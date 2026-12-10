#!/usr/bin/env python3
"""The Kepler reference run, in one command (#239, QS-20, RR11).

    python scripts/kepler_reference.py --bench benches/bench_pc.yaml \\
        --kepler <innovateuk-sensor clone> --sensor-id 5C168B \\
        --sensor-address CE:CD:99:EE:91:C1

Qualifies the bench against the Kepler firmware named for the release
(ETB-SUP8-001 §5.6, RR11): back the J-Link sensor up, program the reference
image, run a fixed subset of Kepler's automated set from a clone of
innovateuk-sensor at a pinned ref, restore the sensor from the backup and
check that it reports what it did before.

The run file (``specs/qualification/kepler_reference_run.yaml`` by default)
names the firmware, its SHA-256 and RD VERSION, the innovateuk-sensor ref and
commit, the unit the subset is written for, and the subset itself. Before any
instrument is opened the run is refused (exit 2) unless:

* the firmware file's SHA-256 is the run file's;
* the clone is at the run file's commit, with no change to a tracked file,
  and holds every file of the subset;
* ``--sensor-id`` is the run file's unit.

Then the probe's sensor is checked, before anything is backed up or
programmed: ``benchtools jlink read 0x10001080 4`` reads the ID word in its
UICR, and ``benchtools jlink reset --run`` lets the core run again. The run
is refused (exit 2) unless the word is a valid record of ``--sensor-id``. On
a simulated probe (resource ``sim://``) the word is the simulator's own,
``0A1B2C``, which is what is expected there.

Then each step is a ``benchtools`` command of its own, started with this
Python, the ``benchtools`` of this checkout first on its path, so that each
releases the dongle's port and the J-Link when it ends:

1. ``benchtools run`` on a copy of ``specs/qualification/kepler_reference.yaml``
   with the run's values (the sensor, the firmware, its version), with
   ``--stop-on-error``: setup checks that the sensor at the address answers
   ``RD ID`` with ``--sensor-id`` (a setup step that does not pass stops the
   run before any test); the sensor's replies recorded, the backup, the
   reference image programmed with the sensor ID kept, the version checked;
2. if that passed, each item of the subset from the clone, in order: a
   command document through ``benchtools ble --resource <dongle> script``
   with ``SENSOR_ID``, a specification through ``benchtools run`` against
   the bench file. A failing item does not stop the next;
3. whenever step 1 wrote a backup - whatever happened after it, an
   interruption included - ``benchtools run`` on a copy of
   ``specs/qualification/kepler_reference_restore.yaml`` with that backup and
   the replies step 1 recorded: the restore and the restore check.

Each step runs in its own folder under the run's folder,
``results/kepler_reference/<UTC time>/`` by default, never in the clone. The
copies of the two specifications are written there too. ``summary.json`` and
``summary.md`` there name the ``benchtools`` version and commit, the
innovateuk-sensor ref and commit, the Kepler plugin's ref, the firmware and
its SHA-256, and each step's result.

Warnings are not acknowledged unless ``--acknowledge`` is given: each
``benchtools run`` asks at the terminal, so the operator confirms each one.
Exit status: 0 when every step passed, 1 when one did not, 2 when the run was
refused before anything was backed up or programmed.

Traces to: ETB-SUP8-001 §5.6 (RR11), ETB-SYS5-001 QS-20, issue #239.
"""

from __future__ import annotations

import argparse
import datetime
import hashlib
import json
import os
import re
import subprocess
import sys
import traceback
from pathlib import Path
from typing import Any, Callable, Dict, List, Optional, Sequence, Set, Tuple

ROOT = Path(__file__).resolve().parents[1]

RUN_FILE = ROOT / "specs" / "qualification" / "kepler_reference_run.yaml"
BEFORE_SPEC = ROOT / "specs" / "qualification" / "kepler_reference.yaml"
RESTORE_SPEC = ROOT / "specs" / "qualification" / "kepler_reference_restore.yaml"
RESULTS = ROOT / "results" / "kepler_reference"

#: The probe's backup manifest (benchtools.instruments.jlink.backup).
BACKUP_MANIFEST = "jlink_backup.json"

#: The replies the first specification records, by measurement name, and the
#: restore specification's parameter each becomes.
BEFORE_REPLIES = ("before_version", "before_sha", "before_id", "before_config")

#: The nRF52 UICR word holding the sensor ID: a validity byte (0x00 when
#: valid) and then the ID's three bytes, most significant first.
ID_ADDRESS = 0x10001080

#: The ID the simulated probe's UICR holds
#: (benchtools.instruments.jlink.simfirmware.SIMULATED_DEVICE_ID).
SIMULATED_PROBE_ID = "0A1B2C"

#: What a benchtools command's exit status means (Bench_Runner_Guide §6.1).
EXIT_STATUS = {0: "PASS", 1: "FAIL", 2: "ERROR", 3: "REFUSED"}

KINDS = ("document", "spec")

#: Runs one command in a folder and returns its exit status.
Runner = Callable[[Sequence[str], Path], int]


class Refused(Exception):
    """The run cannot start; nothing was opened."""


# ----------------------------------------------------------------------------
# The run file and the checks made before the bench is touched
# ----------------------------------------------------------------------------
def _yaml():
    try:
        import yaml  # pylint: disable=import-outside-toplevel  # an optional extra
    except ImportError as exc:  # pragma: no cover - the spec extra is installed in CI
        raise Refused("PyYAML is needed (pip install -e .[spec])") from exc
    return yaml


def load_run(path: Path) -> Dict[str, Any]:
    """The run file, checked for the keys the run needs."""
    try:
        data = _yaml().safe_load(Path(path).read_text(encoding="utf-8"))
    except OSError as exc:
        raise Refused("cannot read the run file %s: %s" % (path, exc)) from exc
    if not isinstance(data, dict):
        raise Refused("%s is not a mapping" % path)
    missing = ["firmware.%s" % key for key in ("path", "sha256", "version")
               if not str((data.get("firmware") or {}).get(key, "")).strip()]
    missing += ["kepler.%s" % key for key in ("ref", "commit", "unit", "subset")
                if not (data.get("kepler") or {}).get(key)]
    if missing:
        raise Refused("%s lacks %s" % (path, ", ".join(missing)))
    commit = str(data["kepler"]["commit"]).strip().lower()
    if len(commit) != 40 or any(char not in "0123456789abcdef" for char in commit):
        raise Refused("%s: kepler.commit must be a full 40-character SHA, not %r"
                      % (path, data["kepler"]["commit"]))
    for index, item in enumerate(data["kepler"]["subset"]):
        if not isinstance(item, dict) or item.get("kind") not in KINDS or not item.get("path"):
            raise Refused("%s: subset item %d needs a kind (%s) and a path"
                          % (path, index + 1, " or ".join(KINDS)))
    return data


def file_sha256(path: Path) -> str:
    """The SHA-256 of a file's bytes, in hex."""
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for block in iter(lambda: handle.read(1 << 20), b""):
            digest.update(block)
    return digest.hexdigest()


def check_firmware(run: Dict[str, Any]) -> str:
    """The firmware's SHA-256, refused unless it is the run file's."""
    firmware = run["firmware"]
    path = Path(firmware["path"])
    if not path.is_file():
        raise Refused("the firmware %s does not exist" % path)
    actual = file_sha256(path)
    expected = str(firmware["sha256"]).strip().lower()
    if actual != expected:
        raise Refused("the firmware %s has SHA-256 %s, not the run file's %s"
                      % (path, actual, expected))
    return actual


def _git(repository: Path, *arguments: str) -> str:
    try:
        completed = subprocess.run(["git", "-C", str(repository)] + list(arguments),
                                   capture_output=True, text=True, check=False)
    except OSError as exc:
        raise Refused("git is not available: %s" % exc) from exc
    if completed.returncode != 0:
        raise Refused("git %s in %s failed: %s"
                      % (" ".join(arguments), repository, completed.stderr.strip()))
    return completed.stdout.strip()


def check_kepler(run: Dict[str, Any], clone: Path) -> str:
    """The clone's commit, refused unless it is the run file's, unchanged,
    with every file of the subset."""
    kepler = run["kepler"]
    if not clone.is_dir():
        raise Refused("the innovateuk-sensor clone %s does not exist" % clone)
    head = _git(clone, "rev-parse", "HEAD").lower()
    expected = str(kepler["commit"]).strip().lower()
    if head != expected:
        raise Refused("the clone %s is at %s, not %s (%s); check out the pinned ref"
                      % (clone, head, expected, kepler["ref"]))
    changed = _git(clone, "status", "--porcelain", "--untracked-files=no")
    if changed:
        raise Refused("the clone %s has changes to tracked files, so it is not %s:\n%s"
                      % (clone, kepler["ref"], changed))
    absent = [item["path"] for item in kepler["subset"] if not (clone / item["path"]).is_file()]
    if absent:
        raise Refused("the clone %s lacks %s" % (clone, ", ".join(absent)))
    return head


def check_unit(run: Dict[str, Any], sensor_id: str) -> None:
    """Refuse a sensor the subset is not written for."""
    unit = str(run["kepler"]["unit"]).strip().upper()
    if sensor_id.strip().upper() != unit:
        raise Refused("the subset is written for %s, not %s; check which sensor the probe "
                      "is on (specs/qualification/README.md)" % (unit, sensor_id))


def _instrument(bench: Path, alias: str) -> Dict[str, Any]:
    data = _yaml().safe_load(Path(bench).read_text(encoding="utf-8")) or {}
    instrument = (data.get("instruments") or {}).get(alias) or {}
    if not instrument.get("resource"):
        raise Refused("the bench file %s has no %s" % (bench, alias))
    return instrument


def dongle_resource(bench: Path) -> str:
    """The dongle's resource in the bench file, for ``benchtools ble``."""
    return str(_instrument(bench, "dongle")["resource"])


def probe_command(bench: Path) -> List[str]:
    """``benchtools jlink`` with the bench file's probe: its resource,
    device, serial number and GDB."""
    probe = _instrument(bench, "probe")
    options = probe.get("options") or {}
    command = [sys.executable, "-m", "benchtools", "jlink", "-r", str(probe["resource"])]
    for option, key in (("-d", "device"), ("--serial", "serial"), ("--gdb", "gdb_executable")):
        if options.get(key):
            command += [option, str(options[key])]
    return command


def probe_id(word_hex: str) -> Optional[str]:
    """The sensor ID in the UICR word read at :data:`ID_ADDRESS` (its bytes
    in address order, as hex), or None when the record is not valid."""
    data = bytes.fromhex(word_hex)
    if len(data) != 4 or data[0] != 0x00:
        return None
    return data[1:].hex().upper()


def check_probe(bench: Path, sensor_id: str, folder: Path, runner: Runner) -> Dict[str, Any]:
    """Read the probe's UICR ID word and let the core run again; refused
    unless it is a valid record of *sensor_id* (on a simulated probe, of the
    simulator's ID)."""
    base = probe_command(bench)
    simulated = base[base.index("-r") + 1].startswith("sim://")
    expected = SIMULATED_PROBE_ID if simulated else sensor_id
    code = runner(base + ["--json", "probe_id.json", "read", "0x%08X" % ID_ADDRESS, "4"], folder)
    # The read leaves the core halted; a halted sensor does not advertise.
    reset = runner(base + ["reset", "--run"], folder)
    record = read_record(folder / "probe_id.json") or {}
    word = str(record.get("hex", ""))
    try:
        found = probe_id(word) if code == 0 else None
    except ValueError:
        found = None
    if found is None:
        raise Refused("could not read a valid sensor ID from the probe's UICR at 0x%08X "
                      "(exit %s, read %r); check the J-Link and its sensor"
                      % (ID_ADDRESS, code, word))
    if reset != 0:
        raise Refused("the probe's sensor %s did not reset and run (exit %s)" % (found, reset))
    if found != expected:
        raise Refused("the J-Link is on sensor %s, not %s; check which sensor the probe is on "
                      "(specs/qualification/README.md)" % (found, expected))
    return {"id": found, "word": word, "simulated": simulated, "folder": str(folder)}


# ----------------------------------------------------------------------------
# The steps
# ----------------------------------------------------------------------------
_PARAMETER_LINE = re.compile(r"^  ([A-Za-z_][A-Za-z0-9_]*):(\s.*)?$")
_PLUGIN_LINE = re.compile(r"^  - (.+?)\s*(#.*)?$")


def _rewritten_lines(text: str, source: Path,
                     parameters: Dict[str, Any]) -> Tuple[List[str], Set[str]]:
    """*text*'s lines with the given parameters' lines and the plugin lines
    rewritten, and the names of the parameters written."""
    lines: List[str] = []
    section, written = "", set()
    for line in text.splitlines():
        if line and not line[0].isspace() and not line.startswith("#"):
            section = line.split(":", 1)[0]
        match = _PARAMETER_LINE.match(line) if section == "parameters" else None
        plugin = _PLUGIN_LINE.match(line) if section == "plugins" else None
        if match and match.group(1) in parameters:
            name = match.group(1)
            line = "  %s: %s   # set by scripts/kepler_reference.py" % (
                name, json.dumps(parameters[name]))
            written.add(name)
        elif plugin:
            line = "  - %s" % json.dumps(str((source.parent / plugin.group(1)).resolve()))
        lines.append(line)
    return lines, written


def spec_copy(source: Path, target: Path, parameters: Dict[str, Any]) -> Path:
    """Write *source* to *target* with *parameters* set and its plugins named
    by absolute path, since the copy is not beside them.

    The source's text is copied, and only the lines of those parameters and
    of the plugins are rewritten, so the copy keeps the source's comments and
    its hex literals: a YAML dump wrote ``id_address: 268439680`` for
    ``0x10001080`` (#239). Each new value is written as JSON, which YAML reads
    as the same value. The copy is read back and checked.
    """
    yaml = _yaml()
    text = source.read_text(encoding="utf-8")
    data = yaml.safe_load(text)
    unknown = sorted(set(parameters) - set(data.get("parameters") or {}))
    if unknown:
        raise ValueError("%s has no parameter %s" % (source, ", ".join(unknown)))
    plugins = [str((source.parent / plugin).resolve()) for plugin in data.get("plugins") or []]
    lines, written = _rewritten_lines(text, source, parameters)
    copy = "# Written by scripts/kepler_reference.py from %s.\n%s\n" % (
        source.name, "\n".join(lines))
    expected = dict(data["parameters"], **parameters)
    try:
        check = yaml.safe_load(copy)
    except yaml.YAMLError:          # a rewritten line broke a block scalar
        check = {}
    if (set(parameters) - written or check.get("parameters") != expected
            or (check.get("plugins") or []) != plugins):
        raise ValueError("%s: its parameters or plugins could not be set line by line"
                         % source)
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(copy, encoding="utf-8")
    return target


def run_child(command: Sequence[str], folder: Path) -> int:
    """Run one benchtools command in *folder*, with this checkout's benchtools
    first on its path; the terminal is the child's, so it can ask for a
    warning to be acknowledged."""
    folder.mkdir(parents=True, exist_ok=True)
    environment = dict(os.environ)
    environment["PYTHONPATH"] = os.pathsep.join(
        [str(ROOT)] + [part for part in [environment.get("PYTHONPATH", "")] if part])
    print("kepler_reference: %s (in %s)" % (" ".join(command), folder), flush=True)
    return subprocess.run(list(command), cwd=str(folder), env=environment, check=False).returncode


def read_record(path: Path) -> Optional[Dict[str, Any]]:
    """A run's JSON record, or None when the run wrote none."""
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None


def measurements(record: Optional[Dict[str, Any]]) -> Dict[str, Any]:
    """Every measurement of a record by name: the last one of each name."""
    found: Dict[str, Any] = {}
    for case in (record or {}).get("cases", []):
        for step in case.get("steps", []):
            for measurement in step.get("measurements", []):
                found[measurement["name"]] = measurement
    return found


def backup_directory(folder: Path) -> Optional[Path]:
    """The backup the first specification wrote under *folder*: the one
    directory holding a backup manifest, or None."""
    if not folder.is_dir():
        return None
    found = sorted(path.parent for path in folder.glob("*/" + BACKUP_MANIFEST))
    return found[-1] if found else None


def _status(code: int) -> str:
    return EXIT_STATUS.get(code, "ERROR")


def _run_command(spec: Path, bench: Path, acknowledge: bool, stop_on_error: bool = False
                 ) -> List[str]:
    command = [sys.executable, "-m", "benchtools", "run", str(spec), "--bench", str(bench),
               "--json", "result.json", "--markdown", "report.md",
               "--event-log", "events.log"]
    if stop_on_error:
        command.append("--stop-on-error")
    if acknowledge:
        command.append("--acknowledge")
    return command


def _item_command(item: Dict[str, Any], clone: Path, bench: Path, resource: str,
                  args: argparse.Namespace) -> List[str]:
    path = clone / item["path"]
    if item["kind"] == "document":
        return [sys.executable, "-m", "benchtools", "ble", "--resource", resource,
                "--json", "result.json", "script", str(path),
                "--var", "SENSOR_ID=" + args.sensor_id.strip().upper(),
                "--report", "report.md", "--events", "events.log"]
    return _run_command(path, bench, args.acknowledge)


def _benchtools_identity(record: Optional[Dict[str, Any]]) -> Dict[str, Any]:
    """The benchtools version and commit, from the first run's record, else
    from this checkout."""
    if record and record.get("benchtools"):
        return {"version": record.get("benchtools"), "commit": record.get("benchtools_ref"),
                "dirty": record.get("benchtools_dirty", False)}
    sys.path.insert(0, str(ROOT))
    try:
        from benchtools import __version__  # pylint: disable=import-outside-toplevel
        from benchtools.runner.runner import benchtools_source  # pylint: disable=import-outside-toplevel
        commit, dirty = benchtools_source()
    finally:
        sys.path.remove(str(ROOT))
    return {"version": __version__, "commit": commit, "dirty": dirty}


def _plugin(record: Optional[Dict[str, Any]]) -> Dict[str, Any]:
    for plugin in (record or {}).get("plugins", []):
        if plugin.get("name") == "kepler":
            return {"name": "kepler", "path": plugin.get("path"), "ref": plugin.get("ref"),
                    "dirty": plugin.get("dirty", False)}
    return {"name": "kepler", "path": str(ROOT / "plugins" / "kepler"), "ref": None,
            "dirty": False}


def execute(args: argparse.Namespace,  # pylint: disable=too-many-locals  # one run, start to end
            runner: Runner = run_child) -> Dict[str, Any]:
    """Make the run; returns its summary. Raises :class:`Refused` before the
    bench is touched."""
    run = load_run(Path(args.run_file))
    check_unit(run, args.sensor_id)
    bench = Path(args.bench).resolve()
    if not bench.is_file():
        raise Refused("the bench file %s does not exist" % bench)
    clone = Path(args.kepler).resolve()
    firmware_sha = check_firmware(run)
    commit = check_kepler(run, clone)
    resource = dongle_resource(bench)

    stamp = datetime.datetime.now(datetime.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    folder = Path(args.results).resolve() / stamp
    sensor_id = args.sensor_id.strip().upper()
    probe = check_probe(bench, sensor_id, folder / "0_probe", runner)
    summary: Dict[str, Any] = {
        "started": stamp,
        "run_folder": str(folder),
        "run_file": str(Path(args.run_file).resolve()),
        "bench": str(bench),
        "sensor": {"id": sensor_id, "address": args.sensor_address},
        "probe": probe,
        "firmware": {"name": run["firmware"].get("name", ""),
                     "path": str(Path(run["firmware"]["path"])),
                     "sha256": firmware_sha, "version": run["firmware"]["version"]},
        "kepler": {"repository": run["kepler"].get("repository", ""),
                   "ref": run["kepler"]["ref"], "commit": commit, "clone": str(clone)},
        "steps": [],
    }

    before_folder = folder / "1_before"
    before_spec = spec_copy(BEFORE_SPEC, before_folder / BEFORE_SPEC.name, {
        "sensor_address": args.sensor_address, "sensor_id": sensor_id,
        "rd_id": "0x" + sensor_id, "firmware": str(Path(run["firmware"]["path"])),
        "reference_version": run["firmware"]["version"], "backup_dir": "backup"})
    before = None
    try:
        code = runner(_run_command(before_spec, bench, args.acknowledge, stop_on_error=True),
                      before_folder)
        before = read_record(before_folder / "result.json")
        summary["steps"].append({"step": "backup, reference image, version",
                                 "path": str(BEFORE_SPEC.relative_to(ROOT)),
                                 "folder": str(before_folder), "exit": code,
                                 "result": _status(code)})
        if code == 0:
            for index, item in enumerate(run["kepler"]["subset"], start=1):
                item_folder = folder / ("2_kepler_%02d_%s" % (index, Path(item["path"]).stem))
                item_code = runner(_item_command(item, clone, bench, resource, args),
                                   item_folder)
                summary["steps"].append({"step": "Kepler %s" % item["kind"],
                                         "path": item["path"], "folder": str(item_folder),
                                         "exit": item_code, "result": _status(item_code)})
        else:
            summary["steps"].append({"step": "Kepler subset", "path": "", "folder": "",
                                     "exit": None,
                                     "result": "NOT RUN: the first step did not pass"})
    except KeyboardInterrupt:
        summary["steps"].append({"step": "interrupted", "path": "", "folder": "", "exit": None,
                                 "result": "INTERRUPTED"})
    except Exception as exc:  # pylint: disable=broad-exception-caught  # recorded, restored, reported
        summary["steps"].append({"step": "stopped by an error", "path": "", "folder": "",
                                 "exit": None, "result": "ERROR: %s" % _describe(exc)})
        traceback.print_exc()
    finally:
        try:
            _restore(summary, folder, before_folder, before, bench, args, runner)
        except Exception as exc:  # pylint: disable=broad-exception-caught  # recorded and reported
            summary["steps"].append({"step": "restore and restore check", "path": "",
                                     "folder": "", "exit": None,
                                     "result": "ERROR: %s" % _describe(exc)})
            traceback.print_exc()
    summary["benchtools"] = _benchtools_identity(before)
    summary["plugin"] = _plugin(before)
    summary["simulated"] = bool((before or {}).get("simulated", False))
    summary["result"] = "PASS" if all(step["result"] == "PASS"
                                      for step in summary["steps"]) else "FAIL"
    write_summary(summary, folder)
    return summary


def _describe(exc: BaseException) -> str:
    return "%s: %s" % (type(exc).__name__, exc)


def _restore(  # pylint: disable=too-many-arguments,too-many-positional-arguments  # the run's state
        summary: Dict[str, Any], folder: Path, before_folder: Path,
        before: Optional[Dict[str, Any]], bench: Path, args: argparse.Namespace,
        runner: Runner) -> None:
    """Restore from the backup the first step wrote, if it wrote one."""
    backup = backup_directory(before_folder / "backup")
    if backup is None:
        summary["steps"].append({
            "step": "restore and restore check", "path": "", "folder": "", "exit": None,
            "result": "NOT RUN: no backup was written, so nothing was programmed"})
        return
    if before is None:
        before = read_record(before_folder / "result.json")
    replies = measurements(before)
    restore_folder = folder / "3_restore"
    parameters = {"sensor_address": args.sensor_address,
                  "sensor_id": args.sensor_id.strip().upper(), "backup": str(backup)}
    parameters.update({name: str((replies.get(name) or {}).get("value", ""))
                       for name in BEFORE_REPLIES})
    restore_spec = spec_copy(RESTORE_SPEC, restore_folder / RESTORE_SPEC.name, parameters)
    summary["backup"] = str(backup)
    code = runner(_run_command(restore_spec, bench, args.acknowledge), restore_folder)
    restored = read_record(restore_folder / "result.json")
    summary["restore_check"] = {
        name: {"value": record.get("value"), "limit": record.get("limit"),
               "result": record.get("status")}
        for name, record in measurements(restored).items()}
    summary["steps"].append({"step": "restore and restore check",
                             "path": str(RESTORE_SPEC.relative_to(ROOT)),
                             "folder": str(restore_folder), "exit": code,
                             "result": _status(code)})


# ----------------------------------------------------------------------------
# The summary
# ----------------------------------------------------------------------------
def summary_markdown(summary: Dict[str, Any]) -> str:
    """The summary as a markdown report."""
    tools = summary.get("benchtools", {})
    plugin = summary.get("plugin", {})
    firmware = summary["firmware"]
    kepler = summary["kepler"]
    lines = [
        "# Kepler reference run: %s" % summary["result"],
        "",
        "| Item | Value |",
        "|---|---|",
        "| Started (UTC) | %s |" % summary["started"],
        "| benchtools | %s, commit %s%s |" % (tools.get("version"), tools.get("commit"),
                                             " (uncommitted changes)" if tools.get("dirty")
                                             else ""),
        "| Kepler plugin | %s, ref %s%s |" % (plugin.get("path"), plugin.get("ref"),
                                             " (uncommitted changes)" if plugin.get("dirty")
                                             else ""),
        "| innovateuk-sensor | %s at %s, commit %s (clone %s) |" % (
            kepler.get("repository"), kepler["ref"], kepler["commit"], kepler["clone"]),
        "| Firmware | %s: %s |" % (firmware.get("name") or firmware["version"], firmware["path"]),
        "| Firmware SHA-256 | %s |" % firmware["sha256"],
        "| Firmware version | %s |" % firmware["version"],
        "| Sensor | %s (%s) |" % (summary["sensor"]["id"], summary["sensor"]["address"]),
        "| Probe's UICR ID | %s (word %s)%s |" % (
            summary.get("probe", {}).get("id"), summary.get("probe", {}).get("word"),
            ", the simulator's" if summary.get("probe", {}).get("simulated") else ""),
        "| Bench | %s%s |" % (summary["bench"], " (simulated)" if summary.get("simulated")
                               else ""),
        "| Backup | %s |" % summary.get("backup", "none"),
        "",
        "| Step | File | Result | Exit | Folder |",
        "|---|---|---|---|---|",
    ]
    for step in summary["steps"]:
        lines.append("| %s | %s | %s | %s | %s |" % (
            step["step"], step["path"] or "-", step["result"],
            "-" if step["exit"] is None else step["exit"], step["folder"] or "-"))
    if summary.get("restore_check"):
        lines += ["", "Restore check:", "", "| Check | Value | Limit | Result |",
                  "|---|---|---|---|"]
        for name, check in summary["restore_check"].items():
            lines.append("| %s | %s | %s | %s |" % (name, check["value"], check["limit"],
                                                    check["result"]))
    return "\n".join(lines) + "\n"


def write_summary(summary: Dict[str, Any], folder: Path) -> None:
    """``summary.json`` and ``summary.md`` in the run's folder."""
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "summary.json").write_text(json.dumps(summary, indent=2) + "\n",
                                         encoding="utf-8")
    (folder / "summary.md").write_text(summary_markdown(summary), encoding="utf-8")


def main(argv: Optional[Sequence[str]] = None, runner: Runner = run_child) -> int:
    """The command line. Returns the exit status."""
    parser = argparse.ArgumentParser(description=__doc__.split("\n", maxsplit=1)[0])
    parser.add_argument("--bench", required=True, help="the bench file, e.g. benches/bench_pc.yaml")
    parser.add_argument("--kepler", required=True,
                        help="a clone of innovateuk-sensor at the run file's ref (read only)")
    parser.add_argument("--sensor-id", required=True,
                        help="the ID of the sensor on the J-Link, read from its UICR, e.g. 5C168B")
    parser.add_argument("--sensor-address", required=True,
                        help="that sensor's BLE address, e.g. CE:CD:99:EE:91:C1")
    parser.add_argument("--run-file", default=str(RUN_FILE),
                        help="the run's parameters (default: %(default)s)")
    parser.add_argument("--results", default=str(RESULTS),
                        help="where the run's folder is made (default: %(default)s)")
    parser.add_argument("--acknowledge", action="store_true",
                        help="acknowledge every specification's warning up front")
    args = parser.parse_args(argv)
    try:
        summary = execute(args, runner)
    except Refused as exc:
        print("kepler_reference: refused, nothing was backed up or programmed: %s" % exc,
              file=sys.stderr)
        return 2
    print(summary_markdown(summary))
    print("kepler_reference: %s; summary in %s" % (summary["result"], summary["run_folder"]))
    return 0 if summary["result"] == "PASS" else 1


if __name__ == "__main__":
    sys.exit(main())
