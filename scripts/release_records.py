#!/usr/bin/env python3
"""Check that a release carries its release records (ETB-SUP8-001 §5.6).

    python scripts/release_records.py check --branch release/v0.04.0000
    python scripts/release_records.py check --version 0.04.0000 [--hotfix]

Every release makes the records RR1 to RR11 of ETB-SUP8-001 §5.6 (#423,
#239). RR1 to RR8 and RR11 are made on the release branch, before its pull
request into ``main`` merges. RR9 and RR10 need the tag, so they reach
``develop`` through a later pull request; the next release's check confirms
them. A hotfix makes RR6 to RR10, and is checked for RR6 to RR8 only: it
branches from ``main``, which never holds the RR9 and RR10 that went to
``develop``, and it does not make RR11, the Kepler reference run.

``check`` looks for each record by the heading it is filed under, as the
record documents define them (ETB-MAN3-002, ETB-SUP8-002 and ETB-SYS5-002
section 3.1). A heading's title, less its section number, must start with the
text below; a heading inside a section must equal it, except RR11's, which
must start with it (``Kepler Reference Run: **PASS**`` counts).

======  ==================  =====================================================
Record  Document            Heading
======  ==================  =====================================================
RR1     ETB-SUP1-003        ``QA Summary: `v<version>```
RR2     ETB-MAN3-002        ``Review: `v<version>```, holding RR3 and RR4
RR3     ETB-MAN3-002        ``Risk Review`` in the RR2 section
RR4     ETB-MAN3-002        ``Deviation Review`` in the RR2 section
RR5     ETB-SUP9-001        ``Release `v<version>```
RR6     ETB-SVD-001         the text ``Release baseline `v<version>```, and no
                            ``next`` revision row left in any controlled document
RR7     ETB-SUP8-002        ``Baseline `v<version>```, holding
                            ``Configuration Audit``
RR8     ETB-SUP8-002        ``Recovery Check`` in that section
RR9     ETB-SUP8-002        ``Configuration Audit on the Tag`` in the previous
                            release's section
RR10    ETB-SUP8-002        ``Export of the GitHub-only Records`` in the previous
                            release's section
RR11    ETB-SYS5-002        ``Qualification Summary for `v<version>```, holding
                            ``Kepler Reference Run``
======  ==================  =====================================================

RR9 and RR10 are checked for the previous release only from ``v0.04.0000``
onwards; earlier releases predate the rule. The output names the previous
release it checked, or says none was found.

RR11 is checked for a release from ``v0.05.0000`` onwards, and only once the
Kepler reference specification ``specs/qualification/kepler_reference.yaml``
exists (#239): until then the run is not defined. That wait is temporary:
once a release from ``v0.05.0000`` is tagged, a missing specification fails
RR11, and #239's third pull request replaces the wait with a fixed first
release. The output says whether RR11 was checked, and why not.

With ``--branch``, a branch outside ``release/`` and ``hotfix/`` has nothing to
check, and the command passes. A branch inside them whose name is not
``release/v<version>`` or ``hotfix/v<version>`` fails. The command exits 1 and
lists each record it did not find.

``.github/workflows/release_records.yml`` runs it on every pull request into
``main``.

Standard library only, Python 3.8 and later.

Traces to: ETB-SUP8-001 §5.6, issues #423, #433 and #239.
"""

from __future__ import annotations

import argparse
import importlib.util
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

SUP1_003 = "docs/aspice/EmbeddedTestBench_SUP1_003_Process_QA_Record.md"
MAN3_002 = "docs/aspice/EmbeddedTestBench_MAN3_002_Progress_and_Risk_Review_Record.md"
SUP9_001 = "docs/aspice/EmbeddedTestBench_SUP9_Problem_Resolution_Management_Plan.md"
SVD_001 = "docs/aspice/EmbeddedTestBench_SVD_Software_Version_Description.md"
SUP8_002 = "docs/aspice/EmbeddedTestBench_SUP8_002_Configuration_Audit_Record.md"
SYS5_002 = "docs/aspice/EmbeddedTestBench_SYS5_002_System_Qualification_Test_Report.md"

#: The first release whose RR9 and RR10 are checked, by the release after it.
FIRST_CHECKED = (0, 4, 0)

#: The first release that must carry RR11, the Kepler reference run (#239).
FIRST_RR11 = (0, 5, 0)

#: The Kepler reference specification that RR11 runs, named by #239. RR11 is
#: not checked until it exists.
KEPLER_SPEC = "specs/qualification/kepler_reference.yaml"

_VERSION = re.compile(r"^v?(\d+)\.(\d+)\.(\d+)$")
_BRANCH = re.compile(r"^(release|hotfix)/v(\d+\.\d+\.\d+)$")
_GITFLOW = re.compile(r"^(release|hotfix)/", re.IGNORECASE)
_NUMBER = re.compile(r"^\d+(\.\d+)*\.?\s+")
_HEADING = re.compile(r"^(#{1,6})\s+(.*?)\s*$")
_FENCE = re.compile(r"^\s*(```|~~~)")


def _load_doc_versions():
    spec = importlib.util.spec_from_file_location(
        "doc_versions_for_release_records", Path(__file__).with_name("doc_versions.py"))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def parse_version(text):
    """``0.04.0000`` or ``v0.04.0000`` as a tuple of ints, or None."""
    match = _VERSION.match(text.strip())
    if match is None:
        return None
    return tuple(int(part) for part in match.groups())


def parse_branch(branch):
    """``(kind, version)`` for ``release/v<version>`` or ``hotfix/v<version>``.

    ``kind`` is ``release`` or ``hotfix``. Any other branch gives None; see
    ``is_gitflow`` for a malformed release or hotfix branch.
    """
    match = _BRANCH.match(branch.strip())
    if match is None:
        return None
    return match.group(1), match.group(2)


def is_gitflow(branch):
    """True for any branch under ``release/`` or ``hotfix/``, in any case."""
    return _GITFLOW.match(branch.strip()) is not None


def headings(text):
    """The headings of a Markdown text as (line index, level, title).

    Lines inside fenced code blocks are not headings.
    """
    found = []
    fenced = False
    for index, line in enumerate(text.split("\n")):
        if _FENCE.match(line):
            fenced = not fenced
            continue
        if fenced:
            continue
        match = _HEADING.match(line)
        if match:
            found.append((index, len(match.group(1)), match.group(2)))
    return found


def section(text, needle):
    """The headings inside the first section whose title contains ``needle``.

    A title matches when, less its section number, it starts with
    ``needle``. Returns the section's own title and the titles of the headings
    below it, less their section numbers, up to the next heading at its level
    or above; or None when no heading matches.
    """
    found = headings(text)
    for position, (_, level, title) in enumerate(found):
        if bare(title).startswith(needle):
            inner = []
            for _, other_level, other_title in found[position + 1:]:
                if other_level <= level:
                    break
                inner.append(bare(other_title))
            return title, inner
    return None


def bare(title):
    """A heading title less its leading section number, e.g. ``4.3 ``."""
    return _NUMBER.sub("", title, count=1)


def _tag(version):
    return "`v%s`" % version


def _read(root, path):
    file = Path(root) / path
    if not file.is_file():
        return None
    return file.read_text(encoding="utf-8")


def previous_release(version, tags):
    """The highest tag in ``tags`` below ``version``, as its text, or None."""
    wanted = parse_version(version)
    below = []
    for tag in tags:
        parsed = parse_version(tag)
        if parsed is not None and parsed < wanted:
            below.append((parsed, tag.lstrip("v")))
    if not below:
        return None
    return max(below)[1]


def git_tags(root):
    """The repository's ``v*`` tags, or an empty list when git cannot say."""
    try:
        result = subprocess.run(["git", "tag", "--list", "v*"], cwd=str(root),
                                capture_output=True, text=True, check=False)
    except OSError:
        return []
    if result.returncode != 0:
        return []
    return [line.strip() for line in result.stdout.splitlines() if line.strip()]


def _section_problems(text, document, needle, record, parts):
    """The messages for a section that is missing, or lacks a part.

    ``parts`` is a list of (record, title) or (record, title, True): a heading
    inside the section must have each title, or, with True, a title that
    starts with it.
    """
    found = section(text, needle)
    if found is None:
        return ["%s: %s has no heading '%s'" % (record, document, needle)]

    def has(title, starts=False):
        if starts:
            return any(inner.startswith(title) for inner in found[1])
        return title in found[1]

    return ["%s: %s '%s' has no '%s' heading" % (part[0], document, needle, part[1])
            for part in parts if not has(*part[1:])]


def _next_rows(root):
    """A message for each controlled document that still has a ``next`` row."""
    dv = _load_doc_versions()
    found = []
    for path in dv.controlled_documents(root):
        if any(row[1] == dv.NEXT for row in dv.history(dv.read_text(Path(root) / path))):
            found.append("RR6: %s still has a 'next' revision row "
                         "(run scripts/doc_versions.py number)" % path)
    return found


def problems(version, root=ROOT, hotfix=False, tags=None):
    """Every release record missing for ``version``, as a list of messages.

    ``tags`` defaults to the repository's tags. The previous release's RR9 and
    RR10 are checked for a release, not for a hotfix. RR11 is checked as
    ``rr11_state`` says.
    """
    tags = git_tags(root) if tags is None else tags
    state = rr11_state(version, hotfix, root, tags)
    check_rr11 = state == "checked"
    paths = [SUP1_003, MAN3_002, SUP9_001, SVD_001, SUP8_002]
    if check_rr11:
        paths.append(SYS5_002)
    texts = {path: _read(root, path) for path in paths}
    missing = ["%s: file not found" % path for path, text in texts.items() if text is None]
    if missing:
        return missing

    tag = _tag(version)
    found = []
    if not hotfix:
        found += _section_problems(texts[SUP1_003], "ETB-SUP1-003", "QA Summary: " + tag,
                                   "RR1", [])
        found += _section_problems(texts[MAN3_002], "ETB-MAN3-002", "Review: " + tag, "RR2",
                                   [("RR3", "Risk Review"), ("RR4", "Deviation Review")])
        found += _section_problems(texts[SUP9_001], "ETB-SUP9-001", "Release " + tag,
                                   "RR5", [])
    if ("Release baseline " + tag) not in texts[SVD_001]:
        found.append("RR6: ETB-SVD-001 does not name 'Release baseline %s'" % tag)
    found += _next_rows(root)
    found += _section_problems(texts[SUP8_002], "ETB-SUP8-002", "Baseline " + tag, "RR7",
                               [("RR7", "Configuration Audit"), ("RR8", "Recovery Check")])

    previous = previous_release(version, tags)
    if not hotfix and previous is not None and parse_version(previous) >= FIRST_CHECKED:
        found += _section_problems(texts[SUP8_002], "ETB-SUP8-002",
                                   "Baseline " + _tag(previous), "RR9",
                                   [("RR9", "Configuration Audit on the Tag"),
                                    ("RR10", "Export of the GitHub-only Records")])
    if check_rr11:
        found += _section_problems(texts[SYS5_002], "ETB-SYS5-002",
                                   "Qualification Summary for " + tag, "RR11",
                                   [("RR11", "Kepler Reference Run", True)])
    elif state == "spec missing":
        found.append("RR11: %s not found, although %s is tagged; the Kepler reference "
                     "run must be defined (#239)" % (KEPLER_SPEC, released_from_rr11(tags)))
    return found


def released_from_rr11(tags):
    """The lowest tag at or above ``v0.05.0000``, or None."""
    released = sorted((parse_version(tag), tag) for tag in tags
                      if parse_version(tag) is not None
                      and parse_version(tag) >= FIRST_RR11)
    return released[0][1] if released else None


def rr11_state(version, hotfix=False, root=ROOT, tags=None):
    """Whether ``version`` must carry RR11, the Kepler reference run.

    ``hotfix`` and ``before``: not checked. Otherwise, with the Kepler
    reference specification ``KEPLER_SPEC`` present, ``checked``. Without it,
    ``waiting`` while no release from ``v0.05.0000`` is tagged, because the
    run is not yet defined (#239); once one is tagged, ``spec missing``, a
    failure, so that removing the specification cannot switch RR11 off.
    ``tags`` defaults to the repository's tags; with none (git unavailable,
    or a clone without tags) a missing specification is ``waiting``.
    """
    if hotfix:
        return "hotfix"
    if parse_version(version) < FIRST_RR11:
        return "before"
    if (Path(root) / KEPLER_SPEC).is_file():
        return "checked"
    tags = git_tags(root) if tags is None else tags
    return "spec missing" if released_from_rr11(tags) else "waiting"


def rr11_checked(version, hotfix=False, root=ROOT, tags=None):
    """True when RR11's heading is looked for (``rr11_state`` is ``checked``)."""
    return rr11_state(version, hotfix, root, tags) == "checked"


def rr11_note(version, hotfix=False, root=ROOT, tags=None):
    """One line saying whether RR11, the Kepler reference run, was checked."""
    state = rr11_state(version, hotfix, root, tags)
    if state == "hotfix":
        return "Kepler reference run (RR11): not checked for a hotfix."
    if state == "before":
        return "Kepler reference run (RR11): not checked before v0.05.0000."
    if state == "waiting":
        return ("Kepler reference run (RR11): not checked, because %s does not exist "
                "yet (#239)." % KEPLER_SPEC)
    if state == "spec missing":
        return ("Kepler reference run (RR11): fails, because %s is missing although "
                "%s is tagged." % (KEPLER_SPEC, released_from_rr11(tags or git_tags(root))))
    return "Kepler reference run (RR11): checked."


def previous_note(version, root=ROOT, hotfix=False, tags=None):
    """One line saying which previous release's RR9 and RR10 were checked."""
    if hotfix:
        return "Previous release: not checked for a hotfix."
    previous = previous_release(version, git_tags(root) if tags is None else tags)
    if previous is None:
        return "Previous release: none found in the tags; RR9 and RR10 not checked."
    if parse_version(previous) < FIRST_CHECKED:
        return ("Previous release: v%s, before v0.04.0000; RR9 and RR10 not checked."
                % previous)
    return "Previous release: v%s; RR9 and RR10 checked." % previous


def main(argv=None):
    """The command line: ``check``. Returns the exit status."""
    parser = argparse.ArgumentParser(description=__doc__.split("\n", maxsplit=1)[0])
    commands = parser.add_subparsers(dest="command", required=True)
    check = commands.add_parser("check", help="check the release records for a version")
    which = check.add_mutually_exclusive_group(required=True)
    which.add_argument("--branch", help="a pull request's head branch, e.g. release/v0.04.0000")
    which.add_argument("--version", help="the version being released, e.g. 0.04.0000")
    check.add_argument("--hotfix", action="store_true", help="check a hotfix's records only")
    check.add_argument("--root", default=str(ROOT), help="the repository root")
    args = parser.parse_args(argv)

    if args.branch is not None:
        parsed = parse_branch(args.branch)
        if parsed is None and is_gitflow(args.branch):
            print("%s is not of the form release/v0.04.0000 or hotfix/v0.04.0001"
                  % args.branch)
            return 1
        if parsed is None:
            print("%s is not a release or hotfix branch: nothing to check" % args.branch)
            return 0
        kind, version = parsed
        hotfix = kind == "hotfix"
    else:
        if parse_version(args.version) is None:
            parser.error("version %r is not of the form 0.04.0000" % args.version)
        version = args.version.lstrip("v")
        hotfix = args.hotfix

    tags = git_tags(args.root)
    if not tags:
        print("No tags found; RR9/RR10 and the RR11 tag test not applied.")
    missing = problems(version, root=args.root, hotfix=hotfix, tags=tags)
    print(previous_note(version, hotfix=hotfix, tags=tags))
    print(rr11_note(version, hotfix=hotfix, root=args.root, tags=tags))
    kind = "hotfix" if hotfix else "release"
    if missing:
        print("Release records missing for %s v%s (ETB-SUP8-001 section 5.6):" % (kind, version))
        for message in missing:
            print("  " + message)
        return 1
    print("Release records present for %s v%s." % (kind, version))
    return 0


if __name__ == "__main__":
    sys.exit(main())
