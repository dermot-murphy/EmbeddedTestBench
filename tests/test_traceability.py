"""Consistency between the code and the ASPICE work products.

Traceability documents rot silently: a requirement is added and never traced, a
design unit is renamed and the docstring pointing at it goes stale, an element is
deleted and its rows linger. None of that breaks a build, so none of it gets
noticed until an assessment.

These tests make the documents part of the build. They check consistency, not
content — whether a requirement is *well written* is a review question, but
whether it is *traced at all* is mechanical.

Traces to: SWE4-UT-TRACE, and the SWE.1/2/3/4 base practices for bidirectional
traceability.
"""

from __future__ import annotations

import pathlib
import re
import subprocess

import pytest

ROOT = pathlib.Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs" / "aspice"
SOURCE_DIRS = (ROOT / "benchtools", ROOT / "tests")

REQUIREMENTS_DOC = DOCS / "EmbeddedTestBench_SWE1_SW_Requirements.md"
ARCHITECTURE_DOC = DOCS / "EmbeddedTestBench_SWE2_SW_Architecture.md"
DESIGN_DOC = DOCS / "EmbeddedTestBench_SWE3_Detailed_Design.md"
TEST_SPEC_DOC = DOCS / "EmbeddedTestBench_SWE4_Unit_Verification.md"
MATRIX_DOC = DOCS / "EmbeddedTestBench_Traceability_Matrix.md"
REPORT_DOC = DOCS / "EmbeddedTestBench_SWE4_Unit_Verification_Report.md"

def _element_prefixes() -> list:
    """The element prefixes of ETB-SWE1-001 §5, longest first.

    Read from the document, not listed here, so that a new element cannot be
    left out of the checks (#368: ``VIEW`` and ``DMM`` were). Longest first,
    so that ``PSCOPE`` is not read as ``SCOPE`` one character in (#200).
    """
    text = REQUIREMENTS_DOC.read_text(encoding="utf-8")
    section = text[text.index("## 5. Element structure"):]
    section = section[:section.index("\n## ", 1)]
    found = re.findall(r"^\| `([A-Z0-9]+)-` \|", section, re.M)
    return sorted(set(found), key=lambda prefix: (-len(prefix), prefix))


_PREFIXES = "(?:%s)" % "|".join(_element_prefixes())

#: Requirement identifier, e.g. CORE-FR-001, JLINK-FR-060 or CORE-NFR-007.
_REQUIREMENT = _PREFIXES + r"-(?:FR|NFR)-\d{3}"

#: Design unit identifier, e.g. CORE-DD-SCPI.
_DESIGN_UNIT = _PREFIXES + r"-DD-[A-Z0-9]+"

#: Anything shaped like a design unit, whatever its prefix: catches an ID of
#: a retired scheme such as ``SWE3-DD-VXI11`` (#368).
_ANY_DESIGN_UNIT = r"\b[A-Z][A-Z0-9]*-DD-[A-Z0-9]+"

#: Architectural element identifier, e.g. CORE-ARC-006.
_ARCHITECTURE = _PREFIXES + r"-ARC-\d{3}"

#: Project-owned firmware and plugin source, which carry design traces as the
#: Python package does. Vendor trees are not scanned.
_TRACED_TREES = (ROOT / "benchtools", ROOT / "plugins", ROOT / "firmware")
_TRACED_SUFFIXES = {".py", ".c", ".h"}
_VENDOR_PARTS = {"__pycache__", "_build", "build", "nRF5_SDK", "sdk", "external", "vendor"}

#: Files that carry no behaviour of their own: a package's ``__init__`` and
#: ``__main__``. They still need a ``Traces to`` line, but not a unit.
_NO_UNIT_NEEDED = {"__init__.py", "__main__.py"}


def _text(path: pathlib.Path) -> str:
    assert path.exists(), "missing work product: %s" % path.relative_to(ROOT)
    # The documents are UTF-8; the locale default (cp1252 on Windows) cannot
    # read every byte in them (#286).
    return path.read_text(encoding="utf-8")


def _declared_requirements() -> set:
    """Requirements defined in SWE.1, i.e. appearing in a table's first column."""
    return set(re.findall(r"^\| (%s)" % _REQUIREMENT, _text(REQUIREMENTS_DOC), re.M))


def _source_files():
    for directory in SOURCE_DIRS:
        for path in directory.rglob("*.py"):
            if "__pycache__" not in path.parts:
                yield path


def _read(path: pathlib.Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace")


#: Build files and page scripts that carry a unit's trace (for example BLE-DD-BUILD,
#: VIEW-DD-PAGE).
_BUILD_NAMES = {"Makefile", "CMakeLists.txt", "pico_sdk_import.cmake"}
_BUILD_SUFFIXES = {".cmake", ".bat", ".sh", ".emProject", ".xml", ".ld", ".js"}


#: Directories the walk of ``_walked_files`` skips: build output and caches
#: that ``.gitignore`` keeps out of a clone's tracked files (#458).
_UNTRACKED_PARTS = _VENDOR_PARTS | {"Output", ".pytest_cache", "dist", "results"}


def _walked_files():
    """Every file under ``_TRACED_TREES``, less build output and caches.

    The tree of a ``git archive`` or a source download has no git history, so
    ``git ls-files`` cannot list it (#458). This walk stands in for it there.
    ``test_the_walk_finds_what_git_tracks`` keeps the two in step."""
    for tree in _TRACED_TREES:
        for path in sorted(tree.rglob("*")):
            relative = path.relative_to(ROOT).parts
            if (_UNTRACKED_PARTS & set(relative)
                    or any(part.endswith(".egg-info") for part in relative)):
                continue
            if path.is_file():
                yield path


def _git_files():
    """The files git tracks under ``_TRACED_TREES``, or None without git."""
    if not (ROOT / ".git").exists():
        return None
    trees = [str(tree.relative_to(ROOT)) for tree in _TRACED_TREES]
    try:
        listed = subprocess.run(["git", "ls-files", "-z", "--"] + trees, cwd=ROOT,
                                capture_output=True, check=True).stdout.decode("utf-8")
    except (OSError, subprocess.CalledProcessError):
        return None
    return [ROOT / name for name in listed.split("\0") if name]


def _tracked_files():
    """The files git tracks under ``_TRACED_TREES``. Build output and
    anything else untracked is left out, and the walk stays fast. Where
    there is no git history, the walk of ``_walked_files`` is used (#458)."""
    listed = _git_files()
    return listed if listed is not None else list(_walked_files())


def _traced_files(build_files: bool = False, files=None):
    """Project-owned source under ``_TRACED_TREES``; with ``build_files``,
    their build scripts, configuration and page scripts too. ``files`` is
    the list to filter, by default ``_tracked_files()``."""
    for path in (_tracked_files() if files is None else files):
        if _VENDOR_PARTS & set(path.parts) or not path.is_file():
            continue
        if path.suffix in _TRACED_SUFFIXES:
            yield path
        elif build_files and (path.name in _BUILD_NAMES
                              or path.suffix in _BUILD_SUFFIXES
                              or path.name == "sdk_config.h"):
            yield path


@pytest.mark.parametrize(
    "path",
    [REQUIREMENTS_DOC, ARCHITECTURE_DOC, DESIGN_DOC, TEST_SPEC_DOC, MATRIX_DOC,
     DOCS / "EmbeddedTestBench_SWE4_Unit_Verification_Report.md",
     DOCS / "EmbeddedTestBench_IF001_GPD3303D_Remote_Control_Interface.md",
     DOCS / "EmbeddedTestBench_IF002_PicoScope3000_Driver_Interface.md",
     DOCS / "EmbeddedTestBench_SWE3_002_GPD3303D_Driver_Design.md",
     ROOT / "docs" / "tek3014b" / "VISA_Determination_Report.md"],
    ids=lambda p: p.name,
)
def test_work_product_present(path):
    """Each work product this module reads exists."""
    assert path.exists(), "missing work product: %s" % path


class TestRequirementTraceability:
    def test_requirements_are_declared(self):
        """Guard against the whole class passing on an empty set."""
        assert len(_declared_requirements()) > 50

    def test_every_requirement_appears_in_the_matrix(self):
        matrix = _text(MATRIX_DOC)
        missing = sorted(r for r in _declared_requirements() if r not in matrix)
        assert not missing, (
            "%d requirement(s) are not traced in the traceability matrix: %s"
            % (len(missing), ", ".join(missing))
        )

    def test_the_matrix_has_no_orphan_requirements(self):
        """A row naming a requirement SWE.1 does not define is a stale row."""
        declared = _declared_requirements()
        claimed = set(re.findall(_REQUIREMENT, _text(MATRIX_DOC)))
        orphans = sorted(claimed - declared)
        assert not orphans, (
            "the matrix references %d requirement(s) that SWE.1 does not define: %s"
            % (len(orphans), ", ".join(orphans))
        )

    def test_requirements_cited_in_code_are_defined(self):
        """A docstring may not cite a requirement that does not exist."""
        declared = _declared_requirements()
        offenders = []
        for path in _source_files():
            for cited in set(re.findall(_REQUIREMENT, path.read_text())):
                if cited not in declared:
                    offenders.append("%s cites %s" % (path.relative_to(ROOT), cited))
        assert not offenders, (
            "undefined requirement(s) cited in source:\n  " + "\n  ".join(sorted(offenders))
        )


class TestDesignTraceability:
    def test_design_units_are_declared(self):
        assert len(set(re.findall(_DESIGN_UNIT, _text(DESIGN_DOC)))) > 15

    def test_design_units_cited_in_code_are_defined(self):
        """Every ``Traces to: ...-DD-X`` must name a section of SWE.3."""
        declared = set(re.findall(_DESIGN_UNIT, _text(DESIGN_DOC)))
        offenders = []
        for path in (ROOT / "benchtools").rglob("*.py"):
            if "__pycache__" in path.parts:
                continue
            for cited in set(re.findall(_DESIGN_UNIT, path.read_text())):
                if cited not in declared:
                    offenders.append("%s cites %s" % (path.relative_to(ROOT), cited))
        assert not offenders, (
            "undefined design unit(s) cited in source:\n  " + "\n  ".join(sorted(offenders))
        )

    def test_every_module_names_a_declared_design_unit(self):
        """'Traces to' must name a unit, not only a requirement (#368)."""
        declared = set(re.findall(_DESIGN_UNIT, _text(DESIGN_DOC)))
        offenders = [
            str(path.relative_to(ROOT)) for path in _traced_files()
            if path.name not in _NO_UNIT_NEEDED
            and not set(re.findall(_DESIGN_UNIT, _read(path))) & declared
        ]
        assert not offenders, (
            "file(s) that name no design unit of ETB-SWE3-001:\n  "
            + "\n  ".join(sorted(offenders))
        )

    def test_no_file_cites_a_unit_of_another_scheme(self):
        """An ID such as SWE3-DD-VXI11 is a stale trace, not a unit (#368)."""
        declared = set(re.findall(_DESIGN_UNIT, _text(DESIGN_DOC)))
        offenders = sorted(
            "%s cites %s" % (path.relative_to(ROOT), cited)
            for path in _traced_files()
            for cited in set(re.findall(_ANY_DESIGN_UNIT, _read(path))) - declared
        )
        assert not offenders, "undeclared design unit(s):\n  " + "\n  ".join(offenders)

    def test_every_design_unit_is_cited_by_its_code(self):
        """Downward traceability: each unit is named by the code it describes (#368)."""
        declared = set(re.findall(_DESIGN_UNIT, _text(DESIGN_DOC)))
        cited = set()
        for path in _traced_files(build_files=True):
            cited |= set(re.findall(_DESIGN_UNIT, _read(path)))
        missing = sorted(declared - cited)
        assert not missing, (
            "design unit(s) of ETB-SWE3-001 named by no file of the code: "
            + ", ".join(missing)
        )

    def test_every_firmware_file_declares_its_trace(self):
        """Project-owned C carries its trace as the Python does (#368)."""
        offenders = [
            str(path.relative_to(ROOT)) for path in _traced_files()
            if path.suffix in (".c", ".h") and "Traces to" not in _read(path)
        ]
        assert not offenders, (
            "firmware file(s) with no 'Traces to' line:\n  " + "\n  ".join(sorted(offenders))
        )

    def test_no_file_cites_an_id_of_a_retired_scheme(self):
        """SWE1-FR-001 and SWE2-ARC-003 were the IDs before the element
        prefixes; a trace in that form names nothing that exists (#368)."""
        offenders = sorted(
            "%s cites %s" % (path.relative_to(ROOT), cited)
            for path in _traced_files()
            for cited in set(re.findall(r"\bSWE\d-(?:FR|NFR|ARC|DD)-[A-Z0-9]+", _read(path)))
        )
        assert not offenders, "retired ID(s):\n  " + "\n  ".join(offenders)

    @pytest.mark.skipif(_git_files() is None, reason="needs a git clone to compare with")
    def test_the_walk_finds_what_git_tracks(self):
        """Without git the walk stands in for ``git ls-files`` (#458). In a
        clone, the walk must find every traced file git tracks, build files
        included, and nothing that ``.gitignore`` excludes. A new file not
        yet added to git is allowed: an export would not hold it anyway."""
        tracked = {path.relative_to(ROOT) for path in
                   _traced_files(build_files=True, files=_git_files())}
        walked = {path.relative_to(ROOT) for path in
                  _traced_files(build_files=True, files=list(_walked_files()))}
        trees = [str(tree.relative_to(ROOT)) for tree in _TRACED_TREES]
        ignored = subprocess.run(
            ["git", "ls-files", "-z", "--others", "--ignored", "--exclude-standard", "--"]
            + trees, cwd=ROOT, capture_output=True, check=True).stdout.decode("utf-8")
        ignored = {pathlib.Path(name) for name in ignored.split("\0") if name}
        assert tracked <= walked, "git only: %s" % sorted(map(str, tracked - walked))
        assert not (walked - tracked) & ignored, (
            "walked although .gitignore excludes it: %s"
            % sorted(map(str, (walked - tracked) & ignored))
        )

    def test_the_element_prefixes_are_read_from_the_requirements(self):
        prefixes = _element_prefixes()
        assert {"CORE", "VIEW", "DMM", "PSCOPE", "SCOPE"} <= set(prefixes)
        assert prefixes.index("PSCOPE") < prefixes.index("SCOPE")

    def test_every_module_declares_its_trace(self):
        """Upward traceability is carried in the artefact, not only in a table."""
        offenders = [
            str(path.relative_to(ROOT))
            for path in _source_files()
            if "Traces to" not in path.read_text()
        ]
        assert not offenders, (
            "module(s) with no 'Traces to' line in their docstring:\n  "
            + "\n  ".join(sorted(offenders))
        )


class TestTestGroupTraceability:
    def test_test_groups_are_declared(self):
        assert len(set(re.findall(r"SWE4-UT-[A-Z0-9]+", _text(TEST_SPEC_DOC)))) > 15

    def test_test_groups_cited_in_tests_are_declared(self):
        declared = set(re.findall(r"SWE4-UT-[A-Z0-9]+", _text(TEST_SPEC_DOC)))
        offenders = []
        for path in (ROOT / "tests").rglob("*.py"):
            if "__pycache__" in path.parts:
                continue
            for cited in set(re.findall(r"SWE4-UT-[A-Z0-9]+", path.read_text())):
                if cited not in declared:
                    offenders.append("%s cites %s" % (path.relative_to(ROOT), cited))
        assert not offenders, (
            "test group(s) cited in tests but absent from the test specification:\n  "
            + "\n  ".join(sorted(offenders))
        )

    def test_every_test_file_belongs_to_a_group(self):
        """A pytest file no group names has no test-case ID and no trace (#292)."""
        named = _named_test_files(_text(TEST_SPEC_DOC))
        unnamed = sorted(
            path.relative_to(ROOT / "tests").as_posix()
            for path in (ROOT / "tests").rglob("test_*.py")
            if "__pycache__" not in path.parts
            and path.relative_to(ROOT / "tests").as_posix() not in named)
        assert not unnamed, (
            "pytest file(s) under tests/ that no group in ETB-SWE4-001 names:\n  "
            + "\n  ".join(unnamed))

    def test_every_named_test_file_exists(self):
        """A group citing a deleted file would cite tests that do not exist."""
        missing = sorted(name for name in _named_test_files(_text(TEST_SPEC_DOC))
                         if not (ROOT / "tests" / name).is_file())
        assert not missing, (
            "file(s) named by a group in ETB-SWE4-001 that are not under tests/:\n  "
            + "\n  ".join(missing))

    def test_named_files_are_read_from_the_file_column_only(self):
        """Only the file column counts, a firmware glob is skipped, and a bare
        name is a top-level file: it does not name a nested file of that name."""
        text = (
            "| SWE4-UT-TRACE | `core/test_a.py`, `test_cli.py` "
            "| Mentions `core/test_other.py` | X |\n"
            "| SWE4-UT-FWUNIT | `firmware/x/test/*.c` | Firmware | Y |\n"
        )
        named = _named_test_files(text)
        assert named == {"core/test_a.py", "test_cli.py"}
        assert "runner/test_cli.py" not in named


def _named_test_files(text: str) -> set:
    """The pytest files the groups in *text* name: each a path under tests/.

    Only a group's file column counts, and only ``.py`` names in backticks;
    a firmware glob (``firmware/.../*.c``) is not a pytest file.
    """
    named = set()
    for match in _GROUP_CELL.finditer(text):
        named.update(re.findall(r"`([\w/]+\.py)`", match.group(2).split("|")[0]))
    return named


#: A first-column cell that names a test group, matched loosely (bold or code
#: marks, any characters to the cell's end) so that a malformed ID is caught
#: rather than silently dropped; the strict form is what an ID must be.
_GROUP_CELL = re.compile(r"^\|\s*[*`]*(SWE4-UT-[^|*`\s]*)[*`]*\s*\|(.*)$", re.M)
_GROUP_ID = re.compile(r"SWE4-UT-[A-Z0-9]+")

#: What a result cell may say: a verdict, optionally with a note in brackets,
#: or "Not run:" with the reason.
_VERDICT = re.compile(r"^(?:(?:Pass|Fail|\d+ failed|Pass, \d+ skipped)(?: \(.+\))?|Not run: .+)$")


def _report_section() -> str:
    text = _text(REPORT_DOC)
    start = text.index("## 5. Results by test group")
    return text[start:text.index("\n## ", start + 1)]


def _report_rows() -> dict:
    """Test group -> its (tests, result) cells in the report's results table (section 5)."""
    rows = {}
    for match in _GROUP_CELL.finditer(_report_section()):
        cells = [cell.strip() for cell in match.group(2).split("|")]
        rows[match.group(1)] = (cells[1] if len(cells) > 1 else "",
                                cells[2] if len(cells) > 2 else "")
    return rows


def _report_results() -> set:
    """Test groups with a row in the report's results table (section 5)."""
    return set(_report_rows())


def _specified_groups() -> set:
    """Test groups defined in the specification, i.e. a table's first column."""
    return {match.group(1) for match in _GROUP_CELL.finditer(_text(TEST_SPEC_DOC))}


class TestVerificationReport:
    """Every specified test group has a result in the report, and the report has
    no result for a group the specification does not define (#286)."""

    def test_the_report_has_results(self):
        """Guard against the class passing on an empty table."""
        assert len(_report_results()) > 50

    def test_every_group_id_is_well_formed(self):
        malformed = sorted(group for group in _specified_groups() | _report_results()
                           if not _GROUP_ID.fullmatch(group))
        assert not malformed, "malformed test group ID(s): %s" % ", ".join(malformed)

    def test_every_specified_group_has_a_result(self):
        missing = sorted(_specified_groups() - _report_results())
        assert not missing, (
            "test group(s) with no row in ETB-SWE4-002 section 5:\n  " + "\n  ".join(missing))

    def test_every_result_is_for_a_specified_group(self):
        extra = sorted(_report_results() - _specified_groups())
        assert not extra, (
            "row(s) in ETB-SWE4-002 section 5 for groups ETB-SWE4-001 does not define:\n  "
            + "\n  ".join(extra))

    def test_every_result_has_a_count_and_a_verdict(self):
        offenders = []
        for group, (tests, result) in sorted(_report_rows().items()):
            if not tests.isdigit():
                offenders.append("%s: tests %r is not a count" % (group, tests))
            elif tests == "0" and not result.startswith("Not run:"):
                offenders.append("%s: %r with no tests" % (group, result))
            if not _VERDICT.match(result):
                offenders.append("%s: result %r is not a verdict" % (group, result))
        assert not offenders, "ETB-SWE4-002 section 5:\n  " + "\n  ".join(offenders)


class TestSystemTraceability:
    """The chain stakeholder -> system -> software, one requirement at a time,
    as ETB-RTM-001 records it (#364)."""

    SYS2_DOC = DOCS / "EmbeddedTestBench_SYS2_System_Requirements.md"
    SYS3_DOC = DOCS / "EmbeddedTestBench_SYS3_System_Architecture.md"

    @staticmethod
    def _section(title: str) -> list:
        text = _text(MATRIX_DOC)
        start = text.index(title)
        end = text.index("\n## ", start)
        rows = []
        for line in text[start:end].splitlines():
            cells = [cell.strip() for cell in line.split("|")[1:-1]]
            if cells and re.match(r"^(STK|ETB-SYS2|[A-Z0-9]+-(?:FR|NFR|ARC))-", cells[0]):
                rows.append(cells)
        return rows

    def _system_requirements(self) -> set:
        return set(re.findall(r"^\| (ETB-SYS2-0\d\d) \| .* \| [TAID] \| `v",
                              _text(self.SYS2_DOC), re.M))

    def test_every_stakeholder_need_has_a_system_requirement(self):
        """Each STK-nn names at least one system requirement."""
        rows = self._section("Stakeholder Needs to System Requirements")
        assert len(rows) == 26
        empty = [row[0] for row in rows if not re.search(r"ETB-SYS2-\d{3}", row[1])]
        assert not empty, "stakeholder requirement(s) with no system requirement: %s" % empty

    def test_every_system_requirement_is_traced_both_ways(self):
        """Each system requirement has a stakeholder parent, elements and software children."""
        declared = self._system_requirements()
        rows = {row[0]: row for row in
                self._section("System Requirements to Elements and Software Requirements")}
        assert set(rows) == declared, sorted(declared ^ set(rows))
        elements = set(re.findall(r"\*\*(SE-[A-Z0-9]+)\*\*", _text(self.SYS3_DOC)))
        software = _declared_requirements()
        problems = []
        for rid, (_, stk, allocated, refined) in rows.items():
            if not re.search(r"STK-\d+", stk):
                problems.append("%s has no stakeholder parent" % rid)
            named = set(re.findall(r"SE-[A-Z0-9]+", allocated))
            if not named or named - elements:
                problems.append("%s: elements %s" % (rid, sorted(named - elements) or "none"))
            children = set(re.findall(_REQUIREMENT, refined))
            if not children or children - software:
                problems.append("%s: software %s" % (rid, sorted(children - software) or "none"))
        assert not problems, "\n  ".join(["system trace:"] + problems)

    def _architecture_allocation(self) -> dict:
        """ETB-SYS3-001 §7, one entry per system requirement.

        A row names one requirement, a pair (``ETB-SYS2-046, -047``) or a range
        (``ETB-SYS2-020 to -025``); a range covers the declared requirements
        between its ends.
        """
        declared = sorted(self._system_requirements())
        text = _text(self.SYS3_DOC)
        start = text.index("## 7. Requirement Allocation")
        section = text[start:text.index("\n## ", start + 1)]
        allocation = {}
        for line in section.splitlines():
            cells = [cell.strip() for cell in line.split("|")[1:-1]]
            if len(cells) != 2 or not cells[0].startswith("ETB-SYS2-"):
                continue
            numbers = re.findall(r"-(\d{3})\b", cells[0])
            if " to " in cells[0]:
                low, high = "ETB-SYS2-" + numbers[0], "ETB-SYS2-" + numbers[-1]
                covered = [rid for rid in declared if low <= rid <= high]
            else:
                covered = ["ETB-SYS2-" + number for number in numbers]
            for rid in covered:
                assert rid not in allocation, "%s is allocated twice in ETB-SYS3-001 §7" % rid
                allocation[rid] = set(re.findall(r"SE-[A-Z0-9]+", cells[1]))
        return allocation

    def test_the_architecture_and_the_matrix_allocate_alike(self):
        """ETB-SYS3-001 §7 and ETB-RTM-001 §24 give the same elements for every
        system requirement (#380: they had drifted apart)."""
        declared = self._system_requirements()
        architecture = self._architecture_allocation()
        matrix = {row[0]: set(re.findall(r"SE-[A-Z0-9]+", row[2])) for row in
                  self._section("System Requirements to Elements and Software Requirements")}
        assert set(architecture) == declared, sorted(declared ^ set(architecture))
        differ = ["%s: SYS3 %s, RTM %s" % (rid, sorted(architecture[rid]),
                                           sorted(matrix.get(rid, set())))
                  for rid in sorted(declared) if architecture[rid] != matrix.get(rid)]
        assert not differ, "allocation differs:\n  " + "\n  ".join(differ)

    def test_every_software_requirement_has_a_system_parent(self):
        """Each software requirement names at least one declared system requirement."""
        declared = self._system_requirements()
        section = self._section("Software Requirements to System Requirements")
        rows = {row[0]: row for row in section}
        software = _declared_requirements()
        assert set(rows) == software, sorted(software ^ set(rows))[:10]
        orphans = [rid for rid, row in rows.items()
                   if not set(re.findall(r"ETB-SYS2-\d{3}", row[1])) or
                   set(re.findall(r"ETB-SYS2-\d{3}", row[1])) - declared]
        assert not orphans, "software requirement(s) with no valid system parent: %s" % orphans[:10]

    def test_every_system_requirement_has_its_integration_and_qualification_rows(self):
        """ETB-RTM-001's SYS.4 and SYS.5 sections name every system requirement,
        each case and scenario they cite is declared, and every requirement has
        a qualification scenario (review of #401)."""
        declared = self._system_requirements()
        sys4 = _text(DOCS / "EmbeddedTestBench_SYS4_System_Integration_Test.md")
        sys5 = _text(DOCS / "EmbeddedTestBench_SYS5_System_Qualification_Test.md")
        cases = set(re.findall(r"^\| (ETB-SIT-\d+) \|", sys4, re.M))
        scenarios = set(re.findall(r"^### (QS-\d+b?) ", sys5, re.M))
        problems = []
        checks = (("System Requirements to Integration Cases", cases, False),
                  ("System Requirements to Qualification Scenarios", scenarios, True))
        for title, known, required in checks:
            rows = {row[0]: row[1] for row in self._section(title)}
            if set(rows) != declared:
                problems.append("%s: rows differ for %s" % (title, sorted(declared ^ set(rows))))
            for rid, cell in rows.items():
                named = set(re.findall(r"ETB-SIT-\d+|QS-\d+b?", cell))
                if named - known:
                    problems.append("%s: %s names %s" % (title, rid, sorted(named - known)))
                if required and not named:
                    problems.append("%s: %s has no scenario" % (title, rid))
        assert not problems, "\n  ".join(["system verification trace:"] + problems)

    def test_every_software_element_realises_a_system_element(self):
        """Each SWE.2 element maps to at least one SYS.3 element."""
        rows = self._section("Software Architecture to System Architecture")
        declared = set(re.findall(_ARCHITECTURE, _text(ARCHITECTURE_DOC)))
        assert {row[0] for row in rows} == declared, sorted(declared ^ {row[0] for row in rows})
        assert all(re.search(r"SE-[A-Z0-9]+", row[1]) for row in rows)


class TestIntegrationAndQualificationCases:
    """ETB-SWE5-001 §6 and ETB-SWE6-001 §5 name the tests that realise each
    case (#370); a named test that does not exist is a broken trace."""

    DOCS_WITH_CASES = (DOCS / "EmbeddedTestBench_SWE5_SW_Integration_Test.md",
                       DOCS / "EmbeddedTestBench_SWE6_SW_Qualification_Test.md")

    @staticmethod
    def _named_tests(text: str) -> list:
        found = []
        for line in text.splitlines():
            if re.match(r"^\| ETB-(?:IT|QT)-\d+a? \|", line):
                found += re.findall(r"`([\w/]+\.py)::([^`]+)`", line)
        return found

    def test_every_case_names_a_test(self):
        for doc in self.DOCS_WITH_CASES:
            for line in _text(doc).splitlines():
                if re.match(r"^\| ETB-(?:IT|QT)-\d+a? \|", line):
                    assert re.search(r"`[\w/]+\.py::", line), "no test named: " + line[:60]

    def test_every_named_test_exists(self):
        missing = []
        for doc in self.DOCS_WITH_CASES:
            for path, node in self._named_tests(_text(doc)):
                source = ROOT / "tests" / path
                parts = [part.split("[")[0] for part in node.split("::")]
                text = source.read_text(encoding="utf-8") if source.exists() else ""
                defined = bool(text) and ("def %s(" % parts[-1]) in text and all(
                    re.search(r"^\s*class %s\b" % re.escape(cls), text, re.M)
                    for cls in parts[:-1])
                if not defined:
                    missing.append("%s: %s::%s" % (doc.name, path, node))
        assert not missing, "named test(s) not found:\n  " + "\n  ".join(missing)


class TestArchitectureTraceability:
    def test_architectural_elements_cited_in_code_are_defined(self):
        declared = set(re.findall(_ARCHITECTURE, _text(ARCHITECTURE_DOC)))
        offenders = []
        for path in (ROOT / "benchtools").rglob("*.py"):
            if "__pycache__" in path.parts:
                continue
            for cited in set(re.findall(_ARCHITECTURE, path.read_text())):
                if cited not in declared:
                    offenders.append("%s cites %s" % (path.relative_to(ROOT), cited))
        assert not offenders, (
            "undefined architectural element(s) cited in source:\n  "
            + "\n  ".join(sorted(offenders))
        )

    def test_every_decision_is_traced_in_the_matrix(self):
        """Each AD-nn in SWE.2 must be accounted for in the matrix."""
        decisions = set(re.findall(r"^### (AD-\d+)", _text(ARCHITECTURE_DOC), re.M))
        assert len(decisions) >= 8
        matrix = _text(MATRIX_DOC)
        missing = sorted(d for d in decisions if d not in matrix)
        assert not missing, (
            "architectural decision(s) not traced in the matrix: %s" % ", ".join(missing)
        )


class TestRevisionHistoryOrder:
    """Every history table lists its entries oldest first (ETB-SUP8-001 §6.2)."""

    _HEADING = re.compile(r"^#+ .*(?:revision|change) history", re.I)
    _VERSION_ROW = re.compile(r"^\| *(\d+)\.(\d+) *\|")

    def _history_tables(self):
        for path in sorted((ROOT / "docs").rglob("*.md")):
            lines = path.read_text(encoding="utf-8").splitlines()
            for start, line in enumerate(lines):
                if not self._HEADING.match(line):
                    continue
                versions = []
                for row in lines[start + 1:]:
                    if row.startswith("#"):
                        break
                    match = self._VERSION_ROW.match(row)
                    if match:
                        versions.append((int(match.group(1)), int(match.group(2))))
                yield "%s:%d" % (path.relative_to(ROOT).as_posix(), start + 1), versions

    def test_the_documents_have_revision_histories(self):
        assert sum(1 for _, versions in self._history_tables() if versions) >= 30

    def test_every_revision_history_is_oldest_first(self):
        offenders = [
            where for where, versions in self._history_tables()
            if any(later < earlier for earlier, later in zip(versions, versions[1:]))
        ]
        assert not offenders, (
            "revision history not listed oldest first:\n  " + "\n  ".join(offenders)
        )


#: A pipe that ends a cell; an escaped one (backslash-pipe) does not, in GFM.
_CELL_PIPE = re.compile(r"(?<!\\)\|")
_TABLE_SEPARATOR = re.compile(r"^\|[\s:|-]+\|\s*$")


def _table_faults(text: str) -> list:
    """The broken tables in a Markdown text, as (line, reason) pairs (#447).

    A table is a run of lines that start with a pipe, after any indent (a
    table inside a list item is indented). Its second line must be the
    separator, and every row must have as many cells as the header. Rows cut
    off by a blank line, or by a paragraph, start a run with no header:
    GitHub renders them as text. Fenced code blocks are skipped.
    """
    faults = []
    lines = [line.strip() for line in text.splitlines()]
    in_fence = False
    index = 0
    while index < len(lines):
        line = lines[index]
        if line.startswith("```"):
            in_fence = not in_fence
            index += 1
            continue
        if in_fence or not line.startswith("|"):
            index += 1
            continue
        start = index
        while index < len(lines) and lines[index].startswith("|"):
            index += 1
        block = lines[start:index]
        if len(block) < 2 or not _TABLE_SEPARATOR.match(block[1]):
            faults.append((start + 1, "table rows with no header row and separator above them"))
            continue
        width = len(_CELL_PIPE.findall(block[0].strip())) - 1
        for offset, row in enumerate(block):
            cells = len(_CELL_PIPE.findall(row.strip())) - 1
            if cells != width:
                faults.append((start + offset + 1, "%d cells, header has %d" % (cells, width)))
    return faults


class TestDocumentTables:
    """Every table in ``docs/`` renders as a table (#447).

    A blank line inside a table, or a row with one cell too many, breaks it
    without breaking anything else: ETB-SYS4-001 §1 and §2 (#380) and
    ETB-RTM-001 §19 (#342, found by #444) were each found by reading.
    """

    def test_the_check_finds_each_kind_of_fault(self):
        header = "| A | B |\n|---|---|\n"
        assert not _table_faults(header + "| 1 | 2 |\n")
        assert _table_faults(header + "| 1 | 2 |\n\n| 3 | 4 |\n") == [
            (5, "table rows with no header row and separator above them")]
        assert _table_faults(header + "| 1 | 2 | 3 |\n") == [(3, "3 cells, header has 2")]
        assert not _table_faults(header + "| `a\\|b` | 2 |\n")
        assert _table_faults(header + "| `a|b` | 2 |\n") == [(3, "3 cells, header has 2")]
        assert not _table_faults("```\n| not | a table\n```\n")
        indented = "- item\n\n  | A | B |\n  |---|---|\n  | 1 | 2 | 3 |\n"
        assert _table_faults(indented) == [(5, "3 cells, header has 2")]

    def test_every_table_is_intact(self):
        faults = []
        for path in sorted((ROOT / "docs").rglob("*.md")):
            for line, reason in _table_faults(_text(path)):
                faults.append("%s:%d: %s" % (path.relative_to(ROOT).as_posix(), line, reason))
        assert not faults, "broken table(s):\n  " + "\n  ".join(faults)


class TestMatrixFigures:
    """ETB-RTM-001 §18 states how many requirements trace to a test. The
    figures are read from ETB-SWE1-001 here, so that a requirement added or
    withdrawn without them is caught (#447: BLE-FR-005, #427)."""

    _STATEMENT = re.compile(
        r"All (\d+) functional requirements in force \((\d+) declared; [^)]*\) "
        r"and (\d+) non-functional requirements")

    @staticmethod
    def _withdrawn() -> set:
        return set(re.findall(r"^\| (%s) \| \*\*Withdrawn\*\*" % _REQUIREMENT,
                              _text(REQUIREMENTS_DOC), re.M))

    def _figures(self) -> tuple:
        match = self._STATEMENT.search(_text(MATRIX_DOC))
        assert match, "ETB-RTM-001 §18 no longer states the requirement figures"
        return tuple(int(group) for group in match.groups())

    def test_the_functional_figures_match_the_requirements(self):
        in_force, declared, _ = self._figures()
        functional = {req for req in _declared_requirements() if "-FR-" in req}
        assert declared == len(functional)
        assert in_force == len(functional - self._withdrawn())

    def test_the_non_functional_figure_matches_the_requirements(self):
        _, _, non_functional = self._figures()
        assert non_functional == len({req for req in _declared_requirements() if "-NFR-" in req})


class TestCaseMirrors:
    """ETB-RTM-001 §22 repeats, for each integration case, the stage and the
    architecture elements ETB-SWE5-001 §6 gives it, and for each
    qualification case the requirements ETB-SWE6-001 §5 gives it (#447)."""

    SWE5_DOC = DOCS / "EmbeddedTestBench_SWE5_SW_Integration_Test.md"
    SWE6_DOC = DOCS / "EmbeddedTestBench_SWE6_SW_Qualification_Test.md"

    @staticmethod
    def _rows(text: str, prefix: str) -> dict:
        rows = {}
        for line in text.splitlines():
            if re.match(r"^\| %s-\d+a? \|" % prefix, line):
                cells = [cell.strip() for cell in _CELL_PIPE.split(line.strip())[1:-1]]
                rows[cells[0]] = cells
        return rows

    @staticmethod
    def _matrix_section() -> str:
        text = _text(MATRIX_DOC)
        start = text.index("## 22. Integration and Qualification Cases")
        return text[start:text.index("\n## ", start + 1)]

    def test_the_matrix_mirrors_the_integration_cases(self):
        source = self._rows(_text(self.SWE5_DOC), "ETB-IT")
        mirror = self._rows(self._matrix_section(), "ETB-IT")
        assert source and set(mirror) == set(source)
        differ = []
        for case, cells in source.items():
            stages = set(re.findall(r"I\d+", cells[2]))
            elements = set(re.findall(r"[A-Z0-9]+-ARC-\d{3}", cells[3]))
            # An empty set would mean a column moved, in the source or in both.
            if (not stages or not elements
                    or set(re.findall(r"I\d+", mirror[case][1])) != stages
                    or set(re.findall(r"[A-Z0-9]+-ARC-\d{3}", mirror[case][2])) != elements):
                differ.append(case)
        assert not differ, "ETB-RTM-001 §22 differs from ETB-SWE5-001 §6: " + ", ".join(differ)

    def test_the_matrix_mirrors_the_qualification_cases(self):
        source = self._rows(_text(self.SWE6_DOC), "ETB-QT")
        mirror = self._rows(self._matrix_section(), "ETB-QT")
        assert source and set(mirror) == set(source)
        differ = [
            case for case, cells in source.items()
            if not re.findall(_REQUIREMENT, cells[1])
            or set(re.findall(_REQUIREMENT, cells[1]))
            != set(re.findall(_REQUIREMENT, mirror[case][1]))
        ]
        assert not differ, "ETB-RTM-001 §22 differs from ETB-SWE6-001 §5: " + ", ".join(differ)
