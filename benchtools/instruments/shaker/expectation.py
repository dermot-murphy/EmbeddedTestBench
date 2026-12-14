"""What the shaker is expected to give at any frequency: the setting and its deviation.

The use mode sets the generator's ``amp`` for a velocity open loop, from the
calibration (:mod:`.calibration`). The owner's decision of 2026-12-09: every
frequency within the bench's limits is accepted, 50 Hz included, and the
setting comes with its **expected deviation**, the expanded uncertainty of the
velocity it gives (about 95 %, Student's t), so that a test can judge whether
it is good enough. :func:`expectation_for` gives both.

**The response at a frequency** (``amp`` to velocity, piecewise linear):

* *calibrated* - at a calibrated frequency (within 0.1 %), the fit there;
* *interpolated* - between two calibrated frequencies f1 < f < f2, the
  velocity at each setting is interpolated **log-log** in frequency, the
  geometric mean of the two fits' velocities weighted by
  ``t = ln(f / f1) / ln(f2 / f1)``: ``v = v1^(1 - t) * v2^t``;
* *extrapolated* - outside the calibrated span, the nearest frequency's fit
  unchanged, with a warning. A calibration of one frequency cannot be
  extrapolated, and is refused elsewhere.

**The expected deviation** combines in quadrature:

* the *calibration* term: the combined standard uncertainty of the fit used
  (repeatability, interpolation between settings, the reference's when known);
  between two frequencies the larger of the two;
* the *across-frequency* term, for an interpolated or extrapolated frequency.
  The exciter's response is far from smooth in frequency (the bench sweep of
  2026-12-09 shows it, and near mains it does not repeat), so the neighbour's
  uncertainty alone would understate it. The term is measured on the calibration itself, by leaving
  one frequency out: each inner calibrated frequency is predicted from its two
  neighbours by the same log-log interpolation, and the largest relative error
  over its settings (above :data:`~.calibration.INTERPOLATION_FLOOR_MM_S`) is
  that frequency's error. Between f1 and f2 the term is the larger of f1's and
  f2's; where neither has neighbours on both sides (a calibration of two
  frequencies), the largest relative difference between the two fits. Outside
  the span it is the difference between the nearest fit and the next, scaled
  by how much further away in log frequency the frequency is (at least once).
  Conservative: in use the neighbours are closer than when one is left out.
  A calibrated frequency whose own expected deviation is above the bench's
  ``max_uncertainty_pct`` (25, 50 and 100 Hz on the bench PC) is not used to
  predict another: the next frequency out is used instead, so that one
  unrepeatable frequency does not inflate its neighbours' term. Nor is it a
  bracket to interpolate from, except within its own band - 2 Hz either side
  of it (:data:`~.constants.MAINS_BAND_HZ`), where its own fit is the best
  there is (49 and 51 Hz keep the 50 Hz fit): further out the frequency is
  interpolated across it, from the next calibrated frequency either side
  (22 Hz from 20 and 30 Hz, 95 Hz from 80 and 120 Hz);
* the *velocity extrapolation* term, for a velocity outside the range measured
  at that frequency: the setting is taken in proportion from the nearest
  measured point, and the term is how far that differs from continuing the
  nearest segment's slope, relative to the setting.

With no velocity asked, each row of the table beyond the settings measured
carries its own velocity-extrapolation term, and its own deviation.

**What the deviation leaves out.** It is the deviation within one mounting:
the passes of one calibration, made without remounting the reference. It
does not include the reproducibility between calibrations - a remount, the
magnet's seat, day to day. On the bench PC the curve at 159.2 Hz moved by
about 5 % to 7 % between the morning and afternoon calibrations of
2026-12-09, beyond the U either stated (SHAKER-OPEN-06). Every expectation
carries that note (:data:`REPRODUCIBILITY_NOTE`).

All but the repeatability are Type B terms taken at infinite degrees of
freedom; the effective degrees of freedom follow from the fit's by
Welch-Satterthwaite, and the coverage factor is Student's t at 95 %
(:func:`~.calibration.coverage_factor`).

Nothing is refused for being uncertain or near mains: a deviation above the
bench's ``max_uncertainty_pct``, a frequency within 2 Hz of a multiple of
``mains_hz``, an extrapolated frequency or velocity are **warnings**. A
velocity is refused only when the bench's ``amp_max_pct`` cannot reach it, or
it needs less than the generator's least setting: a limit of the exciter and
the bench, not of the calibration.

**The frequency's own deviation.** The calibration records the tone's
frequency fitted to the reference's samples at each point. Its deviation from
the frequency set is given as a second figure, with the caveat that it is
measured by the reference's own sample clock (5C314E's on the bench PC, not
traceable). A calibration that does not record it says it is not measured.

Traces to: SHAKER-FR-007, SHAKER-FR-013, SHAKER-DD-CALIBRATION.
"""

from __future__ import annotations

import math
from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional, Sequence, Tuple

from ...core.errors import ConfigurationError
from .calibration import (
    INTERPOLATION_FLOOR_MM_S,
    Calibration,
    CalibrationRangeError,
    Fit,
    coverage_factor,
    mains_harmonic,
)
from .constants import COVERAGE_PROBABILITY, MAINS_BAND_HZ, MIN_AMPLITUDE_PCT

__all__ = ["Expectation", "ShakerLimitError", "expectation_for", "mains_warning", "BASES",
           "REPRODUCIBILITY_NOTE", "brackets", "predictors"]

#: How the response at a frequency was found.
BASES = ("calibrated", "interpolated", "extrapolated")

#: What every expected deviation leaves out (the owner, 2026-12-09: "note now,
#: measure later"; SHAKER-OPEN-06).
REPRODUCIBILITY_NOTE = (
    "U is the deviation within one mounting of the reference; it excludes the "
    "reproducibility between calibrations (a remount, the magnet's seat, day to day), "
    "not yet measured: on the bench PC the 159.2 Hz curve moved by about 5 % to 7 % "
    "between two calibrations on 2026-12-09")

#: ``(amp %, velocity mm/s)``, amp rising, velocity non-decreasing.
Curve = List[Tuple[float, float]]


class ShakerLimitError(ConfigurationError):
    """A setting outside the bench's limits, or a velocity they cannot reach; nothing was sent."""


@dataclass
class Expectation:  # pylint: disable=too-many-instance-attributes
    """The expected setting and deviation at a frequency, and what they rest on.

    :ivar amplitude_pct: The ``amp`` setting for the target velocity; None
        when no velocity was asked (see ``table``).
    :ivar uncertainty_pct: The expected deviation of the velocity: the
        expanded uncertainty, about 95 % (``coverage_factor`` times
        ``combined_pct``), in percent of the velocity.
    :ivar components: The standard uncertainties combined, in percent:
        ``calibration``, ``across_frequency``, ``velocity_extrapolation``.
    :ivar basis: ``calibrated``, ``interpolated`` or ``extrapolated``.
    :ivar from_frequencies_hz: The calibrated frequencies the response came from.
    :ivar velocity_extrapolated: True if the target is outside the velocities
        measured, and the setting was extrapolated.
    :ivar max_velocity_mm_s: The velocity expected at the bench's ``amp_max_pct``.
    :ivar tone_frequency_deviation: The tone's measured frequency against the
        frequency set, or ``{"measured": False, ...}``.
    :ivar table: With no velocity asked: each setting, the velocity expected
        there, its velocity-extrapolation term beyond the settings measured,
        and its deviation.
    """

    frequency_hz: float
    velocity_mm_s: Optional[float]
    amplitude_pct: Optional[float]
    uncertainty_pct: float
    coverage_factor: float
    degrees_of_freedom: Optional[float]
    combined_pct: float
    components: Dict[str, float]
    basis: str
    from_frequencies_hz: List[float]
    velocity_range_mm_s: List[float]
    max_velocity_mm_s: float
    amp_max_pct: float
    velocity_extrapolated: bool = False
    coverage_probability: float = COVERAGE_PROBABILITY
    tone_frequency_deviation: Dict[str, Any] = field(default_factory=dict)
    table: List[Dict[str, Any]] = field(default_factory=list)
    calibrated_against: str = ""
    traceable: bool = False
    calibration: Dict[str, Any] = field(default_factory=dict)
    notes: List[str] = field(default_factory=list)
    warnings: List[str] = field(default_factory=list)

    def as_dict(self) -> Dict[str, Any]:
        """The expectation as a JSON-ready dictionary."""
        return dict(self.__dict__)


def mains_warning(frequency_hz: float, mains_hz: float) -> str:
    """Why *frequency_hz* is near mains; empty when it is not (or *mains_hz* is 0)."""
    harmonic = mains_harmonic(frequency_hz, mains_hz)
    if harmonic is None:
        return ""
    return ("%g Hz is within %g Hz of %g Hz (%s mains), where the exciter's response may "
            "beat with mains pick-up and not repeat" % (
                frequency_hz, MAINS_BAND_HZ, harmonic * mains_hz,
                "the" if harmonic == 1 else "harmonic %d of" % harmonic))


# ----------------------------------------------------------------------
# Curves
# ----------------------------------------------------------------------
def _curve(fit: Fit) -> Curve:
    return list(zip(fit.amplitudes_pct, fit.velocities_mm_s))


def forward(curve: Curve, amplitude_pct: float) -> float:
    """The velocity at *amplitude_pct*: piecewise linear, in proportion beyond the ends."""
    first_a, first_v = curve[0]
    last_a, last_v = curve[-1]
    if amplitude_pct <= first_a:
        return first_v * amplitude_pct / first_a if first_a > 0 else first_v
    if amplitude_pct >= last_a:
        return last_v * amplitude_pct / last_a if last_a > 0 else last_v
    for (a_0, v_0), (a_1, v_1) in zip(curve, curve[1:]):
        if amplitude_pct <= a_1:
            return v_0 + (v_1 - v_0) * (amplitude_pct - a_0) / (a_1 - a_0)
    return last_v  # pragma: no cover - the ends are handled above


def inverse(curve: Curve, velocity_mm_s: float) -> Tuple[float, Optional[float]]:
    """The setting for *velocity_mm_s*, and the extrapolation term in percent.

    The term is 0 inside the measured velocities, and None outside them when
    the nearest segment has no positive slope to compare with.

    :raises CalibrationRangeError: if the curve measured nothing above 0.
    """
    low, high = curve[0][1], curve[-1][1]
    if high <= 0:
        raise CalibrationRangeError("the calibration measured no velocity above 0 there")
    if low <= velocity_mm_s <= high:
        for (a_0, v_0), (a_1, v_1) in zip(curve, curve[1:]):
            if velocity_mm_s <= v_1 and v_1 > v_0:
                return a_0 + (a_1 - a_0) * (velocity_mm_s - v_0) / (v_1 - v_0), 0.0
        return curve[0][0], 0.0
    return _extrapolate(curve, velocity_mm_s, velocity_mm_s < low)


def _extrapolate(curve: Curve, velocity_mm_s: float,
                 below: bool) -> Tuple[float, Optional[float]]:
    edge_a, edge_v = curve[0] if below else curve[-1]
    if edge_v <= 0:
        edge_a, edge_v = next((a, v) for a, v in curve if v > 0)
    proportional = edge_a * velocity_mm_s / edge_v
    if len(curve) < 2:
        return proportional, None
    other_a, other_v = curve[1] if below else curve[-2]
    slope = (edge_v - other_v) / (edge_a - other_a)
    if slope <= 0:
        return proportional, None
    by_slope = edge_a + (velocity_mm_s - edge_v) / slope
    return proportional, 100.0 * abs(proportional - by_slope) / proportional


def between(curve_1: Curve, frequency_1: float, curve_2: Curve, frequency_2: float,
            frequency_hz: float) -> Curve:
    """The response at *frequency_hz*, interpolated log-log from two curves."""
    fraction = math.log(frequency_hz / frequency_1) / math.log(frequency_2 / frequency_1)
    settings = [a for a, _ in curve_1] + [a for a, _ in curve_2]
    low = max(curve_1[0][0], curve_2[0][0])
    high = min(curve_1[-1][0], curve_2[-1][0])
    amplitudes = sorted({a for a in settings if low <= a <= high}) or sorted(set(settings))
    found: Curve = []
    for amplitude in amplitudes:
        v_1, v_2 = forward(curve_1, amplitude), forward(curve_2, amplitude)
        if v_1 > 0 and v_2 > 0:
            value = v_1 ** (1.0 - fraction) * v_2 ** fraction
        else:
            value = v_1 + (v_2 - v_1) * fraction
        found.append((amplitude, max(value, found[-1][1]) if found else value))
    return found


def _relative_errors(predicted: Curve, measured: Curve) -> List[float]:
    return [100.0 * abs(forward(predicted, a) - v) / v for a, v in measured
            if v >= INTERPOLATION_FLOOR_MM_S and predicted[0][0] <= a <= predicted[-1][0]]


def _usable(fit: Fit, max_uncertainty_pct: Optional[float]) -> bool:
    return max_uncertainty_pct is None or fit.uncertainty_pct <= max_uncertainty_pct


def predictors(fits: Sequence[Fit], index: int,
               max_uncertainty_pct: Optional[float] = None) -> Optional[Tuple[Fit, Fit]]:
    """The nearest fit either side of *index* to predict it from.

    A fit whose own expanded uncertainty is above *max_uncertainty_pct* is
    passed over for the next one out. None if either side has none.
    """
    before = next((fit for fit in reversed(fits[:index])
                   if _usable(fit, max_uncertainty_pct)), None)
    after = next((fit for fit in fits[index + 1:] if _usable(fit, max_uncertainty_pct)), None)
    if before is None or after is None:
        return None
    return before, after


def left_out_error(fits: Sequence[Fit], index: int,
                   max_uncertainty_pct: Optional[float] = None) -> Optional[float]:
    """The largest error predicting fit *index* from its neighbours, in percent.

    The neighbours are the nearest either side whose own expanded uncertainty
    is at most *max_uncertainty_pct* (any, when it is None).
    """
    if index <= 0 or index >= len(fits) - 1:
        return None
    pair = predictors(fits, index, max_uncertainty_pct)
    if pair is None:
        return None
    (before, after), here = pair, fits[index]
    predicted = between(_curve(before), before.frequency_hz, _curve(after), after.frequency_hz,
                        here.frequency_hz)
    errors = _relative_errors(predicted, _curve(here))
    return max(errors) if errors else None


def difference(first: Fit, second: Fit) -> float:
    """The largest relative difference between two fits at their common settings, %."""
    one, two = _curve(first), _curve(second)
    values = [200.0 * abs(v - forward(two, a)) / (v + forward(two, a)) for a, v in one
              if v >= INTERPOLATION_FLOOR_MM_S and two[0][0] <= a <= two[-1][0]]
    return max(values) if values else 100.0


# ----------------------------------------------------------------------
# The response at a frequency
# ----------------------------------------------------------------------
@dataclass
class _Response:
    curve: Curve
    basis: str
    sources: List[Fit]
    across_pct: float
    notes: List[str]


def _response(calibration: Calibration, frequency_hz: float,
              max_uncertainty_pct: Optional[float] = None) -> _Response:
    exact = calibration.fit(frequency_hz)
    if exact is not None:
        return _Response(_curve(exact), "calibrated", [exact], 0.0, [])
    fits = calibration.fits
    if not fits:
        raise CalibrationRangeError("the calibration has no frequency to set from")
    if len(fits) == 1:
        raise CalibrationRangeError(
            "%g Hz is not calibrated, and the calibration has only %g Hz: nothing to "
            "estimate the response elsewhere from" % (frequency_hz, fits[0].frequency_hz))
    frequencies = [fit.frequency_hz for fit in fits]
    if frequencies[0] < frequency_hz < frequencies[-1]:
        lower, upper = brackets(fits, frequency_hz, max_uncertainty_pct)
        return _interpolated(fits, lower, upper, frequency_hz, max_uncertainty_pct)
    nearest, step = (fits[0], fits[1]) if frequency_hz < frequencies[0] else (fits[-1], fits[-2])
    ratio = abs(math.log(frequency_hz / nearest.frequency_hz)) / abs(
        math.log(step.frequency_hz / nearest.frequency_hz))
    across = difference(nearest, step) * max(1.0, ratio)
    return _Response(_curve(nearest), "extrapolated", [nearest], across,
                     ["extrapolated from %g Hz, the nearest calibrated frequency; the "
                      "across-frequency term (%.1f %%) is its difference from %g Hz, scaled "
                      "by %.2f" % (nearest.frequency_hz, across, step.frequency_hz,
                                   max(1.0, ratio))])


def brackets(fits: Sequence[Fit], frequency_hz: float,
             max_uncertainty_pct: Optional[float] = None) -> Tuple[int, int]:
    """The indices of the calibrated frequencies to interpolate *frequency_hz* from.

    The nearest either side, passing over one whose own expanded uncertainty
    is above *max_uncertainty_pct* unless *frequency_hz* is within
    ``MAINS_BAND_HZ`` (2 Hz) of it, its own band. The first and last
    calibrated frequencies are always eligible, so that the span is kept.
    """
    def eligible(index: int) -> bool:
        fit = fits[index]
        return (index in (0, len(fits) - 1) or _usable(fit, max_uncertainty_pct)
                or abs(fit.frequency_hz - frequency_hz) <= MAINS_BAND_HZ)

    upper = next(index for index, fit in enumerate(fits) if fit.frequency_hz > frequency_hz)
    lower = upper - 1
    while not eligible(lower):
        lower -= 1
    while not eligible(upper):
        upper += 1
    return lower, upper


def _passed_over(fits: Sequence[Fit], index: int,
                 max_uncertainty_pct: Optional[float]) -> set:
    """The frequencies passed over as predictors of fit *index*."""
    pair = predictors(fits, index, max_uncertainty_pct) if 0 < index < len(fits) - 1 else None
    if pair is None:
        return set()
    low, high = pair[0].frequency_hz, pair[1].frequency_hz
    return {fit.frequency_hz for fit in fits
            if low < fit.frequency_hz < high and fit is not fits[index]}


def _interpolated(fits: Sequence[Fit], lower: int, upper: int,  # pylint: disable=too-many-arguments
                  frequency_hz: float, max_uncertainty_pct: Optional[float] = None) -> _Response:
    low, high = fits[lower], fits[upper]
    ends = [value for value in (left_out_error(fits, lower, max_uncertainty_pct),
                                left_out_error(fits, upper, max_uncertainty_pct))
            if value is not None]
    if ends:
        across = max(ends)
        skipped = sorted(_passed_over(fits, lower, max_uncertainty_pct)
                         | _passed_over(fits, upper, max_uncertainty_pct))
        how = ("the larger error of predicting %s from their neighbours, leaving each out%s"
               % (" and ".join("%g Hz" % fit.frequency_hz for fit in (low, high)),
                  "" if not skipped else ", not predicting from %s (U above "
                  "max_uncertainty_pct)" % ", ".join("%g Hz" % value for value in skipped)))
    else:
        across = difference(low, high)
        how = "the largest difference between the two fits"
    across_note = ""
    if upper - lower > 1:
        across_note = ("; across %s (U above max_uncertainty_pct, and %g Hz is more than %g Hz "
                       "from it)" % (", ".join("%g Hz" % fit.frequency_hz
                                               for fit in fits[lower + 1:upper]),
                                     frequency_hz, MAINS_BAND_HZ))
    return _Response(between(_curve(low), low.frequency_hz, _curve(high), high.frequency_hz,
                             frequency_hz),
                     "interpolated", [low, high], across,
                     ["interpolated log-log between %g Hz and %g Hz%s; the across-frequency "
                      "term (%.1f %%) is %s" % (low.frequency_hz, high.frequency_hz,
                                                across_note, across, how)])


def tone_deviation(calibration: Calibration, frequencies: Sequence[float]) -> Dict[str, Any]:
    """The tone's measured frequency against the frequency set, at *frequencies*."""
    values = [100.0 * (point.tone_frequency_hz - point.frequency_hz) / point.frequency_hz
              for frequency in frequencies for point in calibration.points_at(frequency)
              if point.tone_frequency_hz is not None]
    if not values:
        return {"measured": False,
                "note": "not measured: the calibration records no tone frequencies"}
    mean = sum(values) / len(values)
    spread = (math.sqrt(sum((value - mean) ** 2 for value in values) / (len(values) - 1))
              if len(values) > 1 else 0.0)
    return {"measured": True, "mean_pct": round(mean, 4), "std_pct": round(spread, 4),
            "max_abs_pct": round(max(abs(value) for value in values), 4),
            "points": len(values),
            "note": "the tone's frequency fitted to the reference's samples against the "
                    "frequency set: it includes the reference's own sample-clock error (%s, "
                    "%s) and the fit's resolution" % (
                        calibration.against,
                        "traceable" if calibration.traceable else "not traceable")}


# ----------------------------------------------------------------------
# The expectation
# ----------------------------------------------------------------------
def _expanded(source: Fit, across_pct: float,
              velocity_term: float) -> Tuple[float, Optional[float], float, float]:
    """Combined, effective dof, coverage factor and expanded uncertainty, %."""
    combined = math.sqrt(source.combined_pct ** 2 + across_pct ** 2 + velocity_term ** 2)
    dof = None
    if source.degrees_of_freedom is not None and source.combined_pct > 0:
        dof = combined ** 4 / (source.combined_pct ** 4 / source.degrees_of_freedom)
    factor = coverage_factor(dof)
    return combined, dof, factor, factor * combined


def forward_term(curve: Curve, amplitude_pct: float) -> float:
    """The velocity-extrapolation term at a setting beyond the curve's, in percent.

    How far the proportional reading differs from continuing the end segment's
    slope, relative to the proportional one; 0 inside the curve, or with no
    positive slope to compare with.
    """
    if curve[0][0] <= amplitude_pct <= curve[-1][0] or len(curve) < 2:
        return 0.0
    below = amplitude_pct < curve[0][0]
    (edge_a, edge_v), (other_a, other_v) = ((curve[0], curve[1]) if below
                                            else (curve[-1], curve[-2]))
    slope = (edge_v - other_v) / (edge_a - other_a)
    proportional = forward(curve, amplitude_pct)
    if slope <= 0 or proportional <= 0:
        return 0.0
    by_slope = edge_v + slope * (amplitude_pct - edge_a)
    return 100.0 * abs(proportional - by_slope) / proportional


def _table(curve: Curve, source: Fit, across_pct: float,
           amp_max_pct: float) -> List[Dict[str, Any]]:
    settings = [a for a, _ in curve if a <= amp_max_pct]
    if not settings or settings[-1] < amp_max_pct:
        settings.append(amp_max_pct)
    rows = []
    for amplitude in settings:
        term = forward_term(curve, amplitude)
        rows.append({"amplitude_pct": round(amplitude, 3),
                     "velocity_mm_s": round(forward(curve, amplitude), 4),
                     "velocity_extrapolation_pct": round(term, 3),
                     "uncertainty_pct": round(_expanded(source, across_pct, term)[3], 3),
                     "measured_range": curve[0][0] <= amplitude <= curve[-1][0]})
    return rows


def expectation_for(calibration: Calibration, frequency_hz: float,  # pylint: disable=too-many-locals,too-many-arguments
                    velocity_mm_s: Optional[float] = None, *, amp_max_pct: float,
                    max_uncertainty_pct: Optional[float] = None,
                    mains_hz: float = 0.0) -> Expectation:
    """The setting for *velocity_mm_s* at *frequency_hz*, and its expected deviation.

    With no velocity, ``table`` lists each setting up to *amp_max_pct*, the
    velocity expected there and its deviation.

    :raises CalibrationRangeError: if the calibration cannot give a response
        at *frequency_hz* (none, or one frequency and another asked).
    :raises ShakerLimitError: if *amp_max_pct* cannot reach *velocity_mm_s*,
        or it needs less than the least setting.
    """
    response = _response(calibration, frequency_hz, max_uncertainty_pct)
    curve = response.curve
    source = max(response.sources, key=lambda fit: fit.combined_pct)
    notes = list(response.notes) + [REPRODUCIBILITY_NOTE]
    for fit in response.sources:
        notes.extend(note for note in fit.notes if note not in notes)
    warnings: List[str] = []
    if response.basis == "extrapolated":
        warnings.append("%g Hz is outside the calibrated %g Hz to %g Hz: the response is "
                        "extrapolated from %g Hz" % (
                            frequency_hz, calibration.frequencies[0],
                            calibration.frequencies[-1], source.frequency_hz))
    amplitude: Optional[float] = None
    velocity_term = 0.0
    extrapolated = False
    if velocity_mm_s is not None:
        amplitude, term = inverse(curve, velocity_mm_s)
        extrapolated = not curve[0][1] <= velocity_mm_s <= curve[-1][1]
        reach = forward(curve, amp_max_pct)
        if amplitude > amp_max_pct:
            raise ShakerLimitError(
                "%g mm/s at %g Hz needs amp about %.1f %%, beyond the bench's amp_max_pct of "
                "%g %%: about %.3g mm/s is the most it reaches there" % (
                    velocity_mm_s, frequency_hz, amplitude, amp_max_pct, reach))
        if amplitude < MIN_AMPLITUDE_PCT:
            raise ShakerLimitError(
                "%g mm/s at %g Hz needs amp about %.2f %%, below the least setting of %g %%"
                % (velocity_mm_s, frequency_hz, amplitude, MIN_AMPLITUDE_PCT))
        if extrapolated:
            velocity_term = term or 0.0
            warnings.append(
                "%g mm/s is outside the velocities measured at %g Hz (%.3g to %.3g mm/s): "
                "the setting is extrapolated in proportion from the nearest point%s" % (
                    velocity_mm_s, frequency_hz, curve[0][1], curve[-1][1],
                    "" if term is not None else ", and its extra error could not be estimated"))
    components = {"calibration": round(source.combined_pct, 3),
                  "across_frequency": round(response.across_pct, 3),
                  "velocity_extrapolation": round(velocity_term, 3)}
    combined, dof, factor, uncertainty = _expanded(source, response.across_pct, velocity_term)
    if max_uncertainty_pct is not None and uncertainty > max_uncertainty_pct:
        warnings.append("the expected deviation at %g Hz, U = %.1f %% (95 %%), is above the "
                        "bench's max_uncertainty_pct of %g %%: the velocity there is not "
                        "well known (pass-to-pass scatter %s)" % (
                            frequency_hz, uncertainty, max_uncertainty_pct,
                            ", ".join("%.1f %% at %g Hz" % (fit.repeatability_pct,
                                                            fit.frequency_hz)
                                      for fit in response.sources)))
    mains = mains_warning(frequency_hz, mains_hz)
    if mains:
        warnings.append(mains)
    table = ([] if velocity_mm_s is not None
             else _table(curve, source, response.across_pct, amp_max_pct))
    return Expectation(
        frequency_hz=frequency_hz, velocity_mm_s=velocity_mm_s,
        amplitude_pct=None if amplitude is None else round(amplitude, 3),
        uncertainty_pct=round(uncertainty, 3), coverage_factor=round(factor, 3),
        degrees_of_freedom=None if dof is None else round(dof, 1),
        combined_pct=round(combined, 3), components=components, basis=response.basis,
        from_frequencies_hz=[fit.frequency_hz for fit in response.sources],
        velocity_range_mm_s=[round(curve[0][1], 5), round(curve[-1][1], 5)],
        max_velocity_mm_s=round(forward(curve, amp_max_pct), 4), amp_max_pct=amp_max_pct,
        velocity_extrapolated=extrapolated,
        tone_frequency_deviation=tone_deviation(
            calibration, [fit.frequency_hz for fit in response.sources]),
        table=table, calibrated_against=calibration.against,
        traceable=calibration.traceable, notes=notes, warnings=warnings)
