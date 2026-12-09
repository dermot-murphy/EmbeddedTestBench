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
  (:meth:`Shaker.regulate`, :meth:`Shaker.hold`) is kept as a calibration aid:
  it finds the setting for a target with the reference on.
* **use** - the device under test is on the exciter and there is no reference.
  :meth:`Shaker.set_velocity` sets the amplitude for a target velocity at a
  frequency from a valid calibration, open loop, refusing a frequency or
  velocity the calibration does not cover, and reports the calibration used
  (file, SHA-256, date) and its expected uncertainty. If the device under test
  reports acceleration itself, a plugin may provide it as a ``check``, which
  :meth:`Shaker.set_velocity` can read as a comparison, never as a reference.

Both modes share the open loop - :meth:`Shaker.on` and :meth:`Shaker.off` -
and :meth:`Shaker.measure`, which reads the reference or the check. On
``sim://`` the generator is simulated and the simulated accelerometer
(:class:`~.simulator.SimulatedReference`) is the reference in the calibration
mode and the check in the use mode.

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
from .calibration import Calibration, CalibrationPoint, utc_now
from .constants import (
    DEFAULT_AMP_MAX_PCT,
    DEFAULT_CALIBRATION_MAX_AGE_DAYS,
    DEFAULT_CHANNEL,
    DEFAULT_FREQ_RANGE_HZ,
    DEFAULT_MASS_TOLERANCE_PCT,
    DEFAULT_MAX_ITERATIONS,
    DEFAULT_ON_LIMIT_S,
    DEFAULT_REPEATS,
    DEFAULT_SETTLE_S,
    DEFAULT_START_PCT,
    DEFAULT_TOLERANCE_PCT,
    DEFAULT_WAVE,
    GENERATOR_FREQ_RANGE_HZ,
    MANUFACTURER,
    MAX_ITERATIONS_LIMIT,
    MAX_REPEATS,
    MAX_STEP_RATIO,
    MEASURES,
    MIN_AMPLITUDE_PCT,
    MODEL,
    MODES,
    NOISE_FLOOR_MM_S,
    ON_LIMIT_RANGE_S,
)
from .reference import REFERENCE_HOOK
from .simulator import ExciterModel, SimulatedReference
from .vibration import Vibration, analyse

__all__ = ["Shaker", "ShakerLimitError", "Regulation", "Hold", "Setting"]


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


@dataclass
class Setting:  # pylint: disable=too-many-instance-attributes
    """What the use mode set, from which calibration, and how sure it is.

    :ivar amplitude_pct: The ``amp`` setting the calibration gives.
    :ivar uncertainty_pct: The calibration's expanded uncertainty (k = 2) at
        the frequency, in percent of the target: the velocity expected on a
        device of the calibration's mass and mounting.
    :ivar calibration: The file, its SHA-256, its date, its reference and the
        mass it was made with.
    :ivar warnings: What may make the calibration not hold, such as a mounted
        mass unlike the calibration's.
    :ivar checked: True if a ``check`` was read; then ``measured_mm_s``,
        ``error_pct`` and ``within_uncertainty`` say what it read.
    """

    frequency_hz: float
    target_mm_s: float
    amplitude_pct: float
    mode: str
    uncertainty_pct: float
    measure: str
    calibration: Dict[str, Any] = field(default_factory=dict)
    uncertainty_notes: List[str] = field(default_factory=list)
    warnings: List[str] = field(default_factory=list)
    checked: bool = False
    checked_by: str = ""
    measured_mm_s: Optional[float] = None
    error_pct: Optional[float] = None
    within_uncertainty: Optional[bool] = None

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


def _positive(name: str, value: Any) -> float:
    number = _number(name, value)
    if number <= 0:
        raise ConfigurationError("%s must be above 0, not %r" % (name, value))
    return number


#: The bench options :meth:`Shaker.connect` passes on to the shaker.
_OPTIONS = frozenset((
    "channel", "amp_max_pct", "freq_range_hz", "on_limit_s", "settle_s", "tolerance_pct",
    "max_iterations", "measure", "calibration_max_age_days", "repeats", "shaker_id",
    "mounted_mass_g", "mass_tolerance_pct", "reference_uncertainty_pct", "sleep"))


def _is_simulated(resource: str) -> bool:
    text = (resource or "").strip().lower()
    return not text or text.startswith(("sim://", "mock://")) or text in ("sim", "mock")


class Shaker(Instrument):  # pylint: disable=too-many-instance-attributes,too-many-public-methods
    """An exciter on a frequency generator channel: calibrated, then used open loop.

    Use :meth:`connect`. Example::

        with Shaker.connect("sim://", amp_max_pct=80, mode="calibration") as shaker:
            shaker.calibrate([10], [20, 40, 60, 80], path="cal.json")
        with Shaker.connect("sim://", amp_max_pct=80, mode="use",
                            calibration="cal.json") as shaker:
            setting = shaker.set_velocity(10, 5.0)
            print(setting.amplitude_pct, setting.uncertainty_pct)
    """

    MODEL_NAME = "shaker"
    EVENT_SOURCE = "SHAKER"

    def __init__(  # pylint: disable=too-many-arguments,too-many-locals,too-many-statements  # each option is a bench option, checked here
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
        self.mounted_mass_g = (None if mounted_mass_g is None
                               else _positive("mounted_mass_g", mounted_mass_g))
        self.mass_tolerance_pct = _positive("mass_tolerance_pct", mass_tolerance_pct)
        self.reference_uncertainty_pct = (
            None if reference_uncertainty_pct is None
            else _positive("reference_uncertainty_pct", reference_uncertainty_pct))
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
            ``mounted_mass_g``, ``mass_tolerance_pct`` and
            ``reference_uncertainty_pct``.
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
                opened = SimulatedReference(generator, channel, model=model, seed=seed)
            elif mode == "calibration":
                opened = _open_reference(reference)
            elif check:
                opened = _open_reference(check)
            if mode == "calibration":
                shaker = cls(generator, opened, mode=mode, calibration=loaded, **options)
            else:
                shaker = cls(generator, None, mode=mode, check=opened, calibration=loaded,
                             **options)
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
    # Closed loop: a calibration aid, with the reference on the exciter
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

        The calibration mode only: a calibration aid that finds the setting for
        a target with the reference on the exciter. A project, with its device
        under test on the exciter and no reference, uses :meth:`set_velocity`.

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

        Reads the reference, or in the use mode the check; refused with neither.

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
    def calibrate(self, frequencies: Sequence[float], amplitudes: Sequence[float],  # pylint: disable=too-many-locals
                  path: Optional[str] = None, repeats: Optional[int] = None) -> Calibration:
        """Measure the velocity at each frequency and setting; save it to *path*.

        The calibration mode only. The whole grid is measured *repeats* times
        (the bench's ``repeats``, 2 by default), so that the scatter gives the
        repeatability. Every setting is checked against the limits before the
        shaker starts. The shaker is switched off between frequencies and at
        the end. The calibration records the date, the generator and channel,
        the exciter (``shaker_id``), the reference, the mounted mass and the
        reference's uncertainty, and becomes the shaker's calibration. *path*
        is the bench file's ``calibration`` when not given; none means not
        saved.
        """
        reference = self._need_reference()
        checked_f = [self.check_frequency(item) for item in frequencies]
        checked_a = sorted(self.check_amplitude(item) for item in amplitudes)
        passes = self.repeats if repeats is None else self._repeats(repeats)
        if not checked_f or not checked_a:
            raise ConfigurationError("a calibration needs a frequency and an amplitude")
        board = self.generator.identify()
        described = dict(reference.describe())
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
                                  reference_uncertainty_pct=uncertainty)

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
                            round(measured.band_velocity_rms_mm_s, 5), repeat))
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

    # ------------------------------------------------------------------
    # The use mode: open loop from the calibration
    # ------------------------------------------------------------------
    def calibration_status(self) -> Dict[str, Any]:
        """Whether the shaker has a valid calibration, and why not.

        ``valid``, ``problems``, ``file``, ``sha256``, ``created``,
        ``age_days``, ``frequencies_hz`` and each frequency's velocity range
        and uncertainty.
        """
        calibration = self.calibration
        if calibration is None:
            return {"valid": False, "problems": ["no calibration is loaded%s" % (
                " (%s does not exist yet)" % self.calibration_path
                if self.calibration_path else "")],
                "file": self.calibration_path, "sha256": "", "created": "",
                "age_days": None, "frequencies_hz": [], "fits": []}
        problems = calibration.problems(channel=self.channel, measure=self.measure_by,
                                        max_age_days=self.calibration_max_age_days,
                                        board_serial=self._board_serial(),
                                        shaker_id=self.shaker_id)
        age = calibration.age_days()
        return {"valid": not problems, "problems": problems,
                "file": calibration.source or self.calibration_path,
                "sha256": calibration.sha256, "created": calibration.created,
                "age_days": None if age is None else round(age, 2),
                "frequencies_hz": calibration.frequencies,
                "fits": [{"frequency_hz": fit.frequency_hz,
                          "velocity_range_mm_s": list(fit.velocity_range_mm_s),
                          "uncertainty_pct": round(fit.uncertainty_pct, 3)}
                         for fit in calibration.fits]}

    def _board_serial(self) -> str:
        try:
            return str(self.generator.identify().serial_number or "")
        except BenchToolsError:
            return ""

    def _mass_warnings(self, calibration: Calibration) -> List[str]:
        made, mounted = calibration.mounted_mass_g, self.mounted_mass_g
        if made is None or mounted is None:
            return ["the mass %s not known: the calibration holds for a device of the "
                    "reference's mass and mounting" % (
                        "of the calibration's reference and of the mounted device are"
                        if made is None and mounted is None else
                        "of the calibration's reference is" if made is None else
                        "of the mounted device is")]
        differs = 100.0 * abs(mounted - made) / made
        if differs > self.mass_tolerance_pct:
            return ["the mounted %g g differs from the calibration's %g g by %.0f %%, more "
                    "than the %g %% allowed: the exciter's response may not be the "
                    "calibrated one" % (mounted, made, differs, self.mass_tolerance_pct)]
        return []

    def set_velocity(self, frequency: float, velocity: float,
                     verify: bool = False) -> Setting:
        """Shake at *velocity* mm/s RMS at *frequency* hertz, open loop.

        The amplitude comes from the calibration (:meth:`Calibration.setting_for`):
        only a calibrated frequency, only a velocity within those measured
        there, and only a valid calibration (:meth:`calibration_status`).
        The shaker is left on. The result names the calibration (file,
        SHA-256, date) and its expected uncertainty, with any warning about
        the mounted mass. With *verify*, after the settling time the reference
        (calibration mode) or the check (use mode) is read and compared; in
        a project there is usually none, and the setting is not corrected.

        :raises ConfigurationError: with no calibration, or one not valid.
        :raises CalibrationRangeError: for a frequency or velocity it does not
            cover; nothing is sent.
        :raises ShakerLimitError: for a setting beyond the bench's limits.
        """
        frequency = self.check_frequency(frequency)
        target = _number("velocity", velocity)
        if target <= 0:
            raise ConfigurationError("the target velocity must be above 0 mm/s, not %r" % velocity)
        status = self.calibration_status()
        if not status["valid"]:
            raise ConfigurationError("no valid shaker calibration: %s"
                                     % "; ".join(status["problems"]))
        calibration = self.calibration
        assert calibration is not None
        amplitude, fit = calibration.setting_for(frequency, target)
        amplitude = self.check_amplitude(round(amplitude, 3))
        result = Setting(frequency, target, amplitude, self.mode, round(fit.uncertainty_pct, 3),
                         calibration.measure,
                         calibration={"file": status["file"], "sha256": status["sha256"],
                                      "created": status["created"],
                                      "age_days": status["age_days"],
                                      "reference": calibration.reference,
                                      "mounted_mass_g": calibration.mounted_mass_g,
                                      "shaker": calibration.shaker},
                         uncertainty_notes=list(fit.notes),
                         warnings=self._mass_warnings(calibration))
        self.on(frequency, amplitude)
        self._target = target
        if verify:
            if self._sensor() is None:
                raise ConfigurationError("verify needs a reference or a check to read; "
                                         "this bench has neither")
            self._sleep(self.settle_s)
            value = self.measure(frequency).value(calibration.measure)
            result.checked, result.checked_by = True, (
                "reference" if self.mode == "calibration" else "check")
            result.measured_mm_s = round(value, 4)
            result.error_pct = round(100.0 * (value - target) / target, 2)
            result.within_uncertainty = abs(result.error_pct) <= result.uncertainty_pct
        log_event(self._logger, "shaker_setting",
                  "shaker set %g mm/s at %g Hz open loop: amp %.2f %%, +/-%.1f %% (k=2), "
                  "calibration %s of %s%s" % (
                      target, frequency, amplitude, result.uncertainty_pct,
                      (status["sha256"] or "")[:12], status["created"],
                      "; %s read %.3f mm/s (%+.1f %%)" % (result.checked_by,
                                                          result.measured_mm_s or 0.0,
                                                          result.error_pct or 0.0)
                      if result.checked else ""),
                  result.as_dict())
        return result

    def load_calibration(self, path: str) -> Calibration:
        """Use the calibration in *path*: for the use mode, and the loop's start."""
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
