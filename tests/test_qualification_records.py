"""CI reads the machine-readable results of every committed hardware run (ETB-SIT-16).

Each JUnit file under ``docs/aspice/qualification/`` is parsed as CI's test
reporters parse it, and its counts are compared with the run's JSON record
beside it: the same number of tests, failures, errors and skipped. A record
whose two files disagree, or a JUnit file that does not parse, fails here.

Traces to: SWE4-UT-QUALREC, ETB-SYS4-001 ETB-SIT-16, ETB-SYS2-079.
"""

from __future__ import annotations

import importlib
import importlib.util
import pathlib

import pytest

ROOT = pathlib.Path(__file__).resolve().parents[1]
RECORDS = ROOT / "docs" / "aspice" / "qualification"


def _campaign():
    spec = importlib.util.spec_from_file_location("campaign_script",
                                                  ROOT / "scripts" / "campaign.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


campaign = _campaign()
judges = importlib.import_module("campaign_judges")  # on the path campaign.py sets
JUNITS = sorted(RECORDS.rglob("*.junit.xml"))


def test_there_are_records_to_read():
    """Guard against passing on an empty folder."""
    assert len(JUNITS) >= 20


@pytest.mark.parametrize("path", JUNITS, ids=lambda p: p.relative_to(RECORDS).as_posix())
def test_the_junit_parses_and_agrees_with_its_json(path):
    counts = judges.junit_counts(path)
    assert counts["tests"] >= counts["failures"] + counts["errors"] + counts["skipped"]
    verdict, text = campaign.judge_junit(path)
    assert verdict, text


def test_a_record_that_disagrees_is_caught(tmp_path):
    junit = tmp_path / "run.junit.xml"
    junit.write_text('<testsuite tests="2" failures="0" errors="0" skipped="0">'
                     '<testcase name="a"/><testcase name="b"/></testsuite>', encoding="utf-8")
    (tmp_path / "run.json").write_text(
        '{"cases": [{"status": "PASS"}, {"status": "FAIL"}]}', encoding="utf-8")
    verdict, text = campaign.judge_junit(junit)
    assert not verdict
    assert "the JSON says" in text


def test_suites_are_summed(tmp_path):
    junit = tmp_path / "run.junit.xml"
    junit.write_text('<testsuites>'
                     '<testsuite tests="2" failures="1" errors="0" skipped="0"/>'
                     '<testsuite tests="3" failures="0" errors="1" skipped="1"/>'
                     '</testsuites>', encoding="utf-8")
    assert judges.junit_counts(junit) == {"tests": 5, "failures": 1, "errors": 1,
                                            "skipped": 1}
