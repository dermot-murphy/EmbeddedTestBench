"""``benchtools shaker``, the bench driver and the example specification.

Traces to: SHAKER-FR-011, SHAKER-FR-012, SHAKER-FR-013, SWE4-UT-SHAKERCLI.
"""

from __future__ import annotations

import json
import pathlib

import pytest

from benchtools.instruments.shaker import Shaker, cli
from benchtools.runner.bench import BenchConfig, registered_drivers

ROOT = pathlib.Path(__file__).resolve().parents[3]


#: Settings close enough for the simulated exciter's uncertainty to be within
#: the default max_uncertainty_pct of 10 %.
GRID = ("20", "30", "40", "50", "60", "70", "80")


def run(capsys, *argv):
    """The exit status and the JSON printed."""
    status = cli.main(list(argv))
    out = capsys.readouterr().out
    return status, (json.loads(out) if out.strip() else None)


class TestCommandLine:
    def test_info(self, capsys):
        status, payload = run(capsys, "info")
        assert status == 0 and "Shaker" in payload["identity"]
        assert payload["limits"]["amp_max_pct"] == 50.0

    def test_regulate_and_hold(self, capsys, tmp_path):
        out = str(tmp_path / "result.json")
        status, payload = run(capsys, "--amp-max", "80", "--json", out, "regulate", "10", "5",
                              "--hold", "0.01")
        assert status == 0 and payload["regulation"]["reached"]
        assert payload["hold"]["held"]
        with open(out, encoding="utf-8") as handle:
            assert json.load(handle)["regulation"]["reached"]

    def test_measure(self, capsys):
        status, payload = run(capsys, "measure", "20", "30")
        assert status == 0 and payload["velocity_rms_mm_s"] > 1.0

    def test_calibrate_and_save(self, capsys, tmp_path):
        path = str(tmp_path / "cal.json")
        status, payload = run(capsys, "--shaker-id", "x1", "calibrate", "-f", "10", "-a", "20",
                              "40", "--save", path, "--repeats", "1")
        assert status == 0 and len(payload["points"]) == 2
        status, payload = run(capsys, "--amp-max", "80", "--calibration", path,
                              "regulate", "10", "4")
        assert status == 0 and payload["regulation"]["started_from"] == "calibration"

    def test_calibrate_then_set_in_the_use_mode(self, capsys, tmp_path):
        path = str(tmp_path / "cal.json")
        status, _ = run(capsys, "--amp-max", "80", "--shaker-id", "x1", "--mass", "40",
                        "calibrate", "-f", "10", "-a", *GRID, "--save", path)
        assert status == 0
        use = ("--amp-max", "80", "--mode", "use", "--calibration", path, "--shaker-id", "x1")
        status, payload = run(capsys, *use, "status")
        assert status == 0 and payload["valid"] and payload["frequencies_hz"] == [10.0]
        status, payload = run(capsys, *use, "--mass", "41", "set", "10", "5", "--verify")
        assert status == 0 and payload["mode"] == "use" and payload["checked_by"] == "check"
        assert payload["calibration"]["sha256"]
        assert not any("mass" in warning for warning in payload["warnings"])
        assert payload["calibrated_against"] == "simulated" and payload["traceable"] is False
        assert abs(payload["error_pct"]) < 10.0

    def test_set_beyond_what_the_bench_reaches_is_an_error(self, capsys, tmp_path):
        path = str(tmp_path / "cal.json")
        run(capsys, "--amp-max", "80", "--shaker-id", "x1", "calibrate", "-f", "10", "-a",
            "20", "40", "--save", path)
        capsys.readouterr()
        status = cli.main(["--amp-max", "80", "--mode", "use", "--calibration", path,
                           "--shaker-id", "x1", "set", "10", "100"])
        assert status == 1 and "amp_max_pct" in capsys.readouterr().err

    def test_set_with_no_calibration_is_an_error(self, capsys):
        status = cli.main(["--mode", "use", "--shaker-id", "x1", "set", "10", "1"])
        assert status == 1 and "no valid shaker calibration" in capsys.readouterr().err

    def test_the_uncertainty_limit_and_mains(self, capsys, tmp_path):
        path = str(tmp_path / "cal.json")
        run(capsys, "--amp-max", "80", "--shaker-id", "x1", "calibrate", "-f", "10", "50",
            "-a", *GRID, "--save", path)
        use = ["--amp-max", "80", "--mode", "use", "--calibration", path, "--shaker-id", "x1"]
        capsys.readouterr()
        status, payload = run(capsys, *use, "--max-uncertainty", "0.01", "set", "10", "3")
        assert status == 0 and any("max_uncertainty_pct" in item
                                   for item in payload["warnings"])
        status, payload = run(capsys, *use, "set", "50", "2")
        assert status == 0 and any("mains" in item for item in payload["warnings"])
        status, payload = run(capsys, *use, "--mains", "0", "set", "50", "2")
        assert status == 0 and not any("mains" in item for item in payload["warnings"])

    def test_expect(self, capsys, tmp_path):
        path = str(tmp_path / "cal.json")
        run(capsys, "--amp-max", "80", "--shaker-id", "x1", "--mounting", "magnet",
            "calibrate", "-f", "10", "50", "-a", *GRID, "--save", path)
        use = ["--amp-max", "80", "--mode", "use", "--calibration", path, "--shaker-id", "x1"]
        status, payload = run(capsys, *use, "expect", "20", "2")
        assert status == 0 and payload["basis"] == "interpolated"
        assert payload["amplitude_pct"] > 0 and payload["uncertainty_pct"] > 0
        assert payload["coverage_probability"] == 0.95 and payload["coverage_factor"] > 1.9
        assert payload["calibration"]["mounting"] == "magnet"
        assert payload["tone_frequency_deviation"]["measured"]
        assert any("excludes the reproducibility" in note for note in payload["notes"])
        status, payload = run(capsys, *use, "expect", "10")
        assert status == 0 and payload["amplitude_pct"] is None
        assert [row["amplitude_pct"] for row in payload["table"]][-1] == 80

    def test_the_use_mode_needs_the_exciter_named(self, capsys):
        status = cli.main(["--mode", "use", "status"])
        assert status == 1 and "shaker_id" in capsys.readouterr().err

    def test_calibrating_needs_the_exciter_named(self, capsys):
        status = cli.main(["calibrate", "-f", "10", "-a", "20", "40"])
        assert status == 1 and "shaker_id" in capsys.readouterr().err

    def test_on_and_off(self, capsys):
        status, payload = run(capsys, "on", "10", "20")
        assert status == 0 and payload["on"] is True
        status, payload = run(capsys, "off")
        assert status == 0 and payload["on"] is False

    def test_a_setting_beyond_the_limit_is_an_error(self, capsys):
        assert cli.main(["on", "10", "60"]) == 1
        assert "outside" in capsys.readouterr().err

    def test_a_bad_reference_option(self, capsys):
        assert cli.main(["--reference", "plugin", "info"]) == 2
        assert "key=value" in capsys.readouterr().err

    def test_a_reference_plugin_not_loaded(self, capsys):
        assert cli.main(["-r", "COM_NONE", "--reference", "plugin=absent", "info"]) == 1
        assert "could not connect" in capsys.readouterr().err

    def test_reference_options_are_typed(self):
        options = cli._options(["plugin=kepler", "address=E4:69", "scan_s=20.5",  # pylint: disable=protected-access
                                "count=3"])
        assert options == {"plugin": "kepler", "address": "E4:69", "scan_s": 20.5, "count": 3}


class TestBench:
    def test_registered(self):
        assert "shaker" in registered_drivers()
        config = BenchConfig.from_mapping({"instruments": {"shaker": {
            "driver": "shaker", "resource": "sim://",
            "options": {"amp_max_pct": 60, "freq_range_hz": [10, 100]}}}})
        from benchtools.runner.bench import Bench  # pylint: disable=import-outside-toplevel
        with Bench(config) as bench:
            shaker = bench.get("shaker")
            assert isinstance(shaker, Shaker) and shaker.limits["amp_max_pct"] == 60
            assert shaker.event_source == "SHAKER"

    def test_the_example_specification_passes_on_the_simulated_bench(self):
        pytest.importorskip("yaml", reason="pyyaml is not installed (it is an optional extra)")
        # pylint: disable=import-outside-toplevel
        from benchtools.runner.bench import Bench, load_bench
        from benchtools.runner.results import Status
        from benchtools.runner.runner import BenchRunner
        from benchtools.runner.spec import load_spec

        spec = load_spec(str(ROOT / "specs" / "shaker.yaml"))
        assert spec.warning
        bench = Bench(load_bench(str(ROOT / "benches" / "simulated_bench.yaml")))
        try:
            record = BenchRunner(bench).run(spec)
            assert bench.get("shaker").state["on"] is False
        finally:
            bench.close()
        assert [case.status for case in record.cases] == [Status.PASS] * 3
