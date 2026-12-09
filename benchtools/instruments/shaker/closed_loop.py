"""The shaker's closed loop: a calibration aid, with the reference on the exciter.

:class:`ClosedLoopMixin` is not used alone: :class:`~.shaker.Shaker` provides
the limits, the open loop (``on``, ``off``), the measurement and the
calibration. The loop finds the setting for a target velocity while the
reference is mounted (:meth:`ClosedLoopMixin.regulate`) and checks that it is
stable (:meth:`ClosedLoopMixin.hold`). In the use mode there is no reference
on the exciter, and both are refused: a project sets its velocity open loop
(:meth:`~.shaker.Shaker.set_velocity`).

Traces to: SHAKER-FR-008, SHAKER-DD-DRIVER.
"""

from __future__ import annotations

import math
import time
from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional, Tuple

from ...core.errors import ConfigurationError
from ...core.events import log_event
from .constants import (
    DEFAULT_START_PCT,
    MAX_STEP_RATIO,
    MIN_AMPLITUDE_PCT,
    NOISE_FLOOR_MM_S,
)

__all__ = ["ClosedLoopMixin", "Regulation", "Hold", "checked_number"]


def checked_number(name: str, value: Any) -> float:
    """*value* as a finite number.

    :raises ConfigurationError: naming *name*, for anything else.
    """
    try:
        number = float(value)
    except (TypeError, ValueError) as exc:
        raise ConfigurationError("%s must be a number, not %r" % (name, value)) from exc
    if math.isnan(number) or math.isinf(number):
        raise ConfigurationError("%s must be a finite number, not %r" % (name, value))
    return number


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


class ClosedLoopMixin:
    """Regulating to a velocity on the reference, and holding it."""

    def _start_amplitude(self, frequency: float, target: float) -> Tuple[float, str]:
        estimate = None
        if self.calibration is not None and self.calibration.measure == self.measure_by:
            estimate = self.calibration.amplitude_for(frequency, target)
        if estimate is not None:
            return min(max(estimate, MIN_AMPLITUDE_PCT), self.amp_max_pct), "calibration"
        return self.amp_max_pct * DEFAULT_START_PCT / 100.0, "default"

    def regulate(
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
        under test on the exciter and no reference, uses ``set_velocity``.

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
        :raises ConfigurationError: in the use mode.
        """
        frequency = self.check_frequency(frequency)
        target = checked_number("velocity", velocity)
        if target <= 0:
            raise ConfigurationError("the target velocity must be above 0 mm/s, not %r" % velocity)
        tolerance = self.tolerance_pct if tolerance_pct is None else self._tolerance(tolerance_pct)
        limit = self.max_iterations if max_iterations is None else self._iterations(max_iterations)
        by = self.measure_by if measure is None else self._measure(measure)
        self._need_reference()
        start = self._start_amplitude(frequency, target)
        amplitude = start[0]
        result = Regulation(frequency, target, tolerance, by, started_from=start[1])
        history: List[Tuple[float, float]] = []
        for _ in range(limit):
            self._step(result, history, amplitude)
            if abs(result.error_pct) <= tolerance:
                result.reached = True
                break
            following = self._next_amplitude(history, target)
            if following >= self.amp_max_pct and amplitude >= self.amp_max_pct \
                    and result.velocity_mm_s < target:
                result.reason = ("%.3f mm/s at the %g %% limit is below the %g mm/s asked"
                                 % (result.velocity_mm_s, self.amp_max_pct, target))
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

    def _step(self, result: Regulation, history: List[Tuple[float, float]],
              amplitude: float) -> None:
        """One measurement of the loop at *amplitude*, recorded in *result*."""
        self.on(result.frequency_hz, amplitude)
        self._sleep(self.settle_s)
        value = self.measure(result.frequency_hz).value(result.measure)
        error = 100.0 * (value - result.target_mm_s) / result.target_mm_s
        history.append((amplitude, value))
        result.steps.append({"amplitude_pct": round(amplitude, 3),
                             "velocity_mm_s": round(value, 4), "error_pct": round(error, 2)})
        result.iterations += 1
        result.velocity_mm_s, result.error_pct, result.amplitude_pct = value, error, amplitude

    def _next_amplitude(self, history: List[Tuple[float, float]], target: float) -> float:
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
        """Measure the reference again and again for *duration* seconds.

        The calibration mode only, at the present setting. At least two
        measurements. *velocity* is the last regulated target when not given.

        :raises ConfigurationError: in the use mode, if the shaker is off, or
            if there is no target.
        """
        self._need_reference()
        if not self._running or self._frequency is None:
            raise ConfigurationError("the shaker is off: regulate or switch it on first")
        target = self._target if velocity is None else checked_number("velocity", velocity)
        if not target:
            raise ConfigurationError("no target velocity: give one, or regulate first")
        tolerance = self.tolerance_pct if tolerance_pct is None else self._tolerance(tolerance_pct)
        by = self.measure_by if measure is None else self._measure(measure)
        seconds = max(checked_number("duration", duration), 0.0)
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
