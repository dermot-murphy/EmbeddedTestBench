"""The shaker's use mode: a velocity set open loop from the calibration.

:class:`OpenLoopMixin` is not used alone: :class:`~.shaker.Shaker` provides
the limits, the open loop (``on``, ``off``), the measurement and the
calibration. In the use mode the device under test is on the exciter and there
is no reference: :meth:`OpenLoopMixin.set_velocity` sets the generator's
``amp`` for a velocity from the calibration, and
:meth:`OpenLoopMixin.expect` says, without moving anything, what setting a
velocity needs and how far the velocity may be from it (its expected
deviation). Both accept every frequency within the bench's limits: the
response between calibrated frequencies is interpolated, and outside them
extrapolated, with the deviation widened to cover it
(:mod:`.expectation`). A deviation above ``max_uncertainty_pct``, a frequency
near mains, or an extrapolation is a warning, in the result and the log.

Traces to: SHAKER-FR-007, SHAKER-FR-013, SHAKER-DD-DRIVER.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional, Sequence, Tuple

from ...core.errors import BenchToolsError, ConfigurationError
from ...core.events import log_event
from .calibration import Calibration, Fit
from .closed_loop import checked_number
from .expectation import Expectation, expectation_for, forward, mains_warning

__all__ = ["OpenLoopMixin", "Setting"]


@dataclass
class Setting:  # pylint: disable=too-many-instance-attributes
    """What the use mode set, from which calibration, and how sure it is.

    :ivar amplitude_pct: The ``amp`` setting the calibration gives.
    :ivar uncertainty_pct: The expected deviation of the velocity: the
        expanded uncertainty, about 95 % (``coverage_factor``), in percent of
        the target: the velocity expected on a device of the calibration's
        mass and mounting, relative to the reference it was made against.
    :ivar basis: ``calibrated``, ``interpolated`` or ``extrapolated`` (see
        :mod:`.expectation`).
    :ivar calibrated_against: The reference the calibration was made against.
    :ivar traceable: True only if that reference is traceable to a national
        standard; otherwise the velocity is relative to that reference only.
    :ivar calibration: The file, its SHA-256, its date, its reference and the
        mass and mounting it was made with.
    :ivar warnings: What may make the velocity not what was asked: a deviation
        above ``max_uncertainty_pct``, mains, an extrapolation, a mounted mass
        unlike the calibration's, or what could not be checked.
    :ivar checked: True if a ``check`` was read; then ``measured_mm_s``,
        ``error_pct`` and ``within_uncertainty`` say what it read.
    """

    frequency_hz: float
    target_mm_s: float
    amplitude_pct: float
    mode: str
    uncertainty_pct: float
    measure: str
    coverage_factor: float = 0.0
    basis: str = "calibrated"
    from_frequencies_hz: List[float] = field(default_factory=list)
    tone_frequency_deviation: Dict[str, Any] = field(default_factory=dict)
    calibrated_against: str = ""
    traceable: bool = False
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


class OpenLoopMixin:
    """The use mode's open loop and the expectation, for :class:`~.shaker.Shaker`."""

    # ------------------------------------------------------------------
    def calibration_status(self) -> Dict[str, Any]:
        """Whether the shaker has a valid calibration, and why not.

        ``valid``, ``problems``, ``warnings``, ``file``, ``sha256``,
        ``created``, ``age_days``, ``calibrated_against``, ``traceable``,
        ``mounting``, ``frequencies_hz`` and each calibrated frequency's
        velocity range, the velocity at ``amp_max_pct``, its expected
        deviation and coverage factor, and whether that is within
        ``max_uncertainty_pct`` (``within_max_uncertainty``; ``warning`` says
        why not, or mains). Every frequency within the bench's limits can be
        set; this lists only those measured.
        """
        calibration = self.calibration
        if calibration is None:
            return {"valid": False, "problems": ["no calibration is loaded%s" % (
                " (%s does not exist yet)" % self.calibration_path
                if self.calibration_path else "")],
                "warnings": [], "file": self.calibration_path, "sha256": "", "created": "",
                "age_days": None, "calibrated_against": "", "traceable": False,
                "mounting": "", "frequencies_hz": [], "fits": []}
        problems = calibration.problems(channel=self.channel, measure=self.measure_by,
                                        max_age_days=self.calibration_max_age_days,
                                        board_serial=self._board_serial(),
                                        shaker_id=self.shaker_id)
        age = calibration.age_days()
        fits = []
        for fit in calibration.fits:
            warning = self._fit_warning(fit)
            curve = list(zip(fit.amplitudes_pct, fit.velocities_mm_s))
            fits.append({"frequency_hz": fit.frequency_hz,
                         "velocity_range_mm_s": list(fit.velocity_range_mm_s),
                         "max_velocity_mm_s": round(forward(curve, self.amp_max_pct), 4),
                         "uncertainty_pct": round(fit.uncertainty_pct, 3),
                         "coverage_factor": round(fit.coverage_factor, 3),
                         "within_max_uncertainty": fit.uncertainty_pct
                         <= self.max_uncertainty_pct,
                         "warning": warning})
        return {"valid": not problems, "problems": problems,
                "warnings": calibration.warnings(self._board_serial()),
                "file": calibration.source or self.calibration_path,
                "sha256": calibration.sha256, "created": calibration.created,
                "age_days": None if age is None else round(age, 2),
                "calibrated_against": calibration.against,
                "traceable": calibration.traceable, "mounting": calibration.mounting,
                "frequencies_hz": calibration.frequencies, "fits": fits}

    def _mains(self, frequency: float) -> str:
        """Why *frequency* is near mains; empty when it is not."""
        return mains_warning(frequency, self.mains_hz)

    def _mains_notes(self, frequencies: Sequence[float]) -> List[str]:
        return [reason for reason in (self._mains(item) for item in frequencies) if reason]

    def _fit_warning(self, fit: Fit) -> str:
        """What to beware of at *fit*'s frequency: a high deviation, mains; empty if none."""
        reasons = []
        if fit.uncertainty_pct > self.max_uncertainty_pct:
            reasons.append("its expected deviation U = %.1f %% is above the bench's "
                           "max_uncertainty_pct of %g %% (pass-to-pass scatter %.1f %%)" % (
                               fit.uncertainty_pct, self.max_uncertainty_pct,
                               fit.repeatability_pct))
        mains = self._mains(fit.frequency_hz)
        if mains:
            reasons.append(mains)
        return "; ".join(reasons)

    def _board_serial(self) -> str:
        try:
            return str(self.generator.identify().serial_number or "")
        except BenchToolsError:
            return ""

    def _mass_warnings(self, calibration: Calibration) -> List[str]:
        made, mounted = calibration.mounted_mass_g, self.mounted_mass_g
        if made is None or mounted is None:
            return ["the mass %s not known: the calibration holds for a device of the "
                    "reference's mass and mounting%s" % (
                        "of the calibration's reference and of the mounted device are"
                        if made is None and mounted is None else
                        "of the calibration's reference is" if made is None else
                        "of the mounted device is",
                        " (%s)" % calibration.mounting if calibration.mounting else "")]
        differs = 100.0 * abs(mounted - made) / made
        if differs > self.mass_tolerance_pct:
            return ["the mounted mass of %g g differs from the calibration's %g g by %.0f %%, more "
                    "than the %g %% allowed: the exciter's response may not be the "
                    "calibrated one" % (mounted, made, differs, self.mass_tolerance_pct)]
        return []

    # ------------------------------------------------------------------
    def _valid_calibration(self) -> Tuple[Calibration, Dict[str, Any]]:
        status = self.calibration_status()
        calibration = self.calibration
        if calibration is None or not status["valid"]:
            raise ConfigurationError("no valid shaker calibration: %s"
                                     % "; ".join(status["problems"]))
        return calibration, status

    def _expectation(self, frequency: float,
                     velocity: Optional[float]) -> Tuple[Expectation, Calibration]:
        """The expectation with the calibration's record and every warning, logged."""
        frequency = self.check_frequency(frequency)
        target = None
        if velocity is not None:
            target = checked_number("velocity", velocity)
            if target <= 0:
                raise ConfigurationError("the target velocity must be above 0 mm/s, not %r"
                                         % velocity)
        calibration, status = self._valid_calibration()
        found = expectation_for(calibration, frequency, target, amp_max_pct=self.amp_max_pct,
                                max_uncertainty_pct=self.max_uncertainty_pct,
                                mains_hz=self.mains_hz)
        found.calibration = {"file": status["file"], "sha256": status["sha256"],
                             "created": status["created"], "age_days": status["age_days"],
                             "reference": calibration.reference,
                             "mounted_mass_g": calibration.mounted_mass_g,
                             "mounting": calibration.mounting,
                             "shaker": calibration.shaker}
        found.warnings = (found.warnings + self._mass_warnings(calibration)
                          + status["warnings"])
        for warning in found.warnings:
            self._logger.warning("shaker at %g Hz: %s", frequency, warning)
        return found, calibration

    def expect(self, frequency: float, velocity: Optional[float] = None) -> Expectation:
        """What the shaker is expected to give at *frequency* hertz; nothing is sent.

        With *velocity* (mm/s RMS): the ``amp`` setting for it and its
        expected deviation (``uncertainty_pct``, about 95 %, with the coverage
        factor), how the response was found (``basis``: calibrated,
        interpolated or extrapolated, and from which frequencies), the tone
        frequency's own deviation where the calibration measured it, and the
        calibration (file, SHA-256, date, what it was made against and whether
        that is traceable). Without, ``table`` lists each setting up to
        ``amp_max_pct`` and the velocity expected there. Warnings as for
        :meth:`set_velocity`, logged.

        :raises ConfigurationError: with no valid calibration.
        :raises ShakerLimitError: for a frequency outside the bench's limits,
            or a velocity the bench's ``amp_max_pct`` cannot reach.
        """
        found, _ = self._expectation(frequency, velocity)
        log_event(self._logger, "shaker_expectation",
                  "shaker expects at %g Hz%s: +/-%.1f %% (95 %%, %s), calibrated against "
                  "%s%s" % (found.frequency_hz,
                            "" if found.amplitude_pct is None else
                            " %g mm/s at amp %.2f %%" % (found.velocity_mm_s,
                                                         found.amplitude_pct),
                            found.uncertainty_pct, found.basis, found.calibrated_against,
                            "" if found.traceable else " (not traceable)"),
                  found.as_dict())
        return found

    def set_velocity(self, frequency: float, velocity: float,
                     verify: bool = False) -> Setting:
        """Shake at *velocity* mm/s RMS at *frequency* hertz, open loop.

        The amplitude comes from the calibration (:meth:`expect`): at any
        frequency within the bench's limits, interpolated between calibrated
        frequencies and extrapolated beyond them, and for a velocity beyond
        those measured, extrapolated; only from a valid calibration
        (:meth:`calibration_status`). The shaker is left on. The result names
        the calibration (file, SHA-256, date, what it was made against and
        whether that is traceable), the expected deviation, how the setting
        was found, and every warning: a deviation above
        ``max_uncertainty_pct``, mains, an extrapolation, the mounted mass, or
        what could not be checked. Each warning is also logged. With *verify*,
        after the settling time the reference (calibration mode) or the check
        (use mode) is read and compared; in a project there is usually none,
        and the setting is not corrected.

        :raises ConfigurationError: with no calibration, or one not valid; or
            *verify* with nothing to read. Nothing is sent.
        :raises ShakerLimitError: for a frequency beyond the bench's limits, or
            a velocity its ``amp_max_pct`` cannot reach; nothing is sent.
        """
        if verify and self._sensor() is None:
            raise ConfigurationError("verify needs a reference or a check to read; "
                                     "this bench has neither")
        found, calibration = self._expectation(frequency, velocity)
        frequency, target = found.frequency_hz, float(found.velocity_mm_s or 0.0)
        amplitude = self.check_amplitude(round(float(found.amplitude_pct or 0.0), 3))
        result = Setting(frequency, target, amplitude, self.mode, found.uncertainty_pct,
                         calibration.measure, coverage_factor=found.coverage_factor,
                         basis=found.basis, from_frequencies_hz=found.from_frequencies_hz,
                         tone_frequency_deviation=found.tone_frequency_deviation,
                         calibrated_against=found.calibrated_against,
                         traceable=found.traceable, calibration=found.calibration,
                         uncertainty_notes=list(found.notes), warnings=list(found.warnings))
        self.on(frequency, amplitude)
        self._target = target
        if verify:
            self._sleep(self.settle_s)
            value = self.measure(frequency).value(calibration.measure)
            result.checked, result.checked_by = True, (
                "reference" if self.mode == "calibration" else "check")
            result.measured_mm_s = round(value, 4)
            result.error_pct = round(100.0 * (value - target) / target, 2)
            result.within_uncertainty = abs(result.error_pct) <= result.uncertainty_pct
        log_event(self._logger, "shaker_setting",
                  "shaker set %g mm/s at %g Hz open loop (%s): amp %.2f %%, +/-%.1f %% "
                  "(95 %%), calibrated against %s%s, calibration %s of %s%s" % (
                      target, frequency, result.basis, amplitude, result.uncertainty_pct,
                      result.calibrated_against, "" if result.traceable else " (not traceable)",
                      (result.calibration["sha256"] or "")[:12], result.calibration["created"],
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
