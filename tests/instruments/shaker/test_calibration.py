"""The shaker calibration: estimates, the file, and refusals.

Traces to: SHAKER-FR-008, SHAKER-FR-009, SWE4-UT-SHAKERCAL.
"""

from __future__ import annotations

import json

import pytest

from benchtools.core.errors import ConfigurationError
from benchtools.instruments.shaker import Calibration, CalibrationPoint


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
        assert data["format"] == "etb-shaker-calibration" and data["version"] == 1
        assert data["created"] and len(data["points"]) == 5
        loaded = Calibration.load(path)
        assert loaded.source == path and loaded.reference == {"kind": "simulated"}
        assert loaded.amplitude_for(10.0, 2.1) == pytest.approx(30.0)

    @pytest.mark.parametrize("data, message", [
        ({"format": "other"}, "not a shaker calibration"),
        ({"format": "etb-shaker-calibration", "version": 2}, "version 2"),
        ({"format": "etb-shaker-calibration", "version": 1,
          "points": [{"frequency_hz": "x"}]}, "not numbers"),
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
