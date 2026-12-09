"""The shaker's calibration: generator amplitude against velocity, per frequency.

The shaker holds one sensor. A calibration is made with a reference
accelerometer on the exciter (the ``calibration`` mode); a project then mounts
its device under test in the reference's place and sets the amplitude from the
calibration, open loop, with no reference (the ``use`` mode).

A calibration is a table of points, each a frequency, an ``amp`` setting, the
velocity RMS the reference measured there and the pass it was measured in.
The grid is measured ``repeats`` times, so each setting has several readings.
For each frequency the calibration derives a **fit** (:class:`Fit`): the mean
velocity at each setting, made non-decreasing so the inverse is defined, read
piecewise linearly; and an **uncertainty**, from three standard uncertainties:

* *repeatability* (Type A) - the relative standard deviation between passes,
  pooled over the settings, with ``sum(n - 1)`` degrees of freedom. It enters
  as ``s * sqrt(1 + 1/n)``: the error of the mean of *n* passes that the fit
  is, and the pass-to-pass scatter of the run that uses it;
* *interpolation* (Type B) - each inner setting predicted linearly from the
  settings either side of it, the **largest** relative error (the origin is
  not used: the use mode never sets below the first setting, and the
  generator's ``amp`` is not proportional near 0);
  points below :data:`INTERPOLATION_FLOOR_MM_S` are left out, because near the
  noise floor a relative error means nothing. Conservative: in use the
  neighbours are half as far apart. Taken as known exactly (infinite degrees
  of freedom);
* *reference* (Type B) - the reference's own uncertainty, when the bench or
  the reference states it; otherwise not included, and the calibration says so.

They are combined in quadrature. The effective degrees of freedom come from
the Welch-Satterthwaite formula, and the expanded uncertainty is the combined
times Student's t at :data:`~.constants.COVERAGE_PROBABILITY` (95 %) for them
(:func:`coverage_factor`), not a fixed 2.

A calibration is only as good as its reference. A reference that is not
traceable to a national standard (a product sensor, as on the bench PC on
2026-12-09) gives a calibration *against that reference*, not a traceable
one: the file records ``reference.traceable`` and :attr:`Calibration.against`
names the reference.

In the use mode the setting for a velocity comes from :meth:`Calibration.setting_for`:
only at a calibrated frequency, only within the velocities measured there,
since the exciter resonates and its response between frequencies or beyond the
measured range is not known, and only where the expanded uncertainty is within
the bench's ``max_uncertainty_pct``. :meth:`Calibration.amplitude_for` is looser: it is
where the calibration mode's loop starts, and the loop decides.

What invalidates a calibration (:meth:`Calibration.problems`): another format
version, another generator channel or board, no exciter named or another one,
another measure, a date that cannot be read or is in the future, and age beyond
the bench's limit. A board serial that cannot be compared is a warning
(:meth:`Calibration.warnings`), as is a mounted mass unlike the calibration's
(given by the shaker).

A calibration is saved as JSON (:data:`~.constants.CALIBRATION_FORMAT`, version
2)::

    {"format": "etb-shaker-calibration", "version": 2,
     "created": "2026-12-09T14:00:00Z", "measure": "tone", "repeats": 2,
     "generator": {"model": ..., "serial": ..., "channel": 2},
     "shaker": {"id": ...}, "reference": {..., "traceable": false},
     "mounted_mass_g": ..., "reference_uncertainty_pct": null,
     "points": [{"frequency_hz": 10.0, "amplitude_pct": 50.0,
                 "velocity_rms_mm_s": 4.1, "repeat": 1, ...}, ...],
     "notes": [...], "fits": [...]}

``fits`` is written for the reader; on loading it is derived again from the
points. :attr:`Calibration.sha256` is the hash of the file's bytes.

Traces to: SHAKER-FR-007, SHAKER-FR-009, SHAKER-DD-CALIBRATION.
"""

from __future__ import annotations

import datetime
import hashlib
import json
import math
import os
from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional, Tuple

from ...core.errors import ConfigurationError
from .constants import (
    CALIBRATION_FORMAT,
    CALIBRATION_VERSION,
    MAINS_BAND_HZ,
    MEASURES,
    NOISE_FLOOR_MM_S,
    T95_INFINITE,
    T95_TABLE,
)

__all__ = ["Calibration", "CalibrationPoint", "Fit", "CalibrationRangeError", "utc_now",
           "coverage_factor", "mains_harmonic", "reference_name", "INTERPOLATION_FLOOR_MM_S"]

#: Frequencies within this fraction of each other are the same frequency.
_SAME_FREQUENCY = 1e-3

#: Points below this mean velocity, in mm/s RMS, are left out of the
#: interpolation error: near the noise floor a relative error means nothing.
INTERPOLATION_FLOOR_MM_S = 4.0 * NOISE_FLOOR_MM_S

#: A calibration dated more than this many days ahead of now is from the future.
_CLOCK_SLACK_DAYS = 5.0 / 1440.0


class CalibrationRangeError(ConfigurationError):
    """A frequency or velocity the calibration does not cover; nothing was sent."""


@dataclass(frozen=True)
class CalibrationPoint:
    """One measured point: a setting and the velocity it gave."""

    frequency_hz: float
    amplitude_pct: float
    velocity_rms_mm_s: float
    acceleration_peak_g: float = 0.0
    band_velocity_rms_mm_s: float = 0.0
    repeat: int = 1

    def as_dict(self) -> Dict[str, float]:
        """The point as a JSON-ready dictionary."""
        return {"frequency_hz": self.frequency_hz, "amplitude_pct": self.amplitude_pct,
                "velocity_rms_mm_s": self.velocity_rms_mm_s,
                "acceleration_peak_g": self.acceleration_peak_g,
                "band_velocity_rms_mm_s": self.band_velocity_rms_mm_s,
                "repeat": self.repeat}


def coverage_factor(degrees_of_freedom: Optional[float]) -> float:
    """Student's t, two-sided 95 %, for *degrees_of_freedom* (None: infinite).

    Read from :data:`~.constants.T95_TABLE`, linear in ``1/dof`` between its
    entries; fewer than 1 degree of freedom is taken as 1.
    """
    if degrees_of_freedom is None or math.isinf(degrees_of_freedom):
        return T95_INFINITE
    dof = max(float(degrees_of_freedom), 1.0)
    table = list(T95_TABLE) + [(math.inf, T95_INFINITE)]
    for (d_0, t_0), (d_1, t_1) in zip(table, table[1:]):
        if dof <= d_1:
            inverse_0, inverse_1 = 1.0 / d_0, (0.0 if math.isinf(d_1) else 1.0 / d_1)
            fraction = (1.0 / dof - inverse_0) / (inverse_1 - inverse_0)
            return t_0 + (t_1 - t_0) * fraction
    return T95_INFINITE  # pragma: no cover - the last entry is infinite


def mains_harmonic(frequency_hz: float, mains_hz: float,
                   band_hz: float = MAINS_BAND_HZ) -> Optional[int]:
    """The multiple of *mains_hz* that *frequency_hz* is within *band_hz* of.

    None when it is near none, or *mains_hz* is 0 (no mains check).
    """
    if mains_hz <= 0:
        return None
    harmonic = int(round(frequency_hz / mains_hz))
    if harmonic >= 1 and abs(frequency_hz - harmonic * mains_hz) <= band_hz:
        return harmonic
    return None


@dataclass
class Fit:  # pylint: disable=too-many-instance-attributes
    """One frequency's fit and uncertainty, derived from its points.

    :ivar amplitudes_pct: The settings measured, lowest first.
    :ivar velocities_mm_s: The mean velocity at each, made non-decreasing.
    :ivar repeatability_pct: Relative standard deviation between passes,
        pooled over the settings (Type A).
    :ivar interpolation_pct: The largest leave-one-out error between points
        (Type B).
    :ivar reference_pct: The reference's own uncertainty; None if not known.
    :ivar uncertainty_pct: The expanded uncertainty, ``coverage_factor *
        combined_pct``: about 95 % coverage.
    :ivar notes: What the uncertainty leaves out, or what was odd.
    :ivar repeatability_dof: The repeatability's degrees of freedom, ``sum(n - 1)``.
    :ivar combined_pct: The standard uncertainties combined in quadrature,
        the repeatability as ``s * sqrt(1 + 1/n)``.
    :ivar degrees_of_freedom: Welch-Satterthwaite; None for infinite.
    :ivar coverage_factor: Student's t at 95 % for them.
    """

    frequency_hz: float
    amplitudes_pct: List[float]
    velocities_mm_s: List[float]
    repeats: int
    repeatability_pct: float
    interpolation_pct: float
    reference_pct: Optional[float]
    uncertainty_pct: float
    notes: List[str] = field(default_factory=list)
    repeatability_dof: int = 0
    combined_pct: float = 0.0
    degrees_of_freedom: Optional[float] = None
    coverage_factor: float = T95_INFINITE

    @property
    def velocity_range_mm_s(self) -> Tuple[float, float]:
        """The lowest and highest velocity measured: the range the use mode sets."""
        return self.velocities_mm_s[0], self.velocities_mm_s[-1]

    def amplitude_for(self, velocity_mm_s: float) -> Optional[float]:
        """The setting for *velocity_mm_s*, inside the measured range only."""
        low, high = self.velocity_range_mm_s
        if not low <= velocity_mm_s <= high:
            return None
        pairs = list(zip(self.velocities_mm_s, self.amplitudes_pct))
        for (v_0, a_0), (v_1, a_1) in zip(pairs, pairs[1:]):
            if velocity_mm_s <= v_1 and v_1 > v_0:
                return a_0 + (a_1 - a_0) * (velocity_mm_s - v_0) / (v_1 - v_0)
        return pairs[0][1]

    def as_dict(self) -> Dict[str, Any]:
        """The fit as the calibration file shows it."""
        return {"frequency_hz": self.frequency_hz,
                "amplitudes_pct": self.amplitudes_pct,
                "velocities_mm_s": [round(value, 5) for value in self.velocities_mm_s],
                "velocity_range_mm_s": [round(value, 5) for value in self.velocity_range_mm_s],
                "repeats": self.repeats,
                "repeatability_pct": round(self.repeatability_pct, 3),
                "repeatability_dof": self.repeatability_dof,
                "interpolation_pct": round(self.interpolation_pct, 3),
                "reference_pct": self.reference_pct,
                "combined_pct": round(self.combined_pct, 3),
                "degrees_of_freedom": (None if self.degrees_of_freedom is None
                                       else round(self.degrees_of_freedom, 1)),
                "coverage_probability": 0.95,
                "coverage_factor": round(self.coverage_factor, 3),
                "uncertainty_pct": round(self.uncertainty_pct, 3),
                "notes": list(self.notes)}


@dataclass
class Calibration:  # pylint: disable=too-many-instance-attributes
    """A shaker calibration: points, and what they were measured with."""

    points: List[CalibrationPoint] = field(default_factory=list)
    measure: str = "tone"
    created: str = ""
    generator: Dict[str, Any] = field(default_factory=dict)
    reference: Dict[str, Any] = field(default_factory=dict)
    shaker: Dict[str, Any] = field(default_factory=dict)
    mounted_mass_g: Optional[float] = None
    reference_uncertainty_pct: Optional[float] = None
    repeats: int = 1
    notes: List[str] = field(default_factory=list)
    source: str = ""
    sha256: str = ""

    def __post_init__(self) -> None:
        if self.measure not in MEASURES:
            raise ConfigurationError("a calibration measures %s, not %r"
                                     % (" or ".join(MEASURES), self.measure))

    # ------------------------------------------------------------------
    @property
    def traceable(self) -> bool:
        """True only if the reference says it is traceable to a national standard."""
        return self.reference.get("traceable") is True

    @property
    def against(self) -> str:
        """What the calibration was made against: the reference's name."""
        return reference_name(self.reference)

    def add(self, point: CalibrationPoint) -> None:
        """Add a measured point."""
        self.points.append(point)

    @property
    def frequencies(self) -> List[float]:
        """The calibrated frequencies, lowest first."""
        found: List[float] = []
        for point in sorted(self.points, key=lambda item: item.frequency_hz):
            if not found or not _same(found[-1], point.frequency_hz):
                found.append(point.frequency_hz)
        return found

    def points_at(self, frequency_hz: float) -> List[CalibrationPoint]:
        """The points at *frequency_hz*, lowest setting first."""
        return sorted((point for point in self.points
                       if _same(point.frequency_hz, frequency_hz)),
                      key=lambda point: (point.amplitude_pct, point.repeat))

    def calibrated(self, frequency_hz: float) -> Optional[float]:
        """The calibrated frequency that *frequency_hz* is, or None."""
        return next((frequency for frequency in self.frequencies
                     if _same(frequency, frequency_hz)), None)

    def covers(self, frequency_hz: float) -> bool:
        """True if the loop's estimate reaches *frequency_hz*."""
        frequencies = self.frequencies
        return bool(frequencies) and (
            frequencies[0] * (1 - _SAME_FREQUENCY) <= frequency_hz
            <= frequencies[-1] * (1 + _SAME_FREQUENCY))

    # ------------------------------------------------------------------
    # The fit and its uncertainty
    # ------------------------------------------------------------------
    def fit(self, frequency_hz: float) -> Optional[Fit]:
        """The fit at a calibrated frequency, or None at any other."""
        frequency = self.calibrated(frequency_hz)
        if frequency is None:
            return None
        readings: Dict[float, List[float]] = {}
        for point in self.points_at(frequency):
            readings.setdefault(point.amplitude_pct, []).append(point.velocity_rms_mm_s)
        amplitudes = sorted(readings)
        means = [sum(readings[amp]) / len(readings[amp]) for amp in amplitudes]
        notes: List[str] = []
        lifted: List[float] = []
        for value in means:
            lifted.append(max(value, lifted[-1]) if lifted else value)
        if lifted != means:
            notes.append("the velocity fell as the setting rose; such points were lifted to "
                         "their predecessor, and the response there is not to be trusted")
        fit = Fit(frequency, amplitudes, lifted, max(len(values) for values in readings.values()),
                  0.0, 0.0, self.reference_uncertainty_pct, 0.0, notes)
        self._uncertainty(fit, readings, means)
        return fit

    def _uncertainty(self, fit: Fit, readings: Dict[float, List[float]],
                     means: List[float]) -> None:
        """Fill in *fit*'s uncertainty: the terms, Welch-Satterthwaite, t at 95 %."""
        fit.repeatability_pct, fit.repeatability_dof = _repeatability(readings)
        if fit.repeats < 2:
            fit.notes.append("one pass only: the repeatability was not measured")
        fit.interpolation_pct, left_out = _interpolation(fit.amplitudes_pct, means)
        if len(fit.amplitudes_pct) < 3:
            fit.notes.append("fewer than three settings: the error between settings was "
                             "not measured")
        if left_out:
            fit.notes.append("%d point(s) below %g mm/s left out of the interpolation error"
                             % (left_out, INTERPOLATION_FLOOR_MM_S))
        repeat_term = fit.repeatability_pct * math.sqrt(1.0 + 1.0 / fit.repeats)
        parts = [repeat_term, fit.interpolation_pct]
        if self.reference_uncertainty_pct is None:
            fit.notes.append("the reference's own uncertainty is not known and not included")
        else:
            parts.append(self.reference_uncertainty_pct)
        if not self.traceable:
            fit.notes.append("calibrated against %s, which is not traceable to a national "
                             "standard" % self.against)
        fit.combined_pct = math.sqrt(sum(part * part for part in parts))
        if repeat_term > 0 and fit.repeatability_dof > 0:
            fit.degrees_of_freedom = (fit.combined_pct ** 4
                                      / (repeat_term ** 4 / fit.repeatability_dof))
        fit.coverage_factor = coverage_factor(fit.degrees_of_freedom)
        fit.uncertainty_pct = fit.coverage_factor * fit.combined_pct

    @property
    def fits(self) -> List[Fit]:
        """The fit at each calibrated frequency."""
        return [fit for fit in (self.fit(frequency) for frequency in self.frequencies)
                if fit is not None]

    @staticmethod
    def unusable(fit: Fit, max_uncertainty_pct: Optional[float]) -> str:
        """Why *fit* is not calibrated for use; empty when it is."""
        if max_uncertainty_pct is not None and fit.uncertainty_pct > max_uncertainty_pct:
            return ("its expanded uncertainty U = %.1f %% is above the bench's "
                    "max_uncertainty_pct of %g %%" % (fit.uncertainty_pct, max_uncertainty_pct))
        return ""

    def setting_for(self, frequency_hz: float, velocity_mm_s: float,
                    max_uncertainty_pct: Optional[float] = None) -> Tuple[float, Fit]:
        """The ``amp`` setting for *velocity_mm_s* at *frequency_hz*, and the fit.

        The use mode's open loop. Only at a calibrated frequency whose
        expanded uncertainty is at most *max_uncertainty_pct* (no limit when
        None), and only within the velocities measured there.

        :raises CalibrationRangeError: for any other frequency or velocity.
        """
        fit = self.fit(frequency_hz)
        if fit is None:
            raise CalibrationRangeError(
                "%g Hz is not a calibrated frequency; the calibration has %s Hz"
                % (frequency_hz, ", ".join("%g" % item for item in self.frequencies) or "none"))
        reason = self.unusable(fit, max_uncertainty_pct)
        if reason:
            raise CalibrationRangeError("%g Hz is not calibrated for use: %s"
                                        % (fit.frequency_hz, reason))
        amplitude = fit.amplitude_for(velocity_mm_s)
        if amplitude is None:
            low, high = fit.velocity_range_mm_s
            raise CalibrationRangeError(
                "%g mm/s at %g Hz is outside the calibrated %.3g mm/s to %.3g mm/s"
                % (velocity_mm_s, fit.frequency_hz, low, high))
        return amplitude, fit

    # ------------------------------------------------------------------
    # The loop's estimate (calibration mode)
    # ------------------------------------------------------------------
    def amplitude_for(self, frequency_hz: float, velocity_mm_s: float) -> Optional[float]:
        """The ``amp`` setting expected to give *velocity_mm_s* at *frequency_hz*.

        Where the calibration mode's loop starts: piecewise linear from zero,
        in proportion beyond the last point, and between two calibrated
        frequencies on a logarithmic scale. ``None`` outside the calibrated
        frequencies, or where the points measured nothing above zero.
        """
        if velocity_mm_s <= 0 or not self.covers(frequency_hz):
            return None
        frequencies = self.frequencies
        exact = self.calibrated(frequency_hz)
        if exact is not None:
            return _estimate(self.points_at(exact), velocity_mm_s)
        upper = next(index for index, frequency in enumerate(frequencies)
                     if frequency > frequency_hz)
        low, high = frequencies[upper - 1], frequencies[upper]
        below = _estimate(self.points_at(low), velocity_mm_s)
        above = _estimate(self.points_at(high), velocity_mm_s)
        if below is None or above is None:
            return below if above is None else above
        fraction = (math.log(frequency_hz) - math.log(low)) / (math.log(high) - math.log(low))
        return below + (above - below) * fraction

    def velocity_for(self, frequency_hz: float, amplitude_pct: float) -> Optional[float]:
        """The velocity the points at *frequency_hz* give at *amplitude_pct*."""
        points = self.points_at(frequency_hz)
        if not points:
            return None
        pairs = [(0.0, 0.0)] + [(point.amplitude_pct, point.velocity_rms_mm_s)
                                for point in points]
        return _interpolate(pairs, amplitude_pct)

    # ------------------------------------------------------------------
    # Validity
    # ------------------------------------------------------------------
    def age_days(self, now: Optional[datetime.datetime] = None) -> Optional[float]:
        """Days since the calibration was made; None if its date cannot be read."""
        try:
            created = datetime.datetime.strptime(self.created, "%Y-%m-%dT%H:%M:%SZ")
        except (TypeError, ValueError):
            return None
        created = created.replace(tzinfo=datetime.timezone.utc)
        moment = now or datetime.datetime.now(datetime.timezone.utc)
        return (moment - created).total_seconds() / 86400.0

    def problems(self, *, channel: int, measure: str, max_age_days: float,  # pylint: disable=too-many-arguments
                 board_serial: str = "", shaker_id: str = "",
                 now: Optional[datetime.datetime] = None) -> List[str]:
        """Why this calibration is not valid for a shaker; empty when it is.

        :param max_age_days: The bench's limit; 0 or less for none.
        """
        found: List[str] = []
        if not self.points:
            found.append("it has no points")
        if not self.fits or any(len(fit.amplitudes_pct) < 2 for fit in self.fits):
            found.append("a frequency has fewer than two settings")
        if self.generator.get("channel") not in (None, channel):
            found.append("it was made on generator channel %s, not %s"
                         % (self.generator.get("channel"), channel))
        serial = str(self.generator.get("serial") or "")
        if serial and board_serial and serial != board_serial:
            found.append("it was made on generator %s, not %s" % (serial, board_serial))
        made_on = str(self.shaker.get("id") or "")
        if not made_on:
            found.append("it names no exciter (shaker id): calibrate again with 'shaker_id'")
        elif shaker_id and made_on != shaker_id:
            found.append("it was made on shaker %r, not %r" % (made_on, shaker_id))
        if self.measure != measure:
            found.append("it measured the %s, not the %s" % (self.measure, measure))
        age = self.age_days(now)
        if age is None:
            found.append("its date %r cannot be read" % (self.created,))
        elif age < -_CLOCK_SLACK_DAYS:
            found.append("it is dated %s, in the future" % self.created)
        elif 0 < max_age_days < age:
            found.append("it is %.0f days old; the bench allows %g" % (age, max_age_days))
        return found

    def warnings(self, board_serial: str = "") -> List[str]:
        """What could not be checked: a generator serial missing on either side."""
        serial = str(self.generator.get("serial") or "")
        if serial and board_serial:
            return []
        return ["the generator's serial cannot be matched (the calibration's %r, the "
                "board's %r): that it is the same board was not checked"
                % (serial, board_serial)]

    # ------------------------------------------------------------------
    # The file
    # ------------------------------------------------------------------
    def as_dict(self) -> Dict[str, Any]:
        """The calibration as its file holds it."""
        return {"format": CALIBRATION_FORMAT, "version": CALIBRATION_VERSION,
                "created": self.created or utc_now(), "measure": self.measure,
                "repeats": self.repeats,
                "generator": self.generator, "shaker": self.shaker,
                "reference": self.reference, "mounted_mass_g": self.mounted_mass_g,
                "reference_uncertainty_pct": self.reference_uncertainty_pct,
                "frequencies_hz": self.frequencies,
                "notes": list(self.notes),
                "points": [point.as_dict() for point in
                           sorted(self.points, key=lambda item: (item.frequency_hz,
                                                                 item.amplitude_pct,
                                                                 item.repeat))],
                "fits": [fit.as_dict() for fit in self.fits]}

    def save(self, path: str) -> str:
        """Write the calibration to *path* as JSON; returns the path."""
        if not self.created:
            self.created = utc_now()
        directory = os.path.dirname(os.path.abspath(path))
        os.makedirs(directory, exist_ok=True)
        text = json.dumps(self.as_dict(), indent=2) + "\n"
        with open(path, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(text)
        self.source = path
        self.sha256 = hashlib.sha256(text.encode("utf-8")).hexdigest()
        return path

    @classmethod
    def from_dict(cls, data: Any, source: str = "") -> "Calibration":
        """A calibration from its file's contents.

        :raises ConfigurationError: for anything that is not a calibration of
            this format and version, or a point that is not numbers.
        """
        where = source or "calibration"
        if not isinstance(data, dict) or data.get("format") != CALIBRATION_FORMAT:
            raise ConfigurationError("%s is not a shaker calibration (format %r)"
                                     % (where, CALIBRATION_FORMAT))
        if data.get("version") != CALIBRATION_VERSION:
            raise ConfigurationError(
                "%s is calibration version %r; this driver reads %d: calibrate again"
                % (where, data.get("version"), CALIBRATION_VERSION))
        points = []
        for item in data.get("points") or []:
            try:
                points.append(CalibrationPoint(
                    frequency_hz=float(item["frequency_hz"]),
                    amplitude_pct=float(item["amplitude_pct"]),
                    velocity_rms_mm_s=float(item["velocity_rms_mm_s"]),
                    acceleration_peak_g=float(item.get("acceleration_peak_g", 0.0)),
                    band_velocity_rms_mm_s=float(item.get("band_velocity_rms_mm_s", 0.0)),
                    repeat=int(item.get("repeat", 1))))
            except (KeyError, TypeError, ValueError) as exc:
                raise ConfigurationError("%s has a point that is not numbers: %r"
                                         % (where, item)) from exc
        return cls(points=points, measure=str(data.get("measure", "tone")),
                   created=str(data.get("created", "")),
                   generator=dict(data.get("generator") or {}),
                   reference=dict(data.get("reference") or {}),
                   shaker=dict(data.get("shaker") or {}),
                   mounted_mass_g=_optional(data.get("mounted_mass_g"), where, "mounted_mass_g"),
                   reference_uncertainty_pct=_optional(data.get("reference_uncertainty_pct"),
                                                       where, "reference_uncertainty_pct"),
                   repeats=int(data.get("repeats") or 1),
                   notes=[str(item) for item in data.get("notes") or []], source=source)

    @classmethod
    def load(cls, path: str) -> "Calibration":
        """Read a calibration file, and the hash of its bytes.

        :raises ConfigurationError: if it cannot be read or is not one.
        """
        try:
            with open(path, "rb") as handle:
                raw = handle.read()
            data = json.loads(raw.decode("utf-8"))
        except (OSError, ValueError) as exc:
            raise ConfigurationError("cannot read shaker calibration %s: %s" % (path, exc)) from exc
        calibration = cls.from_dict(data, source=path)
        calibration.sha256 = hashlib.sha256(raw).hexdigest()
        return calibration


def _optional(value: Any, where: str, name: str) -> Optional[float]:
    if value is None:
        return None
    try:
        return float(value)
    except (TypeError, ValueError) as exc:
        raise ConfigurationError("%s: %s must be a number or null, not %r"
                                 % (where, name, value)) from exc


def _same(first: float, second: float) -> bool:
    return abs(first - second) <= _SAME_FREQUENCY * max(abs(first), abs(second))


def utc_now() -> str:
    """Now, in UTC, as a calibration dates itself."""
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def reference_name(reference: Dict[str, Any]) -> str:
    """A short name for a reference from its description: its identity's last
    word (``ACK rd id = 0x5C314E`` gives ``5C314E``), else its kind."""
    identity = str(reference.get("id") or "").rsplit("=", 1)[-1].strip()
    if identity.lower().startswith("0x"):
        identity = identity[2:]
    return identity or str(reference.get("kind") or "an unnamed reference")


def _repeatability(readings: Dict[float, List[float]]) -> Tuple[float, int]:
    """The relative standard deviation between passes, in percent, pooled over
    the settings (variances weighted by their degrees of freedom), and its
    degrees of freedom; (0, 0) where no setting has two readings."""
    weighted, dof = 0.0, 0
    for values in readings.values():
        if len(values) < 2:
            continue
        mean = sum(values) / len(values)
        if mean <= 0:
            continue
        variance = sum((value - mean) ** 2 for value in values) / (len(values) - 1)
        weighted += (len(values) - 1) * (100.0 * math.sqrt(variance) / mean) ** 2
        dof += len(values) - 1
    return (math.sqrt(weighted / dof), dof) if dof else (0.0, 0)


def _interpolation(amplitudes: List[float], means: List[float]) -> Tuple[float, int]:
    """The largest relative error, in percent, of an inner point predicted
    linearly from its neighbours, and how many points were left out for being
    below :data:`INTERPOLATION_FLOOR_MM_S`."""
    pairs = list(zip(amplitudes, means))
    worst, left_out = 0.0, 0
    for (a_0, v_0), (a_1, v_1), (a_2, v_2) in zip(pairs, pairs[1:], pairs[2:]):
        if v_1 < INTERPOLATION_FLOOR_MM_S:
            left_out += 1
            continue
        if a_2 == a_0:
            continue
        predicted = v_0 + (v_2 - v_0) * (a_1 - a_0) / (a_2 - a_0)
        worst = max(worst, abs(100.0 * (predicted - v_1) / v_1))
    return worst, left_out


def _interpolate(pairs: List[Tuple[float, float]], x: float) -> float:
    """y at *x* on the polyline *pairs* (x ascending); beyond the last point, in
    proportion from it."""
    for (x0, y0), (x1, y1) in zip(pairs, pairs[1:]):
        if x <= x1:
            return y0 if x1 == x0 else y0 + (y1 - y0) * (x - x0) / (x1 - x0)
    last_x, last_y = pairs[-1]
    return last_y * x / last_x if last_x else last_y


def _estimate(points: List[CalibrationPoint], velocity: float) -> Optional[float]:
    """The setting for *velocity* from one frequency's points.

    The velocities are made non-decreasing in the setting first (a noisy point
    below its predecessor is lifted to it), so the inverse is defined.
    """
    pairs = [(0.0, 0.0)]
    for point in points:
        pairs.append((max(point.velocity_rms_mm_s, pairs[-1][0]), point.amplitude_pct))
    if pairs[-1][0] <= 0:
        return None
    for (v0, a0), (v1, a1) in zip(pairs, pairs[1:]):
        if velocity <= v1 and v1 > v0:
            return a0 + (a1 - a0) * (velocity - v0) / (v1 - v0)
    last_v, last_a = pairs[-1]
    return last_a * velocity / last_v
