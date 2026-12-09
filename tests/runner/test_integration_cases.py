"""Software integration and qualification cases that no other test realised (#370).

Each test names the case of ETB-SWE5-001 §6 or ETB-SWE6-001 §5 it realises.
They were written when the cases were traced to tests and a case had none:

- ETB-IT-07, ETB-QT-17: the JSON report states that a run was simulated;
- ETB-IT-10: the runner reaches drivers only through the registry in
  ``bench.py``, the one runner module that imports instrument packages;
- ETB-IT-13: the S2-LP driver and the ETB kit firmware agree on the protocol;
- ETB-IT-15: a specification drives the serial capture instrument through the
  runner;
- ETB-QT-01: every instrument in the simulated bench opens and is identified.

#431 added the assertions that the cases ETB-DEV-005 accepted as partial were
missing:

- ETB-IT-02: a transport fault under a YAML step run by the runner;
- ETB-IT-07, ETB-QT-17: the console summary line of a simulated run;
- ETB-IT-08, ETB-QT-03: ``specs/sensor_commands.yaml`` through the runner;
- ETB-IT-09: a later step in the same YAML case after a FAIL step;
- ETB-QT-02, ETB-QT-02a: the reports name the specification, the bench and
  every instrument's identity.

Traces to: RUN-FR-006, RUN-FR-016, RUN-FR-024, RUN-FR-035, RUN-FR-037,
RUN-FR-041, RUN-FR-042, BLE-FR-100, BLE-FR-105, BLE-FR-108, SER-FR-006,
S2LP-FR-094, S2LP-FR-098, RUN-DD-RUNNER, RUN-DD-BENCH, RUN-DD-REPORT,
SWE4-UT-INTEGRATION.
"""

from __future__ import annotations

import ast
import json
import os
import pathlib
import re

import pytest

from benchtools.core.errors import ConnectionFailedError, TransportTimeoutError
from benchtools.instruments.s2lp import kit_driver, kit_firmware
from benchtools.runner.bench import Bench, load_bench
from benchtools.runner.cli import main as cli_main
from benchtools.runner.report import write_json, write_markdown
from benchtools.runner.results import Status
from benchtools.runner.runner import BenchRunner
from benchtools.runner.spec import load_spec

# The bench and the specifications are YAML, read when they are loaded.
pytest.importorskip("yaml", reason="pyyaml is not installed (it is an optional extra)")

ROOT = pathlib.Path(__file__).resolve().parents[2]
BENCH = ROOT / "benches" / "simulated_bench.yaml"


def _run(spec_name: str):
    bench = Bench(load_bench(str(BENCH)))
    try:
        return BenchRunner(bench).run(load_spec(str(ROOT / "specs" / spec_name)))
    finally:
        bench.close()


def test_every_simulated_instrument_answers_with_an_identity():
    """ETB-QT-01: the simulated bench opens and identifies every instrument."""
    config = load_bench(str(BENCH))
    bench = Bench(config)
    try:
        for alias in config.instruments:
            bench.get(alias)
        described = bench.describe_instruments()
    finally:
        bench.close()
    assert set(described) == set(config.instruments)
    missing = sorted(alias for alias, entry in described.items()
                     if "identity_error" in entry or not entry.get("model"))
    assert not missing, "instruments with no identity: %s" % ", ".join(missing)


def test_the_serial_capture_specification_passes_through_the_runner():
    """ETB-IT-15: the shipped serial capture specification, through the runner."""
    record = _run("serial_capture.yaml")
    assert record.cases, "the specification ran no case"
    assert all(case.status is Status.PASS for case in record.cases), [
        (case.name, case.status) for case in record.cases]
    assert record.simulated


def test_the_json_report_says_the_run_was_simulated(tmp_path):
    """ETB-IT-07 and ETB-QT-17: the JSON report says the run was simulated."""
    record = _run("serial_capture.yaml")
    path = write_json(record, str(tmp_path / "run.json"))
    data = json.loads(pathlib.Path(path).read_text(encoding="utf-8"))
    assert data["simulated"] is True


def _imported_modules(path: pathlib.Path) -> set:
    """Every module a file imports, with relative imports resolved against the
    file's package, and the names of a ``from X import a, b`` taken as X.a, X.b
    (a name may be a submodule)."""
    package = ["benchtools"] + list(path.relative_to(ROOT / "benchtools").parent.parts)
    found = set()
    for node in ast.walk(ast.parse(path.read_text(encoding="utf-8"))):
        if isinstance(node, ast.Import):
            found.update(alias.name for alias in node.names)
        elif isinstance(node, ast.ImportFrom):
            if node.level:
                base = package[:len(package) - node.level + 1]
                module = ".".join(base + ([node.module] if node.module else []))
            else:
                module = node.module or ""
            found.add(module)
            found.update("%s.%s" % (module, alias.name) for alias in node.names)
    return found


def test_the_runner_reaches_drivers_only_through_the_registry_in_bench_py():
    """ETB-IT-10: of the runner's modules, only bench.py, which holds the driver
    registry, imports an instrument package."""
    importers = set()
    for path in sorted((ROOT / "benchtools" / "runner").glob("*.py")):
        if any(name.startswith("benchtools.instruments") for name in _imported_modules(path)):
            importers.add(path.name)
    assert importers == {"bench.py"}, importers


def test_relative_imports_are_resolved():
    """The helper sees what a relative import names (review of #400)."""
    bench = _imported_modules(ROOT / "benchtools" / "runner" / "bench.py")
    assert "benchtools.instruments.jlink" in bench
    assert "benchtools.core.instrument" in bench


def _firmware_defines(path: pathlib.Path) -> dict:
    found = {}
    for name, value in re.findall(r"^#define\s+(\w+)\s+(.+?)\s*$",
                                  path.read_text(encoding="utf-8"), re.M):
        found[name] = value
    return found


class TestTheKitFirmwareProtocolAgrees:
    """ETB-IT-13: host and firmware agree on the ETB S2-LP kit protocol."""

    PROTOCOL_H = ROOT / "firmware" / "s2lp_kit" / "include" / "protocol.h"
    VERSION_H = ROOT / "firmware" / "s2lp_kit" / "include" / "firmware_version.h"
    TX_H = ROOT / "firmware" / "s2lp_kit" / "src" / "tx.h"
    CMD_C = ROOT / "firmware" / "s2lp_kit" / "src" / "cmd.c"

    @staticmethod
    def _number(text: str) -> int:
        return int(re.search(r"\d+", text).group(0))

    def test_the_protocol_version(self):
        """The firmware's protocol version is the newest the host speaks (2, #463)."""
        defines = _firmware_defines(self.PROTOCOL_H)
        assert self._number(defines["PROTO_VERSION"]) == kit_firmware.KIT_PROTOCOL
        assert kit_firmware.KIT_PROTOCOL == max(kit_firmware.KIT_PROTOCOLS)

    def test_the_transmit_command(self):
        """The firmware takes `tx` from the version the host sends it on, and
        gives up on the radio before the host gives up on the answer (#463)."""
        defines = _firmware_defines(self.PROTOCOL_H)
        assert self._number(defines["PROTO_VERSION"]) >= kit_firmware.TX_PROTOCOL
        assert 'strcmp(words[0], "tx")' in self.CMD_C.read_text(encoding="utf-8")
        timeout_us = self._number(_firmware_defines(self.TX_H)["TX_TIMEOUT_US"])
        assert timeout_us == kit_firmware.TX_TIMEOUT * 1e6
        host = pathlib.Path(kit_firmware.__file__).read_text(encoding="utf-8")
        assert '"tx " + data.hex()' in host and "max(TX_TIMEOUT + TX_MARGIN" in host
        assert kit_firmware.TX_MARGIN > 0

    def test_the_transmit_refusals(self):
        """Every refusal the firmware's `tx` answers is one the driver maps
        (review round 1 of #463, F4 and F5)."""
        cmd_c = self.CMD_C.read_text(encoding="utf-8")
        tx_c = cmd_c[cmd_c.index("static void cmd_tx_answer"):
                     cmd_c.index("static void cmd_counters")]
        answers = set(re.findall(r'cmd_send_text\("err ([a-z ]+)"\)', tx_c))
        assert answers - {"bad argument"} == set(kit_driver.TX_REFUSALS)

    def test_the_limits(self):
        """Register, payload and line limits are the same on both sides."""
        defines = _firmware_defines(self.PROTOCOL_H)
        assert self._number(defines["PROTO_MAX_REGISTERS"]) == kit_firmware.MAX_REGISTERS
        assert self._number(defines["PROTO_MAX_PAYLOAD"]) == kit_firmware.MAX_PAYLOAD
        assert self._number(defines["PROTO_LINE_MAX"]) == kit_firmware.LINE_MAX

    def test_the_record_kinds(self):
        """Frame and rejection records use the same kind letters."""
        defines = _firmware_defines(self.PROTOCOL_H)
        kinds = {re.search(r"'(.)'", defines[name]).group(1)
                 for name in ("PROTO_KIND_FRAME", "PROTO_KIND_REJECT")}
        assert kinds == {"f", "r"}
        host = pathlib.Path(kit_firmware.__file__).read_text(encoding="utf-8")
        assert all('words[0] == "%s"' % kind in host for kind in kinds)

    def test_the_firmware_name(self):
        """The name in the `id` reply is the one the host looks for."""
        defines = _firmware_defines(self.VERSION_H)
        assert defines["FIRMWARE_NAME"].strip('"') == kit_firmware.KIT_FIRMWARE_NAME


# ---------------------------------------------------------------------------
# The assertions #431 added, closing the cases ETB-DEV-005 accepted as partial.
# ---------------------------------------------------------------------------

_ONE_RAIL = """\
name: {name}
instruments:
  psu: gpd3303d
setup:
  - do: psu.configure_channel
    with: {{channel: 1, volts: 3.2, current_limit: 0.5, output: true}}
teardown:
  - do: psu.all_outputs_off
tests:
  - name: Two checks of one rail
    steps:
      - do: psu.measure_voltage
        with: {{channel: 1}}
        expect:
          - name: first_check
            minimum: {first_minimum}
            maximum: {first_maximum}
      - do: psu.measure_voltage
        with: {{channel: 1}}
        expect:
          - name: second_check
            minimum: 3.0
            maximum: 3.4
"""


def _one_rail_spec(tmp_path, name, first_minimum=3.0, first_maximum=3.4):
    """A YAML specification with one case of two supply steps, on disk."""
    path = tmp_path / "one_rail.yaml"
    path.write_text(_ONE_RAIL.format(
        name=name, first_minimum=first_minimum, first_maximum=first_maximum),
        encoding="utf-8")
    return load_spec(str(path))


def _steps(record, phase_case: str):
    matching = [case for case in record.cases if case.name == phase_case]
    assert len(matching) == 1, [case.name for case in record.cases]
    return matching[0]


class TestATransportFaultInAYamlStep:
    """ETB-IT-02: a transport fault raised under a YAML step run by the runner
    surfaces as an ERROR with the fault named, never as a value."""

    @staticmethod
    def _run_with_fault(tmp_path, monkeypatch, where, fault):
        spec = _one_rail_spec(tmp_path, "A transport fault")
        bench = Bench(load_bench(str(BENCH)))
        try:
            transport = bench.get("psu").transport
            original = getattr(transport, where)
            armed = []

            def faulty(*args, **kwargs):
                # Setup's configure_channel goes through untouched; the fault
                # arrives with the first measurement, inside the test case.
                if armed:
                    raise fault
                return original(*args, **kwargs)

            monkeypatch.setattr(transport, where, faulty)
            runner = BenchRunner(bench)
            original_run_case = runner.run_case

            def armed_run_case(*args, **kwargs):
                armed.append(True)
                return original_run_case(*args, **kwargs)

            monkeypatch.setattr(runner, "run_case", armed_run_case)
            return runner.run(spec)
        finally:
            bench.close()

    @pytest.mark.parametrize("where, fault", [
        ("_recv_chunk", TransportTimeoutError("no reply within 5.0 s")),
        ("_send", ConnectionFailedError("the port went away")),
    ], ids=["read times out", "write fails"])
    def test_the_step_is_an_error_naming_the_fault(self, tmp_path, monkeypatch, where, fault):
        record = self._run_with_fault(tmp_path, monkeypatch, where, fault)
        case = _steps(record, "Two checks of one rail")
        first = case.steps[0]
        assert first.status is Status.ERROR
        assert type(fault).__name__ in first.error and str(fault) in first.error
        # No value stands in for the reading that never came.
        assert first.measurements == []
        assert case.status is Status.ERROR
        assert record.status is Status.ERROR

    def test_the_json_report_carries_the_error_and_no_value(self, tmp_path, monkeypatch):
        record = self._run_with_fault(
            tmp_path, monkeypatch, "_recv_chunk", TransportTimeoutError("no reply"))
        path = write_json(record, str(tmp_path / "run.json"))
        data = json.loads(pathlib.Path(path).read_text(encoding="utf-8"))
        step = data["cases"][0]["steps"][0]
        assert step["status"] == "ERROR"
        assert "TransportTimeoutError" in step["error"]
        assert step["measurements"] == []


def test_a_step_after_a_failed_step_runs_and_is_recorded(tmp_path):
    """ETB-IT-09: in a YAML case, the step after a FAIL step still runs and is
    recorded. (An ERROR step ends its case by design: what follows an
    unexecuted step would measure an unknown state.)"""
    spec = _one_rail_spec(tmp_path, "A failure mid-case", first_minimum=0.0, first_maximum=1.0)
    bench = Bench(load_bench(str(BENCH)))
    try:
        record = BenchRunner(bench).run(spec)
    finally:
        bench.close()
    case = _steps(record, "Two checks of one rail")
    assert [step.status for step in case.steps] == [Status.FAIL, Status.PASS]
    assert case.steps[1].measurements[0].name == "second_check"
    assert case.steps[1].measurements[0].value == pytest.approx(3.2, abs=0.1)
    assert case.status is Status.FAIL


def test_the_console_summary_line_says_simulated(capsys):
    """ETB-IT-07, ETB-QT-17: the summary line ``benchtools run`` prints says
    that a simulated run was simulated, as every report file does."""
    assert cli_main([str(ROOT / "specs" / "serial_capture.yaml"),
                     "--bench", str(BENCH)]) == 0
    lines = capsys.readouterr().out.splitlines()
    summary = [line for line in lines if line.startswith("Serial capture")]
    assert summary, lines
    assert " PASS (simulated) - " in summary[0]


@pytest.fixture(scope="module")
def commands_outcome(tmp_path_factory):
    # The specification names its document and its outputs relative to
    # where the runner is started, so it is started in a scratch folder
    # holding a copy of the document: nothing is written into the checkout.
    work = tmp_path_factory.mktemp("sensor_commands")
    (work / "specs").mkdir()
    source = ROOT / "specs" / "sensor_commands.md"
    (work / "specs" / "sensor_commands.md").write_text(
        source.read_text(encoding="utf-8"), encoding="utf-8")
    here = pathlib.Path.cwd()
    os.chdir(str(work))
    try:
        record = _run("sensor_commands.yaml")
    finally:
        os.chdir(str(here))
    report = (work / "ble_commands.md").read_text(encoding="utf-8")
    return record, report, source.read_text(encoding="utf-8")


class TestTheCommandDocumentThroughTheRunner:
    """ETB-IT-08, ETB-QT-03: ``specs/sensor_commands.yaml`` run by the runner
    executes ``specs/sensor_commands.md`` as an ordered sequence of steps -
    delays and commands with nothing promised included - and reports each
    with its command, response, expectation, time and result."""

    COLUMNS = ["Test", "Step", "Command", "Expected", "Actual",
               "Response time (ms)", "Timeout", "Result", "Note"]

    @staticmethod
    def _document_rows(text):
        """(heading, step, command) for every step row of the command document."""
        rows, heading = [], None
        for line in text.splitlines():
            if line.startswith("## "):
                heading = line[3:].strip()
                continue
            cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
            if heading and line.startswith("|") and cells[0].isdigit():
                rows.append((heading, cells[0], cells[1]))
        return rows

    @staticmethod
    def _report_rows(text):
        rows = []
        for line in text.splitlines():
            cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
            if line.startswith("|") and len(cells) == 9 and cells[1].isdigit():
                rows.append(cells)
        return rows

    def test_the_runner_passes_it(self, commands_outcome):
        record, _, _ = commands_outcome
        assert record.status is Status.PASS, [(c.name, c.status, c.error) for c in record.cases]
        assert record.simulated
        script = [step for case in record.cases for step in case.steps
                  if step.action == "dongle.run_script"]
        assert len(script) == 1 and script[0].status is Status.PASS

    def test_every_row_is_reported_in_document_order(self, commands_outcome):
        _, report, document = commands_outcome
        expected = self._document_rows(document)
        reported = [(row[0], row[1], row[2]) for row in self._report_rows(report)]
        assert len(expected) >= 5
        # A delay is reported with its unit: "delay 100" reads "delay 100 ms".
        assert [(h, s, c.split(" ms")[0]) for h, s, c in reported] == expected

    def test_the_report_has_the_columns_asked_for(self, commands_outcome):
        _, report, _ = commands_outcome
        header = "| " + " | ".join(self.COLUMNS) + " |"
        assert header in report

    def test_a_delay_is_a_skipped_step(self, commands_outcome):
        _, report, _ = commands_outcome
        delays = [row for row in self._report_rows(report) if row[2].startswith("delay")]
        assert delays and all(row[7] == "SKIP" for row in delays)

    def test_a_command_with_nothing_promised_is_recorded_with_its_reply(self, commands_outcome):
        _, report, _ = commands_outcome
        unpromised = [row for row in self._report_rows(report)
                      if row[0] == "Commands with nothing promised"]
        assert len(unpromised) == 2
        for row in unpromised:
            assert row[3] == "" and row[4] != "" and row[7] == "SKIP"

    def test_every_asserted_step_has_a_response_a_time_and_a_result(self, commands_outcome):
        _, report, _ = commands_outcome
        for row in self._report_rows(report):
            if row[3]:
                assert row[4], row
                assert row[5].isdigit(), row
                assert row[7] in ("PASS", "FAIL", "ERROR"), row


@pytest.fixture(scope="module")
def bringup_outcome(tmp_path_factory):
    record = _run("sensor_bringup.yaml")
    folder = tmp_path_factory.mktemp("bringup")
    markdown = pathlib.Path(write_markdown(record, str(folder / "run.md")))
    data = json.loads(pathlib.Path(
        write_json(record, str(folder / "run.json"))).read_text(encoding="utf-8"))
    return record, markdown.read_text(encoding="utf-8"), data


class TestTheBringUpReportNamesWhatRan:
    """ETB-QT-02: the report of ``specs/sensor_bringup.yaml`` names the
    specification, the bench and the identity of every instrument it used."""

    def test_it_passes(self, bringup_outcome):
        record, _, _ = bringup_outcome
        assert record.status is Status.PASS

    def test_the_specification_is_named(self, bringup_outcome):
        record, markdown, data = bringup_outcome
        spec = load_spec(str(ROOT / "specs" / "sensor_bringup.yaml"))
        assert markdown.startswith("# Bench test report: %s\n" % spec.name)
        assert "| Specification | %s |" % record.spec_source in markdown
        assert record.spec_source.endswith("sensor_bringup.yaml")
        assert data["suite"] == spec.name

    def test_the_bench_is_named(self, bringup_outcome):
        _, markdown, data = bringup_outcome
        name = load_bench(str(BENCH)).name
        assert "| Bench | %s (simulated) |" % name in markdown
        assert data["bench"] == name

    def test_every_instrument_used_is_identified(self, bringup_outcome):
        record, markdown, data = bringup_outcome
        spec = load_spec(str(ROOT / "specs" / "sensor_bringup.yaml"))
        assert set(record.instruments) == set(spec.instruments_used)
        _assert_identified(record.instruments, markdown, data)


def test_the_five_instrument_run_identifies_every_instrument(tmp_path):
    """ETB-QT-02a: the run of ``specs/sensor_power_signal_and_link.yaml``
    records the identity of each of its five instruments."""
    record = _run("sensor_power_signal_and_link.yaml")
    assert record.status is Status.PASS
    spec = load_spec(str(ROOT / "specs" / "sensor_power_signal_and_link.yaml"))
    assert len(spec.instruments_used) == 5
    assert set(record.instruments) == set(spec.instruments_used)
    markdown = pathlib.Path(write_markdown(record, str(tmp_path / "run.md")))
    data = json.loads(pathlib.Path(
        write_json(record, str(tmp_path / "run.json"))).read_text(encoding="utf-8"))
    _assert_identified(record.instruments, markdown.read_text(encoding="utf-8"), data)


def _assert_identified(instruments, markdown, data):
    """Each instrument answered with an identity, and both reports carry it."""
    for alias, entry in instruments.items():
        assert "identity_error" not in entry, (alias, entry)
        assert entry.get("identity") and entry.get("model"), (alias, entry)
        assert data["instruments"][alias]["identity"] == entry["identity"]
        row = [line for line in markdown.splitlines() if line.startswith("| %s | " % alias)]
        assert len(row) == 1, (alias, row)
        assert "| %s |" % entry["model"] in row[0]
        if entry.get("firmware"):
            assert "| %s |" % entry["firmware"] in row[0]
