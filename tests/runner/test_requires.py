"""The benchtools version: required by a specification or a bench, recorded by a run (#239).

A specification or a bench file can name the ``benchtools`` versions it was
written for, and a run under any other is refused with both versions named.
Every run's record and report names the version that made it.

Traces to: RUN-FR-071, RUN-FR-072, SWE4-UT-SPEC.
"""

from __future__ import annotations

import html
import json
import logging
import shutil
import subprocess
from xml.etree import ElementTree

import pytest

from benchtools import __version__
from benchtools.core import plugins
from benchtools.core.errors import BenchConfigError, ConfigurationError, SpecError
from benchtools.core.events import start_event_log
from benchtools.runner import BenchConfig, BenchRunner
from benchtools.runner.bench import load_bench
from benchtools.runner.cli import main as run_main
from benchtools.runner import runner as runner_module
from benchtools.runner.report import (
    benchtools_text,
    format_markdown,
    requires_text,
    write_json,
    write_junit,
)
from benchtools.runner.runner import benchtools_source
from benchtools.runner.spec import (
    TestSpec,
    VersionRequirement,
    load_spec,
    parse_version,
    required_benchtools,
)
from benchtools.viewer.report import build_report
from benchtools.viewer.server import Hub

SPEC = {"name": "versioned",
        "tests": [{"name": "t", "steps": [{"do": "sleep", "with": {"seconds": 0}}]}]}

BENCH = {"name": "versioned bench", "instruments": {"scope": "tek3014b@sim://"}}

#: A requirement no installed benchtools meets, and one every one does.
NEVER = ">=99.00.0000"
ALWAYS = ">=0.00.0000, <99.00.0000"


class TestVersions:
    def test_a_version_is_read_as_numbers(self):
        assert parse_version("0.05.0000") == (0, 5, 0)
        assert parse_version("v0.05.0000") == (0, 5, 0)
        assert parse_version(" 1.2 ") == (1, 2)

    @pytest.mark.parametrize("text", ["", "0.05.x", "v", "0..5", "0.05.0000-rc1", "latest"])
    def test_anything_else_is_not_a_version(self, text):
        with pytest.raises(ValueError, match="not a version"):
            parse_version(text)

    def test_the_installed_version_is_one(self):
        assert parse_version(__version__)

    @pytest.mark.parametrize("requirement, version, met", [
        ("==0.05.0000", "0.05.0000", True),
        ("==0.05.0000", "0.5", True),            # each part a number: the same version
        ("==0.05.0000", "0.05.0001", False),
        (">=0.05.0000", "0.05.0000", True),
        (">=0.05.0000", "0.10.0000", True),      # 10 is after 9, not before it
        (">=0.05.0000", "0.04.0009", False),
        ("<0.06.0000", "0.05.9999", True),
        ("<0.06.0000", "0.06.0000", False),
        (">=0.05.0000, <0.06.0000", "0.05.0002", True),
        (">=0.05.0000, <0.06.0000", "0.06.0000", False),
        (">=0.05.0000,<0.06.0000", "0.04.0000", False),
        (">= v0.05.0000", "0.05.0000", True),    # the tag form and a space
    ])
    def test_each_operator(self, requirement, version, met):
        assert VersionRequirement.parse(requirement).satisfied_by(version) is met

    @pytest.mark.parametrize("text", ["0.05.0000", "~=0.05", ">=0.05.0000,", ">=", "",
                                      ">=latest"])
    def test_a_malformed_requirement_is_refused(self, text):
        with pytest.raises(ValueError):
            VersionRequirement.parse(text)

    @pytest.mark.parametrize("text", ["<=0.05.0000", ">0.05.0000", "!=0.05.0000",
                                      "<>0.05.0000", ">==0.05.0000", "<<0.05.0000"])
    def test_an_operator_not_offered_is_refused_as_a_clause(self, text):
        """Not read as ``<`` and a version ``=0.05.0000`` (review of #239, F2)."""
        with pytest.raises(ValueError, match="write ==, >= or <"):
            VersionRequirement.parse(text)

    def test_a_requirement_is_text(self):
        with pytest.raises(ValueError, match="is text"):
            VersionRequirement.parse(0.05)

    def test_it_reads_back_as_written(self):
        assert str(VersionRequirement.parse(" >=0.05.0000 , <0.06.0000")) == \
            ">=0.05.0000, <0.06.0000"


class TestTheRequiresBlock:
    def test_none_stated_is_no_requirement(self):
        assert required_benchtools(None, "spec") == ""
        assert required_benchtools({}, "spec") == ""

    def test_a_met_requirement_is_returned(self):
        assert required_benchtools({"benchtools": ">=0.05.0000"}, "s.yaml",
                                   installed="0.05.0000") == ">=0.05.0000"

    def test_an_unmet_one_names_both_versions(self):
        with pytest.raises(ConfigurationError) as caught:
            required_benchtools({"benchtools": ">=0.05.0000"}, "s.yaml",
                                installed="0.04.0000")
        message = str(caught.value)
        assert "s.yaml" in message and ">=0.05.0000" in message and "0.04.0000" in message
        assert not isinstance(caught.value, SpecError)

    @pytest.mark.parametrize("block, match", [
        ("benchtools>=0.05", "must be a mapping"),
        ({"benchtool": ">=0.05.0000"}, "only 'benchtools', not benchtool"),
        ({"benchtools": ">=0.05.0000", "python": ">=3.8"}, "not python"),
        ({"benchtools": None}, "is text"),
        ({"benchtools": "0.05.0000"}, "not a version clause"),
    ])
    def test_a_malformed_block_is_the_file_s_error(self, block, match):
        with pytest.raises(SpecError, match=match):
            required_benchtools(block, "spec")
        with pytest.raises(BenchConfigError, match=match):
            required_benchtools(block, "bench", BenchConfigError)


class TestSpecificationRequires:
    def test_a_met_requirement_loads_and_is_kept(self):
        spec = TestSpec.from_mapping(dict(SPEC, requires={"benchtools": ALWAYS}))
        assert spec.requires == ALWAYS

    def test_none_stated_loads(self):
        assert TestSpec.from_mapping(SPEC).requires == ""

    def test_an_unmet_requirement_is_refused_naming_both_versions(self, tmp_path):
        path = tmp_path / "spec.json"
        path.write_text(json.dumps(dict(SPEC, requires={"benchtools": NEVER})))
        with pytest.raises(ConfigurationError) as caught:
            load_spec(str(path))
        message = str(caught.value)
        assert str(path) in message and NEVER in message and __version__ in message

    def test_a_malformed_requirement_is_a_specification_error(self):
        with pytest.raises(SpecError, match="not a version clause"):
            TestSpec.from_mapping(dict(SPEC, requires={"benchtools": "newest"}))

    def test_it_is_checked_before_anything_else_is_parsed(self):
        """A specification for another benchtools is refused with the versions,
        not with what this one cannot parse (review of #239, F3)."""
        for broken in ({"parameters": ["not", "a", "mapping"]}, {"name": ""}, {"tests": []}):
            with pytest.raises(ConfigurationError, match="requires benchtools"):
                TestSpec.from_mapping(dict(SPEC, requires={"benchtools": NEVER}, **broken))

    def test_an_unnamed_specification_is_called_so(self):
        """Not "specification ''" (review of #239, N2)."""
        with pytest.raises(ConfigurationError, match=r"^specification \(unnamed\) requires"):
            TestSpec.from_mapping(dict(SPEC, name="", requires={"benchtools": NEVER}))
        with pytest.raises(ConfigurationError, match=r"^specification 'versioned' requires"):
            TestSpec.from_mapping(dict(SPEC, requires={"benchtools": NEVER}))

    def test_it_is_read_as_written_not_from_a_parameter(self):
        with pytest.raises(SpecError, match="is text"):
            TestSpec.from_mapping(dict(SPEC, parameters={"wanted": ALWAYS},
                                       requires={"benchtools": {"param": "wanted"}}))


class TestBenchRequires:
    def test_a_met_requirement_loads_and_is_kept(self):
        config = BenchConfig.from_mapping(dict(BENCH, requires={"benchtools": ALWAYS}))
        assert config.requires == ALWAYS

    def test_an_unmet_requirement_is_refused_naming_both_versions(self, tmp_path):
        path = tmp_path / "bench.json"
        path.write_text(json.dumps(dict(BENCH, requires={"benchtools": NEVER})))
        with pytest.raises(ConfigurationError) as caught:
            load_bench(str(path))
        message = str(caught.value)
        assert str(path) in message and NEVER in message and __version__ in message

    def test_it_is_checked_before_the_instruments(self):
        with pytest.raises(ConfigurationError, match="requires benchtools"):
            BenchConfig.from_mapping({"requires": {"benchtools": NEVER}, "instruments": {}})

    def test_a_malformed_requirement_is_a_bench_error(self):
        with pytest.raises(BenchConfigError, match="only 'benchtools'"):
            BenchConfig.from_mapping(dict(BENCH, requires={"python": ">=3.8"}))


class TestTheRunCommand:
    def test_a_specification_requiring_another_version_is_refused(self, tmp_path, capsys):
        spec = tmp_path / "spec.json"
        spec.write_text(json.dumps(dict(SPEC, requires={"benchtools": NEVER})))
        result = tmp_path / "run.json"
        assert run_main([str(spec), "--simulate", "--json", str(result)]) == 2
        err = capsys.readouterr().err
        assert "requires benchtools %s" % NEVER in err and __version__ in err
        assert not result.exists()

    def test_a_bench_requiring_another_version_is_refused(self, tmp_path, capsys):
        spec = tmp_path / "spec.json"
        spec.write_text(json.dumps(SPEC))
        bench = tmp_path / "bench.json"
        bench.write_text(json.dumps(dict(BENCH, requires={"benchtools": NEVER})))
        assert run_main([str(spec), "--bench", str(bench)]) == 2
        assert "requires benchtools %s" % NEVER in capsys.readouterr().err

    def test_a_met_requirement_runs(self, tmp_path, capsys):
        spec = tmp_path / "spec.json"
        spec.write_text(json.dumps(dict(SPEC, requires={"benchtools": ALWAYS})))
        result = tmp_path / "run.json"
        assert run_main([str(spec), "--simulate", "--json", str(result)]) == 0
        assert json.loads(result.read_text())["benchtools"] == __version__
        capsys.readouterr()


def _run(tmp_path, spec=None, bench=None):
    """A run, and the event log it wrote."""
    log = tmp_path / "events.jsonl"
    handler = start_event_log(str(log))
    config = BenchConfig.from_mapping(bench) if bench else BenchConfig.simulated([])
    try:
        with BenchRunner.from_config(config, simulate=True) as runner:
            record = runner.run(TestSpec.from_mapping(spec or SPEC))
    finally:
        logging.getLogger("benchtools").removeHandler(handler)
        handler.close()
    return record, log


@pytest.fixture
def recorded(tmp_path):
    """A run of a specification and a bench that both state requires."""
    return _run(tmp_path, dict(SPEC, requires={"benchtools": ALWAYS}),
                dict(BENCH, requires={"benchtools": ">=0.01.0000"}))


def _run_start(log):
    [start] = [event for event in map(json.loads, log.read_text().splitlines())
               if event.get("kind") == "run_start"]
    return start["data"]


def _viewer_report(log):
    hub = Hub()
    hub.follow(str(log))
    hub.poll()
    return build_report(hub)


REQUIRES = {"specification": ALWAYS, "bench": ">=0.01.0000"}


class TestTheVersionIsRecorded:
    def test_in_the_record_and_its_json(self, recorded, tmp_path):
        record, _log = recorded
        ref, dirty = benchtools_source()
        assert (record.benchtools, record.benchtools_ref, record.benchtools_dirty) == (
            __version__, ref, dirty)
        path = tmp_path / "run.json"
        write_json(record, str(path))
        written = json.loads(path.read_text())
        assert written["benchtools"] == __version__
        assert (written["benchtools_ref"], written["benchtools_dirty"]) == (ref, dirty)

    def test_in_run_start(self, recorded):
        record, log = recorded
        plan = _run_start(log)
        assert plan["benchtools"] == __version__
        assert (plan["benchtools_ref"], plan["benchtools_dirty"]) == (
            record.benchtools_ref, record.benchtools_dirty)

    def test_in_the_markdown_report(self, recorded):
        record, _log = recorded
        line = benchtools_text(record.benchtools, record.benchtools_ref,
                               record.benchtools_dirty)
        assert line.startswith(__version__ + " ")
        assert "| benchtools | %s |" % line in format_markdown(record)

    def test_in_the_junit_properties(self, recorded, tmp_path):
        record, _log = recorded
        path = tmp_path / "junit.xml"
        write_junit(record, str(path))
        properties = {item.get("name"): item.get("value")
                      for item in ElementTree.parse(str(path)).iter("property")}
        assert properties["benchtools"] == benchtools_text(
            record.benchtools, record.benchtools_ref, record.benchtools_dirty)

    def test_in_the_viewer_s_html_report(self, recorded):
        record, log = recorded
        text = benchtools_text(record.benchtools, record.benchtools_ref,
                               record.benchtools_dirty)
        assert "<td>benchtools</td><td>%s</td>" % text in _viewer_report(log)

    def test_a_log_from_before_it_was_recorded_says_so(self, tmp_path):
        log = tmp_path / "old.jsonl"
        log.write_text(json.dumps({"kind": "run_start", "t": 1.0, "source": "RUN",
                                   "data": {"suite": "old"}}) + "\n")
        report = _viewer_report(log)
        assert "<td>benchtools</td><td>not recorded</td>" in report
        assert "<td>Requires benchtools</td><td>none stated</td>" in report


class TestTheCommitBesideTheVersion:
    """A development checkout reports the last release's number, so the git
    commit is recorded beside it (review of #239, F1)."""

    def test_this_checkout_is_named_by_its_commit(self):
        if shutil.which("git") is None:
            pytest.skip("git is not installed")
        ref, dirty = benchtools_source()
        if ref is None:
            pytest.skip("benchtools is not running from a git checkout here")
        assert len(ref) == 40 and int(ref, 16) >= 0 and isinstance(dirty, bool)

    def test_the_text_names_the_commit_and_changes(self):
        ref = "0123456789abcdef0123456789abcdef01234567"
        assert benchtools_text("0.04.0000", ref, False) == "0.04.0000 at 0123456789ab"
        assert benchtools_text("0.04.0000", ref, True) == \
            "0.04.0000 at 0123456789ab, with uncommitted changes to benchtools"

    def test_an_installed_package_records_the_version_alone(self, tmp_path, monkeypatch):
        monkeypatch.setattr(runner_module, "benchtools_source", lambda: (None, False))
        record, log = _run(tmp_path)
        assert (record.benchtools_ref, record.benchtools_dirty) == (None, False)
        assert record.as_dict()["benchtools_ref"] is None
        assert "| benchtools | %s (not a git checkout) |" % __version__ in \
            format_markdown(record)
        assert _run_start(log)["benchtools_ref"] is None

    def test_a_folder_outside_git_has_no_commit(self, tmp_path):
        assert plugins.source_ref(str(tmp_path), "__init__.py") == (None, False)

    def test_a_package_inside_another_repository_is_not_given_its_commit(self, tmp_path):
        """An installed package under some other checkout's tree, untracked there."""
        if shutil.which("git") is None:
            pytest.skip("git is not installed")

        def git(*args):
            subprocess.run(["git", "-C", str(tmp_path), "-c", "user.name=t",
                            "-c", "user.email=t@example.invalid", *args],
                           check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

        git("init", "-q")
        (tmp_path / "README").write_text("other project\n")
        git("add", "README")
        git("commit", "-q", "-m", "other")
        package = tmp_path / "venv" / "benchtools"
        package.mkdir(parents=True)
        (package / "__init__.py").write_text("")
        assert plugins.source_ref(str(package), "__init__.py") == (None, False)
        git("add", "venv")
        git("commit", "-q", "-m", "tracked")
        ref, dirty = plugins.source_ref(str(package), "__init__.py")
        assert ref and not dirty


class TestTheRequirementIsRecorded:
    """What the specification and the bench asked for (review of #239, F4)."""

    def test_in_the_record_and_run_start(self, recorded):
        record, log = recorded
        assert record.requires == REQUIRES
        assert record.as_dict()["requires"] == REQUIRES
        assert _run_start(log)["requires"] == REQUIRES

    def test_only_what_was_stated(self, tmp_path):
        record, log = _run(tmp_path)
        assert record.requires == {} and _run_start(log)["requires"] == {}
        assert "Requires benchtools" not in format_markdown(record)

    def test_in_the_reports(self, recorded, tmp_path):
        record, log = recorded
        text = requires_text(record.requires)
        assert text == "specification %s, bench >=0.01.0000" % ALWAYS
        assert "| Requires benchtools | %s |" % text in format_markdown(record)
        path = tmp_path / "junit.xml"
        write_junit(record, str(path))
        properties = {item.get("name"): item.get("value")
                      for item in ElementTree.parse(str(path)).iter("property")}
        assert properties["requires benchtools, specification"] == ALWAYS
        assert properties["requires benchtools, bench"] == ">=0.01.0000"
        row = "<td>Requires benchtools</td><td>%s</td>" % html.escape(text)
        assert row in _viewer_report(log)
