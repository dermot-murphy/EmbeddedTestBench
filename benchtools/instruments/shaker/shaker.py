"""The shaker: an exciter driven by a frequency generator, regulated on a reference.

The bench has no shaker of its own make. Its shaker is a small electrodynamic
exciter driven from one channel of the PICO2 Test Board's frequency generator
(channel 2 on the bench PC), with a reference accelerometer on the moving
part. This driver makes the three one instrument:

* **open loop** - :meth:`Shaker.on` starts a sine at a frequency and an
  ``amp`` setting, :meth:`Shaker.off` stops it;
* **measure** - :meth:`Shaker.measure` records the reference and returns the
  velocity RMS at the drive frequency (:mod:`.vibration`);
* **closed loop** - :meth:`Shaker.regulate` sets the amplitude, measures,
  and corrects until the reference reads a target velocity RMS within a
  tolerance, in a bounded number of steps; :meth:`Shaker.hold` checks that it
  stays there;
* **calibration** - :meth:`Shaker.calibrate` measures the velocity at a grid
  of frequencies and settings, saved to a file (:mod:`.calibration`), and the
  loop starts from it.

The reference is not part of the bench's code: a device plugin provides it
(:data:`~.reference.REFERENCE_HOOK`), named in the bench file's
``reference`` option. On ``sim://`` the generator is simulated and the
reference is :class:`~.simulator.SimulatedReference`.

**Safety.** The bench file's ``amp_max_pct`` and ``freq_range_hz`` bound
every setting, and one outside them is refused with nothing sent; the
default is 50 % and 10 Hz to 200 Hz. Connecting stops the channel, closing
stops it, and any error while the driver is driving it stops it before the
error is raised. The PICO2 Test Board does not stop its generator when its
host goes away, so every start is a finite run (``cycles``) that ends by
itself after ``on_limit_s`` seconds, 600 by default: a lost host leaves the
exciter running for that long at most. A specification that drives the
shaker carries a ``warning``.

Traces to: SHAKER-FR-001 .. SHAKER-FR-009, SHAKER-FR-011, SHAKER-FR-012,
SHAKER-ARC-001, SHAKER-DD-DRIVER.
"""

from __future__ import annotations

import math
import os
import time
from dataclasses import dataclass, field
from typing import Any, Callable, Dict, List, Optional, Sequence

from ...core.errors import BenchToolsError, ConfigurationError, InstrumentError
from ...core.events import log_event, log_reading
from ...core.instrument import Instrument, InstrumentIdentity
from ...core.paths import input_paths
from ...core.plugins import REGISTRY
from ..pico2_test_board import Pico2TestBoard
from .calibration import Calibration, CalibrationPoint
from .constants import (
    DEFAULT_AMP_MAX_PCT,
    DEFAULT_CHANNEL,
    DEFAULT_FREQ_RANGE_HZ,
    DEFAULT_MAX_ITERATIONS,
    DEFAULT_ON_LIMIT_S,
    DEFAULT_SETTLE_S,
    DEFAULT_START_PCT,
    DEFAULT_TOLERANCE_PCT,
    DEFAULT_WAVE,
    GENERATOR_FREQ_RANGE_HZ,
    MANUFACTURER,
    MAX_ITERATIONS_LIMIT,
    MAX_STEP_RATIO,
    MEASURES,
    MIN_AMPLITUDE_PCT,
    MODEL,
    NOISE_FLOOR_MM_S,
    ON_LIMIT_RANGE_S,
)
from .reference import REFERENCE_HOOK
from .simulator import ExciterModel, SimulatedReference
from .vibration import Vibration, analyse

__all__ = ["Shaker", "ShakerLimitError", "Regulation", "Hold"]


class ShakerLimitError(ConfigurationError):
    """A frequency or amplitude outside the bench's limits; nothing was sent."""


@dataclass
class Regulation:  # pylint: disable=too-many-instance-attributes
    """What the closed loop did, and where it ended.

    :ivar reached: True if the last measurement was within the tolerance.
    :ivar velocity_mm_s: The last measured velocity RMS.
    :ivar error_pct: Its error from the target, in percent of the target.
    :ivar amplitude_pct: The setting the loop ended at.
    :ivar iterations: Measurements made.
    :ivar steps: Each measurement, as a dictionary.
    :ivar reason: Why the loop stopped short, empty when it reached.
    """

    frequency_hz: float
    target_mm_s: float
    tolerance_pct: float
    measure: str
    reached: bool = False
    velocity_mm_s: float = 0.0
    error_pct: float = 0.0
    amplitude_pct: float = 0.0
    iterations: int = 0
    started_from: str = ""
    steps: List[Dict[str, Any]] = field(default_factory=list)
    reason: str = ""

    def as_dict(self) -> Dict[str, Any]:
        """The result as a JSON-ready dictionary."""
        return dict(self.__dict__)


@dataclass
class Hold:  # pylint: disable=too-many-instance-attributes
    """Repeated measurements at one setting, against a target.

    :ivar held: True if every measurement was within the tolerance.
    """

    frequency_hz: float
    amplitude_pct: float
    target_mm_s: float
    tolerance_pct: float
    measure: str
    held: bool = False
    count: int = 0
    minimum_mm_s: float = 0.0
    maximum_mm_s: float = 0.0
    mean_mm_s: float = 0.0
    worst_error_pct: float = 0.0
    duration_s: float = 0.0
    values: List[float] = field(default_factory=list)

    def as_dict(self) -> Dict[str, Any]:
        """The result as a JSON-ready dictionary."""
        return dict(self.__dict__)


def _number(name: str, value: Any) -> float:
    try:
        number = float(value)
    except (TypeError, ValueError) as exc:
        raise ConfigurationError("%s must be a number, not %r" % (name, value)) from exc
    if math.isnan(number) or math.isinf(number):
        raise ConfigurationError("%s must be a finite number, not %r" % (name, value))
    return number


def _is_simulated(resource: str) -> bool:
    text = (resource or "").strip().lower()
    return not text or text.startswith(("sim://", "mock://")) or text in ("sim", "mock")


class Shaker(Instrument):  # pylint: disable=too-many-instance-attributes,too-many-public-methods
    """An exciter on a frequency generator channel, regulated on a reference.

    Use :meth:`connect`. Example::

        with Shaker.connect("sim://", amp_max_pct=80) as shaker:
            result = shaker.regulate(10, 5.0)
            print(result.velocity_mm_s, result.amplitude_pct)
    """

    MODEL_NAME = "shaker"
    EVENT_SOURCE = "SHAKER"

    def __init__(  # pylint: disable=too-many-arguments,too-many-locals  # each option is a bench option, checked here
        self,
        generator,
        reference=None,
        *,
        channel: int = DEFAULT_CHANNEL,
        amp_max_pct: float = DEFAULT_AMP_MAX_PCT,
        freq_range_hz: Sequence[float] = DEFAULT_FREQ_RANGE_HZ,
        on_limit_s: float = DEFAULT_ON_LIMIT_S,
        settle_s: float = DEFAULT_SETTLE_S,
        tolerance_pct: float = DEFAULT_TOLERANCE_PCT,
        max_iterations: int = DEFAULT_MAX_ITERATIONS,
        measure: str = "tone",
        calibration: Optional[Calibration] = None,
        sleep: Callable[[float], None] = time.sleep,
    ) -> None:
        super().__init__(auto_check_errors=False)
        self.generator = generator
        self.reference = reference
        self.channel = int(channel)
        self.amp_max_pct = _number("amp_max_pct", amp_max_pct)
        if not 0.0 < self.amp_max_pct <= 100.0:
            raise ConfigurationError("amp_max_pct must be above 0 and at most 100, not %r"
                                     % amp_max_pct)
        try:
            low, high = (_number("freq_range_hz", item) for item in freq_range_hz)
        except (TypeError, ValueError) as exc:
            raise ConfigurationError("freq_range_hz must be [low, high] in hertz, not %r"
                                     % (freq_range_hz,)) from exc
        board_low, board_high = GENERATOR_FREQ_RANGE_HZ
        if not board_low <= low < high <= board_high:
            raise ConfigurationError(
                "freq_range_hz must lie within the generator's %g Hz to %g Hz, low below "
                "high, not %r" % (board_low, board_high, list(freq_range_hz)))
        self.freq_range_hz = (low, high)
        self.on_limit_s = _number("on_limit_s", on_limit_s)
        if not ON_LIMIT_RANGE_S[0] <= self.on_limit_s <= ON_LIMIT_RANGE_S[1]:
            raise ConfigurationError("on_limit_s must be %g s to %g s, not %r"
                                     % (ON_LIMIT_RANGE_S + (on_limit_s,)))
        self.settle_s = max(_number("settle_s", settle_s), 0.0)
        self.tolerance_pct = self._tolerance(tolerance_pct)
        self.max_iterations = self._iterations(max_iterations)
        self.measure_by = self._measure(measure)
        self.calibration = calibration
        #: Where :meth:`calibrate` saves when given no path: the bench's file.
        self.calibration_path: Optional[str] = None
        self._sleep = sleep
        self._frequency: Optional[float] = None
        self._amplitude: Optional[float] = None
        self._running = False
        self._target: Optional[float] = None
        self._open_flag = False
        self._adopt(generator, getattr(generator, "_transport", None))

    # ------------------------------------------------------------------
    # Construction
    # ------------------------------------------------------------------
    @classmethod
    @input_paths("calibration")
    def connect(  # pylint: disable=too-many-arguments,too-many-locals
        cls,
        resource: str = "sim://",
        timeout: float = 5.0,
        *,
        channel: int = DEFAULT_CHANNEL,
        amp_max_pct: float = DEFAULT_AMP_MAX_PCT,
        freq_range_hz: Sequence[float] = DEFAULT_FREQ_RANGE_HZ,
        on_limit_s: float = DEFAULT_ON_LIMIT_S,
        settle_s: float = DEFAULT_SETTLE_S,
        tolerance_pct: float = DEFAULT_TOLERANCE_PCT,
        max_iterations: int = DEFAULT_MAX_ITERATIONS,
        measure: str = "tone",
        calibration: Optional[str] = None,
        reference: Optional[Dict[str, Any]] = None,
        initialise: bool = True,
        model: Optional[ExciterModel] = None,
        seed: Optional[int] = 246,
    ) -> "Shaker":
        """Open the generator, the reference, and stop the channel.

        :param resource: The generator: the PICO2 Test Board's port (``COM14``)
            or ``sim://`` for a simulated board, exciter and reference.
        :param channel: The generator channel wired to the exciter.
        :param amp_max_pct: The highest ``amp`` setting allowed, percent.
        :param freq_range_hz: ``[low, high]``, the frequencies allowed.
        :param on_limit_s: Seconds a start runs before it stops by itself.
        :param settle_s: Seconds from a start to a measurement.
        :param tolerance_pct: The loop's default tolerance, percent of target.
        :param max_iterations: The loop's default number of measurements.
        :param measure: ``tone`` (the velocity at the drive frequency) or
            ``band`` (broadband) for the loop and the calibration.
        :param calibration: A calibration file to start the loop from. One
            that does not exist yet is not an error: :meth:`calibrate` writes it.
        :param reference: The reference accelerometer: ``plugin`` (the plugin
            that provides it), and its own options, which the plugin's
            :data:`~.reference.REFERENCE_HOOK` is called with. Ignored on
            ``sim://``. Without one, :meth:`measure`, :meth:`regulate` and
            :meth:`calibrate` are refused; :meth:`on` and :meth:`off` work.
        :param model: The simulated exciter, on ``sim://``.
        :param seed: The simulated reference's noise seed, on ``sim://``.
        """
        loaded = None
        if calibration:
            try:
                loaded = Calibration.load(calibration)
            except ConfigurationError:
                if os.path.exists(calibration):
                    raise
        generator = Pico2TestBoard.connect(resource, timeout=timeout)
        opened = None
        try:
            if _is_simulated(resource):
                opened = SimulatedReference(generator, channel, model=model, seed=seed)
            elif reference:
                opened = _open_reference(reference)
            shaker = cls(generator, opened, channel=channel, amp_max_pct=amp_max_pct,
                         freq_range_hz=freq_range_hz, on_limit_s=on_limit_s,
                         settle_s=settle_s, tolerance_pct=tolerance_pct,
                         max_iterations=max_iterations, measure=measure,
                         calibration=loaded)
            shaker.calibration_path = calibration
            if initialise:
                shaker.initialise()
        except Exception:
            if opened is not None:
                opened.close()
            generator.close()
            raise
        return shaker

    # ------------------------------------------------------------------
    # Lifecycle
    # ------------------------------------------------------------------
    def _open(self) -> None:
        self._open_flag = True

    def _post_open(self) -> None:
        """Stop the channel: a run left from a lost host is stopped here."""
        self.off()
        self.identify(refresh=True)

    def _close(self) -> None:
        try:
            if self._open_flag and getattr(self.generator, "is_open", True):
                self.off()
        except Exception:  # pylint: disable=broad-exception-caught  # close() never raises
            self._logger.warning("could not stop the shaker on close", exc_info=True)
        finally:
            self._open_flag = False
            if self.reference is not None:
                try:
                    self.reference.close()
                except Exception:  # pylint: disable=broad-exception-caught
                    self._logger.warning("error closing the reference", exc_info=True)
            self.generator.close()

    def detach(self) -> None:
        """Close the links but leave the channel running, for ``benchtools shaker
        on``. The run still stops by itself after ``on_limit_s`` seconds."""
        self._open_flag = False
        self.close()

    @property
    def is_open(self) -> bool:
        return self._open_flag

    def _read_identity(self) -> InstrumentIdentity:
        board = self.generator.identify()
        reference = self.reference.describe() if self.reference is not None else {}
        described = ", ".join("%s=%s" % item for item in sorted(reference.items())) or "none"
        raw = "%s on %s %s channel %d; reference %s" % (
            MODEL, board.model or "generator", board.firmware, self.channel, described)
        return InstrumentIdentity(raw=raw, manufacturer=MANUFACTURER, model=MODEL,
                                  serial_number=board.serial_number, firmware=board.firmware)

    # ------------------------------------------------------------------
    # Limits
    # ------------------------------------------------------------------
    @staticmethod
    def _tolerance(value: Any) -> float:
        tolerance = _number("tolerance_pct", value)
        if not 0.0 < tolerance <= 50.0:
            raise ConfigurationError("tolerance_pct must be above 0 and at most 50, not %r"
                                     % value)
        return tolerance

    @staticmethod
    def _iterations(value: Any) -> int:
        count = int(_number("max_iterations", value))
        if not 1 <= count <= MAX_ITERATIONS_LIMIT:
            raise ConfigurationError("max_iterations must be 1 to %d, not %r"
                                     % (MAX_ITERATIONS_LIMIT, value))
        return count

    @staticmethod
    def _measure(value: Any) -> str:
        if value not in MEASURES:
            raise ConfigurationError("measure must be %s, not %r" % (" or ".join(MEASURES), value))
        return str(value)

    def check_frequency(self, frequency_hz: Any) -> float:
        """*frequency_hz* as a number, if the bench allows it.

        :raises ShakerLimitError: outside ``freq_range_hz``.
        """
        frequency = _number("frequency", frequency_hz)
        low, high = self.freq_range_hz
        if not low <= frequency <= high:
            raise ShakerLimitError("%g Hz is outside the shaker's %g Hz to %g Hz"
                                   % (frequency, low, high))
        return frequency

    def check_amplitude(self, amplitude_pct: Any) -> float:
        """*amplitude_pct* as a number, if the bench allows it.

        :raises ShakerLimitError: below 0 or above ``amp_max_pct``.
        """
        amplitude = _number("amplitude", amplitude_pct)
        if not 0.0 <= amplitude <= self.amp_max_pct:
            raise ShakerLimitError("amp %g %% is outside the shaker's 0 %% to %g %%"
                                   % (amplitude, self.amp_max_pct))
        return amplitude

    # ------------------------------------------------------------------
    # Open loop
    # ------------------------------------------------------------------
    def _safely(self, action: Callable[[], Any]) -> Any:
        """Run *action*; on any error, stop the channel, then raise."""
        try:
            return action()
        except BaseException:
            try:
                self.off()
            except Exception:  # pylint: disable=broad-exception-caught
                self._logger.warning("could not stop the shaker after an error", exc_info=True)
            raise

    def on(self, frequency: Optional[float] = None,  # pylint: disable=invalid-name  # a specification step: shaker.on
           amplitude: Optional[float] = None) -> Dict[str, Any]:
        """Start a sine at *frequency* hertz and *amplitude* percent.

        Either may be left out to keep the last one set. A running channel
        is restarted with the new settings. The run stops by itself after
        ``on_limit_s`` seconds.

        :raises ShakerLimitError: for a setting outside the bench's limits,
            with nothing sent.
        :raises ConfigurationError: if no frequency or amplitude was ever set.
        """
        if frequency is None and self._frequency is None:
            raise ConfigurationError("no frequency is set: give one")
        if amplitude is None and self._amplitude is None:
            raise ConfigurationError("no amplitude is set: give one")
        frequency = self.check_frequency(self._frequency if frequency is None else frequency)
        amplitude = self.check_amplitude(self._amplitude if amplitude is None else amplitude)
        cycles = max(1, int(math.ceil(frequency * self.on_limit_s)))

        def start() -> None:
            if self._running:
                self.generator.abort_freq(self.channel)
                self._running = False
            self.generator.wr("wave", DEFAULT_WAVE, self.channel)
            self.generator.wr("freq", frequency, self.channel)
            self.generator.wr("amp", amplitude, self.channel)
            self.generator.wr("cycles", cycles, self.channel)
            self.generator.freq_start(self.channel)
            self._running = True

        self._safely(start)
        self._frequency, self._amplitude = frequency, amplitude
        log_event(self._logger, "shaker_on", "shaker on: %g Hz, amp %g %%, for %g s at most"
                  % (frequency, amplitude, self.on_limit_s),
                  {"frequency_hz": frequency, "amplitude_pct": amplitude,
                   "channel": self.channel, "cycles": cycles})
        return self.state

    def off(self) -> Dict[str, Any]:
        """Stop the channel. Safe to call at any time."""
        self.generator.abort_freq(self.channel)
        was_running, self._running = self._running, False
        if was_running:
            log_event(self._logger, "shaker_off", "shaker off", {"channel": self.channel})
        return self.state

    def set_frequency(self, frequency: float) -> Dict[str, Any]:
        """Set the frequency, applied at once if the shaker is on."""
        value = self.check_frequency(frequency)
        if self._running:
            return self.on(frequency=value)
        self._frequency = value
        return self.state

    def set_amplitude(self, amplitude: float) -> Dict[str, Any]:
        """Set the amplitude, applied at once if the shaker is on."""
        value = self.check_amplitude(amplitude)
        if self._running:
            return self.on(amplitude=value)
        self._amplitude = value
        return self.state

    @property
    def state(self) -> Dict[str, Any]:
        """``on``, ``frequency_hz`` and ``amplitude_pct`` as last set."""
        return {"on": self._running, "frequency_hz": self._frequency,
                "amplitude_pct": self._amplitude, "channel": self.channel}

    @property
    def limits(self) -> Dict[str, Any]:
        """The bench's limits: ``amp_max_pct``, ``freq_range_hz``, ``on_limit_s``."""
        return {"amp_max_pct": self.amp_max_pct, "freq_range_hz": list(self.freq_range_hz),
                "on_limit_s": self.on_limit_s}

    # ------------------------------------------------------------------
    # Measuring
    # ------------------------------------------------------------------
    def _need_reference(self):
        if self.reference is None:
            raise ConfigurationError(
                "the shaker has no reference accelerometer: give the bench file's shaker a "
                "'reference' option naming the plugin that provides one")
        return self.reference

    def measure(self, frequency: Optional[float] = None) -> Vibration:
        """Record the reference and return the vibration at *frequency*.

        *frequency* is the frequency the shaker is on when not given.
        """
        reference = self._need_reference()
        if frequency is None:
            if self._frequency is None:
                raise ConfigurationError("no frequency is set: give one")
            frequency = self._frequency
        frequency = _number("frequency", frequency)

        def take() -> Vibration:
            capture = reference.capture(frequency)
            return analyse(capture, frequency,
                           amplitude_pct=self._amplitude if self._running else 0.0)

        result = self._safely(take)
        log_event(self._logger, "shaker_measurement",
                  "shaker %g Hz, amp %s %%: %.3f mm/s RMS at the tone, %.3f mm/s in %g-%g Hz"
                  % (frequency, result.amplitude_pct, result.velocity_rms_mm_s,
                     result.band_velocity_rms_mm_s, result.band_hz[0], result.band_hz[1]),
                  result.as_dict())
        log_reading(self._logger, "velocity", round(result.value(self.measure_by), 4), "mm/s",
                    frequency_hz=frequency, measure=self.measure_by, axis=result.axis)
        return result

    # ------------------------------------------------------------------
    # Closed loop
    # ------------------------------------------------------------------
    def _start_amplitude(self, frequency: float, target: float) -> tuple:
        estimate = None
        if self.calibration is not None and self.calibration.measure == self.measure_by:
            estimate = self.calibration.amplitude_for(frequency, target)
        if estimate is not None:
            return min(max(estimate, MIN_AMPLITUDE_PCT), self.amp_max_pct), "calibration"
        return self.amp_max_pct * DEFAULT_START_PCT / 100.0, "default"

    def regulate(  # pylint: disable=too-many-arguments,too-many-locals
        self,
        frequency: float,
        velocity: float,
        tolerance_pct: Optional[float] = None,
        max_iterations: Optional[int] = None,
        measure: Optional[str] = None,
    ) -> Regulation:
        """Drive the reference to *velocity* mm/s RMS at *frequency* hertz.

        Starts from the calibration's setting for the frequency, or a quarter
        of the amplitude limit with none; then measures, and corrects by the
        secant through the last two measurements (by proportion after the
        first), each step at most doubling or halving the setting and never
        beyond the limit. Stops when a measurement is within the tolerance
        (reached: the shaker is left on), when the limit cannot give enough,
        or after *max_iterations* measurements (not reached: the shaker is
        switched off).

        :param measure: ``tone`` or ``band``; the driver's default if None.
        :raises ShakerLimitError: for a frequency outside the bench's limits.
        """
        frequency = self.check_frequency(frequency)
        target = _number("velocity", velocity)
        if target <= 0:
            raise ConfigurationError("the target velocity must be above 0 mm/s, not %r" % velocity)
        tolerance = self.tolerance_pct if tolerance_pct is None else self._tolerance(tolerance_pct)
        limit = self.max_iterations if max_iterations is None else self._iterations(max_iterations)
        by = self.measure_by if measure is None else self._measure(measure)
        self._need_reference()
        amplitude, origin = self._start_amplitude(frequency, target)
        result = Regulation(frequency, target, tolerance, by, started_from=origin)
        history: List[tuple] = []
        for _ in range(limit):
            self.on(frequency, amplitude)
            self._sleep(self.settle_s)
            measured = self.measure(frequency)
            value = measured.value(by)
            error = 100.0 * (value - target) / target
            history.append((amplitude, value))
            result.steps.append({"amplitude_pct": round(amplitude, 3),
                                 "velocity_mm_s": round(value, 4), "error_pct": round(error, 2)})
            result.iterations += 1
            result.velocity_mm_s, result.error_pct, result.amplitude_pct = value, error, amplitude
            if abs(error) <= tolerance:
                result.reached = True
                break
            following = self._next_amplitude(history, target)
            if following >= self.amp_max_pct and amplitude >= self.amp_max_pct and value < target:
                result.reason = ("%.3f mm/s at the %g %% limit is below the %g mm/s asked"
                                 % (value, self.amp_max_pct, target))
                break
            amplitude = following
        else:
            result.reason = "not within %g %% after %d measurements" % (tolerance, limit)
        if not result.reached:
            self.off()
        else:
            self._target = target
        log_event(self._logger, "shaker_regulation",
                  "shaker %s %g mm/s at %g Hz: %.3f mm/s, amp %.2f %%, %d step(s)%s"
                  % ("reached" if result.reached else "did not reach", target, frequency,
                     result.velocity_mm_s, result.amplitude_pct, result.iterations,
                     "" if result.reached else " - " + result.reason),
                  result.as_dict())
        return result

    def _next_amplitude(self, history: List[tuple], target: float) -> float:
        amplitude, value = history[-1]
        proposal = None
        if len(history) >= 2:
            (a_0, v_0), (a_1, v_1) = history[-2], history[-1]
            if a_1 != a_0 and (v_1 - v_0) / (a_1 - a_0) > 0 and v_1 > NOISE_FLOOR_MM_S:
                proposal = a_1 + (target - v_1) * (a_1 - a_0) / (v_1 - v_0)
        if proposal is None:
            proposal = amplitude * (target / value if value > NOISE_FLOOR_MM_S else MAX_STEP_RATIO)
        proposal = min(max(proposal, amplitude / MAX_STEP_RATIO), amplitude * MAX_STEP_RATIO)
        return min(max(proposal, MIN_AMPLITUDE_PCT), self.amp_max_pct)

    def hold(self, duration: float = 30.0, velocity: Optional[float] = None,
             tolerance_pct: Optional[float] = None, measure: Optional[str] = None) -> Hold:
        """Measure again and again for *duration* seconds at the present setting.

        At least two measurements. *velocity* is the last regulated target
        when not given.

        :raises ConfigurationError: if the shaker is off, or there is no target.
        """
        if not self._running or self._frequency is None:
            raise ConfigurationError("the shaker is off: regulate or switch it on first")
        target = self._target if velocity is None else _number("velocity", velocity)
        if not target:
            raise ConfigurationError("no target velocity: give one, or regulate first")
        tolerance = self.tolerance_pct if tolerance_pct is None else self._tolerance(tolerance_pct)
        by = self.measure_by if measure is None else self._measure(measure)
        seconds = max(_number("duration", duration), 0.0)
        result = Hold(self._frequency, self._amplitude or 0.0, target, tolerance, by)
        started = time.monotonic()
        while result.count < 2 or time.monotonic() - started < seconds:
            result.values.append(self.measure(self._frequency).value(by))
            result.count += 1
        result.duration_s = round(time.monotonic() - started, 2)
        errors = [100.0 * (value - target) / target for value in result.values]
        result.minimum_mm_s, result.maximum_mm_s = min(result.values), max(result.values)
        result.mean_mm_s = sum(result.values) / result.count
        result.worst_error_pct = max(errors, key=abs)
        result.held = all(abs(error) <= tolerance for error in errors)
        log_event(self._logger, "shaker_hold",
                  "shaker held %g mm/s at %g Hz: %d measurement(s), %.3f to %.3f mm/s, %s"
                  % (target, self._frequency, result.count, result.minimum_mm_s,
                     result.maximum_mm_s, "within" if result.held else "NOT within"),
                  result.as_dict())
        return result

    # ------------------------------------------------------------------
    # Calibration
    # ------------------------------------------------------------------
    def calibrate(self, frequencies: Sequence[float], amplitudes: Sequence[float],
                  path: Optional[str] = None) -> Calibration:
        """Measure the velocity at each frequency and setting; save it to *path*.

        Every setting is checked against the limits before the shaker starts.
        The shaker is switched off between frequencies and at the end. The
        calibration becomes the one the loop starts from. *path* is the
        bench file's ``calibration`` when not given; none means not saved.
        """
        reference = self._need_reference()
        checked_f = [self.check_frequency(item) for item in frequencies]
        checked_a = sorted(self.check_amplitude(item) for item in amplitudes)
        if not checked_f or not checked_a:
            raise ConfigurationError("a calibration needs a frequency and an amplitude")
        calibration = Calibration(measure=self.measure_by,
                                  generator={"model": self.generator.identify().model,
                                             "firmware": self.generator.identify().firmware,
                                             "channel": self.channel},
                                  reference=reference.describe())

        def run() -> None:
            for frequency in checked_f:
                for amplitude in checked_a:
                    self.on(frequency, amplitude)
                    self._sleep(self.settle_s)
                    measured = self.measure(frequency)
                    calibration.add(CalibrationPoint(
                        frequency, amplitude, round(measured.value(self.measure_by), 5),
                        round(measured.acceleration_peak_g, 6),
                        round(measured.band_velocity_rms_mm_s, 5)))
                self.off()

        try:
            self._safely(run)
        finally:
            self.off()
        target = path or self.calibration_path
        if target:
            calibration.save(target)
        self.calibration = calibration
        log_event(self._logger, "shaker_calibration", "shaker calibrated: %d point(s)%s"
                  % (len(calibration.points), " saved to %s" % target if target else ""),
                  calibration.as_dict())
        return calibration

    def load_calibration(self, path: str) -> Calibration:
        """Start the loop from the calibration in *path*."""
        self.calibration = Calibration.load(path)
        self.calibration_path = path
        return self.calibration


def _open_reference(options: Dict[str, Any]):
    """The reference a plugin provides, from the bench file's ``reference``."""
    if not isinstance(options, dict) or not options.get("plugin"):
        raise ConfigurationError(
            "the shaker's reference must be a mapping naming its 'plugin', not %r" % (options,))
    settings = dict(options)
    name = str(settings.pop("plugin"))
    factory = REGISTRY.hook_of(name, REFERENCE_HOOK)
    try:
        return factory(**settings)
    except BenchToolsError:
        raise
    except TypeError as exc:
        raise ConfigurationError("plugin %s's %s does not take these options: %s"
                                 % (name, REFERENCE_HOOK, exc)) from exc
    except Exception as exc:  # pylint: disable=broad-exception-caught
        raise InstrumentError("plugin %s could not open its reference: %s" % (name, exc)) from exc
