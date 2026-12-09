"""The benchtools version: required by a specification or a bench, recorded by a run (#239).

A specification or a bench file can name the ``benchtools`` versions it was
written for, and a run under any other is refused with both versions named.
Every run's record and report names the version that made it.

Traces to: RUN-FR-071, RUN-FR-072, SWE4-UT-SPEC.
"""

from __future__ import annotations

import json
import logging
from xml.etree import ElementTree

import pytest

from benchtools import __version__
from benchtools.core.errors import BenchConfigError, ConfigurationError, SpecError
from benchtools.core.events import start_event_log
from benchtools.runner import BenchConfig, BenchRunner
from benchtools.runner.bench import load_bench
from benchtools.runner.cli import main as run_main
from benchtools.runner.report import format_markdown, write_json, write_junit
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

    @pytest.mark.parametrize("text", ["0.05.0000", ">0.05.0000", "<=0.05.0000", "~=0.05",
                                      ">=0.05.0000,", ">=", "", ">=latest"])
    def test_a_malformed_requirement_is_refused(self, text):
        with pytest.raises(ValueError):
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

    def test_a_parameter_can_state_it(self):
        spec = TestSpec.from_mapping(dict(SPEC, parameters={"wanted": ALWAYS},
                                          requires={"benchtools": {"param": "wanted"}}))
        assert spec.requires == ALWAYS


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


@pytest.fixture
def recorded(tmp_path):
    """A run, and the event log it wrote."""
    log = tmp_path / "events.jsonl"
    handler = start_event_log(str(log))
    try:
        with BenchRunner.from_config(BenchConfig.simulated([]), simulate=True) as runner:
            record = runner.run(TestSpec.from_mapping(SPEC))
    finally:
        logging.getLogger("benchtools").removeHandler(handler)
        handler.close()
    return record, log


class TestTheVersionIsRecorded:
    def test_in_the_record_and_its_json(self, recorded, tmp_path):
        record, _log = recorded
        assert record.benchtools == __version__
        path = tmp_path / "run.json"
        write_json(record, str(path))
        assert json.loads(path.read_text())["benchtools"] == __version__

    def test_in_run_start(self, recorded):
        _record, log = recorded
        [start] = [event for event in map(json.loads, log.read_text().splitlines())
                   if event.get("kind") == "run_start"]
        assert start["data"]["benchtools"] == __version__

    def test_in_the_markdown_report(self, recorded):
        record, _log = recorded
        assert "| benchtools | %s |" % __version__ in format_markdown(record)

    def test_in_the_junit_properties(self, recorded, tmp_path):
        record, _log = recorded
        path = tmp_path / "junit.xml"
        write_junit(record, str(path))
        properties = {item.get("name"): item.get("value")
                      for item in ElementTree.parse(str(path)).iter("property")}
        assert properties["benchtools"] == __version__

    def test_in_the_viewer_s_html_report(self, recorded):
        _record, log = recorded
        hub = Hub()
        hub.follow(str(log))
        hub.poll()
        assert "<td>benchtools</td><td>%s</td>" % __version__ in build_report(hub)

    def test_a_log_from_before_it_was_recorded_says_so(self, tmp_path):
        log = tmp_path / "old.jsonl"
        log.write_text(json.dumps({"kind": "run_start", "t": 1.0, "source": "RUN",
                                   "data": {"suite": "old"}}) + "\n")
        hub = Hub()
        hub.follow(str(log))
        hub.poll()
        assert "<td>benchtools</td><td>not recorded</td>" in build_report(hub)
