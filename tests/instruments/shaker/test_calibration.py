"""The shaker calibration: estimates, the fit and its uncertainty, validity,
the file, refusals, and the expectation at any frequency.

Traces to: SHAKER-FR-007, SHAKER-FR-009, SHAKER-FR-013, SWE4-UT-SHAKERCAL.
"""

from __future__ import annotations

import datetime
import hashlib
import json
import math

import pytest

from benchtools.core.errors import ConfigurationError
from benchtools.instruments.shaker import Calibration, CalibrationPoint, CalibrationRangeError
from benchtools.instruments.shaker.calibration import (
    INTERPOLATION_FLOOR_MM_S,
    coverage_factor,
    mains_harmonic,
    reference_name,
)
from benchtools.instruments.shaker.expectation import (
    REPRODUCIBILITY_NOTE,
    ShakerLimitError,
    expectation_for,
    forward,
    forward_term,
    inverse,
    brackets,
    left_out_error,
    predictors,
)


def table() -> Calibration:
    """Three points at 10 Hz, two at 40 Hz."""
    calibration = Calibration()
    for amplitude, velocity in ((10, 0.5), (20, 1.2), (40, 3.0)):
        calibration.add(CalibrationPoint(10.0, amplitude, velocity))
    for amplitude, velocity in ((10, 1.0), (20, 2.0)):
        calibration.add(CalibrationPoint(40.0, amplitude, velocity))
    return calibration


class TestEstimate:
    def test_between_points(self):
        assert table().amplitude_for(10.0, 2.1) == pytest.approx(30.0)

    def test_below_the_first_point_from_zero(self):
        assert table().amplitude_for(10.0, 0.25) == pytest.approx(5.0)

    def test_beyond_the_last_point_in_proportion(self):
        assert table().amplitude_for(10.0, 6.0) == pytest.approx(80.0)

    def test_between_frequencies_on_a_log_scale(self):
        # 20 Hz is halfway in log from 10 Hz (40 % for 3.0) to 40 Hz (30 %).
        assert table().amplitude_for(20.0, 3.0) == pytest.approx(35.0)

    def test_outside_the_frequencies_there_is_none(self):
        assert table().amplitude_for(5.0, 1.0) is None
        assert table().amplitude_for(100.0, 1.0) is None
        assert table().amplitude_for(10.0, 0.0) is None
        assert Calibration().amplitude_for(10.0, 1.0) is None

    def test_a_noisy_point_does_not_break_the_inverse(self):
        calibration = Calibration(points=[CalibrationPoint(10, 10, 1.0),
                                          CalibrationPoint(10, 20, 0.9),
                                          CalibrationPoint(10, 30, 2.0)])
        assert calibration.amplitude_for(10, 1.5) == pytest.approx(25.0)

    def test_velocity_for(self):
        assert table().velocity_for(10.0, 30.0) == pytest.approx(2.1)
        assert table().velocity_for(25.0, 30.0) is None

    def test_frequencies_and_points(self):
        assert table().frequencies == [10.0, 40.0]
        assert [point.amplitude_pct for point in table().points_at(10.0)] == [10, 20, 40]


class TestFile:
    def test_save_and_load(self, tmp_path):
        path = str(tmp_path / "cal" / "shaker.json")
        original = table()
        original.reference = {"kind": "simulated"}
        original.save(path)
        with open(path, encoding="utf-8") as handle:
            data = json.load(handle)
        assert data["format"] == "etb-shaker-calibration" and data["version"] == 2
        assert data["created"] and len(data["points"]) == 5
        assert data["frequencies_hz"] == [10.0, 40.0] and len(data["fits"]) == 2
        # One pass: no Type A term, infinite degrees of freedom, t = 1.96.
        assert data["fits"][0]["coverage_factor"] == 1.96
        assert data["fits"][0]["degrees_of_freedom"] is None
        assert data["notes"] == []
        loaded = Calibration.load(path)
        assert loaded.source == path and loaded.reference == {"kind": "simulated"}
        assert loaded.amplitude_for(10.0, 2.1) == pytest.approx(30.0)
        with open(path, "rb") as handle:
            assert loaded.sha256 == hashlib.sha256(handle.read()).hexdigest()
        assert original.sha256 == loaded.sha256

    def test_what_it_was_made_with_is_kept(self, tmp_path):
        path = str(tmp_path / "c.json")
        original = repeated()
        original.generator = {"model": "PICO2", "serial": "AB", "channel": 2}
        original.shaker = {"id": "exciter-1"}
        original.mounted_mass_g = 42.0
        original.reference_uncertainty_pct = 3.0
        original.save(path)
        loaded = Calibration.load(path)
        assert loaded.generator["serial"] == "AB" and loaded.shaker == {"id": "exciter-1"}
        assert loaded.mounted_mass_g == 42.0 and loaded.reference_uncertainty_pct == 3.0
        assert loaded.repeats == 2 and len(loaded.points) == len(original.points)

    def test_the_mounting_and_the_tone_frequency_are_kept(self, tmp_path):
        path = str(tmp_path / "c.json")
        original = swept()
        original.mounting = "magnet"
        original.save(path)
        loaded = Calibration.load(path)
        assert loaded.mounting == "magnet"
        assert loaded.points[0].tone_frequency_hz == pytest.approx(10.01)
        without = repeated()
        without.save(path)
        with open(path, encoding="utf-8") as handle:
            data = json.load(handle)
        assert data["mounting"] is None and "tone_frequency_hz" not in data["points"][0]
        assert Calibration.load(path).mounting == ""

    @pytest.mark.parametrize("data, message", [
        ({"format": "other"}, "not a shaker calibration"),
        ({"format": "etb-shaker-calibration", "version": 1}, "version 1.*calibrate again"),
        ({"format": "etb-shaker-calibration", "version": 2,
          "points": [{"frequency_hz": "x"}]}, "not numbers"),
        ({"format": "etb-shaker-calibration", "version": 2,
          "mounted_mass_g": "heavy"}, "mounted_mass_g"),
    ])
    def test_refused(self, data, message):
        with pytest.raises(ConfigurationError, match=message):
            Calibration.from_dict(data)

    def test_unreadable(self, tmp_path):
        bad = tmp_path / "bad.json"
        bad.write_text("{", encoding="utf-8")
        with pytest.raises(ConfigurationError, match="cannot read"):
            Calibration.load(str(bad))

    def test_an_unknown_measure(self):
        with pytest.raises(ConfigurationError):
            Calibration(measure="peak")


def repeated() -> Calibration:
    """Two passes at 10 Hz: 2 % apart at each setting."""
    calibration = Calibration(created="2026-12-09T12:00:00Z", repeats=2)
    for repeat, scale in ((1, 1.01), (2, 0.99)):
        for amplitude, velocity in ((20, 1.0), (40, 2.2), (60, 3.0)):
            calibration.add(CalibrationPoint(10.0, amplitude, velocity * scale, repeat=repeat))
    return calibration


class TestFit:
    def test_means_and_range(self):
        fit = repeated().fit(10.0)
        assert fit.amplitudes_pct == [20, 40, 60]
        assert fit.velocities_mm_s == pytest.approx([1.0, 2.2, 3.0])
        assert fit.velocity_range_mm_s == pytest.approx((1.0, 3.0))
        assert fit.repeats == 2

    def test_repeatability(self):
        # Each pair is mean*(1 +/- 1 %): a standard deviation of sqrt(2) %.
        assert repeated().fit(10.0).repeatability_pct == pytest.approx(math.sqrt(2), rel=1e-6)

    def test_interpolation_leaves_one_out(self):
        # Only 40 % is inside: from (20, 1.0) and (60, 3.0) it is 2.0 against
        # 2.2, -9.09 %. The origin is not used.
        assert repeated().fit(10.0).interpolation_pct == pytest.approx(100 * 0.2 / 2.2)

    def test_interpolation_takes_the_largest_error(self):
        calibration = Calibration()
        for amplitude, velocity in ((10, 1.0), (20, 2.0), (30, 3.3), (40, 4.0), (50, 5.0)):
            calibration.add(CalibrationPoint(10.0, amplitude, velocity))
        # 20 %: 2.15 against 2.0 (+7.5 %); 30 %: 3.0 against 3.3 (-9.09 %);
        # 40 %: 4.15 against 4.0 (+3.75 %).
        assert calibration.fit(10.0).interpolation_pct == pytest.approx(100 * 0.3 / 3.3)

    def test_points_near_the_noise_floor_are_left_out(self):
        calibration = Calibration()
        low = INTERPOLATION_FLOOR_MM_S / 2
        for amplitude, velocity in ((10, 0.0), (20, low), (30, 1.0), (40, 2.0), (50, 3.0)):
            calibration.add(CalibrationPoint(10.0, amplitude, velocity))
        fit = calibration.fit(10.0)
        # 20 % (0.1 mm/s, predicted 0.5: +400 %) is left out; 30 % is 1.05
        # against 1.0, +5 %; 40 % is exact.
        assert fit.interpolation_pct == pytest.approx(5.0)
        assert any("1 point(s) below" in note for note in fit.notes)

    def test_expanded_uncertainty_with_and_without_the_reference(self):
        calibration = repeated()
        fit = calibration.fit(10.0)
        assert fit.reference_pct is None and fit.repeatability_dof == 3
        repeat_term = fit.repeatability_pct * math.sqrt(1 + 1 / 2)
        combined = math.hypot(repeat_term, fit.interpolation_pct)
        dof = combined ** 4 / (repeat_term ** 4 / 3)
        assert fit.combined_pct == pytest.approx(combined)
        assert fit.degrees_of_freedom == pytest.approx(dof)
        assert fit.coverage_factor == pytest.approx(coverage_factor(dof))
        assert fit.uncertainty_pct == pytest.approx(coverage_factor(dof) * combined)
        assert any("not known" in note for note in fit.notes)
        calibration.reference_uncertainty_pct = 5.0
        fit = calibration.fit(10.0)
        combined = math.sqrt(repeat_term ** 2 + fit.interpolation_pct ** 2 + 25.0)
        assert fit.uncertainty_pct == pytest.approx(fit.coverage_factor * combined)
        assert not any("not known" in note for note in fit.notes)

    def test_few_degrees_of_freedom_widen_the_coverage_factor(self):
        # Repeatability alone, from 3 degrees of freedom: t = 3.182, not 2.
        calibration = Calibration()
        for repeat, scale in ((1, 1.01), (2, 0.99)):
            for amplitude, velocity in ((20, 1.0), (40, 2.0), (60, 3.0)):
                calibration.add(CalibrationPoint(10.0, amplitude, velocity * scale,
                                                 repeat=repeat))
        fit = calibration.fit(10.0)
        assert fit.interpolation_pct == pytest.approx(0.0, abs=1e-9)
        assert fit.degrees_of_freedom == pytest.approx(3.0)
        assert fit.coverage_factor == pytest.approx(3.182)
        assert fit.as_dict()["coverage_probability"] == 0.95

    def test_not_traceable_unless_the_reference_says_so(self):
        calibration = repeated()
        calibration.reference = {"kind": "kepler-screen", "id": "ACK rd id = 0x5C314E"}
        assert not calibration.traceable and calibration.against == "5C314E"
        assert any("against 5C314E, which is not traceable" in note
                   for note in calibration.fit(10.0).notes)
        calibration.reference = {"kind": "accelerometer", "traceable": True}
        assert calibration.traceable
        assert not any("traceable" in note for note in calibration.fit(10.0).notes)

    def test_one_pass_says_so(self):
        assert any("one pass" in note for note in table().fit(10.0).notes)

    def test_a_falling_point_is_noted(self):
        calibration = Calibration(points=[CalibrationPoint(10, 10, 1.0),
                                          CalibrationPoint(10, 20, 0.9),
                                          CalibrationPoint(10, 30, 2.0)])
        fit = calibration.fit(10)
        assert fit.velocities_mm_s == [1.0, 1.0, 2.0]
        assert any("fell" in note for note in fit.notes)

    def test_no_fit_between_frequencies(self):
        assert table().fit(20.0) is None


class TestHelpers:
    @pytest.mark.parametrize("dof, expected", [
        (1, 12.706), (2, 4.303), (4, 2.776), (30, 2.042), (120, 1.980), (None, 1.960),
        (0.5, 12.706), (float("inf"), 1.960)])
    def test_coverage_factor(self, dof, expected):
        assert coverage_factor(dof) == pytest.approx(expected)

    def test_coverage_factor_between_the_table(self):
        assert 2.021 > coverage_factor(50) > 2.000

    @pytest.mark.parametrize("frequency, mains, expected", [
        (50.0, 50.0, 1), (48.0, 50.0, 1), (52.0, 50.0, 1), (47.9, 50.0, None),
        (100.5, 50.0, 2), (10.0, 50.0, None), (159.2, 50.0, None), (60.0, 60.0, 1),
        (50.0, 0.0, None)])
    def test_mains_harmonic(self, frequency, mains, expected):
        assert mains_harmonic(frequency, mains) == expected

    @pytest.mark.parametrize("reference, name", [
        ({"id": "ACK rd id = 0x5C314E"}, "5C314E"), ({"id": "AB12"}, "AB12"),
        ({"kind": "simulated"}, "simulated"), ({}, "an unnamed reference")])
    def test_reference_name(self, reference, name):
        assert reference_name(reference) == name


def swept(gains=((10.0, 1.0), (20.0, 2.0), (40.0, 4.0), (80.0, 8.0))) -> Calibration:
    """One pass at each frequency, velocity = gain * amp / 10, settings 20, 40, 60 %."""
    calibration = Calibration(created="2026-12-09T12:00:00Z")
    for frequency, gain in gains:
        for amplitude in (20, 40, 60):
            calibration.add(CalibrationPoint(frequency, amplitude, gain * amplitude / 10.0,
                                             tone_frequency_hz=frequency * 1.001))
    return calibration


def expect(calibration, frequency, velocity=None, **options):
    options.setdefault("amp_max_pct", 80.0)
    return expectation_for(calibration, frequency, velocity, **options)


class TestExpectation:
    def test_at_a_calibrated_frequency_it_is_the_fit(self):
        found = expect(repeated(), 10.0, 2.6)
        fit = repeated().fit(10.0)
        assert found.amplitude_pct == pytest.approx(50.0) and found.basis == "calibrated"
        assert found.from_frequencies_hz == [10.0]
        assert found.uncertainty_pct == pytest.approx(fit.uncertainty_pct, abs=1e-3)
        assert found.coverage_factor == pytest.approx(fit.coverage_factor, abs=1e-3)
        assert found.components["across_frequency"] == 0
        assert not found.velocity_extrapolated and not found.warnings

    def test_the_ends_of_the_range(self):
        assert expect(repeated(), 10.0, 1.0).amplitude_pct == pytest.approx(20.0)
        assert expect(repeated(), 10.0, 3.0).amplitude_pct == pytest.approx(60.0)

    def test_a_velocity_beyond_those_measured_is_extrapolated_with_a_warning(self):
        found = expect(repeated(), 10.0, 3.5)
        # In proportion from 3.0 mm/s at 60 %: 70 %. The last segment's slope
        # (0.04 mm/s per %) would give 72.5 %: 3.57 % apart.
        assert found.amplitude_pct == pytest.approx(70.0) and found.velocity_extrapolated
        assert found.components["velocity_extrapolation"] == pytest.approx(3.571, abs=1e-3)
        assert found.uncertainty_pct > expect(repeated(), 10.0, 2.6).uncertainty_pct
        assert any("extrapolated in proportion" in warning for warning in found.warnings)

    def test_below_those_measured_too(self):
        found = expect(repeated(), 10.0, 0.5)
        assert found.amplitude_pct == pytest.approx(10.0) and found.velocity_extrapolated

    def test_only_what_the_amplitude_limit_cannot_reach_is_refused(self):
        with pytest.raises(ShakerLimitError, match="beyond the bench's amp_max_pct of 65"):
            expect(repeated(), 10.0, 3.5, amp_max_pct=65.0)
        with pytest.raises(ShakerLimitError, match="least setting"):
            expect(repeated(), 10.0, 0.01)
        assert issubclass(ShakerLimitError, ConfigurationError)

    def test_between_frequencies_log_log(self):
        # Gain doubles with each doubling of frequency: log-log is exact, so
        # at the geometric mean of 20 and 40 Hz the gain is 2.828.
        found = expect(swept(), math.sqrt(800.0), 2.828427)
        assert found.basis == "interpolated" and found.from_frequencies_hz == [20.0, 40.0]
        assert found.amplitude_pct == pytest.approx(10.0, abs=1e-3)
        assert found.components["across_frequency"] == pytest.approx(0.0, abs=1e-6)

    def test_an_uneven_response_widens_the_deviation_between_frequencies(self):
        # 20 Hz is 3 where 10 and 40 Hz predict 2: leaving it out errs by 33 %.
        gains = ((10.0, 1.0), (20.0, 3.0), (40.0, 4.0), (80.0, 8.0))
        assert left_out_error(swept(gains).fits, 1) == pytest.approx(100.0 / 3)
        found = expect(swept(gains), 15.0, 2.0)
        assert found.components["across_frequency"] == pytest.approx(100.0 / 3, abs=1e-3)
        assert found.uncertainty_pct == pytest.approx(1.96 * 100.0 / 3, abs=0.01)
        assert "leaving each out" in found.notes[0]

    def test_two_frequencies_use_their_difference(self):
        found = expect(swept(((10.0, 1.0), (20.0, 2.0))), 14.0, 1.0)
        # 200 * |1 - 2| / 3 = 66.7 %.
        assert found.components["across_frequency"] == pytest.approx(66.667, abs=1e-3)

    def test_beyond_the_calibrated_frequencies_it_extrapolates_and_warns(self):
        found = expect(swept(), 100.0, 4.0)
        assert found.basis == "extrapolated" and found.from_frequencies_hz == [80.0]
        assert found.amplitude_pct == pytest.approx(5.0)
        assert found.components["across_frequency"] == pytest.approx(66.667, abs=1e-3)
        assert any("outside the calibrated 10 Hz to 80 Hz" in item for item in found.warnings)

    def test_one_frequency_cannot_be_extrapolated(self):
        with pytest.raises(CalibrationRangeError, match="only 10 Hz"):
            expect(repeated(), 20.0, 1.0)
        with pytest.raises(CalibrationRangeError, match="no frequency"):
            expect(Calibration(), 20.0, 1.0)

    def test_a_high_deviation_and_mains_are_warnings_not_refusals(self):
        found = expect(swept(((48.0, 1.0), (52.0, 3.0))), 50.0, 1.0,
                       max_uncertainty_pct=10.0, mains_hz=50.0)
        assert found.amplitude_pct is not None
        assert any("above the bench's max_uncertainty_pct of 10" in item
                   for item in found.warnings)
        assert any("mains" in item for item in found.warnings)

    def test_no_velocity_lists_each_setting(self):
        found = expect(swept(), 20.0, amp_max_pct=70.0)
        assert found.amplitude_pct is None
        assert [row["amplitude_pct"] for row in found.table] == [20, 40, 60, 70]
        assert found.table[-1]["velocity_mm_s"] == pytest.approx(14.0)
        assert not found.table[-1]["measured_range"]
        assert found.max_velocity_mm_s == pytest.approx(14.0)

    def test_a_row_beyond_the_settings_measured_carries_its_extrapolation(self):
        found = expect(repeated(), 10.0, amp_max_pct=80.0)
        inside, beyond = found.table[-2], found.table[-1]
        # In proportion 4.0 mm/s at 80 %; the last slope (0.04 mm/s per %) gives 3.8.
        assert beyond["amplitude_pct"] == 80 and not beyond["measured_range"]
        assert beyond["velocity_extrapolation_pct"] == pytest.approx(5.0)
        assert inside["velocity_extrapolation_pct"] == 0
        assert beyond["uncertainty_pct"] > inside["uncertainty_pct"] == found.uncertainty_pct
        assert forward_term([(20.0, 1.0), (40.0, 2.0)], 30.0) == 0.0

    def test_every_expectation_says_what_its_deviation_leaves_out(self):
        assert REPRODUCIBILITY_NOTE in expect(repeated(), 10.0, 2.0).notes
        assert REPRODUCIBILITY_NOTE in expect(swept(), 30.0, 3.0).notes
        assert "excludes the reproducibility between calibrations" in REPRODUCIBILITY_NOTE

    def test_the_over_ceiling_warning_gives_the_scatter(self):
        found = expect(scattered(), 20.0, 2.0, max_uncertainty_pct=10.0)
        assert any("pass-to-pass scatter" in item and "at 20 Hz" in item
                   for item in found.warnings)

    def test_an_unrepeatable_frequency_does_not_predict_its_neighbours(self):
        calibration = scattered()
        fits = calibration.fits
        assert fits[1].uncertainty_pct > 10.0 >= fits[2].uncertainty_pct
        # 40 Hz predicted from 20 and 80 Hz is far off (20 Hz scatters); from
        # 10 and 80 Hz, passing over 20 Hz, it is exact on the power law.
        assert left_out_error(fits, 2) > 10.0
        assert left_out_error(fits, 2, 10.0) == pytest.approx(0.0, abs=1e-6)
        assert predictors(fits, 2, 10.0)[0].frequency_hz == 10.0
        wide = expect(calibration, 60.0, 6.0)
        narrow = expect(calibration, 60.0, 6.0, max_uncertainty_pct=10.0)
        assert narrow.components["across_frequency"] < wide.components["across_frequency"]
        assert "not predicting from 20 Hz" in narrow.notes[0]
        assert "from their neighbours" in narrow.notes[0]


    def test_the_tone_frequency_deviation(self):
        found = expect(swept(), 20.0, 4.0)
        assert found.tone_frequency_deviation["measured"]
        assert found.tone_frequency_deviation["mean_pct"] == pytest.approx(0.1)
        assert "sample-clock" in found.tone_frequency_deviation["note"]
        assert not expect(repeated(), 10.0, 2.0).tone_frequency_deviation["measured"]

    def test_the_degrees_of_freedom_follow_the_fit(self):
        fit = repeated().fit(10.0)
        found = expect(repeated(), 10.0, 3.5)
        assert fit.degrees_of_freedom < found.degrees_of_freedom
        assert found.coverage_factor <= round(fit.coverage_factor, 3)

    def test_says_what_it_was_calibrated_against(self):
        calibration = swept()
        calibration.reference = {"id": "ACK rd id = 0x5C314E", "traceable": False}
        found = expect(calibration, 30.0, 3.0)
        assert found.calibrated_against == "5C314E" and found.traceable is False


class TestBrackets:
    """An unrepeatable calibrated frequency is not a bracket outside its own band."""

    def test_an_unrepeatable_frequency_is_not_a_bracket_outside_its_band(self):
        calibration = scattered()
        fits = calibration.fits
        # 30 Hz is more than 2 Hz from 20 Hz: interpolated across it, from 10 and 40 Hz,
        # exact on the power law.
        assert brackets(fits, 30.0, 10.0) == (0, 2)
        found = expect(calibration, 30.0, 6.0, max_uncertainty_pct=10.0)
        assert found.from_frequencies_hz == [10.0, 40.0]
        assert found.amplitude_pct == pytest.approx(20.0, abs=0.01)
        assert "across 20 Hz" in found.notes[0]
        # Without the threshold, 20 Hz is a bracket as before.
        assert expect(calibration, 30.0, 6.0).from_frequencies_hz == [20.0, 40.0]

    @pytest.mark.parametrize("frequency, sources", [(21.5, [20.0, 40.0]), (18.0, [10.0, 20.0]),
                                                    (22.5, [10.0, 40.0])])
    def test_within_its_own_band_the_unrepeatable_frequency_is_used(self, frequency, sources):
        found = expect(scattered(), frequency, 4.0, max_uncertainty_pct=10.0)
        assert found.from_frequencies_hz == sources


def scattered() -> Calibration:
    """Two passes at 10, 20, 40, 80 and 160 Hz, gain = f / 10 (a power law); 20 Hz
    scatters by +-40 % between passes and its mean is 1.5 times the law."""
    calibration = Calibration(created="2026-12-09T12:00:00Z", repeats=2)
    for frequency in (10.0, 20.0, 40.0, 80.0, 160.0):
        gain = frequency / 10.0
        for repeat in (1, 2):
            spread = (1.5 + (0.6 if repeat == 1 else -0.6)) if frequency == 20.0 else (
                1.0 + (0.001 if repeat == 1 else -0.001))
            for amplitude in (20, 40, 60):
                calibration.add(CalibrationPoint(frequency, amplitude,
                                                 gain * amplitude / 10.0 * spread,
                                                 repeat=repeat))
    return calibration


class TestCurves:
    def test_forward_in_proportion_beyond_the_ends(self):
        curve = [(20.0, 1.0), (40.0, 3.0)]
        assert forward(curve, 30.0) == pytest.approx(2.0)
        assert forward(curve, 10.0) == pytest.approx(0.5)
        assert forward(curve, 80.0) == pytest.approx(6.0)

    def test_inverse_with_no_positive_slope_has_no_extrapolation_term(self):
        assert inverse([(20.0, 1.0), (40.0, 1.0)], 2.0) == (pytest.approx(80.0), None)

    def test_inverse_of_nothing_is_refused(self):
        with pytest.raises(CalibrationRangeError, match="no velocity above 0"):
            inverse([(20.0, 0.0), (40.0, 0.0)], 1.0)


NOW = datetime.datetime(2026, 12, 10, 12, 0, tzinfo=datetime.timezone.utc)


class TestValidity:
    def made(self) -> Calibration:
        calibration = repeated()
        calibration.generator = {"serial": "AB", "channel": 2}
        calibration.shaker = {"id": "exciter-1"}
        return calibration

    def test_valid(self):
        assert not self.made().problems(channel=2, measure="tone", max_age_days=90,
                                        board_serial="AB", shaker_id="exciter-1", now=NOW)
        assert self.made().age_days(NOW) == pytest.approx(1.0)

    @pytest.mark.parametrize("arguments, message", [
        ({"channel": 1}, "channel 2, not 1"),
        ({"board_serial": "CD"}, "generator AB, not CD"),
        ({"shaker_id": "exciter-2"}, "shaker 'exciter-1'"),
        ({"measure": "band"}, "measured the tone"),
        ({"max_age_days": 0.5}, "1 days old"),
    ])
    def test_invalid(self, arguments, message):
        options = {"channel": 2, "measure": "tone", "max_age_days": 90.0,
                   "board_serial": "AB", "shaker_id": "exciter-1", "now": NOW}
        options.update(arguments)
        problems = self.made().problems(**options)
        assert len(problems) == 1 and message in problems[0], problems

    def test_no_age_limit(self):
        assert not self.made().problems(channel=2, measure="tone", max_age_days=0,
                                        now=NOW + datetime.timedelta(days=9999))

    def test_an_unknown_serial_is_not_a_problem_but_a_warning(self):
        assert not self.made().problems(channel=2, measure="tone", max_age_days=90, now=NOW)
        assert not self.made().warnings("AB")
        assert "cannot be matched" in self.made().warnings("")[0]
        calibration = self.made()
        calibration.generator = {"channel": 2}
        assert "cannot be matched" in calibration.warnings("AB")[0]

    def test_a_calibration_naming_no_exciter_is_refused(self):
        calibration = self.made()
        calibration.shaker = {}
        problems = calibration.problems(channel=2, measure="tone", max_age_days=90,
                                        shaker_id="exciter-1", now=NOW)
        assert len(problems) == 1 and "names no exciter" in problems[0]

    def test_a_calibration_from_the_future_is_refused(self):
        problems = self.made().problems(channel=2, measure="tone", max_age_days=90,
                                        now=NOW - datetime.timedelta(days=2))
        assert len(problems) == 1 and "in the future" in problems[0]
        assert not self.made().problems(channel=2, measure="tone", max_age_days=90,
                                        now=NOW - datetime.timedelta(days=1, minutes=2))

    @pytest.mark.parametrize("calibration, message", [
        (Calibration(created="2026-12-09T12:00:00Z"), "no points"),
        (Calibration(points=[CalibrationPoint(10, 20, 1.0)], created="2026-12-09T12:00:00Z"),
         "fewer than two settings"),
        (Calibration(points=[CalibrationPoint(10, 20, 1.0), CalibrationPoint(10, 40, 2.0)],
                     created="yesterday"), "cannot be read"),
    ])
    def test_incomplete(self, calibration, message):
        problems = calibration.problems(channel=2, measure="tone", max_age_days=90, now=NOW)
        assert any(message in problem for problem in problems), problems
