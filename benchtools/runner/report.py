"""Report writers.

Three formats, for three audiences:

``JSON``
    For a downstream tool. Lossless: everything in the result records.
``Markdown``
    For a person, and for attaching to a test report as evidence. Leads with the
    verdict, then the requirements verified, then per-test measurements.
``JUnit XML``
    For CI. A failure and an error are distinct elements, so a broken rig does
    not read as a product defect.

Writers only read :mod:`benchtools.runner.results`, so adding a format needs no
change to the execution engine.

Traces to: RUN-FR-008, RUN-FR-037, RUN-FR-040 .. RUN-FR-043, RUN-FR-072, CORE-FR-070,
RUN-DD-REPORT.
"""

from __future__ import annotations

import json
import os
from xml.etree import ElementTree
from typing import Any, Dict, List, Optional, Union

from .results import CaseRecord, RunRecord, Status

__all__ = ["write_json", "write_markdown", "write_junit", "format_markdown", "summary_line",
           "benchtools_text", "requires_text"]

#: Marker shown against each outcome in the markdown report.
_MARKS = {
    Status.PASS: "PASS",
    Status.FAIL: "**FAIL**",
    Status.ERROR: "**ERROR**",
    Status.SKIP: "skip",
}


def _ensure_parent(path: str) -> None:
    directory = os.path.dirname(os.path.abspath(path))
    if directory:
        os.makedirs(directory, exist_ok=True)


def _format_value(value: Union[float, str, None], unit: str) -> str:
    if value is None:
        return "-"
    suffix = (" " + unit) if unit else ""
    # A measurement compared as text - a version, a device name - is reported
    # as the text itself. Rendering it as a number would lose the only thing
    # about it that mattered.
    if isinstance(value, str):
        return value + suffix
    return "%.6g%s" % (value, suffix)


def parameter_text(name: str, value: Any) -> str:
    """A parameter's value as a report shows it.

    An address is always shown in hex, the owner's rule of 2026-12-10 (#239):
    a parameter named ``address`` or ending ``_address`` whose value is an
    integer is written ``0x%08X``. The first Kepler reference run's report
    gave ``id_address = 268439680`` for 0x10001080. A text value, such as a
    BLE address, is shown as written.
    """
    if (isinstance(value, int) and not isinstance(value, bool)
            and (name == "address" or name.endswith("_address"))):
        return "0x%08X" % value
    return str(value)


def summary_line(run: RunRecord) -> str:
    """One-line summary, for a console or a commit status.

    A simulated run says so here as in every other output (RUN-FR-006, #431):
    the console line is what most people read, and a simulated PASS that reads
    as a hardware PASS is the mistake the flag exists to prevent.
    """
    return "%s: %s%s - %d passed, %d failed, %d errored, %d skipped in %.2f s" % (
        run.suite,
        run.status.value,
        " (simulated)" if run.simulated else "",
        run.passed,
        run.failed,
        run.errored,
        run.skipped,
        run.duration_s,
    )


# ---------------------------------------------------------------------------
def write_json(run: RunRecord, path: str) -> str:
    """Write the complete result record as JSON."""
    _ensure_parent(path)
    with open(path, "w", encoding="utf-8") as handle:
        json.dump(run.as_dict(), handle, indent=2, sort_keys=False)
        handle.write("\n")
    return path


# ---------------------------------------------------------------------------
def plugin_text(plugin: Dict[str, Any]) -> str:
    """A loaded plugin in one line: name, git ref (or that it has none), folder."""
    ref = plugin.get("ref")
    if ref:
        ref = "%s%s" % (ref[:12], ", with uncommitted changes" if plugin.get("dirty") else "")
    else:
        ref = "not a git checkout"
    return "%s at %s (%s)" % (plugin.get("name", "?"), ref, plugin.get("path", "?"))


def benchtools_text(version: Optional[str], ref: Optional[str], dirty: bool) -> str:
    """The benchtools that made a run, in one line: its version, then the git
    commit it was at (marked if the package folder had changes; changes
    elsewhere in the checkout are not counted), or that it is not a checkout.

    A development checkout reports the last release's version number, so the
    commit is what tells it from that release (#239).
    """
    if ref:
        where = "at %s%s" % (ref[:12],
                             ", with uncommitted changes to benchtools" if dirty else "")
    else:
        where = "(not a git checkout)"
    return "%s %s" % (version or "?", where)


def requires_text(requires: Dict[str, str]) -> str:
    """The ``requires`` a run's specification and bench stated, in one line;
    empty when neither stated one (#239)."""
    return ", ".join("%s %s" % (where, requires[where])
                     for where in ("specification", "bench") if requires.get(where))


def _markdown_summary(run: RunRecord, out: List[str]) -> None:
    """Append the report title, the summary table and the simulation notice."""
    out.append("# Bench test report: %s" % run.suite)
    out.append("")
    out.append("| Field | Value |")
    out.append("|---|---|")
    out.append("| Result | **%s** |" % run.status.value)
    out.append("| Bench | %s%s |" % (run.bench, " (simulated)" if run.simulated else ""))
    out.append("| Specification | %s |" % (run.spec_source or "-"))
    out.append("| benchtools | %s |" % benchtools_text(
        run.benchtools, run.benchtools_ref, run.benchtools_dirty))
    if run.requires:
        out.append("| Requires benchtools | %s |" % requires_text(run.requires))
    if run.parameters:
        out.append("| Parameters | %s |" % ", ".join(
            "%s = %s" % (name, parameter_text(name, value))
            for name, value in sorted(run.parameters.items())))
    if run.selection:
        out.append("| Selected tests | %s |" % ", ".join(run.selection))
    for plugin in run.plugins:
        out.append("| Plugin | %s |" % plugin_text(plugin))
    out.append("| Started | %s |" % run.started)
    out.append("| Duration | %.2f s |" % run.duration_s)
    out.append("| Tests | %d passed, %d failed, %d errored, %d skipped (of %d) |" % (
        run.passed, run.failed, run.errored, run.skipped, run.total))
    out.append("")

    if run.simulated:
        out.append("> Run against simulated instruments. These results verify the "
                   "specification and the tooling, **not** any physical hardware.")
        out.append("")


def _markdown_instruments(run: RunRecord, out: List[str]) -> None:
    """Append the table of instruments that answered, if the run recorded any."""
    if not run.instruments:
        return
    # What actually answered, not what the bench file asked for. Firmware
    # version in particular decides whether a measurement means what it
    # appears to mean, so it belongs in the evidence rather than in a log.
    out.append("## Instruments")
    out.append("")
    out.append("| Alias | Event | Driver | Model | Firmware | Resource |")
    out.append("|---|---|---|---|---|---|")
    for alias in sorted(run.instruments):
        entry = run.instruments[alias]
        out.append("| %s | %s | %s | %s | %s | %s |" % (
            alias,
            entry.get("event", "-") or "-",
            entry.get("driver", "-"),
            entry.get("model", "-") or "-",
            entry.get("firmware", "-") or "-",
            entry.get("resource", "-") or "-",
        ))
        if entry.get("identity_error"):
            out.append("| | | | | **would not identify** | %s |" % entry["identity_error"])
    out.append("")


def _markdown_setup_failure(run: RunRecord, out: List[str]) -> None:
    """Append the section saying the suite setup failed and nothing was run."""
    out.append("## Suite setup failed")
    out.append("")
    out.append("```")
    out.append(run.setup_error)
    out.append("```")
    out.append("")
    out.append("No test was run: every measurement after an unknown setup would be "
               "meaningless.")
    out.append("")


def _markdown_requirements(run: RunRecord, out: List[str]) -> None:
    """Append the result per requirement verified, if any test names one."""
    verified = run.requirements_verified
    if not verified:
        return
    out.append("## Requirements verified")
    out.append("")
    out.append("| Requirement | Result |")
    out.append("|---|---|")
    for requirement, status in verified.items():
        out.append("| %s | %s |" % (requirement, _MARKS[Status(status)]))
    out.append("")


def _markdown_problems(run: RunRecord, out: List[str]) -> None:
    """Append each failed or errored test with the measurements that failed."""
    problems = [case for case in run.cases if case.status.is_problem]
    if not problems:
        return
    out.append("## Problems")
    out.append("")
    for case in problems:
        out.append("### %s - %s" % (case.name, case.status.value))
        out.append("")
        if case.error:
            out.append("Could not be executed: `%s`" % case.error)
            out.append("")
        for measurement in case.measurements:
            if measurement.status.is_problem:
                out.append("- `%s` = %s, limit %s - %s" % (
                    measurement.name,
                    _format_value(measurement.value, measurement.unit),
                    measurement.limit or "-",
                    measurement.reason,
                ))
        out.append("")


def _markdown_case(case: CaseRecord, out: List[str]) -> None:
    """Append one test's result line and its measurements or error."""
    out.append("### %s" % case.name)
    out.append("")
    details = ["Result: **%s**" % case.status.value]
    if case.requirement:
        details.append("Requirement: %s" % case.requirement)
    details.append("Duration: %.3f s" % case.duration_s)
    out.append(" | ".join(details))
    out.append("")
    if case.skip_reason:
        out.append("Skipped: %s" % case.skip_reason)
        out.append("")
    if case.measurements:
        out.append("| Measurement | Value | Limit | Result |")
        out.append("|---|---|---|---|")
        for measurement in case.measurements:
            out.append("| %s | %s | %s | %s |" % (
                measurement.name,
                _format_value(measurement.value, measurement.unit),
                measurement.limit or "-",
                _MARKS[measurement.status],
            ))
        out.append("")
    elif case.error:
        out.append("```")
        out.append(case.error)
        out.append("```")
        out.append("")


def format_markdown(run: RunRecord) -> str:
    """Render the run as a markdown report."""
    out: List[str] = []
    _markdown_summary(run, out)
    _markdown_instruments(run, out)

    if run.setup_error:
        _markdown_setup_failure(run, out)
        return "\n".join(out) + "\n"

    _markdown_requirements(run, out)
    _markdown_problems(run, out)

    out.append("## All tests")
    out.append("")
    for case in run.cases:
        _markdown_case(case, out)
    return "\n".join(out) + "\n"


def write_markdown(run: RunRecord, path: str) -> str:
    """Write a markdown report."""
    _ensure_parent(path)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(format_markdown(run))
    return path


# ---------------------------------------------------------------------------
def write_junit(run: RunRecord, path: str) -> str:
    """Write a JUnit XML report, for CI.

    A measurement outside its limit becomes ``<failure>``; a step that could not
    execute becomes ``<error>``. Most CI systems render and trend these
    differently, which is the distinction worth preserving.
    """
    suite = ElementTree.Element(
        "testsuite",
        {
            "name": run.suite,
            "tests": str(run.total),
            "failures": str(run.failed),
            "errors": str(run.errored),
            "skipped": str(run.skipped),
            "time": "%.3f" % run.duration_s,
            "timestamp": run.started,
        },
    )
    properties = ElementTree.SubElement(suite, "properties")
    for name, value in (
        ("bench", run.bench),
        ("simulated", str(run.simulated).lower()),
        ("specification", run.spec_source or ""),
        ("benchtools", benchtools_text(run.benchtools, run.benchtools_ref,
                                       run.benchtools_dirty)),
    ) + tuple(("requires benchtools, %s" % where, value)
              for where, value in sorted(run.requires.items())) + tuple(
                  ("parameter %s" % name, parameter_text(name, value))
                  for name, value in sorted(run.parameters.items())) + tuple(
                  ("selected test", name) for name in run.selection) + tuple(
                  ("plugin", plugin_text(plugin)) for plugin in run.plugins):
        ElementTree.SubElement(properties, "property", {"name": name, "value": value})

    if run.setup_error:
        case = ElementTree.SubElement(
            suite, "testcase", {"name": "suite setup", "classname": run.suite}
        )
        error = ElementTree.SubElement(
            case, "error", {"message": "suite setup failed", "type": "SetupError"}
        )
        error.text = run.setup_error

    for record in run.cases:
        case = ElementTree.SubElement(
            suite,
            "testcase",
            {
                "name": record.name,
                "classname": "%s.%s" % (run.suite, record.requirement or "unassigned"),
                "time": "%.3f" % record.duration_s,
            },
        )
        if record.status is Status.SKIP:
            ElementTree.SubElement(case, "skipped", {"message": record.skip_reason})
        elif record.status is Status.ERROR:
            error = ElementTree.SubElement(
                case, "error", {"message": record.error or "step execution failed",
                                "type": "StepError"}
            )
            error.text = _case_detail(record)
        elif record.status is Status.FAIL:
            failures = record.failures
            message = "; ".join(
                "%s: %s" % (m.name, m.reason) for m in failures
            ) or "a measurement was out of limit"
            failure = ElementTree.SubElement(
                case, "failure", {"message": message, "type": "LimitFailure"}
            )
            failure.text = _case_detail(record)
        else:
            system_out = ElementTree.SubElement(case, "system-out")
            system_out.text = _case_detail(record)

    _ensure_parent(path)
    tree = ElementTree.ElementTree(suite)
    tree.write(path, encoding="utf-8", xml_declaration=True)
    return path


def _case_detail(record: CaseRecord) -> str:
    """Render a case's measurements as plain text, for an XML payload."""
    lines = []
    for measurement in record.measurements:
        lines.append(
            "%s = %s [limit %s] %s%s"
            % (
                measurement.name,
                _format_value(measurement.value, measurement.unit),
                measurement.limit or "-",
                measurement.status.value,
                (" - " + measurement.reason) if measurement.reason else "",
            )
        )
    if record.error:
        lines.append("error: %s" % record.error)
    return "\n".join(lines)
