#!/usr/bin/env python3
"""The hardware campaign of #421, item by item (ETB-SYS4-001, ETB-SYS5-001).

    python scripts/campaign.py list [--day N]
    python scripts/campaign.py check
    python scripts/campaign.py run <ID> --out <folder> [--simulate] [--param name=value ...]
                               [--owner-present] [--psu-output-approved] [--acknowledge]
    python scripts/campaign.py sheet SYS.4|SYS.5 [--output FILE]
    python scripts/campaign.py judge edges|freq|junit ...

The campaign file (``specs/qualification/campaign_v0.05.0000.yaml`` by
default) holds every integration case (ETB-SIT-01 to -25) and qualification
scenario (QS-01 to QS-20): its steps, wiring, needs, day, planned minutes,
expected results and safety notes. This script runs one item and keeps its
evidence, writes the run sheets from the file, and judges what a step cannot.

``run`` writes into ``<folder>/<ID>/``: each step's evidence, named by its
number (``02_qs12_ppk2_load.md``, ``01_cli.txt``), and ``run.json``, the
record of the run - the item, the git commit and whether the tree was clean,
each step's command, exit status and the operator's answers. A folder that is
already there is moved to ``<folder>/attempts/<ID>_<n>/`` first: an attempt is
kept, never overwritten (specs/qualification/README.md).

On hardware the run is refused (exit 2) before anything is opened when:

* the item is marked not performed, or is an inspection;
* a value the item uses is still TBD, or a ``{name}`` has no value;
* the item needs the owner at the bench and ``--owner-present`` is not given;
* a specification breaks the owner's supply limits (docs/User_Manual.md
  §4.3): ``psu.reset``, ``psu.output_off`` or ``psu.set_output`` (each sets a
  channel to 0 V), a setpoint outside 2.8 to 3.3 V, a raw ``TRACK`` or
  ``OUT1`` - or closes the output switch, unless the step is marked
  ``psu_output`` and ``--psu-output-approved`` is given;
* a specification, or the command document it runs, sends ``ECURESET HARD``,
  ``SESSION SWDL`` or ``WR MODE`` to a sensor other than the J-Link unit, or
  sends ``RD EOL START`` at all.

``--simulate`` runs every step against ``benches/simulated_bench.yaml`` with
every resource ``sim://``, the specifications as shipped (the campaign's
parameters are for the bench PC), and the operator's checks answered
"simulated". It exercises the steps, not the hardware.

Exit status: 0 every step did what was expected, 1 one did not, 2 refused.

Traces to: ETB-SYS4-001 §5, ETB-SYS5-001 §5 and §5.1, issue #421.
"""

from __future__ import annotations

import argparse
import csv
import datetime
import importlib.util
import json
import os
import re
import shutil
import subprocess
import sys
from xml.etree import ElementTree
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional, Sequence, Tuple

ROOT = Path(__file__).resolve().parents[1]
CAMPAIGN = ROOT / "specs" / "qualification" / "campaign_v0.05.0000.yaml"

STEP_KINDS = ("cli", "spec", "command", "judge", "check", "pause")
LEVELS = ("prep", "SYS.4", "SYS.5")

#: The owner's window for every GPD-3303D setpoint while a unit is wired.
SUPPLY_WINDOW = (2.8, 3.3)

#: Sensor commands that reset the sensor or replace its firmware: only on the
#: J-Link unit (docs/User_Manual.md §4.3, §8.2).
UNIT_ONLY_COMMANDS = ("ECURESET HARD", "SESSION SWDL", "WR MODE")
#: Never sent to a sensor on this bench: it crashes it.
FORBIDDEN_COMMANDS = ("RD EOL START",)

_PLACEHOLDER = re.compile(r"\{([a-z0-9_]+)\}")


class Refused(Exception):
    """The run cannot start; nothing has been opened."""


# ----------------------------------------------------------------------------
# The campaign file
# ----------------------------------------------------------------------------

def _yaml():
    try:
        import yaml
    except ImportError as error:  # pragma: no cover - pyyaml is a test extra
        raise SystemExit("campaign: pyyaml is needed (pip install pyyaml)") from error
    return yaml


def load_campaign(path: Path = CAMPAIGN) -> Dict[str, Any]:
    """The campaign file, read."""
    return _yaml().safe_load(path.read_text(encoding="utf-8"))


def items_by_id(campaign: Dict[str, Any]) -> Dict[str, Dict[str, Any]]:
    """Every item, by its ID."""
    return {item["id"]: item for item in campaign["items"]}


def step_kind(step: Dict[str, Any]) -> str:
    """Which of STEP_KINDS a step is."""
    kinds = [kind for kind in STEP_KINDS if kind in step]
    if len(kinds) != 1:
        raise ValueError("a step must be exactly one of %s: %r" % (", ".join(STEP_KINDS), step))
    return kinds[0]


def _is_tbd(value: Any) -> bool:
    return isinstance(value, str) and value.startswith("TBD")


def _spec_parameters(path: Path) -> Dict[str, Any]:
    data = _yaml().safe_load(path.read_text(encoding="utf-8"))
    return dict(data.get("parameters") or {})


def check_campaign(campaign: Dict[str, Any]) -> List[str]:
    """What is wrong with the campaign file; empty when nothing is."""
    problems: List[str] = []
    ids = [item.get("id") for item in campaign["items"]]
    for duplicate in sorted({i for i in ids if ids.count(i) > 1}):
        problems.append("%s appears more than once" % duplicate)
    wanted = ["ETB-SIT-%02d" % n for n in range(1, 26)] + ["QS-01", "QS-01b"] + [
        "QS-%02d" % n for n in range(2, 21)]
    for missing in [i for i in wanted if i not in ids]:
        problems.append("%s is missing" % missing)
    known = set(ids)
    for item in campaign["items"]:
        name = item.get("id")
        if item.get("level") not in LEVELS:
            problems.append("%s: level %r is not one of %s" % (name, item.get("level"), LEVELS))
        if item.get("day") not in campaign["days"]:
            problems.append("%s: day %r is not in days" % (name, item.get("day")))
        for requirement in item.get("requirements") or []:
            if not re.fullmatch(r"ETB-SYS2-\d{3}", str(requirement)):
                problems.append("%s: requirement %r is not an ETB-SYS2 ID" % (name, requirement))
        for need in item.get("needs") or []:
            if need not in known:
                problems.append("%s needs %s, which is not an item" % (name, need))
        for step in item.get("steps") or []:
            try:
                kind = step_kind(step)
            except ValueError as error:
                problems.append("%s: %s" % (name, error))
                continue
            if kind == "spec":
                problems.extend("%s: %s" % (name, p) for p in _check_spec_step(step))
            if kind == "command" and not any(
                    tuple(step["command"][:len(allowed)]) == allowed
                    for allowed in ALLOWED_COMMANDS):
                problems.append("%s: command %r is not one the campaign may run"
                                % (name, step["command"][:3]))
    return problems


def _check_spec_step(step: Dict[str, Any]) -> List[str]:
    path = ROOT / step["spec"]
    if not path.is_file():
        return ["%s does not exist" % step["spec"]]
    declared = _spec_parameters(path)
    unknown = sorted(set(step.get("parameters") or {}) - set(declared))
    problems = ["%s has no parameter %s" % (step["spec"], name) for name in unknown]
    if step.get("bench") and not (ROOT / step["bench"]).is_file():
        problems.append("%s does not exist" % step["bench"])
    return problems


# ----------------------------------------------------------------------------
# Safety: the owner's limits, checked before anything is opened
# ----------------------------------------------------------------------------

def _resolve(value: Any, parameters: Dict[str, Any]) -> Any:
    if isinstance(value, dict) and "param" in value:
        return parameters.get(value["param"])
    return value


def _steps_of(data: Dict[str, Any]) -> Iterable[Dict[str, Any]]:
    yield from data.get("setup") or []
    for test in data.get("tests") or []:
        yield from test.get("steps") or []
    yield from data.get("teardown") or []


def _driver(entry: Any) -> Optional[str]:
    if isinstance(entry, dict):
        return entry.get("driver")
    return entry


def bench_drivers(bench: Path) -> Dict[str, str]:
    """Each instrument alias of a bench file, with its driver."""
    data = _yaml().safe_load(bench.read_text(encoding="utf-8"))
    return {str(alias): str(_driver(entry)) for alias, entry
            in (data.get("instruments") or {}).items()}


def aliases_used(data: Dict[str, Any]) -> List[str]:
    """The instrument aliases a specification's steps call."""
    used = set()
    for step in _steps_of(data):
        alias, separator, _ = str(step.get("do", "")).partition(".")
        if separator:
            used.add(alias)
    return sorted(used)


def supply_problems(data: Dict[str, Any], parameters: Dict[str, Any],
                    output_approved: bool, bench: Optional[Dict[str, str]] = None) -> List[str]:
    """Where a specification would break the owner's supply limits. An alias
    is the supply when the specification or the bench names it gpd3303d."""
    drivers = dict(bench or {})
    drivers.update({str(alias): str(_driver(entry)) for alias, entry
                    in (data.get("instruments") or {}).items() if _driver(entry)})
    aliases = [alias for alias, driver in drivers.items() if driver == "gpd3303d"]
    problems: List[str] = []
    low, high = SUPPLY_WINDOW
    for step in _steps_of(data):
        alias, _, method = str(step.get("do", "")).partition(".")
        if alias not in aliases:
            continue
        arguments = {key: _resolve(value, parameters)
                     for key, value in (step.get("with") or {}).items()}
        if method in ("reset", "output_off", "set_output"):
            problems.append("%s.%s sets a channel to 0 V or resets the supply" % (alias, method))
        if method in ("set_voltage", "configure_channel"):
            volts = arguments.get("volts")
            if not isinstance(volts, (int, float)) or not low <= float(volts) <= high:
                problems.append("%s.%s sets %r V, outside %.1f to %.1f V"
                                % (alias, method, volts, low, high))
        switches_on = method in ("output_on", "all_outputs_on") or (
            method == "configure_channel" and arguments.get("output") is True)
        if switches_on and not output_approved:
            problems.append("%s.%s closes the output switch; that needs the owner's word "
                            "for this run (--psu-output-approved)" % (alias, method))
        if method == "write_raw":
            problems.extend(_raw_supply_problems(alias, arguments.get("command"), parameters))
    return problems


def _raw_supply_problems(alias: str, command: Any, parameters: Dict[str, Any]) -> List[str]:
    if isinstance(command, dict) and "param" in command:
        command = str(command.get("format", "{}")).format(parameters.get(command["param"]))
    # Raw OUT0 opens the one output switch and keeps both setpoints, as
    # all_outputs_off does, so it is allowed; psu.output_off is refused
    # because it parks a channel at 0 V.
    text = str(command).strip().upper()
    if text.startswith(("TRACK", "OUT1", "*RST")):
        return ["%s.write_raw %r is not allowed on the bench" % (alias, command)]
    match = re.match(r"VSET[12]:\s*([0-9.]+)", text)
    if match and not SUPPLY_WINDOW[0] <= float(match.group(1)) <= SUPPLY_WINDOW[1]:
        return ["%s.write_raw %r is outside the supply window" % (alias, command)]
    return []


def _unit_names(unit: Dict[str, Any]) -> set:
    ident = str(unit["id"]).upper()
    return {ident, "0X%s" % ident, str(unit["address"]).upper(), "KAPPA_%s" % ident}


def _shown(value: Any) -> str:
    return ("0X%06X" % value) if isinstance(value, int) else str(value).strip().upper()


def sensor_problems(text: str, parameters: Dict[str, Any], unit: Dict[str, Any]) -> List[str]:
    """Where a specification would reset, reflash or crash a sensor that is
    not the J-Link unit. *text* is the specification's, with the text of any
    command document it runs.

    The sensor is named by ``sensor_id``, ``sensor_address`` or
    ``sensor_name`` (the DFU target, ``KAPPA_<id>``); each one given must be
    the J-Link unit's, and a run that names none is refused, since it cannot
    be told which sensor it would reset."""
    upper = text.upper()
    problems = ["%r is never sent on this bench" % command
                for command in FORBIDDEN_COMMANDS if command in upper]
    if not any(command in upper for command in UNIT_ONLY_COMMANDS):
        return problems
    allowed = _unit_names(unit)
    named = [name for name in ("sensor_id", "sensor_address", "sensor_name")
             if parameters.get(name) not in (None, "")]
    if not named:
        problems.append("it resets or reflashes a sensor and names none (sensor_id, "
                        "sensor_address or sensor_name): it cannot be shown to be the J-Link "
                        "unit %s" % unit["id"])
    for name in named:
        if _shown(parameters[name]) not in allowed:
            problems.append("it resets or reflashes a sensor, and %s is %s, not the J-Link "
                            "unit %s" % (name, parameters[name], unit["id"]))
    return problems


def _option(arguments: Sequence[str], *names: str) -> Optional[str]:
    for index, argument in enumerate(arguments[:-1]):
        if argument in names:
            return arguments[index + 1]
    return None


def cli_problems(arguments: Sequence[str], unit: Dict[str, Any],
                 output_approved: bool) -> List[str]:
    """Where a ``benchtools`` command line would break the owner's limits:
    the supply's window and its output switch, and the sensor commands for
    the J-Link unit only."""
    arguments = [str(argument) for argument in arguments]
    tool = arguments[0] if arguments else ""
    problems: List[str] = []
    if tool == "psu":
        verb = next((a for a in arguments[1:] if a in ("set", "on", "off")), None)
        volts = _option(arguments, "--voltage", "-V")
        if verb == "set" and volts is not None and not (
                SUPPLY_WINDOW[0] <= float(volts) <= SUPPLY_WINDOW[1]):
            problems.append("psu set %s V is outside %.1f to %.1f V" % ((volts,) + SUPPLY_WINDOW))
        if (verb == "on" or "--on" in arguments) and not output_approved:
            problems.append("psu switches the output on; that needs the owner's word for this "
                            "run (--psu-output-approved)")
        if verb == "off" and arguments[-1] in ("1", "2"):
            problems.append("psu off %s parks the channel at 0 V; use psu off with no channel"
                            % arguments[-1])
    if tool == "ble":
        if "--update" in arguments:
            problems.append("ble firmware --update reflashes the dongle; not in this campaign")
        verb = next((a for a in arguments[1:] if a in ("cmd", "script")), None)
        if verb:
            text = " ".join(arguments)
            document = arguments[-1]
            if verb == "script" and Path(document).is_file():
                text += Path(document).read_text(encoding="utf-8")
            target = {"sensor_address": _option(arguments, "--addr"),
                      "sensor_id": _option(arguments, "--select")}
            problems += sensor_problems(text, {k: v for k, v in target.items() if v}, unit)
    return problems


#: The programs a ``command`` step may run; anything else is refused by
#: ``check``, since its effect on the bench cannot be read from the file.
ALLOWED_COMMANDS = (("{python}", "{root}/scripts/kepler_reference.py"),
                    ("{python}", "-m", "pytest"),
                    ("gh", "run", "list"))


# ----------------------------------------------------------------------------
# Running an item
# ----------------------------------------------------------------------------

def _kepler_reference():
    """scripts/kepler_reference.py, for its spec_copy."""
    spec = importlib.util.spec_from_file_location("kepler_reference",
                                                  ROOT / "scripts" / "kepler_reference.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def git_state() -> Dict[str, Any]:
    """The checkout's commit, describe and whether a tracked file changed."""
    def git(*arguments: str) -> Optional[str]:
        try:
            completed = subprocess.run(["git", "-C", str(ROOT)] + list(arguments),
                                       capture_output=True, text=True, check=False)
        except OSError:
            return None
        return completed.stdout.strip() if completed.returncode == 0 else None
    commit = git("rev-parse", "HEAD")
    if not commit:
        return {"commit": None, "describe": None, "clean": None,
                "note": "no git: the run is from an export, not a checkout"}
    return {"commit": commit, "describe": git("describe", "--always", "--tags"),
            "clean": git("status", "--porcelain", "--untracked-files=no") == ""}


def _values(campaign: Dict[str, Any], given: Dict[str, str], simulate: bool) -> Dict[str, str]:
    values = {name: str(value) for name, value in campaign["resources"].items()}
    if simulate:
        values.update({name: "sim://" for name in values if name not in ("gdb", "device")})
        values.setdefault("backups", "backups")
        values.setdefault("backup", "backups")
        values.setdefault("kepler_clone", "kepler-clone")
        values.setdefault("dongle_manifest", str(ROOT / "firmware" / "nordic_dongle" / "_build"))
        values.setdefault("sit22_junit", str(ROOT / "docs" / "aspice" / "qualification"
                                             / "2026-10-04" / "qs03.junit.xml"))
    values.update(given)
    values["python"] = sys.executable
    values["root"] = str(ROOT)
    values["bench"] = str(ROOT / (campaign["simulated_bench"] if simulate else campaign["bench"]))
    return values


def _fill(text: str, values: Dict[str, str], missing: List[str]) -> str:
    def replace(match: "re.Match[str]") -> str:
        name = match.group(1)
        if name not in values:
            missing.append(name)
            return match.group(0)
        return values[name]
    return _PLACEHOLDER.sub(replace, text)


def plan(item: Dict[str, Any], campaign: Dict[str, Any], given: Dict[str, str],
         simulate: bool) -> List[Dict[str, Any]]:
    """The item's steps with every {name} filled in and the operator's
    parameters applied; raises Refused on what is missing or TBD."""
    values = _values(campaign, given, simulate)
    missing: List[str] = []
    tbd: List[str] = []
    steps: List[Dict[str, Any]] = []
    for step in item.get("steps") or []:
        kind = step_kind(step)
        filled = dict(step)
        if kind in ("cli", "command", "judge"):
            filled[kind] = [_fill(str(part), values, missing) for part in step[kind]]
            filled["env"] = {key: _fill(str(value), values, missing)
                             for key, value in (step.get("env") or {}).items()}
            tbd += [part for part in filled[kind] + list(filled["env"].values()) if _is_tbd(part)]
        if kind == "spec":
            declared = _spec_parameters(ROOT / step["spec"])
            parameters = {} if simulate else dict(step.get("parameters") or {})
            parameters.update({name: _typed(value) for name, value in given.items()
                               if name in declared})
            filled["parameters"] = parameters
            tbd += ["%s=%s" % (name, value) for name, value in parameters.items() if _is_tbd(value)]
        steps.append(filled)
    if missing:
        raise Refused("no value for %s: give each with --param name=value"
                      % ", ".join(sorted(set(missing))))
    if tbd and not simulate:
        raise Refused("still TBD: %s" % ", ".join(sorted(set(tbd))))
    return steps


def _typed(value: str) -> Any:
    try:
        return json.loads(value)
    except ValueError:
        return value


def refusals(item: Dict[str, Any], steps: Sequence[Dict[str, Any]], campaign: Dict[str, Any],
             options: argparse.Namespace) -> List[str]:
    """Why the hardware run of *item* must not start; empty when it may."""
    problems: List[str] = []
    if item.get("owner_present") and not options.owner_present:
        problems.append("%s needs the owner at the bench (--owner-present)" % item["id"])
    for step in steps:
        if step_kind(step) == "cli":
            approved = bool(step.get("psu_output")) and options.psu_output_approved
            problems += ["%s: %s" % (" ".join(step["cli"][:2]), p) for p in
                         cli_problems(step["cli"], campaign["jlink_unit"], approved)]
        if step_kind(step) != "spec" or step.get("simulate"):
            continue
        path = ROOT / step["spec"]
        data = _yaml().safe_load(path.read_text(encoding="utf-8"))
        parameters = dict(data.get("parameters") or {}, **step["parameters"])
        approved = bool(step.get("psu_output")) and options.psu_output_approved
        bench = bench_drivers(ROOT / (step.get("bench") or campaign["bench"]))
        absent = step.get("expect_missing")
        if absent and absent in bench:
            problems.append("%s asks for %r to show the refusal of a missing instrument, and "
                            "the bench has one now: give it an instrument the bench lacks"
                            % (step["spec"], absent))
        problems += ["%s needs instrument %r, which %s does not have yet"
                     % (step["spec"], alias, step.get("bench") or campaign["bench"])
                     for alias in aliases_used(data) if alias not in bench and alias != absent]
        problems += ["%s: %s" % (step["spec"], p)
                     for p in supply_problems(data, parameters, approved, bench)]
        text = path.read_text(encoding="utf-8")
        document = parameters.get("document")
        if isinstance(document, str) and (ROOT / document).is_file():
            text += (ROOT / document).read_text(encoding="utf-8")
        problems += ["%s: %s" % (step["spec"], p)
                     for p in sensor_problems(text, parameters, campaign["jlink_unit"])]
    return problems


def _stem(step: Dict[str, Any], index: int) -> str:
    kind = step_kind(step)
    if kind == "spec":
        name = Path(step["spec"]).stem + ("_simulated" if step.get("simulate") else "")
    else:
        name = kind
    return "%02d_%s" % (index, name)


def _environment(extra: Optional[Dict[str, str]] = None) -> Dict[str, str]:
    environment = dict(os.environ)
    environment["PYTHONPATH"] = os.pathsep.join(
        [str(ROOT)] + [part for part in [environment.get("PYTHONPATH", "")] if part])
    environment.update(extra or {})
    return environment


def _captured(command: Sequence[str], folder: Path, log: Path,
              environment: Dict[str, str]) -> int:
    completed = subprocess.run(list(command), cwd=str(folder), env=environment,
                               capture_output=True, text=True, check=False)
    output = "$ %s\n%s%s" % (" ".join(command), completed.stdout, completed.stderr)
    log.write_text(output, encoding="utf-8")
    sys.stdout.write(output)
    return completed.returncode


def _spec_command(step: Dict[str, Any], folder: Path, stem: str, campaign: Dict[str, Any],
                  options: argparse.Namespace) -> List[str]:
    source = ROOT / step["spec"]
    spec = source
    if step["parameters"]:
        spec = _kepler_reference().spec_copy(source, folder / (stem + ".spec.yaml"),
                                             step["parameters"])
    bench = campaign["simulated_bench"] if options.simulate else (
        step.get("bench") or campaign["bench"])
    command = [sys.executable, "-m", "benchtools", "run", str(spec), "--bench", str(ROOT / bench)]
    if step.get("simulate") and not options.simulate:
        command.append("--simulate")
    for name in step.get("tests") or []:
        command += ["--test", name]
    if step.get("control") is not None:
        command += ["--control", str(step["control"])]
    if options.acknowledge and not step.get("no_terminal"):
        command.append("--acknowledge")
    command += ["--event-log", stem + ".events.jsonl", "--markdown", stem + ".md",
                "--json", stem + ".json", "--junit", stem + ".junit.xml"]
    return command


_EXPECTED = re.compile(r"\(expected (PASS|FAIL|ERROR|SKIP)\)")


def spec_verdict(record_path: Path, spec_path: Path,
                 selected: Sequence[str] = ()) -> Tuple[bool, str]:
    """Whether a specification run came out as its tests say it should.

    A test named "... (expected ERROR)" (or FAIL) must end so; every other
    test must PASS. ``benchtools run`` exits 1 for any FAIL or ERROR, so its
    exit status cannot tell an expected refusal from a real one: the run's
    JSON can. A run stopped in setup has no cases; it is as expected only
    when every test it would have run expects ERROR (QS-06a)."""
    if not record_path.is_file():
        return False, "no JSON record: %s" % record_path.name
    record = json.loads(record_path.read_text(encoding="utf-8"))
    cases = record.get("cases") or []
    if not cases:
        data = _yaml().safe_load(spec_path.read_text(encoding="utf-8"))
        names = [str(test.get("name", "")) for test in data.get("tests") or []
                 if not selected or str(test.get("name", "")) in selected]
        wanted = [_EXPECTED.search(name) for name in names]
        verdict = bool(names) and all(m and m.group(1) == "ERROR" for m in wanted)
        return verdict, "%s, no cases run: %s" % (record.get("status"),
                                                  record.get("setup_error") or "-")
    if selected:
        cases = [case for case in cases if case.get("name") in selected]
    wrong = []
    for case in cases:
        match = _EXPECTED.search(str(case.get("name", "")))
        wanted = match.group(1) if match else "PASS"
        if case.get("status") != wanted:
            wrong.append("%r is %s, expected %s" % (case.get("name"), case.get("status"), wanted))
    text = "%d cases, %s" % (len(cases), "; ".join(wrong) if wrong else "each as expected")
    return not wrong, text


def _ask(text: str, options: argparse.Namespace, answers: Tuple[str, ...]) -> str:
    if options.simulate:
        print("campaign: %s -> simulated" % text)
        return "simulated"
    while True:
        reply = input("campaign: %s [%s] " % (text, "/".join(answers))).strip().lower()
        if reply in answers:
            return reply


def run_step(step: Dict[str, Any], index: int, folder: Path, campaign: Dict[str, Any],
             options: argparse.Namespace) -> Dict[str, Any]:
    """Run one step in *folder*; what it came to."""
    kind = step_kind(step)
    stem = _stem(step, index)
    record: Dict[str, Any] = {"step": index, "kind": kind}
    expected_exit = int(step.get("expect_exit", 0))
    if options.simulate and step.get("no_terminal"):
        expected_exit = 0  # a simulated bench passes a specification's warning
    if kind in ("check", "pause"):
        record["text"] = step[kind]
        if kind == "pause":
            if not options.simulate:
                input("campaign: %s - press Enter when done " % step[kind])
            record["answer"] = "done"
        else:
            record["answer"] = _ask(step[kind], options, ("yes", "no", "blocked"))
        record["ok"] = record["answer"] in ("yes", "done", "simulated")
        return record
    environment = _environment(step.get("env"))
    if kind == "cli":
        command = [sys.executable, "-m", "benchtools"] + list(step["cli"])
        status = _captured(command, folder, folder / (stem + ".txt"), environment)
    elif kind == "judge":
        command = [sys.executable, str(Path(__file__).resolve()), "judge"] + list(step["judge"])
        status = _captured(command, folder, folder / (stem + ".txt"), environment)
    elif kind == "command":
        command = list(step["command"])
        if step.get("terminal"):
            status = subprocess.run(command, cwd=str(folder), env=environment,
                                    check=False).returncode
        else:
            status = _captured(command, folder, folder / (stem + ".txt"), environment)
    else:
        command = _spec_command(step, folder, stem, campaign, options)
        stdin = subprocess.DEVNULL if step.get("no_terminal") else None
        print("campaign: %s" % " ".join(command), flush=True)
        status = subprocess.run(command, cwd=str(folder), env=environment, stdin=stdin,
                                check=False).returncode
        if "expect_exit" not in step:
            ok, text = spec_verdict(folder / (stem + ".json"), ROOT / step["spec"],
                                    step.get("tests") or ())
            record.update({"command": command, "exit": status, "verdict": text, "ok": ok})
            return record
    record.update({"command": command, "exit": status, "expected_exit": expected_exit,
                   "ok": status == expected_exit})
    return record


def _set_aside(folder: Path) -> Optional[Path]:
    """Move an earlier attempt out of the way, never over another."""
    if not folder.exists() or not any(folder.iterdir()):
        return None
    attempts = folder.parent / "attempts"
    attempts.mkdir(parents=True, exist_ok=True)
    number = 1
    while (attempts / ("%s_%d" % (folder.name, number))).exists():
        number += 1
    target = attempts / ("%s_%d" % (folder.name, number))
    shutil.move(str(folder), str(target))
    return target


def run_item(item_id: str, options: argparse.Namespace, campaign: Dict[str, Any]) -> int:
    """Run one item; its exit status."""
    item = items_by_id(campaign).get(item_id)
    if item is None:
        raise Refused("%s is not in the campaign" % item_id)
    if item.get("not_performed"):
        raise Refused("%s is not performed: %s" % (item_id, item["not_performed"]))
    if item.get("inspection"):
        raise Refused("%s is an inspection with nothing to run; its record is %s"
                      % (item_id, item["inspection"]))
    if item.get("procedure"):
        raise Refused("%s is bench preparation by hand: %s" % (item_id, item["procedure"]))
    given = dict(options.param or [])
    steps = plan(item, campaign, given, options.simulate)
    if not options.simulate:
        problems = refusals(item, steps, campaign, options)
        if problems:
            raise Refused("; ".join(problems))
    folder = Path(options.out).resolve() / item_id
    earlier = _set_aside(folder)
    folder.mkdir(parents=True, exist_ok=True)
    started = datetime.datetime.now(datetime.timezone.utc)
    record: Dict[str, Any] = {
        "item": item_id, "title": item["title"], "campaign": campaign["campaign"],
        "simulated": bool(options.simulate), "started": started.isoformat(timespec="seconds"),
        "git": git_state(), "parameters_given": given,
        "owner_present": bool(options.owner_present),
        "psu_output_approved": bool(options.psu_output_approved),
        "earlier_attempt": str(earlier) if earlier else None, "steps": []}
    status = 0
    for index, step in enumerate(steps, start=1):
        outcome = run_step(step, index, folder, campaign, options)
        record["steps"].append(outcome)
        if not outcome["ok"]:
            status = 1
            if step.get("stop_on_failure"):
                record["stopped_at"] = index
                break
    record["finished"] = datetime.datetime.now(datetime.timezone.utc).isoformat(
        timespec="seconds")
    record["result"] = "every step as expected" if status == 0 else "a step was not as expected"
    (folder / "run.json").write_text(json.dumps(record, indent=2), encoding="utf-8")
    print("campaign: %s - %s (%s)" % (item_id, record["result"], folder))
    return status


# ----------------------------------------------------------------------------
# Judges: what a step's limit cannot compare
# ----------------------------------------------------------------------------

def _columns(path: Path) -> Dict[str, List[float]]:
    with path.open(newline="", encoding="utf-8") as handle:
        rows = list(csv.reader(handle))
    header, body = rows[0], rows[1:]
    return {name: [float(row[i]) for row in body] for i, name in enumerate(header)}


def _rising(values: Sequence[float], threshold: float) -> List[int]:
    return [i for i in range(1, len(values)) if values[i - 1] < threshold <= values[i]]


def judge_edges(path: Path, logic: str, analog: str, threshold: float,
                max_samples: float) -> Tuple[bool, str]:
    """The first rising logic edge against the analogue crossing nearest it."""
    columns = _columns(path)
    logic_edges = _rising(columns[logic], 0.5)
    analog_edges = _rising(columns[analog], threshold)
    if not logic_edges or not analog_edges:
        return False, "no rising edge on %s or %s" % (logic, analog)
    edge = logic_edges[0]
    nearest = min(analog_edges, key=lambda i: abs(i - edge))
    times = columns["time_s"]
    interval = times[1] - times[0]
    delay = nearest - edge
    verdict = abs(delay) <= max_samples
    return verdict, ("%s rises at sample %d, %s crosses %.3g V at sample %d: %+d samples "
                     "(%+.3g s), limit %g samples" % (logic, edge, analog, threshold, nearest,
                                                     delay, delay * interval, max_samples))


def judge_freq(path: Path, column: str, nominal: float, tolerance_pct: float) -> Tuple[bool, str]:
    """The frequency of one column from its rising crossings of its mean."""
    columns = _columns(path)
    values, times = columns[column], columns["time_s"]
    middle = (max(values) + min(values)) / 2.0
    hysteresis = (max(values) - min(values)) * 0.1
    crossings, armed = [], False
    for i, value in enumerate(values):
        if value < middle - hysteresis:
            armed = True
        elif armed and value >= middle:
            crossings.append(times[i])
            armed = False
    if len(crossings) < 3:
        return False, "%d rising crossings in %s: too few to measure" % (len(crossings), column)
    frequency = (len(crossings) - 1) / (crossings[-1] - crossings[0])
    error = abs(frequency - nominal) / nominal * 100.0
    return error <= tolerance_pct, ("%s: %.6g Hz over %d periods, %.3g %% from %g Hz, limit %g %%"
                                    % (column, frequency, len(crossings) - 1, error, nominal,
                                       tolerance_pct))


def junit_counts(path: Path) -> Dict[str, int]:
    """A JUnit file's tests, failures, errors and skipped, summed over its suites."""
    root = ElementTree.parse(str(path)).getroot()
    suites = [root] if root.tag == "testsuite" else list(root.iter("testsuite"))
    return {key: sum(int(suite.get(key, 0)) for suite in suites)
            for key in ("tests", "failures", "errors", "skipped")}


def json_counts(path: Path) -> Dict[str, int]:
    """The same counts from a run's JSON record."""
    record = json.loads(path.read_text(encoding="utf-8"))
    statuses = [case.get("status") for case in record.get("cases") or []]
    return {"tests": len(statuses), "failures": statuses.count("FAIL"),
            "errors": statuses.count("ERROR"), "skipped": statuses.count("SKIP")}


def judge_junit(path: Path) -> Tuple[bool, str]:
    """A hardware run's JUnit read as CI reads it, against the run's JSON."""
    counts = junit_counts(path)
    sibling = path.with_name(path.name[:-len(".junit.xml")] + ".json")
    text = "%s: %d tests, %d failures, %d errors, %d skipped" % (
        path.name, counts["tests"], counts["failures"], counts["errors"], counts["skipped"])
    if not sibling.is_file():
        return True, text + "; no JSON beside it to compare"
    other = json_counts(sibling)
    if other != counts:
        return False, text + "; the JSON says %r" % other
    return True, text + "; the JSON agrees"


# ----------------------------------------------------------------------------
# Run sheets
# ----------------------------------------------------------------------------

def _command_text(step: Dict[str, Any], values: Dict[str, str]) -> str:
    kind = step_kind(step)
    missing: List[str] = []
    if kind == "cli":
        parts = ["python -m benchtools"] + [_quote(_fill(str(p), values, missing))
                                            for p in step["cli"]]
    elif kind == "judge":
        parts = ["python scripts/campaign.py judge"] + [_quote(str(p)) for p in step["judge"]]
    elif kind == "command":
        parts = [_quote(_fill(str(p), values, missing)) for p in step["command"]]
        if step.get("env"):
            parts = ["%s=%s" % (k, _fill(str(v), values, missing))
                     for k, v in step["env"].items()] + parts
    else:
        parts = ["python -m benchtools run", step["spec"]]
        if step.get("bench"):
            parts += ["--bench", step["bench"]]
        if step.get("simulate"):
            parts.append("--simulate")
        for name in step.get("tests") or []:
            parts += ["--test", _quote(name)]
        if step.get("parameters"):
            parts.append("with " + ", ".join("%s=%s" % (k, v)
                                             for k, v in step["parameters"].items()))
        if step.get("no_terminal"):
            parts.append("(no terminal, no --acknowledge: exit %s expected)"
                         % step.get("expect_exit", 0))
        if step.get("control") is not None:
            parts.append("--control %s" % step["control"])
        if step.get("psu_output"):
            parts.append("(needs --psu-output-approved)")
    return " ".join(parts)


def _quote(text: str) -> str:
    return '"%s"' % text if (" " in text or not text) else text


def _requirements(item: Dict[str, Any]) -> str:
    names = [str(r) for r in item.get("requirements") or []]
    return ", ".join(names) if names else "None of its own"


def sheet(level: str, campaign: Dict[str, Any]) -> str:
    """The run sheet of one level, as markdown."""
    values = {name: str(value) for name, value in campaign["resources"].items()}
    values.update({"python": "python", "root": ".", "bench": campaign["bench"]})
    items = [item for item in campaign["items"] if item["level"] == level]
    prep = [item for item in campaign["items"] if item["level"] == "prep"]
    title = {"SYS.4": "SYS.4 Run Sheet - ETB-SIT-01 to -25",
             "SYS.5": "SYS.5 Run Sheet - QS-01 to QS-20"}[level]
    source = {"SYS.4": "ETB-SYS4-001 §5 and §5.2", "SYS.5": "ETB-SYS5-001 §5 and §4.1"}[level]
    lines = [
        "# %s (campaign %s, #%s)" % (title, campaign["campaign"], campaign["issue"]),
        "",
        "Written by `python scripts/campaign.py sheet %s` from" % level,
        "`specs/qualification/campaign_v0.05.0000.yaml`. Do not edit it by hand:",
        "change the campaign file and write the sheet again (`tests/test_campaign.py`",
        "fails while they disagree).",
        "",
        "Prepared at the desk on 2026-12-13 for %s. **Nothing on this sheet has" % source,
        "been run on hardware.** Each item is run with",
        "`python scripts/campaign.py run <ID> --out <folder>`, which keeps the evidence",
        "and refuses a run that breaks the owner's limits (see the campaign's",
        "[README](README.md)). The bench rules of `docs/User_Manual.md` §4.3 and §8.2",
        "apply to every item, whatever its own safety notes say.",
        "",
        "Values marked TBD are not known yet; the runner refuses a hardware run",
        "while an item still holds one. Times are planned minutes, not measured.",
        "",
        "## Summary",
        "",
        "| ID | Title | Day | Minutes | Needs | Owner present |",
        "|---|---|---|---|---|---|",
    ]
    for item in items:
        lines.append("| %s | %s | %s | %s | %s | %s |" % (
            item["id"], item["title"], item["day"] or "-", item["minutes"] or "-",
            ", ".join(item.get("needs") or []) or "-",
            "yes" if item.get("owner_present") else "-"))
    total = sum(int(item["minutes"]) for item in items)
    lines += ["", "Planned in all: %d minutes (%.1f h)." % (total, total / 60.0), ""]
    skipped = [item for item in items if item.get("not_performed")]
    if skipped:
        lines += ["## Not performed", "",
                  "ETB-DEV-004 is to be narrowed to these; this sheet does not change it.", ""]
        lines += ["- **%s**: %s" % (item["id"], item["not_performed"]) for item in skipped]
        lines.append("")
    if level == "SYS.4":
        lines += ["## Preparation items", ""]
        lines += _item_sections(prep, values)
    lines += ["## Items", ""]
    lines += _item_sections(items, values)
    return "\n".join(lines).rstrip() + "\n"


def _item_sections(items: Sequence[Dict[str, Any]], values: Dict[str, str]) -> List[str]:
    lines: List[str] = []
    for item in items:
        lines += ["### %s - %s" % (item["id"], item["title"]), ""]
        facts = [("Interface", item.get("interface")),
                 ("Requirements", _requirements(item) if item["level"] != "prep" else None),
                 ("Day", item["day"] or None), ("Planned", "%s min" % item["minutes"]
                                                if item["minutes"] else None),
                 ("Needs", ", ".join(item.get("needs") or []) or None),
                 ("Owner at the bench", "yes" if item.get("owner_present") else None),
                 ("Destructive", "yes - the J-Link unit" if item.get("destructive") else None),
                 ("Not performed", item.get("not_performed")),
                 ("Record", item.get("inspection")),
                 ("Procedure", item.get("procedure"))]
        lines += ["| | |", "|---|---|"]
        lines += ["| %s | %s |" % (name, value) for name, value in facts if value]
        lines.append("")
        if item.get("wiring"):
            lines += ["**Wiring and configuration.** %s" % " ".join(str(item["wiring"]).split()),
                      ""]
        if item.get("steps"):
            lines += ["**Steps.**", ""]
            for index, step in enumerate(item["steps"], start=1):
                kind = step_kind(step)
                if kind in ("check", "pause"):
                    word = "Check" if kind == "check" else "Do"
                    lines.append("%d. %s: %s." % (index, word, str(step[kind]).rstrip(".")))
                else:
                    lines.append("%d. `%s`" % (index, _command_text(step, values)))
            lines.append("")
        lines += ["**Expected.**", ""] + ["- %s" % " ".join(str(e).split())
                                         for e in item.get("expected") or []]
        lines += ["", "**Safety.**", ""] + ["- %s" % " ".join(str(s).split())
                                           for s in item.get("safety") or []]
        lines.append("")
    return lines


# ----------------------------------------------------------------------------
# Command line
# ----------------------------------------------------------------------------

def _parameter(text: str) -> Tuple[str, str]:
    name, separator, value = text.partition("=")
    if not separator or not name:
        raise argparse.ArgumentTypeError("expected name=value, got %r" % text)
    return name, value


def build_parser() -> argparse.ArgumentParser:
    """The command line."""
    summary = __doc__.split("\n\n", maxsplit=1)[0]
    parser = argparse.ArgumentParser(prog="campaign", description=summary)
    parser.add_argument("--campaign", type=Path, default=CAMPAIGN)
    commands = parser.add_subparsers(dest="command", required=True)
    listing = commands.add_parser("list", help="the items, by day")
    listing.add_argument("--day", type=int)
    commands.add_parser("check", help="check the campaign file")
    running = commands.add_parser("run", help="run one item and keep its evidence")
    running.add_argument("item")
    running.add_argument("--out", required=True, help="the folder for the evidence")
    running.add_argument("--simulate", action="store_true")
    running.add_argument("--param", action="append", type=_parameter, metavar="NAME=VALUE")
    running.add_argument("--owner-present", action="store_true",
                         help="the owner is at the bench for this run")
    running.add_argument("--psu-output-approved", action="store_true",
                         help="the owner has said the supply's output may be switched on "
                              "for this run")
    running.add_argument("--acknowledge", action="store_true",
                         help="passed to benchtools run: only on the owner's word")
    sheets = commands.add_parser("sheet", help="write a run sheet")
    sheets.add_argument("level", choices=("SYS.4", "SYS.5"))
    sheets.add_argument("--output", type=Path)
    judges = commands.add_parser("judge", help="judge what a limit cannot")
    kinds = judges.add_subparsers(dest="kind", required=True)
    edges = kinds.add_parser("edges")
    edges.add_argument("csv", type=Path)
    edges.add_argument("--logic", required=True)
    edges.add_argument("--analog", required=True)
    edges.add_argument("--threshold", type=float, required=True)
    edges.add_argument("--max-samples", type=float, required=True)
    freq = kinds.add_parser("freq")
    freq.add_argument("csv", type=Path)
    freq.add_argument("--column", required=True)
    freq.add_argument("--nominal", type=float, required=True)
    freq.add_argument("--tolerance-pct", type=float, required=True)
    junit = kinds.add_parser("junit")
    junit.add_argument("xml", type=Path)
    return parser


def _judge(options: argparse.Namespace) -> int:
    if options.kind == "edges":
        verdict, text = judge_edges(options.csv, options.logic, options.analog,
                                    options.threshold, options.max_samples)
    elif options.kind == "freq":
        verdict, text = judge_freq(options.csv, options.column, options.nominal,
                                   options.tolerance_pct)
    else:
        verdict, text = judge_junit(options.xml)
    print("%s: %s" % ("PASS" if verdict else "FAIL", text))
    return 0 if verdict else 1


def main(argv: Optional[Sequence[str]] = None) -> int:
    """Entry point; the exit status."""
    options = build_parser().parse_args(argv)
    campaign = load_campaign(options.campaign)
    if options.command == "list":
        for item in campaign["items"]:
            if options.day is None or item["day"] == options.day:
                print("%-14s day %s  %3s min  %s" % (item["id"], item["day"], item["minutes"],
                                                     item["title"]))
        return 0
    if options.command == "check":
        problems = check_campaign(campaign)
        for problem in problems:
            print("campaign: %s" % problem)
        return 1 if problems else 0
    if options.command == "sheet":
        text = sheet(options.level, campaign)
        if options.output:
            options.output.write_text(text, encoding="utf-8")
        else:
            sys.stdout.write(text)
        return 0
    if options.command == "judge":
        return _judge(options)
    try:
        return run_item(options.item, options, campaign)
    except Refused as refusal:
        print("campaign: refused: %s" % refusal, file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
