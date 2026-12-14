"""The shaker: an exciter driven by a frequency generator, in two modes.

The bench has no shaker of its own make. Its shaker is a small electrodynamic
exciter driven from one channel of the PICO2 Test Board's frequency generator
(channel 2 on the bench PC). The exciter holds **one sensor**, so the driver
has two modes (the owner's design, 2026-12-09):

* **calibration** - a reference accelerometer is on the exciter, provided by a
  device plugin (:data:`~.reference.REFERENCE_HOOK`, the bench's ``reference``
  option). :meth:`Shaker.calibrate` measures the velocity RMS at a grid of
  frequencies and ``amp`` settings, ``repeats`` times, and saves a calibration
  file (:mod:`.calibration`) with its fit and uncertainty, the date, the
  reference, the mounted mass, the generator and the exciter. The closed loop
  (:mod:`.closed_loop`: ``regulate``, ``hold``) is kept as a calibration aid:
  it finds the setting for a target with the reference on, and is refused in
  the use mode. A calibration is only as traceable as its reference: one made
  against a product sensor says so.
* **use** - the device under test is on the exciter and there is no reference.
  :meth:`Shaker.set_velocity` (:mod:`.open_loop`) sets the amplitude for a
  target velocity from a valid calibration, open loop, at any frequency within
  the bench's limits: between calibrated frequencies the response is
  interpolated, beyond them extrapolated (:mod:`.expectation`). It reports the
  calibration used (file, SHA-256, date, what it was made against), the
  expected deviation of the velocity, and warns - in the result and the log -
  of a deviation above ``max_uncertainty_pct``, a frequency within 2 Hz of a
  multiple of mains (``mains_hz``) and an extrapolation. It refuses only what
  the bench's limits cannot reach. :meth:`Shaker.expect` gives the same
  without moving anything. The use mode needs the bench to name the exciter
  (``shaker_id``). If the device under test
  reports acceleration itself, a plugin may provide it as a ``check``, which
  :meth:`Shaker.set_velocity` can read as a comparison, never as a reference.

Both modes share the open loop - :meth:`Shaker.on` and :meth:`Shaker.off` -
and :meth:`Shaker.measure`, which reads the reference or the check. On
``sim://`` the generator is simulated and the simulated accelerometer
(:class:`~.simulator.SimulatedReference`) is the reference in the calibration
mode and the check in the use mode.

**Safety.** The bench file's ``amp_max_pct`` and ``freq_range_hz`` bound
every setting, and one outside them is refused with nothing sent; the
default is 50 % and 10 Hz to 200 Hz. Connecting stops the channel (with or
without ``initialise``), closing stops it, and any error while the driver is
driving it stops it before the error is raised. The PICO2 Test Board does not
stop its generator when its host goes away, so every start is a finite run (``cycles``) that ends by
itself after ``on_limit_s`` seconds, 600 by default: a lost host leaves the
exciter running for that long at most. A specification that drives the
shaker carries a ``warning``.

Traces to: SHAKER-FR-001 .. SHAKER-FR-009, SHAKER-FR-011 .. SHAKER-FR-013,
SHAKER-ARC-001, SHAKER-DD-DRIVER.
"""

from __future__ import annotations

import math
import os
import time
from typing import Any, Callable, Dict, Optional, Sequence

from ...core.errors import BenchToolsError, ConfigurationError, InstrumentError
from ...core.events import log_event, log_reading
from ...core.instrument import Instrument, InstrumentIdentity
from ...core.paths import input_paths
from ...core.plugins import REGISTRY
from ..pico2_test_board import Pico2TestBoard
from .calibration import Calibration, CalibrationPoint, utc_now
from .closed_loop import ClosedLoopMixin, Hold, Regulation
from .closed_loop import checked_number as _number
from .expectation import Expectation, ShakerLimitError
from .open_loop import OpenLoopMixin, Setting
from .constants import (
    DEFAULT_AMP_MAX_PCT,
    DEFAULT_CALIBRATION_MAX_AGE_DAYS,
    DEFAULT_CHANNEL,
    DEFAULT_FREQ_RANGE_HZ,
    DEFAULT_MAINS_HZ,
    DEFAULT_MASS_TOLERANCE_PCT,
    DEFAULT_MAX_ITERATIONS,
    DEFAULT_MAX_UNCERTAINTY_PCT,
    DEFAULT_ON_LIMIT_S,
    DEFAULT_REPEATS,
    DEFAULT_SETTLE_S,
    DEFAULT_TOLERANCE_PCT,
    DEFAULT_WAVE,
    GENERATOR_FREQ_RANGE_HZ,
    MANUFACTURER,
    MAX_ITERATIONS_LIMIT,
    MAX_REPEATS,
    MEASURES,
    MODEL,
    MODES,
    ON_LIMIT_RANGE_S,
)
from .reference import REFERENCE_HOOK, check_reference
from .simulator import ExciterModel, SimulatedReference
from .vibration import Vibration, analyse

__all__ = ["Shaker", "ShakerLimitError", "Regulation", "Hold", "Setting", "Expectation"]


def _positive(name: str, value: Any) -> float:
    number = _number(name, value)
    if number <= 0:
        raise ConfigurationError("%s must be above 0, not %r" % (name, value))
    return number


#: The bench options :meth:`Shaker.connect` passes on to the shaker.
_OPTIONS = frozenset((
    "channel", "amp_max_pct", "freq_range_hz", "on_limit_s", "settle_s", "tolerance_pct",
    "max_iterations", "measure", "calibration_max_age_days", "repeats", "shaker_id",
    "mounted_mass_g", "mass_tolerance_pct", "reference_uncertainty_pct",
    "max_uncertainty_pct", "mains_hz", "mounting", "sleep"))


def _is_simulated(resource: str) -> bool:
    text = (resource or "").strip().lower()
    return not text or text.startswith(("sim://", "mock://")) or text in ("sim", "mock")


class Shaker(ClosedLoopMixin, OpenLoopMixin, Instrument):  # pylint: disable=too-many-instance-attributes
    """An exciter on a frequency generator channel: calibrated, then used open loop.

    Use :meth:`connect`. Example::

        with Shaker.connect("sim://", amp_max_pct=80, mode="calibration",
                            shaker_id="exciter-1") as shaker:
            shaker.calibrate([10], [20, 40, 60, 80], path="cal.json")
        with Shaker.connect("sim://", amp_max_pct=80, mode="use", shaker_id="exciter-1",
                            calibration="cal.json") as shaker:
            setting = shaker.set_velocity(10, 5.0)
            print(setting.amplitude_pct, setting.uncertainty_pct)
    """

    MODEL_NAME = "shaker"
    EVENT_SOURCE = "SHAKER"

    def __init__(  # pylint: disable=too-many-arguments,too-many-locals  # each option is a bench option, checked here
        self,
        generator,
        reference=None,
        *,
        mode: Optional[str] = None,
        check=None,
        channel: int = DEFAULT_CHANNEL,
        amp_max_pct: float = DEFAULT_AMP_MAX_PCT,
        freq_range_hz: Sequence[float] = DEFAULT_FREQ_RANGE_HZ,
        on_limit_s: float = DEFAULT_ON_LIMIT_S,
        settle_s: float = DEFAULT_SETTLE_S,
        tolerance_pct: float = DEFAULT_TOLERANCE_PCT,
        max_iterations: int = DEFAULT_MAX_ITERATIONS,
        measure: str = "tone",
        calibration: Optional[Calibration] = None,
        calibration_max_age_days: float = DEFAULT_CALIBRATION_MAX_AGE_DAYS,
        repeats: int = DEFAULT_REPEATS,
        shaker_id: str = "",
        mounted_mass_g: Optional[float] = None,
        mass_tolerance_pct: float = DEFAULT_MASS_TOLERANCE_PCT,
        reference_uncertainty_pct: Optional[float] = None,
        max_uncertainty_pct: float = DEFAULT_MAX_UNCERTAINTY_PCT,
        mains_hz: float = DEFAULT_MAINS_HZ,
        mounting: str = "",
        sleep: Callable[[float], None] = time.sleep,
    ) -> None:
        super().__init__(auto_check_errors=False)
        self.mode = self._mode(mode, reference, check)
        self.generator = generator
        self.reference = reference
        self.check = check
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
        self.calibration_max_age_days = _number("calibration_max_age_days",
                                                calibration_max_age_days)
        self.repeats = self._repeats(repeats)
        self.shaker_id = str(shaker_id or "")
        if self.mode == "use" and not self.shaker_id:
            raise ConfigurationError(
                "the use mode needs 'shaker_id', the exciter's identity, so that a "
                "calibration of another exciter is not used")
        self.mounted_mass_g = (None if mounted_mass_g is None
                               else _positive("mounted_mass_g", mounted_mass_g))
        self.mounting = str(mounting or "")
        self.mass_tolerance_pct = _positive("mass_tolerance_pct", mass_tolerance_pct)
        self.reference_uncertainty_pct = (
            None if reference_uncertainty_pct is None
            else _positive("reference_uncertainty_pct", reference_uncertainty_pct))
        self.max_uncertainty_pct = _positive("max_uncertainty_pct", max_uncertainty_pct)
        self.mains_hz = _number("mains_hz", mains_hz)
        if self.mains_hz < 0:
            raise ConfigurationError("mains_hz must be 0 (no check) or above, not %r" % mains_hz)
        #: Where :meth:`calibrate` saves when given no path: the bench's file.
        self.calibration_path: Optional[str] = None
        self._sleep = sleep
        self._frequency: Optional[float] = None
        self._amplitude: Optional[float] = None
        self._running = False
        self._target: Optional[float] = None
        self._open_flag = False
        self._adopt(generator, getattr(generator, "_transport", None))

    @staticmethod
    def _mode(mode: Optional[str], reference: Any, check: Any) -> str:
        chosen = mode or ("calibration" if reference is not None else "use")
        if chosen not in MODES:
            raise ConfigurationError("mode must be %s, not %r" % (" or ".join(MODES), mode))
        if chosen == "use" and reference is not None:
            raise ConfigurationError(
                "the use mode has no reference: the shaker holds the device under test. "
                "Give 'check' instead if the device reports acceleration itself")
        if chosen == "calibration" and check is not None:
            raise ConfigurationError("the calibration mode measures with its 'reference', "
                                     "not a 'check'")
        return chosen

    # ------------------------------------------------------------------
    # Construction
    # ------------------------------------------------------------------
    @classmethod
    @input_paths("calibration")
    def connect(  # pylint: disable=too-many-arguments,too-many-locals,too-many-branches  # each mode and option checked before a port opens
        cls,
        resource: str = "sim://",
        timeout: float = 5.0,
        *,
        mode: Optional[str] = None,
        calibration: Optional[str] = None,
        reference: Optional[Dict[str, Any]] = None,
        check: Optional[Dict[str, Any]] = None,
        initialise: bool = True,
        model: Optional[ExciterModel] = None,
        seed: Optional[int] = 246,
        **options: Any,
    ) -> "Shaker":
        """Open the generator, the reference or the check, and stop the channel.

        :param resource: The generator: the PICO2 Test Board's port (``COM14``)
            or ``sim://`` for a simulated board, exciter and accelerometer.
        :param mode: ``calibration`` (a reference on the exciter) or ``use``
            (the device under test on it, no reference). When not given,
            ``calibration`` if a reference is named or on ``sim://``, else ``use``.
        :param calibration: The calibration file: the one the use mode sets
            from, and the one :meth:`calibrate` writes. One that does not
            exist yet is not an error when connecting.
        :param reference: The reference accelerometer, for the calibration
            mode: ``plugin`` (the plugin that provides it) and its own options,
            which the plugin's :data:`~.reference.REFERENCE_HOOK` is called
            with. Ignored on ``sim://``.
        :param check: The same, for the use mode: the device under test's own
            accelerometer, if it has one, read as a comparison only.
        :param model: The simulated exciter, on ``sim://``.
        :param seed: The simulated accelerometer's noise seed, on ``sim://``.
        :param options: The rest of the bench's options: ``channel``,
            ``amp_max_pct``, ``freq_range_hz``, ``on_limit_s``, ``settle_s``,
            ``tolerance_pct``, ``max_iterations``, ``measure``,
            ``calibration_max_age_days``, ``repeats``, ``shaker_id``,
            ``mounted_mass_g``, ``mass_tolerance_pct``,
            ``reference_uncertainty_pct``, ``max_uncertainty_pct``,
            ``mains_hz`` and ``mounting``.

        The channel is stopped whether or not *initialise* is given: a run
        left from a lost host must not go on under a new connection.
        """
        unknown = set(options) - _OPTIONS
        if unknown:
            raise ConfigurationError("the shaker has no option %s" % ", ".join(sorted(unknown)))
        loaded = None
        if calibration:
            try:
                loaded = Calibration.load(calibration)
            except ConfigurationError:
                if os.path.exists(calibration):
                    raise
        simulated = _is_simulated(resource)
        if mode is None:
            mode = "calibration" if (simulated or reference) else "use"
        if mode not in MODES:
            raise ConfigurationError("mode must be %s, not %r" % (" or ".join(MODES), mode))
        if not simulated and mode == "calibration" and not reference:
            raise ConfigurationError("the calibration mode needs a 'reference': the plugin "
                                     "that provides the accelerometer on the exciter")
        if not simulated and mode == "use" and reference:
            cls._mode(mode, reference, None)       # raises, naming 'check'
        channel = int(options.get("channel", DEFAULT_CHANNEL))
        generator = Pico2TestBoard.connect(resource, timeout=timeout)
        opened = None
        try:
            if simulated:
                opened = check_reference(SimulatedReference(generator, channel, model=model,
                                                            seed=seed))
            elif mode == "calibration":
                opened = _open_reference(reference, "reference")
            elif check:
                opened = _open_reference(check, "check")
            if mode == "calibration":
                shaker = cls(generator, opened, mode=mode, calibration=loaded, **options)
            else:
                shaker = cls(generator, None, mode=mode, check=opened, calibration=loaded,
                             **options)
            shaker.calibration_path = calibration
            shaker.off()                 # with or without initialise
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
            for sensor in (self.reference, self.check):
                if sensor is not None:
                    try:
                        sensor.close()
                    except Exception:  # pylint: disable=broad-exception-caught
                        self._logger.warning("error closing the accelerometer", exc_info=True)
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
        sensor = self._sensor()
        found = sensor.describe() if sensor is not None else {}
        described = ", ".join("%s=%s" % item for item in sorted(found.items())) or "none"
        raw = "%s on %s %s channel %d; %s mode; %s %s" % (
            MODEL, board.model or "generator", board.firmware, self.channel, self.mode,
            "reference" if self.mode == "calibration" else "check", described)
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
    def _repeats(value: Any) -> int:
        count = int(_number("repeats", value))
        if not 1 <= count <= MAX_REPEATS:
            raise ConfigurationError("repeats must be 1 to %d, not %r" % (MAX_REPEATS, value))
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
    def _sensor(self):
        """The reference in the calibration mode, the check (or None) in the use mode."""
        return self.reference if self.mode == "calibration" else self.check

    def _need_reference(self):
        if self.mode != "calibration":
            raise ConfigurationError(
                "the shaker is in the use mode: the device under test is on the exciter and "
                "there is no reference. Calibrating and the closed loop need the calibration "
                "mode, with the reference mounted")
        if self.reference is None:
            raise ConfigurationError(
                "the shaker has no reference accelerometer: give the bench file's shaker a "
                "'reference' option naming the plugin that provides one")
        return self.reference

    def measure(self, frequency: Optional[float] = None) -> Vibration:
        """Record the reference (or, in the use mode, the check) at *frequency*.

        *frequency* is the frequency the shaker is on when not given.

        :raises ConfigurationError: in the use mode with no check.
        """
        reference = self._sensor()
        if reference is None:
            raise ConfigurationError(
                "nothing to measure with: the use mode has no reference, and this bench "
                "names no 'check'")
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
    # Calibration
    # ------------------------------------------------------------------
    def calibrate(self, frequencies: Sequence[float], amplitudes: Sequence[float],  # pylint: disable=too-many-locals
                  path: Optional[str] = None, repeats: Optional[int] = None) -> Calibration:
        """Measure the velocity at each frequency and setting; save it to *path*.

        The calibration mode only. The whole grid is measured *repeats* times
        (the bench's ``repeats``, 2 by default), so that the scatter gives the
        repeatability. Every setting is checked against the limits before the
        shaker starts. The shaker is switched off between frequencies and at
        the end. The calibration records the date, the generator and channel,
        the exciter (``shaker_id``, required), the reference and whether it is
        traceable, the mounted mass and the reference's uncertainty, and
        becomes the shaker's calibration. A frequency within 2 Hz of a
        multiple of mains is calibrated, with a warning in the calibration's
        notes. *path* is the bench file's ``calibration`` when not given;
        none means not saved.

        :raises ConfigurationError: in the use mode, or with no ``shaker_id``.
        """
        reference = self._need_reference()
        if not self.shaker_id:
            raise ConfigurationError("a calibration needs 'shaker_id', the exciter's "
                                     "identity: the use mode refuses one without it")
        checked_f = [self.check_frequency(item) for item in frequencies]
        checked_a = sorted(self.check_amplitude(item) for item in amplitudes)
        passes = self.repeats if repeats is None else self._repeats(repeats)
        if not checked_f or not checked_a:
            raise ConfigurationError("a calibration needs a frequency and an amplitude")
        board = self.generator.identify()
        described = dict(reference.describe())
        described["traceable"] = described.get("traceable") is True
        uncertainty = self.reference_uncertainty_pct
        if uncertainty is None and described.get("uncertainty_pct") is not None:
            uncertainty = _positive("uncertainty_pct", described["uncertainty_pct"])
        mass = self.mounted_mass_g
        if mass is None and described.get("mass_g") is not None:
            mass = _positive("mass_g", described["mass_g"])
        calibration = Calibration(measure=self.measure_by, repeats=passes, created=utc_now(),
                                  generator={"model": board.model, "firmware": board.firmware,
                                             "serial": board.serial_number,
                                             "channel": self.channel},
                                  shaker={"id": self.shaker_id},
                                  reference=described, mounted_mass_g=mass,
                                  reference_uncertainty_pct=uncertainty,
                                  notes=self._mains_notes(checked_f),
                                  mounting=self.mounting)
        for note in calibration.notes:
            self._logger.warning("shaker calibration: %s", note)

        def run() -> None:
            for repeat in range(1, passes + 1):
                for frequency in checked_f:
                    for amplitude in checked_a:
                        self.on(frequency, amplitude)
                        self._sleep(self.settle_s)
                        measured = self.measure(frequency)
                        calibration.add(CalibrationPoint(
                            frequency, amplitude, round(measured.value(self.measure_by), 5),
                            round(measured.acceleration_peak_g, 6),
                            round(measured.band_velocity_rms_mm_s, 5), repeat,
                            round(measured.tone_frequency_hz, 4)))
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


def _open_reference(options: Dict[str, Any], role: str = "reference"):
    """The reference (or check) a plugin provides, from the bench file's
    ``reference`` (or ``check``), checked against the interface."""
    if not isinstance(options, dict) or not options.get("plugin"):
        raise ConfigurationError(
            "the shaker's %s must be a mapping naming its 'plugin', not %r" % (role, options))
    settings = dict(options)
    name = str(settings.pop("plugin"))
    factory = REGISTRY.hook_of(name, REFERENCE_HOOK)
    try:
        opened = factory(**settings)
    except BenchToolsError:
        raise
    except TypeError as exc:
        raise ConfigurationError("plugin %s's %s does not take these options: %s"
                                 % (name, REFERENCE_HOOK, exc)) from exc
    except Exception as exc:
        raise InstrumentError("plugin %s could not open its %s: %s" % (name, role, exc)) from exc
    try:
        return check_reference(opened, "plugin %s's %s" % (name, role))
    except ConfigurationError:
        try:
            opened.close()
        except Exception:  # pylint: disable=broad-exception-caught  # the refusal is what matters
            pass
        raise
