"""Tests for scripts/campaign.py and the v0.06.0000 hardware campaign (#421).

The campaign file is checked and its run sheets are compared with the
committed ones; the judges are given files whose answer is known; the
refusals are shown before anything is opened (TBD values, the owner's supply
limits, a sensor command for another unit, a missing instrument, an item not
performed); one item is run on the simulated bench end to end, twice, to show
its evidence and the earlier attempt kept. Each new specification of the
campaign is run on the simulated bench and its outcome there pinned.

Traces to: SWE4-UT-CAMPAIGN, ETB-SYS4-001 §5, ETB-SYS5-001 §5, issue #421.
"""

from __future__ import annotations

import argparse
import importlib.util
import json
import pathlib
import re

import pytest

from benchtools.runner.cli import main as run_main
from benchtools.simulated import reset_world
from tests.instruments.nordic_dongle.test_dfu import FIRMWARE, INIT, make_package

yaml = pytest.importorskip("yaml", reason="pyyaml is not installed (it is an optional extra)")

ROOT = pathlib.Path(__file__).resolve().parents[1]
SIMULATED = ROOT / "benches" / "simulated_bench.yaml"
SHEETS = ROOT / "docs" / "aspice" / "qualification" / "v0.06.0000_campaign"


def _load():
    spec = importlib.util.spec_from_file_location("campaign_script",
                                                  ROOT / "scripts" / "campaign.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


campaign = _load()


@pytest.fixture(scope="module")
def file():
    return campaign.load_campaign()


def _options(**given):
    values = {"owner_present": False, "psu_output_approved": False, "simulate": False,
              "acknowledge": False, "param": None, "out": None}
    values.update(given)
    return argparse.Namespace(**values)


class TestTheCampaignFile:
    def test_it_checks_clean(self, file):
        assert campaign.check_campaign(file) == []

    def test_every_case_and_scenario_is_there_once(self, file):
        ids = [item["id"] for item in file["items"]]
        assert len(ids) == len(set(ids))
        assert {"ETB-SIT-%02d" % n for n in range(1, 26)} <= set(ids)
        assert {"QS-01", "QS-01b"} | {"QS-%02d" % n for n in range(2, 21)} <= set(ids)

    def test_qs05_is_not_performed_with_the_owners_reason(self, file):
        item = campaign.items_by_id(file)["QS-05"]
        assert item["not_performed"] == ("no independent engineer available "
                                         "(owner, 2026-12-13)")

    @pytest.mark.parametrize("name", ["ETB-SIT-01", "ETB-SIT-02", "ETB-SIT-15", "QS-04",
                                      "ETB-SIT-23", "QS-13"])
    def test_the_tds3014b_and_serial_items_are_not_performed_with_the_owners_words(
            self, file, name):
        item = campaign.items_by_id(file)[name]
        assert "(owner, 2026-12-13: \"" in item["not_performed"]
        assert not item.get("steps")

    def test_no_step_uses_the_tds3014b_or_a_serial_adapter(self, file):
        for item in file["items"]:
            for step in item.get("steps") or []:
                assert "{scope}" not in str(step) and "{uart}" not in str(step), item["id"]

    def test_the_bench_days_are_five(self, file):
        days = {item["day"] for item in file["items"]} - {0}
        assert days == {1, 2, 3, 4, 5}

    def test_a_flash_is_restored_the_same_day(self, file):
        """The J-Link unit never stays overnight on a test image. QS-20's
        script restores the unit itself."""
        items = file["items"]
        for index, item in enumerate(items):
            if not item.get("destructive") or "kepler_reference.py" in str(item["steps"]):
                continue
            later = [other for other in items[index:] if other["day"] == item["day"]]
            restored = any(other["id"] == "PREP-RESTORE" for other in later) or any(
                "PREP-RESTORE" in str(step.get("pause", "")) for other in later
                for step in other.get("steps") or [])
            assert restored, "%s is not followed by PREP-RESTORE on day %s" % (
                item["id"], item["day"])

    def test_a_missing_item_and_an_unknown_parameter_are_found(self, file):
        broken = dict(file, items=[item for item in file["items"] if item["id"] != "QS-14"])
        broken["items"].append({"id": "QS-14", "level": "SYS.5", "day": 4, "steps": [
            {"spec": "specs/qualification/qs14_picoscope.yaml", "parameters": {"nope": 1}}]})
        problems = campaign.check_campaign(broken)
        assert any("has no parameter nope" in p for p in problems)
        del broken["items"][-1]
        assert "QS-14 is missing" in campaign.check_campaign(broken)

    def test_the_requirements_are_the_documents(self, file):
        """Each item names the requirements ETB-SYS4-001 §5 or ETB-SYS5-001 §5
        gives it, ranges ("-030 to -035") read out."""
        def ids(text):
            text = text.replace("\n", " ")
            found = set()
            for first, last in re.findall(r"(\d{3}) to -(\d{3})", text):
                found.update("ETB-SYS2-%03d" % n for n in range(int(first), int(last) + 1))
            found.update("ETB-SYS2-" + n for n in re.findall(r"(?:ETB-SYS2|(?<![\w-]))-(\d{3})",
                                                              text))
            return found
        documents = {}
        sys4 = (ROOT / "docs" / "aspice"
                / "EmbeddedTestBench_SYS4_System_Integration_Test.md").read_text(encoding="utf-8")
        for match in re.finditer(r"(?m)^\| (ETB-SIT-\d\d) \|(?:[^|]*\|){3}([^|]*)\|", sys4):
            documents[match.group(1)] = ids(match.group(2))
        sys5 = (ROOT / "docs" / "aspice"
                / "EmbeddedTestBench_SYS5_System_Qualification_Test.md").read_text(encoding="utf-8")
        for match in re.finditer(r"(?ms)^### (QS-\d\db?) .*?\*Qualifies:\*(.*?)\.(?: |$)",
                                 sys5):
            text = match.group(2)
            documents[match.group(1)] = set() if "no system requirement" in text else ids(text)
        items = campaign.items_by_id(file)
        assert len(documents) == 46
        wrong = {name: (sorted(want), sorted(items[name].get("requirements") or []))
                 for name, want in documents.items()
                 if want != set(items[name].get("requirements") or [])}
        assert not wrong

    def test_the_elements_are_the_documents(self, file):
        """Each SYS.4 case names the elements ETB-SYS4-001 §5 gives it."""
        sys4 = (ROOT / "docs" / "aspice"
                / "EmbeddedTestBench_SYS4_System_Integration_Test.md").read_text(encoding="utf-8")
        items = campaign.items_by_id(file)
        found = re.findall(r"(?m)^\| (ETB-SIT-\d\d) \|(?:[^|]*\|){2}([^|]*)\|", sys4)
        assert len(found) == 25
        for name, text in found:
            assert items[name]["elements"] == [e.strip() for e in text.split(",")], name

    def test_a_requirement_read_as_a_number_is_found(self, file):
        """YAML reads -015 as an octal number; every ID is written out."""
        broken = dict(file, items=[dict(file["items"][6], requirements=[-13])]
                      + file["items"][7:])
        assert any("requirement -13" in p for p in campaign.check_campaign(broken))

    def test_a_step_of_two_kinds_is_refused(self):
        with pytest.raises(ValueError):
            campaign.step_kind({"cli": [], "check": "x"})


class TestTheRunSheets:
    @pytest.mark.parametrize("level,name", [("SYS.4", "SYS4_Run_Sheet.md"),
                                            ("SYS.5", "SYS5_Run_Sheet.md")])
    def test_the_committed_sheet_is_the_generated_one(self, file, level, name):
        committed = (SHEETS / name).read_text(encoding="utf-8")
        assert committed == campaign.sheet(level, file), (
            "%s differs from the campaign file: run python scripts/campaign.py sheet %s "
            "--output %s" % (name, level, (SHEETS / name).relative_to(ROOT).as_posix()))

    def test_the_sheet_names_each_item_with_its_safety(self, file):
        text = campaign.sheet("SYS.4", file)
        assert "### ETB-SIT-05 - " in text
        assert "### PREP-BACKUP - " in text
        assert "**Safety.**" in text
        five = campaign.sheet("SYS.5", file)
        assert "no independent engineer available (owner, 2026-12-13)" in five


def _csv(path, rows):
    path.write_text("time_s,D0,B_volts,ch1_volts\n" + "\n".join(
        ",".join(str(v) for v in row) for row in rows) + "\n", encoding="utf-8")
    return path


class TestTheJudges:
    def test_edges_within_the_limit(self, tmp_path):
        rows = [(i * 1e-6, int(i >= 5), 3.3 if i >= 6 else 0.0, 0.0) for i in range(20)]
        verdict, text = campaign.judge_edges(_csv(tmp_path / "a.csv", rows), "D0", "B_volts",
                                             1.65, 2)
        assert verdict, text
        assert "+1 samples" in text

    def test_edges_too_far_apart(self, tmp_path):
        rows = [(i * 1e-6, int(i >= 5), 3.3 if i >= 12 else 0.0, 0.0) for i in range(20)]
        verdict, _ = campaign.judge_edges(_csv(tmp_path / "a.csv", rows), "D0", "B_volts",
                                          1.65, 2)
        assert not verdict

    def test_no_edge_is_a_failure(self, tmp_path):
        rows = [(i * 1e-6, 0, 0.0, 0.0) for i in range(20)]
        verdict, text = campaign.judge_edges(_csv(tmp_path / "a.csv", rows), "D0", "B_volts",
                                             1.65, 2)
        assert not verdict and "no rising edge" in text

    @pytest.mark.parametrize("hz,passes", [(1000.0, True), (1005.0, True), (1020.0, False)])
    def test_frequency(self, tmp_path, hz, passes):
        import math
        rows = [(i * 1e-5, 0, 0.0, math.sin(2 * math.pi * hz * i * 1e-5)) for i in range(2000)]
        verdict, text = campaign.judge_freq(_csv(tmp_path / "f.csv", rows), "ch1_volts",
                                            1000.0, 1.0)
        assert verdict is passes, text

    def test_the_command_line_judge_exit_status(self, tmp_path, capsys):
        rows = [(i * 1e-6, int(i >= 5), 3.3 if i >= 5 else 0.0, 0.0) for i in range(20)]
        path = _csv(tmp_path / "a.csv", rows)
        assert campaign.main(["judge", "edges", str(path), "--logic", "D0", "--analog",
                              "B_volts", "--threshold", "1.65", "--max-samples", "2"]) == 0
        assert capsys.readouterr().out.startswith("PASS: ")


SUPPLY = {"instruments": {"psu": "gpd3303d"}}


def _spec(*steps):
    return dict(SUPPLY, tests=[{"name": "t", "steps": list(steps)}])


class TestTheSupplyLimits:
    @pytest.mark.parametrize("step", [
        {"do": "psu.reset"},
        {"do": "psu.output_off", "with": {"channel": 1}},
        {"do": "psu.set_output", "with": {"on": False}},
        {"do": "psu.set_voltage", "with": {"channel": 2, "volts": 3.4}},
        {"do": "psu.set_voltage", "with": {"channel": 2, "volts": 2.7}},
        {"do": "psu.configure_channel", "with": {"channel": 1, "volts": 5.0, "current": 0.1}},
        {"do": "psu.write_raw", "with": {"command": "TRACK1"}},
        {"do": "psu.write_raw", "with": {"command": "OUT1"}},
        {"do": "psu.write_raw", "with": {"command": "VSET2:5.000"}},
        {"do": "psu.all_outputs_on"},
        {"do": "psu.output_on", "with": {"channel": 1}},
        {"do": "psu.configure_channel", "with": {"channel": 1, "volts": 3.0, "output": True}},
    ])
    def test_refused(self, step):
        assert campaign.supply_problems(_spec(step), {}, output_approved=False)

    @pytest.mark.parametrize("step", [
        {"do": "psu.set_voltage", "with": {"channel": 2, "volts": 3.0}},
        {"do": "psu.set_voltage", "with": {"channel": 2, "volts": {"param": "v"}}},
        {"do": "psu.write_raw", "with": {"command": {"param": "v", "format": "VSET2:{}"}}},
        {"do": "psu.all_outputs_off"},
        {"do": "psu.status"},
        {"do": "dmm.reset"},
    ])
    def test_allowed(self, step):
        assert campaign.supply_problems(_spec(step), {"v": 3.0}, output_approved=False) == []

    def test_the_output_on_with_the_owners_word(self):
        assert campaign.supply_problems(_spec({"do": "psu.all_outputs_on"}), {},
                                        output_approved=True) == []

    def test_a_setpoint_from_a_parameter_outside_the_window(self):
        step = {"do": "psu.set_voltage", "with": {"channel": 2, "volts": {"param": "v"}}}
        assert campaign.supply_problems(_spec(step), {"v": 3.4}, output_approved=False)

    def test_the_supply_named_by_the_bench_alone(self):
        data = {"tests": [{"name": "t", "steps": [{"do": "power.reset"}]}]}
        assert campaign.supply_problems(data, {}, False, bench={"power": "gpd3303d"})

    @pytest.mark.parametrize("name", ["qs12b_ppk2_ammeter", "qs03_supply"])
    def test_the_campaigns_supply_specifications_keep_the_limits(self, name):
        path = ROOT / "specs" / "qualification" / (name + ".yaml")
        data = yaml.safe_load(path.read_text(encoding="utf-8"))
        assert campaign.supply_problems(data, data.get("parameters") or {},
                                        output_approved=True) == []

    def test_sit05_keeps_the_limits(self):
        path = ROOT / "specs" / "integration" / "sit05_tracking.yaml"
        data = yaml.safe_load(path.read_text(encoding="utf-8"))
        assert campaign.supply_problems(data, data["parameters"], output_approved=False) == []


class TestTheSensorCommands:
    def test_a_reset_on_another_unit_is_refused(self, file):
        problems = campaign.sensor_problems("ECURESET HARD", {"sensor_id": "5C1712"},
                                            file["jlink_unit"])
        assert problems and "5C168B" in problems[0]

    @pytest.mark.parametrize("parameters", [{"sensor_id": "5C168B"},
                                            {"sensor_address": "CE:CD:99:EE:91:C1"},
                                            {"sensor_id": 0x5C168B}])
    def test_a_reset_on_the_jlink_unit_is_allowed(self, file, parameters):
        assert campaign.sensor_problems("x\nECURESET HARD\n", parameters,
                                        file["jlink_unit"]) == []

    def test_a_command_spelt_with_other_whitespace_is_still_seen(self, file):
        problems = campaign.sensor_problems("SESSION\t SWDL", {"sensor_id": "5C1712"},
                                            file["jlink_unit"])
        assert problems and "5C168B" in problems[0]

    def test_eol_start_is_never_allowed(self, file):
        assert campaign.sensor_problems("RD EOL START", {"sensor_id": "5C168B"},
                                        file["jlink_unit"])

    def test_qs02_as_shipped_and_as_the_campaign_runs_it_names_the_jlink_unit(self, file):
        item = campaign.items_by_id(file)["QS-02"]
        steps = campaign.plan(item, file, {}, simulate=False)
        assert campaign.refusals(item, steps, file, _options()) == []
        shipped = [dict(step, parameters={}) for step in steps]
        assert campaign.refusals(item, shipped, file, _options()) == []
        other = [dict(step, parameters={"sensor_id": "5C1712"}) for step in steps]
        problems = campaign.refusals(item, other, file, _options())
        assert any("5C1712" in p for p in problems)

    def test_a_reset_that_names_no_sensor_is_refused(self, file):
        problems = campaign.sensor_problems("ECURESET HARD", {}, file["jlink_unit"])
        assert problems and "names none" in problems[0]

    @pytest.mark.parametrize("name,allowed", [("KAPPA_5C168B", True),
                                              ("KAPPA_5C1712", False)])
    def test_the_dfu_target_name_is_checked(self, file, name, allowed):
        problems = campaign.sensor_problems("SESSION SWDL", {"sensor_name": name},
                                            file["jlink_unit"])
        assert (problems == []) is allowed

    def test_qs16b_as_shipped_names_the_jlink_unit(self, file):
        item = campaign.items_by_id(file)["QS-16"]
        steps = campaign.plan(item, file, {"package": "p.zip", "expected_version": "V",
                                           "expected_interval_s": "2", "mean_min_ms": "1",
                                           "mean_max_ms": "3", "spread_max_ms": "1",
                                           "min_events": "1"}, simulate=False)
        dfu = [step for step in steps if "qs16b" in str(step.get("spec"))]
        assert dfu
        other = [dict(step, parameters=dict(step["parameters"], sensor_name="KAPPA_5C1712"))
                 for step in dfu]
        problems = campaign.refusals(item, other, file, _options(owner_present=True))
        assert any("KAPPA_5C1712" in p for p in problems)


def test_a_run_from_an_export_says_no_git(monkeypatch, tmp_path):
    monkeypatch.setattr(campaign, "ROOT", tmp_path)
    state = campaign.git_state()
    assert state["commit"] is None and state["note"].startswith("no git")


class TestTheCommandLineSteps:
    """cli steps are held to the same limits as specification steps."""

    @pytest.mark.parametrize("arguments,approved,refused", [
        (["psu", "-r", "COM11", "set", "1", "--voltage", "3.3", "--current", "0.1"], False, ""),
        (["psu", "-r", "COM11", "set", "2", "--voltage", "5"], False, "outside"),
        (["psu", "-r", "COM11", "set", "2", "--voltage=5"], False, "outside"),
        (["psu", "-r", "COM11", "set", "2", "-V5"], False, "outside"),
        (["psu", "-r", "COM11", "set", "2", "-V", "5"], False, "outside"),
        (["psu", "-r", "COM11", "set", "1", "-V3.0"], False, ""),
        (["supply", "-r", "COM11", "set", "2", "--voltage", "5", "--on"], True, "outside"),
        (["gpd3303d", "-r", "COM11", "set", "2", "-V5"], False, "outside"),
        (["dongle", "-r", "COM10", "cmd", "--addr", "D1:8D:3B:4C:19:96", "ECURESET HARD"],
         False, "not the J-Link unit"),
        (["nordic", "-r", "COM10", "cmd", "--addr", "D1:8D:3B:4C:19:96", "ECURESET HARD"],
         False, "not the J-Link unit"),
        (["ppk2", "-r", "COM5", "voltage", "5"], False, "ppk2 5.0 V is outside"),
        (["ppk", "-r", "COM5", "--voltage-limit", "5", "power", "on"], False, "outside"),
        (["ppk2", "-r", "COM5", "--voltage-limit", "3.3", "voltage", "3.0"], False, ""),
        (["ppk2", "-r", "COM5", "measure", "--duration", "1"], False, ""),
        (["psu", "-r", "COM11", "set", "2", "--volt", "5"], False, "outside"),
        (["psu", "-r", "COM11", "set", "2", "-V", "3.0", "-V", "5"], False, "outside"),
        (["psu", "-r", "COM11", "set", "2", "--voltage", "3.0", "--voltage=5"], False,
         "outside"),
        (["psu", "-r", "COM11", "set", "2", "--voltage", "5", "--voltage", "3.0"], False, ""),
        (["psu", "-r", "COM11", "set", "3", "--voltage", "3.0"], False, "parser rejects"),
        (["ble", "-r", "COM10", "cmd", "--ad", "D1:8D:3B:4C:19:96", "ECURESET HARD"], False,
         "not the J-Link unit"),
        (["ble", "-r", "COM10", "script", "no_such_document.md"], False, "not a file"),
        (["ble", "-r", "COM10", "cmd", "--addr=D1:8D:3B:4C:19:96", "ECURESET HARD"], False,
         "not the J-Link unit"),
        (["ble", "-r", "COM10", "cmd", "--addr=CE:CD:99:EE:91:C1", "ECURESET HARD"], False, ""),
        (["ble", "-r", "COM10", "cmd", "--addr", "D1:8D:3B:4C:19:96", "ECURESET  HARD"], False,
         "not the J-Link unit"),
        (["ble", "-r", "COM10", "cmd", "--addr", "D1:8D:3B:4C:19:96", "ECURESET\tHARD"], False,
         "not the J-Link unit"),
        (["psu", "-r", "COM11", "set", "1", "--voltage", "3.0", "--on"], False,
         "--psu-output-approved"),
        (["psu", "-r", "COM11", "set", "1", "--voltage", "3.0", "--on"], True, ""),
        (["psu", "-r", "COM11", "on"], False, "--psu-output-approved"),
        (["psu", "-r", "COM11", "off", "2"], False, "parks the channel"),
        (["psu", "-r", "COM11", "off"], False, ""),
        (["ble", "-r", "COM10", "cmd", "--addr", "D1:8D:3B:4C:19:96", "ECURESET HARD"], False,
         "not the J-Link unit"),
        (["ble", "-r", "COM10", "cmd", "--select", "5C1712", "SESSION SWDL"], False,
         "not the J-Link unit"),
        (["ble", "-r", "COM10", "cmd", "ECURESET HARD"], False, "names none"),
        (["ble", "-r", "COM10", "cmd", "--addr", "CE:CD:99:EE:91:C1", "ECURESET HARD"], False,
         ""),
        (["ble", "-r", "COM10", "cmd", "--select", "5C168B", "RD EOL START"], False,
         "never sent"),
        (["ble", "-r", "COM10", "cmd", "--addr", "D1:8D:3B:4C:19:96", "RD VERSION"], False, ""),
    ])
    def test_the_limits(self, file, arguments, approved, refused):
        problems = campaign.cli_problems(arguments, file["jlink_unit"], approved)
        if refused:
            assert any(refused in p for p in problems), problems
        else:
            assert problems == []

    def test_a_cli_step_is_refused_before_anything_runs(self, file):
        item = {"id": "X", "steps": [{"cli": ["psu", "-r", "{psu}", "set", "2", "--voltage",
                                              "5"]}]}
        steps = campaign.plan(item, file, {}, simulate=False)
        problems = campaign.refusals(item, steps, file, _options())
        assert any("outside" in p for p in problems)

    def test_a_command_the_campaign_may_not_run_fails_the_check(self, file):
        broken = dict(file, items=[dict(item) for item in file["items"]])
        target = [item for item in broken["items"] if item["id"] == "QS-08"][0]
        target["steps"] = [{"command": ["rm", "-rf", "x"]}]
        assert any("not one the campaign may run" in p
                   for p in campaign.check_campaign(broken))


class TestRefusedBeforeAnythingRuns:
    @pytest.mark.parametrize("item,reason", [
        ("QS-05", "not performed: no independent engineer available"),
        ("QS-11", "an inspection"),
        ("PREP-PSCOPE", "preparation by hand"),
        ("QS-13", "not performed: no USB serial device on the bench"),
        ("ETB-SIT-01", "not performed: TDS3014B not used on this bench"),
        ("QS-15", "still TBD: expected_version=TBD-release-pico2-version"),
        ("PREP-BACKUP", "no value for backups"),
        ("ETB-SIT-10", "no value for dongle_manifest"),
        ("NOPE", "not in the campaign"),
    ])
    def test_refused(self, tmp_path, capsys, item, reason):
        assert campaign.main(["run", item, "--out", str(tmp_path)]) == 2
        assert reason in capsys.readouterr().err
        assert not any(tmp_path.iterdir())

    def test_the_owner_at_the_bench(self, tmp_path, capsys):
        assert campaign.main(["run", "ETB-SIT-07", "--out", str(tmp_path)]) == 2
        assert "needs the owner at the bench" in capsys.readouterr().err

    def test_the_supply_output_needs_the_owners_word(self, file):
        item = campaign.items_by_id(file)["QS-12"]
        steps = campaign.plan(item, file, {}, simulate=False)
        problems = campaign.refusals(item, steps, file, _options(owner_present=True))
        assert any("--psu-output-approved" in p for p in problems)
        assert campaign.refusals(item, steps, file, _options(
            owner_present=True, psu_output_approved=True)) == []

    def test_an_instrument_the_bench_lacks(self, file):
        item = {"id": "X", "steps": [
            {"spec": "specs/qualification/qs06a_missing_instrument.yaml"}]}
        steps = campaign.plan(item, file, {}, simulate=False)
        problems = campaign.refusals(item, steps, file, _options())
        assert any("needs instrument 'scope'" in p for p in problems)

    def test_qs06a_refused_once_the_bench_has_its_missing_instrument(self, file):
        item = campaign.items_by_id(file)["QS-06"]
        steps = campaign.plan(item, file, {}, simulate=False)
        options = _options(owner_present=True)
        assert campaign.refusals(item, steps, file, options) == []
        with_scope = dict(file, bench="benches/lab1.yaml")
        problems = campaign.refusals(item, steps, with_scope, options)
        assert any("the bench has one now" in p for p in problems)

    def test_every_placeholder_is_filled(self, file):
        """{pico2} and {s2lp} carry digits; none may reach a command unfilled."""
        given = {"backups": "B", "backup": "B", "kepler_clone": "K", "dongle_manifest": "M"}
        for item in file["items"]:
            for simulate in (False, True):
                try:
                    steps = campaign.plan(item, file, given, simulate)
                except campaign.Refused:
                    continue
                for step in steps:
                    for kind in ("cli", "command", "judge"):
                        for part in step.get(kind) or []:
                            assert not campaign._PLACEHOLDER.search(part), (item["id"], part)

    def test_a_simulated_command_gets_the_simulated_bench(self, file):
        item = campaign.items_by_id(file)["QS-20"]
        steps = campaign.plan(item, file, {"kepler_clone": "K"}, simulate=True)
        assert str(SIMULATED) in steps[0]["command"]

    def test_a_parameter_given_replaces_a_tbd(self, file):
        item = campaign.items_by_id(file)["QS-15"]
        given = {"expected_version": "V1.00.0002", "reference_c": "21.5"}
        steps = campaign.plan(item, file, given, simulate=False)
        spec = [step for step in steps if "spec" in step][0]
        assert spec["parameters"]["reference_c"] == 21.5
        assert spec["parameters"]["expected_version"] == "V1.00.0002"


class TestASimulatedRun:
    def test_an_item_runs_and_keeps_its_evidence_and_the_earlier_attempt(self, tmp_path):
        assert campaign.main(["run", "QS-15", "--out", str(tmp_path), "--simulate"]) == 0
        folder = tmp_path / "QS-15"
        for suffix in (".events.jsonl", ".md", ".json", ".junit.xml"):
            assert (folder / ("02_qs15_pico2_test_board" + suffix)).is_file()
        record = json.loads((folder / "run.json").read_text(encoding="utf-8"))
        assert record["item"] == "QS-15" and record["simulated"] is True
        if (campaign.ROOT / ".git").exists():
            assert len(record["git"]["commit"]) == 40
        else:
            assert record["git"]["note"].startswith("no git")
        assert [step["ok"] for step in record["steps"]] == [True] * len(record["steps"])
        assert "PASS" in (folder / "03_judge.txt").read_text(encoding="utf-8")
        assert campaign.main(["run", "QS-15", "--out", str(tmp_path), "--simulate"]) == 0
        assert (tmp_path / "attempts" / "QS-15_1" / "run.json").is_file()
        second = json.loads((folder / "run.json").read_text(encoding="utf-8"))
        assert second["earlier_attempt"].endswith("QS-15_1")

    def test_a_failed_step_marked_stop_on_failure_stops_the_item(self, tmp_path):
        file = {"campaign": "x", "bench": "benches/bench_pc.yaml",
                "simulated_bench": "benches/simulated_bench.yaml",
                "resources": {}, "days": {1: "d"}, "jlink_unit": {},
                "items": [{"id": "X", "title": "x", "level": "SYS.4", "day": 1, "steps": [
                    {"command": ["{python}", "-c", "raise SystemExit(1)"],
                     "stop_on_failure": True},
                    {"command": ["{python}", "-c", "pass"]}]}]}
        status = campaign.run_item("X", _options(simulate=True, out=str(tmp_path)), file)
        assert status == 1
        record = json.loads((tmp_path / "X" / "run.json").read_text(encoding="utf-8"))
        assert record["stopped_at"] == 1 and len(record["steps"]) == 1


def _run(tmp_path, name, parameters=None, folder="qualification"):
    source = ROOT / "specs" / folder / (name + ".yaml")
    spec = source
    if parameters:
        spec = campaign._kepler_reference().spec_copy(source, tmp_path / (name + ".yaml"),
                                                      parameters)
    run_main([str(spec), "--bench", str(SIMULATED), "--acknowledge",
              "--json", str(tmp_path / (name + ".json"))])
    record = json.loads((tmp_path / (name + ".json")).read_text(encoding="utf-8"))
    return record["status"], {case["name"]: case["status"] for case in record["cases"]}


class TestTheNewSpecificationsOnTheSimulatedBench:
    """Each one's outcome on the simulated bench, pinned case by case. The
    hardware values are set by the campaign file; a FAIL here is the
    simulator's numbers, not the bench's."""

    @pytest.mark.parametrize("name,folder,expected", [
        ("qs14_picoscope", "qualification", ("PASS", [])),
        ("qs15_pico2_test_board", "qualification", ("PASS", [])),
        ("qs16_sensor_ble", "qualification", ("PASS", [])),
        # The simulated PPK2 draws its own profile, not a resistor's current.
        ("qs12_ppk2_load", "qualification", ("ERROR",
         ["The load draws the current its resistance gives",
          "Pulses marked by logic input D0 have the generator's timing and the load's charge",
          "A voltage above the bench's limit is refused (expected ERROR)"])),
        # The simulated supply is INDEPENDENT, its output on: setup stops it.
        ("sit05_tracking", "integration", ("ERROR", [])),
    ])
    def test_outcome(self, tmp_path, monkeypatch, name, folder, expected):
        status, failing = expected
        monkeypatch.chdir(tmp_path)
        got, cases = _run(tmp_path, name, folder=folder)
        assert got == status
        assert sorted(n for n, s in cases.items() if s != "PASS") == sorted(failing)

    def test_qs12b_stops_in_setup_on_the_ch2_setpoint(self, tmp_path, monkeypatch):
        """The simulated supply's CH2 setpoint is 0 V, outside the window:
        the specification stops before it switches anything on."""
        monkeypatch.chdir(tmp_path)
        assert _run(tmp_path, "qs12b_ppk2_ammeter") == ("ERROR", {})

    @pytest.fixture
    def fresh_world(self):
        """The simulated sensors as a new run finds them, before and after: the
        DFU leaves the simulated 5C1712 in its bootloader otherwise, and a later
        test finds two sensors (test_kepler_reference.py)."""
        reset_world()
        yield
        reset_world()

    def test_qs16b_dfu(self, tmp_path, monkeypatch, fresh_world):  # pylint: disable=unused-argument
        monkeypatch.chdir(tmp_path)
        package = make_package(tmp_path / "app.zip", [("application", INIT, FIRMWARE)])
        status, cases = _run(tmp_path, "qs16b_ble_dfu", {
            "package": package, "sensor_address": "D1:8D:3B:4C:19:96",
            "sensor_name": "KAPPA_5C1712", "sensor_id": "5C1712"})
        assert status == "PASS", cases

    def test_qs16b_stops_before_swdl_when_the_unit_is_another(self, tmp_path, monkeypatch,
                                                               fresh_world):  # pylint: disable=unused-argument
        """As shipped it names the J-Link unit; the simulated sensor is 5C1712,
        so setup stops before SESSION SWDL is sent."""
        monkeypatch.chdir(tmp_path)
        status, cases = _run(tmp_path, "qs16b_ble_dfu", {
            "sensor_address": "D1:8D:3B:4C:19:96", "package": "none.zip"})
        assert (status, cases) == ("ERROR", {})

    def test_qs17_watch_and_control(self, tmp_path, monkeypatch):
        monkeypatch.chdir(tmp_path)
        status, cases = _run(tmp_path, "qs17_watch_control", {"pace_s": 0.0})
        assert status == "PASS", cases


class TestTheVerdictOfASpecificationRun:
    """benchtools exits 1 on any FAIL or ERROR; the campaign reads the JSON."""

    def _record(self, tmp_path, cases, setup_error=None):
        path = tmp_path / "r.json"
        path.write_text(json.dumps({"status": "X", "setup_error": setup_error,
                                    "cases": [{"name": n, "status": s} for n, s in cases]}),
                        encoding="utf-8")
        return path

    def _spec(self, tmp_path, *names):
        path = tmp_path / "s.yaml"
        path.write_text(yaml.safe_dump({"tests": [{"name": n} for n in names]}),
                        encoding="utf-8")
        return path

    def test_expected_errors_and_failures(self, tmp_path):
        record = self._record(tmp_path, [("a (expected ERROR)", "ERROR"),
                                         ("b (expected FAIL)", "FAIL"), ("c", "PASS")])
        assert campaign.spec_verdict(record, self._spec(tmp_path))[0]

    def test_an_unexpected_pass_of_a_refusal(self, tmp_path):
        record = self._record(tmp_path, [("a (expected ERROR)", "PASS")])
        verdict, text = campaign.spec_verdict(record, self._spec(tmp_path))
        assert not verdict and "expected ERROR" in text

    def test_cases_not_selected_are_not_judged(self, tmp_path):
        record = self._record(tmp_path, [("a", "PASS"), ("b", "SKIP")])
        assert campaign.spec_verdict(record, self._spec(tmp_path), ["a"])[0]
        assert not campaign.spec_verdict(record, self._spec(tmp_path))[0]

    def test_a_run_stopped_in_setup(self, tmp_path):
        record = self._record(tmp_path, [], setup_error="no scope")
        assert campaign.spec_verdict(record, self._spec(tmp_path, "a (expected ERROR)"))[0]
        assert not campaign.spec_verdict(record, self._spec(tmp_path, "a"))[0]

    def test_no_record(self, tmp_path):
        assert not campaign.spec_verdict(tmp_path / "none.json", tmp_path / "s.yaml")[0]
