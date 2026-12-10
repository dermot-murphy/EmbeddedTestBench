"""Tests for scripts/kepler_reference.py, the Kepler reference run (#239).

The run needs innovateuk-sensor, which is private and not in CI, so a small
git repository stands in for the clone: one command document and one
specification, written for the simulated sensor 5C1712. One test makes the
whole run on the simulated bench with real ``benchtools`` children; the
others replace the children with a function, to show what runs when, and
what is refused before anything runs.

Traces to: ETB-SUP8-001 §5.6 (RR11), ETB-SYS5-001 QS-20, SWE4-UT-KEPREF.
"""

from __future__ import annotations

import importlib.util
import json
import pathlib
import shutil
import subprocess
import time

import pytest

from benchtools.instruments.jlink.image import write_intel_hex
from benchtools.runner.cli import main as run_main

yaml = pytest.importorskip("yaml", reason="pyyaml is not installed (it is an optional extra)")

ROOT = pathlib.Path(__file__).resolve().parents[1]
BENCH = ROOT / "benches" / "simulated_bench.yaml"
SENSOR = ["--sensor-id", "5C1712", "--sensor-address", "D1:8D:3B:4C:19:96"]


def load_script():
    spec = importlib.util.spec_from_file_location(
        "kepler_reference_script", ROOT / "scripts" / "kepler_reference.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


kr = load_script()

DOCUMENT = """# A stand-in Kepler command document

| Variable | Default | Note |
|---|---|---|
| SENSOR_ID |  | Required |

## Identity

| Step | Command | Expected response | Timeout (ms) | Frames | Save | Note |
|---|---|---|---|---|---|---|
| S-1 | connect ${SENSOR_ID} |  | 30000 |  |  |  |
| S-2 | RD ID | /^ACK RD ID = 0x${SENSOR_ID}$/ | 5000 |  |  |  |
| S-3 | disconnect |  |  |  |  |  |
"""

SPEC = """name: A stand-in Kepler specification
requirements: [SR-1]
parameters:
  sensor_address: "D1:8D:3B:4C:19:96"
instruments:
  dongle: ble-dongle
setup:
  - do: dongle.scan
    with: {duration: 5.0}
  - do: dongle.select
    with: {sensor: {param: sensor_address}}
tests:
  - name: The sensor answers RD ID
    requirement: SR-1
    steps:
      - do: dongle.open_link
      - do: dongle.command
        with: {request: RD ID, timeout: 5.0}
        expect:
          - {name: rd_id, measure: value, equals: "0x5C1712"}
      - do: dongle.close_link
teardown:
  - do: dongle.close_link
"""


def git(repository, *arguments):
    """Run git; tried three times, because on Windows a fresh repository's
    files can be held for a moment by another process (git exited 128 on
    ``add`` twice in about 50 runs, and never again on retry)."""
    for attempt in range(3):
        completed = subprocess.run(["git", "-C", str(repository)] + list(arguments),
                                   check=False, capture_output=True, text=True)
        if completed.returncode == 0:
            return completed.stdout.strip()
        time.sleep(0.5 * (attempt + 1))
    raise AssertionError("git %s: exit %d: %s"
                         % (" ".join(arguments), completed.returncode, completed.stderr))


@pytest.fixture
def clone(tmp_path):
    """A git repository standing in for innovateuk-sensor at its pinned ref."""
    if shutil.which("git") is None:
        pytest.skip("git is not installed")
    repository = tmp_path / "kepler"
    (repository / "bench").mkdir(parents=True)
    (repository / "bench" / "session.md").write_text(DOCUMENT, encoding="utf-8")
    (repository / "bench" / "ble_only.yaml").write_text(SPEC, encoding="utf-8")
    git(repository.parent, "init", "-q", str(repository))
    git(repository, "add", ".")
    git(repository, "-c", "user.name=t", "-c", "user.email=t@t", "commit", "-q", "-m", "tests")
    git(repository, "tag", "V99.00.0000")
    return repository


@pytest.fixture
def firmware(tmp_path):
    """A small Intel HEX image: a few bytes in the application area."""
    path = tmp_path / "images" / "reference.hex"
    path.parent.mkdir()
    path.write_text(write_intel_hex(0x00070000, bytes(range(16))), encoding="ascii")
    return path


@pytest.fixture
def run_file(tmp_path, clone, firmware):
    data = {
        "firmware": {"name": "a test image", "path": str(firmware),
                     "sha256": kr.file_sha256(firmware),
                     # What the simulated sensor reports: the simulated flash
                     # does not change it.
                     "version": "V11.00.0000-95-gc051f3665"},
        "kepler": {"repository": "test/kepler", "ref": "V99.00.0000",
                   "commit": git(clone, "rev-parse", "HEAD"), "unit": "5C1712",
                   "subset": [{"kind": "document", "path": "bench/session.md", "reason": "r"},
                              {"kind": "spec", "path": "bench/ble_only.yaml", "reason": "r"}]},
    }
    path = tmp_path / "run.yaml"
    path.write_text(yaml.safe_dump(data), encoding="utf-8")
    return path


def arguments(tmp_path, run_file, clone, *extra):
    return (["--bench", str(BENCH), "--kepler", str(clone), "--run-file", str(run_file),
             "--results", str(tmp_path / "results")] + SENSOR + list(extra))


def the_summary(tmp_path):
    (folder,) = list((tmp_path / "results").iterdir())
    return json.loads((folder / "summary.json").read_text(encoding="utf-8")), folder


class TestTheIdWordIsReportedInHex:  # pylint: disable=too-few-public-methods
    """The owner's instruction of 2026-12-10 on #239: an ID is shown in hex in
    every document. The first reference run's report showed the kept ID word
    as 2.3335e+09."""

    @pytest.mark.parametrize("spec, name", [
        ("specs/qualification/kepler_reference.yaml", "sensor_id_word_kept"),
        ("specs/qualification/qs01b_debug.yaml", "identity_kept"),
    ])
    def test_the_expectation_has_a_hex_format(self, spec, name):
        data = yaml.safe_load((ROOT / spec).read_text(encoding="utf-8"))
        found = [expectation
                 for test in data["tests"] for step in test.get("steps", [])
                 for expectation in step.get("expect", [])
                 if expectation.get("name") == name]
        assert found and all(e.get("format") == "0x{:08X}" for e in found)


class TestOnTheSimulatedBench:
    def test_the_first_specification_passes_on_its_own(self, tmp_path, monkeypatch):
        monkeypatch.chdir(tmp_path)
        assert run_main([str(kr.BEFORE_SPEC), "--bench", str(BENCH)]) == 0
        folder = tmp_path / "results" / "kepler_reference_backup"
        assert list(folder.glob("*/" + kr.BACKUP_MANIFEST))

    def test_another_sensor_at_the_address_stops_it_before_the_backup(self, tmp_path,
                                                                      monkeypatch):
        """R1-1 (b): RD ID is checked in setup, so a mismatch is an ERROR that
        stops the run before any test: no backup, no flash."""
        copy = kr.spec_copy(kr.BEFORE_SPEC, tmp_path / "spec" / "copy.yaml", {
            "rd_id": "0x5C168B",
            "firmware": str(kr.BEFORE_SPEC.parent / "kepler_reference_simulated.hex")})
        monkeypatch.chdir(tmp_path)
        assert run_main([str(copy), "--bench", str(BENCH), "--stop-on-error",
                         "--json", "result.json"]) == 1
        record = json.loads((tmp_path / "result.json").read_text(encoding="utf-8"))
        assert "RD ID" in json.dumps(record) or record.get("setup_error")
        assert not (tmp_path / "results" / "kepler_reference_backup").exists()

    def test_the_whole_run_passes_and_leaves_the_clone_as_it_was(self, tmp_path, run_file,
                                                                 clone, firmware):
        code = kr.main(arguments(tmp_path, run_file, clone))
        summary, folder = the_summary(tmp_path)
        assert code == 0, json.dumps(summary["steps"], indent=1)
        assert [step["result"] for step in summary["steps"]] == ["PASS"] * 4
        assert summary["simulated"] is True
        assert summary["probe"]["id"] == kr.SIMULATED_PROBE_ID
        assert summary["firmware"]["sha256"] == kr.file_sha256(firmware)
        assert summary["kepler"]["commit"] == git(clone, "rev-parse", "HEAD")
        assert summary["kepler"]["ref"] == "V99.00.0000"
        assert summary["benchtools"]["version"]
        assert summary["plugin"]["name"] == "kepler" and summary["plugin"]["path"]
        assert set(summary["restore_check"]) >= {"version_as_before", "sha_as_before",
                                                 "id_as_before", "config_as_before"}
        assert all(check["result"] == "PASS" for check in summary["restore_check"].values())
        # Outputs go to the run's folder, never into the clone.
        assert git(clone, "status", "--porcelain", "--untracked-files=all") == ""
        assert (folder / "summary.md").is_file()
        assert (folder / "2_kepler_01_session" / "report.md").is_file()


def fake(results, interrupt_at=None, fail_with=None):
    """A stand-in for the children: each step's result by its folder's
    prefix, the probe read answering ``probe_hex`` (the simulator's word by
    default), the first step writing a backup unless told not to. Records
    each call as ``(folder name, command)``."""
    calls = []

    def runner(command, folder):
        calls.append((folder.name, list(command)))
        folder.mkdir(parents=True, exist_ok=True)
        if folder.name == "0_probe":
            if "read" in command:
                (folder / "probe_id.json").write_text(json.dumps(
                    {"hex": results.get("probe_hex", "000a1b2c")}), encoding="utf-8")
            return 0
        if interrupt_at and folder.name.startswith(interrupt_at):
            raise KeyboardInterrupt
        if fail_with and folder.name.startswith(fail_with[0]):
            raise fail_with[1]
        if folder.name == "1_before":
            if results.get("backup", True):
                backup = folder / "backup" / "20261209T000000Z"
                backup.mkdir(parents=True)
                (backup / kr.BACKUP_MANIFEST).write_text("{}", encoding="utf-8")
            record = {"benchtools": "9.99.9999", "benchtools_ref": "abc", "simulated": True,
                      "plugins": [{"name": "kepler", "path": "p", "ref": "def", "dirty": False}],
                      "cases": [{"steps": [{"measurements": [
                          {"name": name, "value": "%s-value" % name, "limit": "", "status": "PASS"}
                          for name in kr.BEFORE_REPLIES]}]}]}
            (folder / "result.json").write_text(json.dumps(record), encoding="utf-8")
        for prefix, code in results.items():
            if prefix not in ("backup", "probe_hex") and folder.name.startswith(prefix):
                return code
        return 0

    runner.calls = calls
    return runner


def names(runner):
    return [name for name, _ in runner.calls if name != "0_probe"]


class TestOrder:
    def test_every_step_in_order(self, tmp_path, run_file, clone):
        runner = fake({})
        assert kr.main(arguments(tmp_path, run_file, clone), runner) == 0
        assert names(runner) == ["1_before", "2_kepler_01_session", "2_kepler_02_ble_only",
                                 "3_restore"]
        summary, _ = the_summary(tmp_path)
        assert summary["benchtools"] == {"version": "9.99.9999", "commit": "abc",
                                         "dirty": False}
        assert summary["plugin"]["ref"] == "def"

    def test_the_first_step_stops_on_error_and_the_bench_file_is_passed(self, tmp_path,
                                                                        run_file, clone):
        runner = fake({})
        kr.main(arguments(tmp_path, run_file, clone), runner)
        first = dict(runner.calls)["1_before"]
        assert "--stop-on-error" in first and str(BENCH) in first
        assert "--acknowledge" not in first

    def test_acknowledge_is_passed_only_when_given(self, tmp_path, run_file, clone):
        runner = fake({})
        kr.main(arguments(tmp_path, run_file, clone, "--acknowledge"), runner)
        runs = [command for _, command in runner.calls if "run" in command]
        assert runs and all("--acknowledge" in command for command in runs)

    def test_a_document_runs_through_ble_script_with_the_sensor(self, tmp_path, run_file, clone):
        runner = fake({})
        kr.main(arguments(tmp_path, run_file, clone), runner)
        document = dict(runner.calls)["2_kepler_01_session"]
        assert document[document.index("--resource") + 1] == "sim://"
        assert "script" in document and "SENSOR_ID=5C1712" in document
        assert str(clone / "bench" / "session.md") in document

    def test_no_backup_means_no_subset_and_no_restore(self, tmp_path, run_file, clone):
        runner = fake({"backup": False, "1_before": 1})
        assert kr.main(arguments(tmp_path, run_file, clone), runner) == 1
        assert names(runner) == ["1_before"]
        summary, _ = the_summary(tmp_path)
        assert summary["steps"][-1]["result"].startswith("NOT RUN: no backup")

    def test_a_backup_then_a_failure_restores_without_the_subset(self, tmp_path, run_file, clone):
        runner = fake({"1_before": 1})
        assert kr.main(arguments(tmp_path, run_file, clone), runner) == 1
        assert names(runner) == ["1_before", "3_restore"]

    def test_a_failed_item_does_not_stop_the_next_or_the_restore(self, tmp_path, run_file, clone):
        runner = fake({"2_kepler_01": 1})
        assert kr.main(arguments(tmp_path, run_file, clone), runner) == 1
        assert names(runner)[-2:] == ["2_kepler_02_ble_only", "3_restore"]
        summary, _ = the_summary(tmp_path)
        assert [step["result"] for step in summary["steps"]] == ["PASS", "FAIL", "PASS", "PASS"]

    def test_an_interruption_still_restores(self, tmp_path, run_file, clone):
        runner = fake({}, interrupt_at="2_kepler_01")
        assert kr.main(arguments(tmp_path, run_file, clone), runner) == 1
        assert names(runner)[-1] == "3_restore"
        summary, _ = the_summary(tmp_path)
        assert "INTERRUPTED" in [step["result"] for step in summary["steps"]]

    def test_an_error_in_the_script_still_restores_and_writes_the_summary(
            self, tmp_path, run_file, clone):
        """R1-2."""
        runner = fake({}, fail_with=("2_kepler_01", RuntimeError("a fault")))
        assert kr.main(arguments(tmp_path, run_file, clone), runner) == 1
        assert names(runner)[-1] == "3_restore"
        summary, _ = the_summary(tmp_path)
        assert "ERROR: RuntimeError: a fault" in [step["result"] for step in summary["steps"]]
        assert summary["result"] == "FAIL"

    def test_an_error_in_the_restore_is_recorded(self, tmp_path, run_file, clone):
        runner = fake({}, fail_with=("3_restore", OSError("gone")))
        assert kr.main(arguments(tmp_path, run_file, clone), runner) == 1
        summary, _ = the_summary(tmp_path)
        assert summary["steps"][-1]["result"] == "ERROR: OSError: gone"

    def test_a_failed_restore_fails_the_run(self, tmp_path, run_file, clone):
        assert kr.main(arguments(tmp_path, run_file, clone), fake({"3_restore": 1})) == 1


class TestTheProbe:
    """R1-1 (a): the probe's UICR ID is read before anything else is done."""

    def test_the_id_in_the_uicr_word(self):
        assert kr.probe_id("005c168b") == "5C168B"   # the word 0x8B165C00
        assert kr.probe_id("000a1b2c") == "0A1B2C"
        assert kr.probe_id("ffffffff") is None
        assert kr.probe_id("005c16") is None

    def test_the_simulated_id_is_the_simulators(self):
        from benchtools.instruments.jlink import simfirmware  # pylint: disable=import-outside-toplevel
        assert kr.SIMULATED_PROBE_ID == "%06X" % simfirmware.SIMULATED_DEVICE_ID

    def test_it_is_read_then_left_running(self, tmp_path, run_file, clone):
        runner = fake({})
        kr.main(arguments(tmp_path, run_file, clone), runner)
        read, reset = [command for name, command in runner.calls if name == "0_probe"]
        assert read[-3:] == ["read", "0x10001080", "4"] and reset[-2:] == ["reset", "--run"]
        assert runner.calls[2][0] == "1_before"

    def hardware_bench(self, tmp_path):
        data = yaml.safe_load(BENCH.read_text(encoding="utf-8"))
        data["instruments"]["probe"]["resource"] = "jlink://"
        data["instruments"]["probe"]["options"]["gdb_executable"] = "gdb.exe"
        path = tmp_path / "hardware_bench.yaml"
        path.write_text(yaml.safe_dump(data), encoding="utf-8")
        return path

    def test_on_a_real_probe_the_sensor_named_passes(self, tmp_path, run_file, clone):
        argv = arguments(tmp_path, run_file, clone)
        argv[argv.index("--bench") + 1] = str(self.hardware_bench(tmp_path))
        runner = fake({"probe_hex": "005c1712"})
        assert kr.main(argv, runner) == 0
        read = runner.calls[0][1]
        assert read[read.index("-r") + 1] == "jlink://"
        assert read[read.index("--gdb") + 1] == "gdb.exe"

    @pytest.mark.parametrize("word", ["000a1b2c", "005c168b", "ff5c1712", ""])
    def test_on_a_real_probe_any_other_word_is_refused(self, tmp_path, run_file, clone, word):
        argv = arguments(tmp_path, run_file, clone)
        argv[argv.index("--bench") + 1] = str(self.hardware_bench(tmp_path))
        runner = fake({"probe_hex": word})
        assert kr.main(argv, runner) == 2
        assert names(runner) == []

    def test_on_the_simulator_another_word_is_refused(self, tmp_path, run_file, clone):
        runner = fake({"probe_hex": "005c1712"})
        assert kr.main(arguments(tmp_path, run_file, clone), runner) == 2
        assert names(runner) == []


class TestCopies:
    def test_the_first_copy_carries_the_run_values(self, tmp_path, run_file, clone, firmware):
        kr.main(arguments(tmp_path, run_file, clone), fake({}))
        _, folder = the_summary(tmp_path)
        data = yaml.safe_load((folder / "1_before" / "kepler_reference.yaml").read_text())
        assert data["parameters"]["firmware"] == str(firmware)
        assert data["parameters"]["reference_version"] == "V11.00.0000-95-gc051f3665"
        assert data["parameters"]["rd_id"] == "0x5C1712"
        assert data["plugins"] == [str(ROOT / "plugins" / "kepler")]

    def test_the_restore_copy_carries_the_backup_and_the_replies(self, tmp_path, run_file, clone):
        kr.main(arguments(tmp_path, run_file, clone), fake({}))
        _, folder = the_summary(tmp_path)
        data = yaml.safe_load((folder / "3_restore" / "kepler_reference_restore.yaml").read_text())
        assert data["parameters"]["backup"] == str(
            folder / "1_before" / "backup" / "20261209T000000Z")
        for name in kr.BEFORE_REPLIES:
            assert data["parameters"][name] == "%s-value" % name

    def test_a_parameter_the_specification_lacks_is_refused(self, tmp_path):
        with pytest.raises(ValueError, match="no parameter"):
            kr.spec_copy(kr.BEFORE_SPEC, tmp_path / "copy.yaml", {"nonsense": 1})

    def test_the_copy_keeps_addresses_in_hex_and_the_comments(self, tmp_path):
        """A YAML dump wrote id_address: 268439680 and preserve: - - 268439680
        (#239); addresses are always shown in hex."""
        copy = kr.spec_copy(kr.BEFORE_SPEC, tmp_path / "copy.yaml", {
            "rd_id": "0x5C168B", "firmware": r"U:\images\a b.hex"})
        text = copy.read_text(encoding="utf-8")
        assert "id_address: 0x10001080" in text
        assert "preserve: [[0x10001080, 4]]" in text
        assert "268439680" not in text
        assert "# The Kepler reference run, first half" in text     # comments kept
        data = yaml.safe_load(text)
        assert data["parameters"]["firmware"] == r"U:\images\a b.hex"
        assert data["parameters"]["rd_id"] == "0x5C168B"
        plugin = (kr.BEFORE_SPEC.parent / "../../plugins/kepler").resolve()
        assert data["plugins"] == [str(plugin)]

    @pytest.mark.parametrize("source", [
        "parameters:\n  rd_id: >\n    0x5C1712\nplugins: []\n",       # a block scalar
        "parameters:\n  rd_id: \"0x5C1712\"\nplugins: [../plugins/kepler]\n",  # flow style
    ])
    def test_a_source_it_cannot_rewrite_line_by_line_is_refused(self, tmp_path, source):
        path = tmp_path / "source.yaml"
        path.write_text(source, encoding="utf-8")
        with pytest.raises(ValueError, match="line by line"):
            kr.spec_copy(path, tmp_path / "copy.yaml", {"rd_id": "0x5C168B"})
        assert not (tmp_path / "copy.yaml").exists()

    def test_the_restore_copy_is_made_the_same_way(self, tmp_path):
        copy = kr.spec_copy(kr.RESTORE_SPEC, tmp_path / "restore.yaml",
                            {"before_id": "0x5C168B", "backup": r"C:\a b\c"})
        data = yaml.safe_load(copy.read_text(encoding="utf-8"))
        assert data["parameters"]["before_id"] == "0x5C168B"
        assert data["parameters"]["backup"] == r"C:\a b\c"


class TestRefusals:
    """Each is refused, exit 2, before any child runs."""

    def refused(self, tmp_path, run_file, clone, *extra):
        runner = fake({})
        argv = arguments(tmp_path, run_file, clone)
        for index in range(0, len(extra), 2):
            argv[argv.index(extra[index]) + 1] = extra[index + 1]
        assert kr.main(argv, runner) == 2
        assert not runner.calls

    def test_a_firmware_with_another_sha256(self, tmp_path, run_file, clone, firmware):
        firmware.write_text(firmware.read_text() + "\n", encoding="ascii")
        self.refused(tmp_path, run_file, clone)

    def test_a_missing_firmware(self, tmp_path, run_file, clone, firmware):
        firmware.unlink()
        self.refused(tmp_path, run_file, clone)

    def test_a_clone_at_another_commit(self, tmp_path, run_file, clone):
        (clone / "extra.txt").write_text("x")
        git(clone, "add", ".")
        git(clone, "-c", "user.name=t", "-c", "user.email=t@t", "commit", "-q", "-m", "later")
        self.refused(tmp_path, run_file, clone)

    def test_a_clone_with_a_changed_file(self, tmp_path, run_file, clone):
        (clone / "bench" / "session.md").write_text(DOCUMENT + "\n", encoding="utf-8")
        self.refused(tmp_path, run_file, clone)

    def test_a_subset_file_the_clone_lacks(self, tmp_path, run_file, clone):
        data = yaml.safe_load(run_file.read_text())
        data["kepler"]["subset"].append({"kind": "spec", "path": "bench/absent.yaml"})
        run_file.write_text(yaml.safe_dump(data))
        self.refused(tmp_path, run_file, clone)

    def test_a_commit_that_is_not_a_full_sha(self, tmp_path, run_file, clone):
        """R1-3: a prefix of the right commit is refused too."""
        data = yaml.safe_load(run_file.read_text())
        data["kepler"]["commit"] = data["kepler"]["commit"][:9]
        run_file.write_text(yaml.safe_dump(data))
        self.refused(tmp_path, run_file, clone)

    def test_a_sensor_the_subset_is_not_written_for(self, tmp_path, run_file, clone):
        self.refused(tmp_path, run_file, clone, "--sensor-id", "5C168B")

    def test_an_item_of_no_known_kind(self, tmp_path, run_file, clone):
        data = yaml.safe_load(run_file.read_text())
        data["kepler"]["subset"][0]["kind"] = "script"
        run_file.write_text(yaml.safe_dump(data))
        self.refused(tmp_path, run_file, clone)


class TestTheRunFile:
    def test_the_checked_in_run_file_loads(self):
        run = kr.load_run(kr.RUN_FILE)
        assert run["kepler"]["unit"] == "5C168B"
        assert len(run["kepler"]["commit"]) == 40
        assert len(run["firmware"]["sha256"]) == 64
        assert all(item["kind"] in kr.KINDS and item.get("reason")
                   for item in run["kepler"]["subset"])

    def test_the_markdown_summary_names_what_ran(self, tmp_path, run_file, clone):
        kr.main(arguments(tmp_path, run_file, clone), fake({}))
        _, folder = the_summary(tmp_path)
        text = (folder / "summary.md").read_text(encoding="utf-8")
        for needle in ("Firmware SHA-256", "innovateuk-sensor", "Kepler plugin", "benchtools",
                       "bench/session.md", "bench/ble_only.yaml"):
            assert needle in text
