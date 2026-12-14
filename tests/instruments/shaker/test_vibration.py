"""Velocity from acceleration: the tone fit, the band, and capture settings.

Traces to: SHAKER-FR-006, SWE4-UT-SHAKERVIB.
"""

from __future__ import annotations

import math
import random

import pytest

from benchtools.core.errors import ConfigurationError, MeasurementError
from benchtools.instruments.shaker import (
    AccelerationCapture,
    analyse,
    band_velocity_rms,
    capture_settings,
    fit_tone,
    velocity_rms_of_tone,
)


def sine(peak, frequency, rate, count, *, noise=0.0, seed=1, offset=0.0):  # pylint: disable=too-many-arguments
    """A sampled sine with an offset and noise."""
    generator = random.Random(seed)
    return [offset + peak * math.sin(2 * math.pi * frequency * n / rate + 0.3)
            + generator.gauss(0.0, noise) for n in range(count)]


class TestTone:
    def test_velocity_of_a_tone(self):
        # 1 g peak at 159.2 Hz: 9.80665 m/s^2 / 1000.3 rad/s = 9.80 mm/s peak, 6.93 RMS.
        assert velocity_rms_of_tone(1.0, 159.2) == pytest.approx(6.932, abs=1e-3)
        assert velocity_rms_of_tone(0.0453, 10.0) == pytest.approx(5.0, rel=0.01)

    def test_a_tone_needs_a_frequency(self):
        with pytest.raises(MeasurementError):
            velocity_rms_of_tone(1.0, 0.0)

    def test_the_fit_finds_amplitude_and_frequency(self):
        samples = sine(0.05, 10.003, 200.0, 1024, offset=0.98)
        frequency, peak = fit_tone(samples, 200.0, 10.0)
        assert frequency == pytest.approx(10.003, abs=0.002)
        assert peak == pytest.approx(0.05, rel=1e-3)

    def test_the_fit_ignores_noise(self):
        samples = sine(0.02, 10.0, 200.0, 4096, noise=0.01)
        _, peak = fit_tone(samples, 200.0, 10.0)
        assert peak == pytest.approx(0.02, rel=0.05)

    def test_a_frequency_the_capture_cannot_hold_is_refused(self):
        with pytest.raises(MeasurementError):
            fit_tone([0.0] * 100, 200.0, 100.0)
        with pytest.raises(MeasurementError):
            fit_tone([0.0] * 10, 200.0, 10.0)

    def test_one_step_fits_the_frequency_given(self):
        samples = sine(0.1, 20.0, 400.0, 1024)
        frequency, peak = fit_tone(samples, 400.0, 20.0, steps=1)
        assert frequency == 20.0 and peak == pytest.approx(0.1, rel=1e-3)


class TestBand:
    def test_a_tone_in_the_band_reads_its_rms(self):
        samples = sine(0.0453, 10.0, 200.0, 4096)
        assert band_velocity_rms(samples, 200.0) == pytest.approx(5.0, rel=0.02)

    def test_a_tone_below_the_band_is_left_out(self):
        samples = sine(0.0453, 10.0, 200.0, 4096)
        assert band_velocity_rms(samples, 200.0, low_hz=16.0) < 0.2

    def test_noise_adds_to_the_band_not_the_tone(self):
        samples = sine(0.0453, 10.0, 200.0, 4096, noise=0.01)
        capture = AccelerationCapture(tuple(samples), 200.0)
        result = analyse(capture, 10.0, amplitude_pct=50.0)
        assert result.velocity_rms_mm_s == pytest.approx(5.0, rel=0.02)
        assert result.band_velocity_rms_mm_s > result.velocity_rms_mm_s
        assert result.value("band") == result.band_velocity_rms_mm_s
        assert result.value("tone") == result.velocity_rms_mm_s
        assert result.as_dict()["band_hz"] == [2.0, 100.0]
        assert result.samples == 4096 and result.amplitude_pct == 50.0

    def test_too_few_samples(self):
        with pytest.raises(MeasurementError):
            band_velocity_rms([0.0, 1.0], 200.0)


class TestCaptureSettings:
    @pytest.mark.parametrize("frequency, expected", [
        (10.0, (200, 1024)), (15.0, (200, 1024)), (50.0, (800, 4096)),
        (159.2, (1600, 8192)), (320.0, (3200, 16384))])
    def test_rate_and_count(self, frequency, expected):
        assert capture_settings(frequency) == expected

    def test_a_frequency_too_high_for_any_rate(self):
        with pytest.raises(ConfigurationError, match="sample rate"):
            capture_settings(400.0)

    def test_duration(self):
        assert AccelerationCapture((0.0,) * 1024, 200.0).duration_s == pytest.approx(5.12)
