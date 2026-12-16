"""The judges of the #421 campaign: what a step's limit cannot compare.

Edges in a PicoScope capture, a frequency read from samples, and a JUnit
file checked against the JSON beside it. Used by ``scripts/campaign.py``
(``judge`` steps and ``python scripts/campaign.py judge ...``) and by
``tests/test_qualification_records.py``.

Traces to: ETB-SYS4-001 §5 (ETB-SIT-16, -17, -18), ETB-SYS5-001 §5.1, issue #421.
"""

from __future__ import annotations

import csv
import json
from xml.etree import ElementTree
from pathlib import Path
from typing import Dict, List, Sequence, Tuple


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
