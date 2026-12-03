"""Tests for scripts/release_records.py, the release records check (#433).

Traces to: ETB-SUP8-001 §5.6.
"""

from __future__ import annotations

import importlib.util
import pathlib

import pytest

ROOT = pathlib.Path(__file__).resolve().parents[1]


def load_script():
    spec = importlib.util.spec_from_file_location(
        "release_records_script", ROOT / "scripts" / "release_records.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


rr = load_script()

VERSION = "0.05.0000"
PREVIOUS = "0.04.0000"

#: A controlled document's identification and history, as doc_versions reads them.
CONTROLLED = """# A Document

## 1. Document Identification & Control

| Field | Value | Field | Value |
|---|---|---|---|
| **Document ID** | ETB-TEST-001 | **Version** | [latest, §2](#2-revision-history) |
| **Project** | Embedded Test Bench | **Date** | [latest, §2](#2-revision-history) |

## 2. Revision History

| Version | Date | Author | Description of Change |
|---|---|---|---|
| 0.1 | 2026-12-01 | Claude | initial |
{extra}
## 3. Body

Text.
"""


#: The parts of a record set that a test can leave out, all present by default.
PARTS = ("risk", "deviation", "audit", "recovery", "tag_audit", "export")


def records(version=VERSION, previous=PREVIOUS, drop=(), next_row=False, **leave_out):
    """A full set of record documents, less ``drop`` and any part set False."""
    has = {part: leave_out.get(part, True) for part in PARTS}
    tag = "`v%s`" % version
    before = "`v%s`" % previous
    review = ("# Record\n\n## 5. Review: %s\n\n### 5.1 Milestones\n\n%s%s\n"
              "## 6. Review & Approval\n")
    trend = "# Plan\n\n### 9.1 Trend Analyses\n\n#### Release %s (2026-12-08, #410)\n\nText.\n"
    files = {
        rr.SUP1_003: "# Record\n\n## 4. Audit\n\n### 4.3 QA Summary: %s\n\nText.\n" % tag,
        rr.MAN3_002: review % (
            tag,
            "### 5.7 Risk Review\n\nText.\n\n" if has["risk"] else "",
            "### 5.9 Deviation Review\n\nText.\n\n" if has["deviation"] else ""),
        rr.SUP9_001: trend % tag,
        rr.SVD_001: "# SVD\n\n| **Baseline** | Release baseline %s, a minor release |\n" % tag,
        rr.SUP8_002: (
            "# Record\n\n## 4. Baseline %s\n\n%s%s%s"
            "## 5. Baseline %s\n\n%s%s"
            "## 6. Review & Approval\n") % (
            before,
            "### 4.1 Configuration Audit\n\nText.\n\n",
            "### 4.3 Configuration Audit on the Tag\n\nText.\n\n" if has["tag_audit"] else "",
            "### 4.4 Export of the GitHub-only Records\n\nText.\n\n" if has["export"] else "",
            tag,
            "### 5.1 Configuration Audit\n\nText.\n\n" if has["audit"] else "",
            "### 5.2 Recovery Check\n\nText.\n\n" if has["recovery"] else ""),
        "docs/aspice/EmbeddedTestBench_TEST_001.md": CONTROLLED.format(
            extra="| next | 2026-12-02 | Claude | #1: a change |\n" if next_row else ""),
    }
    for path in drop:
        files.pop(path)
    return files


def write(root, files):
    for path, text in files.items():
        target = root / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(text, encoding="utf-8")
    return root


TAGS = ["v0.03.0000", "v" + PREVIOUS]


class TestParsing:
    def test_a_release_branch_gives_its_version(self):
        assert rr.parse_branch("release/v0.04.0000") == ("release", "0.04.0000")

    def test_a_hotfix_branch_gives_its_version(self):
        assert rr.parse_branch("hotfix/v0.04.0001") == ("hotfix", "0.04.0001")

    @pytest.mark.parametrize("branch", ["develop", "feature/433-x", "release/0.04.0000",
                                        "release/v0.04", "dependabot/github_actions/x"])
    def test_any_other_branch_has_nothing_to_check(self, branch):
        assert rr.parse_branch(branch) is None

    def test_versions_compare_as_numbers(self):
        assert rr.parse_version("v0.10.0000") > rr.parse_version("0.9.9999")

    def test_the_previous_release_is_the_highest_tag_below(self):
        tags = ["v0.03.0000", "v0.04.0000", "v0.04.0001", "v0.05.0000", "not-a-tag"]
        assert rr.previous_release("0.05.0000", tags) == "0.04.0001"

    def test_the_first_release_has_no_previous(self):
        assert rr.previous_release("0.01.0000", ["v0.01.0000"]) is None


class TestHeadings:
    def test_a_heading_inside_a_code_fence_is_not_a_heading(self):
        text = "# Real\n\n```\n# Not a heading\n```\n\n## Also real\n"
        assert [title for _, _, title in rr.headings(text)] == ["Real", "Also real"]

    def test_a_section_holds_the_headings_below_it_up_to_its_level(self):
        text = "## A\n### A.1\n#### A.1.1\n## B\n### B.1\n"
        assert rr.section(text, "A") == ("A", ["A.1", "A.1.1"])

    def test_a_missing_section_is_none(self):
        assert rr.section("## A\n", "Z") is None


class TestCheck:
    def test_a_release_with_every_record_passes(self, tmp_path):
        assert rr.problems(VERSION, root=write(tmp_path, records()), tags=TAGS) == []

    @pytest.mark.parametrize("path,record", [
        (rr.SUP1_003, "RR1"), (rr.MAN3_002, "RR2"), (rr.SUP9_001, "RR5")])
    def test_a_missing_release_branch_record_is_reported(self, tmp_path, path, record):
        files = records()
        files[path] = "# Empty\n"
        found = rr.problems(VERSION, root=write(tmp_path, files), tags=TAGS)
        assert [message for message in found if message.startswith(record)]

    @pytest.mark.parametrize("option,record", [
        ("risk", "RR3"), ("deviation", "RR4"), ("audit", "RR7"), ("recovery", "RR8"),
        ("tag_audit", "RR9"), ("export", "RR10")])
    def test_each_missing_part_is_reported_by_its_record(self, tmp_path, option, record):
        found = rr.problems(VERSION, root=write(tmp_path, records(**{option: False})), tags=TAGS)
        assert len(found) == 1 and found[0].startswith(record)

    def test_an_svd_for_another_version_fails_rr6(self, tmp_path):
        files = records()
        files[rr.SVD_001] = "# SVD\n\n| **Baseline** | Release baseline `v0.04.0000` |\n"
        found = rr.problems(VERSION, root=write(tmp_path, files), tags=TAGS)
        assert found and found[0].startswith("RR6")

    def test_a_next_revision_row_left_fails_rr6(self, tmp_path):
        found = rr.problems(VERSION, root=write(tmp_path, records(next_row=True)), tags=TAGS)
        assert len(found) == 1 and "TEST_001" in found[0] and found[0].startswith("RR6")

    def test_a_missing_file_is_reported(self, tmp_path):
        found = rr.problems(VERSION, root=write(tmp_path, records(drop=(rr.SVD_001,))), tags=TAGS)
        assert found == ["%s: file not found" % rr.SVD_001]

    def test_a_hotfix_is_not_checked_for_rr1_to_rr5(self, tmp_path):
        files = records()
        for path in (rr.SUP1_003, rr.MAN3_002, rr.SUP9_001):
            files[path] = "# Empty\n"
        assert rr.problems(VERSION, root=write(tmp_path, files), hotfix=True, tags=TAGS) == []

    def test_a_hotfix_is_checked_for_its_baseline(self, tmp_path):
        found = rr.problems(VERSION, root=write(tmp_path, records(recovery=False)),
                            hotfix=True, tags=TAGS)
        assert len(found) == 1 and found[0].startswith("RR8")

    def test_a_previous_release_before_the_rule_is_not_checked(self, tmp_path):
        files = records(version="0.04.0000", previous="0.03.0000", tag_audit=False, export=False)
        assert rr.problems("0.04.0000", root=write(tmp_path, files),
                           tags=["v0.02.0002", "v0.03.0000"]) == []


class TestCommand:
    def test_another_branch_passes_with_nothing_to_check(self, capsys):
        assert rr.main(["check", "--branch", "develop"]) == 0
        assert "nothing to check" in capsys.readouterr().out

    def test_missing_records_exit_1_and_are_listed(self, tmp_path, capsys):
        files = records(risk=False)
        code = rr.main(["check", "--version", VERSION, "--root", str(write(tmp_path, files))])
        out = capsys.readouterr().out
        assert code == 1
        assert "RR3" in out

    def test_a_bad_version_is_a_usage_error(self):
        with pytest.raises(SystemExit) as caught:
            rr.main(["check", "--version", "0.04"])
        assert caught.value.code == 2

    def test_the_branch_form_checks_a_release(self, tmp_path, monkeypatch, capsys):
        monkeypatch.setattr(rr, "git_tags", lambda root: TAGS)
        code = rr.main(["check", "--branch", "release/v" + VERSION,
                        "--root", str(write(tmp_path, records()))])
        assert code == 0
        assert "present for release v%s" % VERSION in capsys.readouterr().out
