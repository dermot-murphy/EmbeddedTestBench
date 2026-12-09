"""The shaker's calibration: generator amplitude against velocity, per frequency.

A calibration is a table of points, each a frequency, an ``amp`` setting and
the velocity RMS the reference measured there. :meth:`Calibration.amplitude_for`
reads from it the setting expected to give a velocity, which is where the
closed loop starts; the loop, not the table, decides the setting it ends at.

The exciter's response is not proportional (the generator's own ``amp`` is
not, ETB-PICO2-UM §5.3, and the exciter resonates), so the table is read
piecewise: between two measured points the setting is interpolated linearly;
beyond the last it is scaled in proportion from it; at a frequency between
two calibrated ones the two estimates are interpolated on a logarithmic
frequency scale. Outside the calibrated frequencies there is no estimate.

A calibration is saved as JSON (:data:`~.constants.CALIBRATION_FORMAT`)::

    {"format": "etb-shaker-calibration", "version": 1,
     "created": "2026-12-09T14:00:00Z", "measure": "tone",
     "generator": {...}, "reference": {...},
     "points": [{"frequency_hz": 10.0, "amplitude_pct": 50.0,
                 "velocity_rms_mm_s": 4.1, ...}, ...]}

Traces to: SHAKER-FR-008, SHAKER-FR-009, SHAKER-DD-CALIBRATION.
"""

from __future__ import annotations

import datetime
import json
import math
import os
from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional, Tuple

from ...core.errors import ConfigurationError
from .constants import CALIBRATION_FORMAT, CALIBRATION_VERSION, MEASURES

__all__ = ["Calibration", "CalibrationPoint"]

#: Frequencies within this fraction of each other are the same frequency.
_SAME_FREQUENCY = 1e-3


@dataclass(frozen=True)
class CalibrationPoint:
    """One measured point: a setting and the velocity it gave."""

    frequency_hz: float
    amplitude_pct: float
    velocity_rms_mm_s: float
    acceleration_peak_g: float = 0.0
    band_velocity_rms_mm_s: float = 0.0

    def as_dict(self) -> Dict[str, float]:
        """The point as a JSON-ready dictionary."""
        return {"frequency_hz": self.frequency_hz, "amplitude_pct": self.amplitude_pct,
                "velocity_rms_mm_s": self.velocity_rms_mm_s,
                "acceleration_peak_g": self.acceleration_peak_g,
                "band_velocity_rms_mm_s": self.band_velocity_rms_mm_s}


@dataclass
class Calibration:
    """A shaker calibration: points, and what they were measured with."""

    points: List[CalibrationPoint] = field(default_factory=list)
    measure: str = "tone"
    created: str = ""
    generator: Dict[str, Any] = field(default_factory=dict)
    reference: Dict[str, Any] = field(default_factory=dict)
    source: str = ""

    def __post_init__(self) -> None:
        if self.measure not in MEASURES:
            raise ConfigurationError("a calibration measures %s, not %r"
                                     % (" or ".join(MEASURES), self.measure))

    # ------------------------------------------------------------------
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
                      key=lambda point: point.amplitude_pct)

    def covers(self, frequency_hz: float) -> bool:
        """True if the calibration gives an estimate at *frequency_hz*."""
        frequencies = self.frequencies
        return bool(frequencies) and (
            frequencies[0] * (1 - _SAME_FREQUENCY) <= frequency_hz
            <= frequencies[-1] * (1 + _SAME_FREQUENCY))

    def amplitude_for(self, frequency_hz: float, velocity_mm_s: float) -> Optional[float]:
        """The ``amp`` setting expected to give *velocity_mm_s* at *frequency_hz*.

        ``None`` outside the calibrated frequencies, or where the points
        measured nothing above zero.
        """
        if velocity_mm_s <= 0 or not self.covers(frequency_hz):
            return None
        frequencies = self.frequencies
        for frequency in frequencies:
            if _same(frequency, frequency_hz):
                return _estimate(self.points_at(frequency), velocity_mm_s)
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
    def as_dict(self) -> Dict[str, Any]:
        """The calibration as its file holds it."""
        return {"format": CALIBRATION_FORMAT, "version": CALIBRATION_VERSION,
                "created": self.created or _now(), "measure": self.measure,
                "generator": self.generator, "reference": self.reference,
                "points": [point.as_dict() for point in
                           sorted(self.points, key=lambda item: (item.frequency_hz,
                                                                 item.amplitude_pct))]}

    def save(self, path: str) -> str:
        """Write the calibration to *path* as JSON; returns the path."""
        directory = os.path.dirname(os.path.abspath(path))
        os.makedirs(directory, exist_ok=True)
        with open(path, "w", encoding="utf-8") as handle:
            json.dump(self.as_dict(), handle, indent=2)
            handle.write("\n")
        self.source = path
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
            raise ConfigurationError("%s is calibration version %r; this driver reads %d"
                                     % (where, data.get("version"), CALIBRATION_VERSION))
        points = []
        for item in data.get("points") or []:
            try:
                points.append(CalibrationPoint(
                    frequency_hz=float(item["frequency_hz"]),
                    amplitude_pct=float(item["amplitude_pct"]),
                    velocity_rms_mm_s=float(item["velocity_rms_mm_s"]),
                    acceleration_peak_g=float(item.get("acceleration_peak_g", 0.0)),
                    band_velocity_rms_mm_s=float(item.get("band_velocity_rms_mm_s", 0.0))))
            except (KeyError, TypeError, ValueError) as exc:
                raise ConfigurationError("%s has a point that is not numbers: %r"
                                         % (where, item)) from exc
        return cls(points=points, measure=str(data.get("measure", "tone")),
                   created=str(data.get("created", "")),
                   generator=dict(data.get("generator") or {}),
                   reference=dict(data.get("reference") or {}), source=source)

    @classmethod
    def load(cls, path: str) -> "Calibration":
        """Read a calibration file.

        :raises ConfigurationError: if it cannot be read or is not one.
        """
        try:
            with open(path, encoding="utf-8") as handle:
                data = json.load(handle)
        except (OSError, ValueError) as exc:
            raise ConfigurationError("cannot read shaker calibration %s: %s" % (path, exc)) from exc
        return cls.from_dict(data, source=path)


def _same(first: float, second: float) -> bool:
    return abs(first - second) <= _SAME_FREQUENCY * max(abs(first), abs(second))


def _now() -> str:
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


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
