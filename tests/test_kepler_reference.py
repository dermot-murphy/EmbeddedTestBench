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
    return subprocess.run(["git", "-C", str(repository)] + list(arguments), check=True,
                          capture_output=True, text=True).stdout.strip()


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


class TestOnTheSimulatedBench:
    def test_the_first_specification_passes_on_its_own(self, tmp_path, monkeypatch):
        monkeypatch.chdir(tmp_path)
        assert run_main([str(kr.BEFORE_SPEC), "--bench", str(BENCH)]) == 0
        assert list((tmp_path / "backup").glob("*/" + kr.BACKUP_MANIFEST))

    def test_the_whole_run_passes_and_leaves_the_clone_as_it_was(self, tmp_path, run_file,
                                                                 clone, firmware):
        code = kr.main(arguments(tmp_path, run_file, clone))
        summary, folder = the_summary(tmp_path)
        assert code == 0, json.dumps(summary["steps"], indent=1)
        assert [step["result"] for step in summary["steps"]] == ["PASS"] * 4
        assert summary["simulated"] is True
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


def fake(results, interrupt_at=None):
    """A stand-in for the children: each step's result by its folder's
    prefix, the first step writing a backup unless told not to. Records each
    call as ``(folder name, command)``."""
    calls = []

    def runner(command, folder):
        calls.append((folder.name, list(command)))
        folder.mkdir(parents=True, exist_ok=True)
        if interrupt_at and folder.name.startswith(interrupt_at):
            raise KeyboardInterrupt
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
            if prefix != "backup" and folder.name.startswith(prefix):
                return code
        return 0

    runner.calls = calls
    return runner


def names(runner):
    return [name for name, _ in runner.calls]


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
        first = runner.calls[0][1]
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

    def test_a_failed_restore_fails_the_run(self, tmp_path, run_file, clone):
        assert kr.main(arguments(tmp_path, run_file, clone), fake({"3_restore": 1})) == 1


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
