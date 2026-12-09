"""Velocity from an acceleration capture: the figures the shaker regulates.

Two figures are taken from each capture:

* the **tone**: the sine at the drive frequency, fitted by least squares to
  the whole capture with its mean removed. The reference's clock is not the
  generator's, so the fit is tried over a narrow band of frequencies around
  the drive frequency and the strongest kept. Its velocity RMS is
  ``A g / (2 pi f) / sqrt(2)``, for peak acceleration ``A`` in g;
* the **band**: the velocity RMS of everything from a low edge, 2 Hz unless
  stated, to half the sample rate, from a Hann-windowed spectrum, each bin
  divided by ``2 pi f`` and the energy summed (Parseval). This is what a
  broadband vibration meter reads, noise and harmonics included.

The loop regulates the tone unless told otherwise: it is the motion at the
frequency asked for, and the band adds the reference's noise, which at 10 Hz
is not small.

Traces to: SHAKER-FR-006, SHAKER-DD-VIBRATION.
"""

from __future__ import annotations

import math
from dataclasses import asdict, dataclass, field
from typing import Any, Dict, List, Optional, Sequence, Tuple

from ...analysis.spectrum import spectrum
from ...core.errors import MeasurementError
from .constants import DEFAULT_BAND_LOW_HZ, STANDARD_GRAVITY, TONE_SEARCH, TONE_STEPS
from .reference import AccelerationCapture, rms

__all__ = ["Vibration", "analyse", "band_velocity_rms", "fit_tone", "velocity_rms_of_tone"]


@dataclass(frozen=True)
class Vibration:  # pylint: disable=too-many-instance-attributes
    """One measurement of the exciter's motion on the reference.

    Velocities are RMS in mm/s, accelerations in g.
    """

    frequency_hz: float
    tone_frequency_hz: float
    acceleration_peak_g: float
    acceleration_rms_g: float
    velocity_rms_mm_s: float
    band_velocity_rms_mm_s: float
    band_hz: Tuple[float, float]
    axis: str
    rate_hz: float
    samples: int
    amplitude_pct: Optional[float] = None
    details: Dict[str, Any] = field(default_factory=dict)

    def value(self, measure: str) -> float:
        """The velocity the loop regulates: ``tone`` or ``band``."""
        return self.band_velocity_rms_mm_s if measure == "band" else self.velocity_rms_mm_s

    def as_dict(self) -> Dict[str, Any]:
        """The measurement as a JSON-ready dictionary."""
        data = asdict(self)
        data["band_hz"] = list(self.band_hz)
        return data


def velocity_rms_of_tone(acceleration_peak_g: float, frequency_hz: float) -> float:
    """Velocity RMS in mm/s of a sine of *acceleration_peak_g* at *frequency_hz*."""
    if frequency_hz <= 0:
        raise MeasurementError("a tone needs a frequency above 0 Hz")
    return acceleration_peak_g * STANDARD_GRAVITY * 1000.0 / (2.0 * math.pi * frequency_hz) \
        / math.sqrt(2.0)


def _fit(values: Sequence[float], rate: float,  # pylint: disable=too-many-locals  # the five sums of the normal equations
         frequency: float) -> Tuple[float, float]:
    """Least-squares amplitude and phase of a sine at *frequency* in *values*."""
    step = 2.0 * math.pi * frequency / rate
    sum_ss = sum_cc = sum_sc = sum_xs = sum_xc = 0.0
    for index, value in enumerate(values):
        angle = step * index
        sine, cosine = math.sin(angle), math.cos(angle)
        sum_ss += sine * sine
        sum_cc += cosine * cosine
        sum_sc += sine * cosine
        sum_xs += value * sine
        sum_xc += value * cosine
    determinant = sum_ss * sum_cc - sum_sc * sum_sc
    if determinant <= 0:
        return 0.0, 0.0
    in_phase = (sum_xs * sum_cc - sum_xc * sum_sc) / determinant
    quadrature = (sum_xc * sum_ss - sum_xs * sum_sc) / determinant
    return math.hypot(in_phase, quadrature), math.atan2(quadrature, in_phase)


def fit_tone(  # pylint: disable=too-many-locals  # the search and its parabola
        samples: Sequence[float], rate_hz: float, frequency_hz: float,
        search: float = TONE_SEARCH, steps: int = TONE_STEPS) -> Tuple[float, float]:
    """The frequency and peak amplitude of the tone near *frequency_hz*.

    The capture's mean is removed, and a sine fitted at *steps* frequencies
    within *search* (a fraction) of *frequency_hz*; the strongest is refined
    by a parabola through it and its neighbours.

    :raises MeasurementError: for a capture too short to hold two cycles, or
        a frequency at or above half the sample rate.
    """
    count = len(samples)
    if rate_hz <= 0 or frequency_hz <= 0 or frequency_hz >= rate_hz / 2.0:
        raise MeasurementError("a %g Hz tone cannot be read from samples at %g Hz"
                               % (frequency_hz, rate_hz))
    if count * frequency_hz / rate_hz < 2.0:
        raise MeasurementError("%d samples at %g Hz hold under two cycles of %g Hz"
                               % (count, rate_hz, frequency_hz))
    mean = sum(samples) / count
    values = [value - mean for value in samples]
    steps = max(int(steps), 1)
    if steps == 1 or search <= 0:
        return frequency_hz, _fit(values, rate_hz, frequency_hz)[0]
    grid = [frequency_hz * (1.0 - search + 2.0 * search * index / (steps - 1))
            for index in range(steps)]
    amplitudes = [_fit(values, rate_hz, frequency)[0] for frequency in grid]
    best = max(range(steps), key=amplitudes.__getitem__)
    if 0 < best < steps - 1:
        left, middle, right = amplitudes[best - 1:best + 2]
        curvature = left - 2.0 * middle + right
        if curvature < 0:
            offset = 0.5 * (left - right) / curvature
            frequency = grid[best] + offset * (grid[1] - grid[0])
            return frequency, max(_fit(values, rate_hz, frequency)[0], middle)
    return grid[best], amplitudes[best]


def band_velocity_rms(samples: Sequence[float], rate_hz: float,
                      low_hz: float = DEFAULT_BAND_LOW_HZ,
                      high_hz: Optional[float] = None) -> float:
    """Velocity RMS in mm/s of everything from *low_hz* to *high_hz*.

    A Hann window, each bin's acceleration divided by ``2 pi f``, and the
    energy summed: the window's own power, not its peak, scales the result,
    so a tone and noise are both read at their RMS. *high_hz* is half the
    sample rate when not given.
    """
    count = len(samples)
    if count < 4 or rate_hz <= 0:
        raise MeasurementError("a band needs at least four samples")
    high = rate_hz / 2.0 if high_hz is None else min(float(high_hz), rate_hz / 2.0)
    mean = sum(samples) / count
    bins = spectrum([value - mean for value in samples], rate_hz)
    window_power = sum((0.5 - 0.5 * math.cos(2 * math.pi * n / (count - 1))) ** 2
                       for n in range(count))
    # spectrum() gives |X(k)| * 2 / N; Parseval for one side: the mean square
    # in bin k is 2 |X(k)|^2 / (N * sum(w^2)).
    scale = count / (2.0 * window_power)
    total = 0.0
    for frequency, magnitude in bins[1:]:
        if frequency < low_hz or frequency > high:
            continue
        velocity = magnitude * STANDARD_GRAVITY * 1000.0 / (2.0 * math.pi * frequency)
        total += velocity * velocity
    return math.sqrt(total * scale)


def analyse(capture: AccelerationCapture, frequency_hz: float,
            amplitude_pct: Optional[float] = None,
            band_low_hz: float = DEFAULT_BAND_LOW_HZ) -> Vibration:
    """The :class:`Vibration` a capture shows at drive frequency *frequency_hz*."""
    samples: List[float] = list(capture.samples)
    tone_frequency, peak = fit_tone(samples, capture.rate_hz, frequency_hz)
    band = (float(band_low_hz), capture.rate_hz / 2.0)
    mean = sum(samples) / len(samples)
    return Vibration(
        frequency_hz=float(frequency_hz),
        tone_frequency_hz=round(tone_frequency, 4),
        acceleration_peak_g=peak,
        acceleration_rms_g=rms(value - mean for value in samples),
        velocity_rms_mm_s=velocity_rms_of_tone(peak, tone_frequency),
        band_velocity_rms_mm_s=band_velocity_rms(samples, capture.rate_hz, band_low_hz),
        band_hz=band,
        axis=capture.axis,
        rate_hz=capture.rate_hz,
        samples=len(samples),
        amplitude_pct=amplitude_pct,
        details=dict(capture.details),
    )
