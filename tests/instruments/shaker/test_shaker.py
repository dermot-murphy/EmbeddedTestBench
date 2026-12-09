"""The shaker driver against the simulated generator, exciter and reference.

Traces to: SHAKER-FR-001 .. SHAKER-FR-010, SHAKER-FR-012, SWE4-UT-SHAKER.
"""

from __future__ import annotations

import logging
import math

import pytest

from benchtools.core.errors import ConfigurationError, InstrumentError
from benchtools.core.plugins import REGISTRY, Plugin
from benchtools.instruments.shaker import (
    REFERENCE_HOOK,
    Calibration,
    ExciterModel,
    Shaker,
    ShakerLimitError,
    SimulatedReference,
)
from benchtools.instruments.shaker import shaker as module


def connect(**options) -> Shaker:
    """A simulated shaker that does not wait to settle."""
    options.setdefault("amp_max_pct", 80.0)
    options.setdefault("settle_s", 0.0)
    return Shaker.connect("sim://", **options)


@pytest.fixture(name="shaker")
def fixture_shaker():
    shaker = connect()
    yield shaker
    shaker.close()


def board(shaker):
    """The simulated PICO2 Test Board behind *shaker*."""
    return shaker.generator._transport.simulator  # pylint: disable=protected-access


class TestConnect:
    def test_identity_and_event_name(self, shaker):
        identity = shaker.identify()
        assert identity.manufacturer == "Embedded Test Bench" and identity.model == "Shaker"
        assert "channel 2" in identity.raw and "kind=simulated" in identity.raw
        assert shaker.event_source == "SHAKER"

    def test_connecting_stops_the_channel(self, shaker):
        assert board(shaker).command_log[-1] == "routine freq abort 2" or \
            "routine freq abort 2" in board(shaker).command_log
        assert shaker.state == {"on": False, "frequency_hz": None, "amplitude_pct": None,
                                "channel": 2}

    @pytest.mark.parametrize("options", [
        {"amp_max_pct": 0}, {"amp_max_pct": 101}, {"freq_range_hz": [5, 100]},
        {"freq_range_hz": [100, 50]}, {"freq_range_hz": [10]}, {"on_limit_s": 0.5},
        {"tolerance_pct": 0}, {"max_iterations": 0}, {"measure": "peak"},
        {"amp_max_pct": "high"},
    ])
    def test_limits_that_make_no_sense_are_refused(self, options):
        with pytest.raises(ConfigurationError):
            connect(**options)

    def test_limits(self, shaker):
        assert shaker.limits == {"amp_max_pct": 80.0, "freq_range_hz": [10.0, 200.0],
                                 "on_limit_s": 600.0}

    def test_a_missing_calibration_file_is_not_an_error(self, tmp_path):
        shaker = connect(calibration=str(tmp_path / "none.json"))
        try:
            assert shaker.calibration is None
            assert shaker.calibration_path == str(tmp_path / "none.json")
        finally:
            shaker.close()

    def test_a_bad_calibration_file_is(self, tmp_path):
        bad = tmp_path / "bad.json"
        bad.write_text("[]", encoding="utf-8")
        with pytest.raises(ConfigurationError):
            connect(calibration=str(bad))


class TestOpenLoop:
    def test_on_writes_a_finite_sine_and_starts(self, shaker):
        state = shaker.on(10, 30)
        assert state == {"on": True, "frequency_hz": 10.0, "amplitude_pct": 30.0, "channel": 2}
        log = board(shaker).command_log
        assert log[-5:] == ["wr wave 2 sine", "wr freq 2 10", "wr amp 2 30",
                            "wr cycles 2 6000", "routine freq start 2"]
        status = shaker.generator.freq_status(2)
        assert status.status == "Running" and status.wave == "sine"

    def test_the_run_ends_by_itself_after_the_on_limit(self):
        shaker = connect(on_limit_s=2.0)
        try:
            shaker.on(159.2, 10)
            assert "wr cycles 2 319" in board(shaker).command_log
        finally:
            shaker.close()

    def test_a_running_shaker_is_restarted_with_new_settings(self, shaker):
        shaker.on(10, 30)
        shaker.set_amplitude(40)
        shaker.set_frequency(12)
        log = board(shaker).command_log
        assert log.count("routine freq abort 2") >= 2
        assert shaker.state["frequency_hz"] == 12 and shaker.state["amplitude_pct"] == 40

    def test_settings_while_off_wait_for_on(self, shaker):
        shaker.set_frequency(15)
        shaker.set_amplitude(20)
        assert not shaker.state["on"]
        shaker.on()
        assert shaker.state == {"on": True, "frequency_hz": 15.0, "amplitude_pct": 20.0,
                                "channel": 2}

    @pytest.mark.parametrize("frequency, amplitude", [
        (9.5, 10), (200.1, 10), (10, 80.5), (10, -1), ("ten", 10)])
    def test_settings_outside_the_limits_are_refused_with_nothing_sent(
            self, shaker, frequency, amplitude):
        sent = len(board(shaker).command_log)
        with pytest.raises(ConfigurationError):
            shaker.on(frequency, amplitude)
        assert len(board(shaker).command_log) == sent

    def test_a_limit_error_is_a_configuration_error(self, shaker):
        with pytest.raises(ShakerLimitError):
            shaker.set_amplitude(90)
        with pytest.raises(ShakerLimitError):
            shaker.set_frequency(5)

    def test_on_needs_a_frequency_and_an_amplitude(self, shaker):
        with pytest.raises(ConfigurationError, match="frequency"):
            shaker.on(amplitude=10)
        with pytest.raises(ConfigurationError, match="amplitude"):
            shaker.on(frequency=10)

    def test_off_and_close_stop_the_channel(self):
        shaker = connect()
        shaker.on(10, 30)
        shaker.off()
        assert shaker.generator.freq_status(2).status == "Aborted"
        shaker.on(10, 30)
        simulated = board(shaker)
        shaker.close()
        assert simulated.command_log[-1] == "routine freq abort 2"

    def test_detach_leaves_it_running(self):
        shaker = connect()
        shaker.on(10, 30)
        simulated = board(shaker)
        shaker.detach()
        assert simulated.command_log[-1] == "routine freq start 2"

    def test_on_and_off_are_logged(self, shaker, caplog):
        with caplog.at_level(logging.INFO):
            shaker.on(10, 30)
            shaker.off()
        kinds = [getattr(record, "event_kind", "") for record in caplog.records]
        assert "shaker_on" in kinds and "shaker_off" in kinds


class FailingReference:
    """A reference that fails, to see the shaker stop."""

    axis = "z"

    def __init__(self):
        self.closed = False

    def capture(self, frequency_hz):
        raise InstrumentError("the reference fell off at %g Hz" % frequency_hz)

    @staticmethod
    def describe():
        return {"kind": "failing"}

    def close(self):
        self.closed = True


class TestSafety:
    def test_an_error_while_measuring_stops_the_shaker(self, shaker):
        shaker.reference = FailingReference()
        shaker.on(10, 30)
        with pytest.raises(InstrumentError):
            shaker.measure()
        assert shaker.state["on"] is False
        assert shaker.generator.freq_status(2).status == "Aborted"

    def test_an_error_in_the_loop_stops_the_shaker(self, shaker):
        shaker.reference = FailingReference()
        with pytest.raises(InstrumentError):
            shaker.regulate(10, 5.0)
        assert shaker.generator.freq_status(2).status == "Aborted"

    def test_closing_closes_the_reference(self):
        shaker = connect()
        reference = FailingReference()
        shaker.reference = reference
        shaker.close()
        assert reference.closed

    def test_no_reference_refuses_to_measure_but_drives(self):
        generator = connect().generator
        shaker = Shaker(generator, None, amp_max_pct=50)
        shaker.initialise()
        try:
            shaker.on(10, 20)
            with pytest.raises(ConfigurationError, match="reference"):
                shaker.measure()
            with pytest.raises(ConfigurationError, match="reference"):
                shaker.regulate(10, 1.0)
            with pytest.raises(ConfigurationError, match="reference"):
                shaker.calibrate([10], [10])
        finally:
            shaker.close()


class TestMeasure:
    def test_measure_reads_the_tone(self, shaker):
        shaker.on(10, 50)
        result = shaker.measure()
        expected = ExciterModel().acceleration_g(10, 50)
        assert result.acceleration_peak_g == pytest.approx(expected, rel=0.03)
        assert result.velocity_rms_mm_s == pytest.approx(
            expected * 9806.65 / (2 * math.pi * 10) / math.sqrt(2), rel=0.03)
        assert result.amplitude_pct == 50 and result.rate_hz == 200 and result.samples == 1024
        assert result.details["simulated"] is True

    def test_measure_when_off_reads_noise(self, shaker):
        result = shaker.measure(10)
        assert result.velocity_rms_mm_s < 0.1 and result.amplitude_pct == 0.0

    def test_measure_needs_a_frequency(self, shaker):
        with pytest.raises(ConfigurationError):
            shaker.measure()

    def test_a_measurement_is_logged_with_a_reading(self, shaker, caplog):
        shaker.on(10, 30)
        with caplog.at_level(logging.DEBUG):
            shaker.measure()
        kinds = [getattr(record, "event_kind", "") for record in caplog.records]
        assert "shaker_measurement" in kinds and "reading" in kinds

    def test_the_model_is_not_proportional(self):
        model = ExciterModel()
        assert model.output(50) == pytest.approx(0.428)
        gain_low = model.acceleration_g(15, 10) / model.output(10)
        gain_high = model.acceleration_g(15, 80) / model.output(80)
        assert gain_high > 1.2 * gain_low          # the resonance falls toward 15 Hz
        assert model.acceleration_g(20, 50) > 5 * model.acceleration_g(10, 50)


class TestRegulate:
    @pytest.mark.parametrize("frequency, target", [(10, 5.0), (20, 10.0), (50, 3.0),
                                                   (159.2, 1.0)])
    def test_reaches_the_target_within_tolerance(self, shaker, frequency, target):
        result = shaker.regulate(frequency, target)
        assert result.reached, result.as_dict()
        assert abs(result.velocity_mm_s - target) <= 0.05 * target
        assert result.iterations <= shaker.max_iterations
        assert result.started_from == "default"
        assert shaker.state["on"] and shaker.state["amplitude_pct"] == result.amplitude_pct
        assert all(step["amplitude_pct"] <= 80 for step in result.steps)

    def test_no_step_more_than_doubles(self, shaker):
        result = shaker.regulate(10, 5.0)
        settings = [step["amplitude_pct"] for step in result.steps]
        assert all(before / 2.0 - 1e-9 <= after <= 2.0 * before + 1e-9
                   for before, after in zip(settings, settings[1:]))

    def test_a_target_beyond_the_limit_is_not_reached_and_stops(self, shaker):
        result = shaker.regulate(10, 50.0)
        assert not result.reached
        assert "limit" in result.reason
        assert result.amplitude_pct == 80.0
        assert shaker.state["on"] is False

    def test_too_few_iterations_is_not_reached(self, shaker):
        result = shaker.regulate(10, 5.0, max_iterations=1)
        assert not result.reached and result.iterations == 1
        assert "after 1" in result.reason and not shaker.state["on"]

    def test_a_tight_tolerance(self, shaker):
        result = shaker.regulate(20, 8.0, tolerance_pct=1.0, max_iterations=10)
        assert result.reached and abs(result.error_pct) <= 1.0

    def test_a_calibration_starts_the_loop_close(self, shaker, tmp_path):
        path = str(tmp_path / "shaker.json")
        calibration = shaker.calibrate([10, 20], [20, 40, 60, 80], path=path)
        assert len(calibration.points) == 8 and shaker.state["on"] is False
        assert Calibration.load(path).frequencies == [10.0, 20.0]
        result = shaker.regulate(10, 5.0)
        assert result.started_from == "calibration"
        assert result.reached and result.iterations <= 2

    def test_a_calibration_is_loaded_from_the_bench_file(self, tmp_path):
        path = str(tmp_path / "shaker.json")
        first = connect(calibration=path)
        try:
            first.calibrate([10], [20, 50, 80])          # saved to the bench's file
        finally:
            first.close()
        second = connect(calibration=path)
        try:
            assert second.regulate(10, 5.0).started_from == "calibration"
        finally:
            second.close()

    def test_load_calibration(self, shaker, tmp_path):
        path = str(tmp_path / "c.json")
        shaker.calibrate([10], [30, 60])
        shaker.calibration.save(path)
        shaker.calibration = None
        assert shaker.load_calibration(path).frequencies == [10.0]

    def test_a_calibration_of_another_measure_is_not_used(self, shaker):
        shaker.calibrate([10], [30, 60])
        shaker.calibration.measure = "band"
        assert shaker.regulate(10, 5.0).started_from == "default"

    def test_the_band_can_be_regulated(self, shaker):
        result = shaker.regulate(20, 10.0, measure="band")
        assert result.reached and result.measure == "band"

    @pytest.mark.parametrize("arguments", [(5, 5.0), (10, 0.0), (10, -1.0)])
    def test_refused(self, shaker, arguments):
        with pytest.raises(ConfigurationError):
            shaker.regulate(*arguments)

    def test_calibrate_checks_every_setting_first(self, shaker):
        sent = len(board(shaker).command_log)
        with pytest.raises(ShakerLimitError):
            shaker.calibrate([10, 20], [20, 90])
        with pytest.raises(ConfigurationError):
            shaker.calibrate([], [20])
        assert len(board(shaker).command_log) == sent

    def test_the_loop_is_logged(self, shaker, caplog):
        with caplog.at_level(logging.INFO):
            shaker.regulate(10, 5.0)
        assert any(getattr(record, "event_kind", "") == "shaker_regulation"
                   for record in caplog.records)


class TestHold:
    def test_holds_after_regulating(self, shaker):
        shaker.regulate(10, 5.0)
        held = shaker.hold(0.0)
        assert held.held and held.count == 2 and held.target_mm_s == 5.0
        assert held.minimum_mm_s <= held.mean_mm_s <= held.maximum_mm_s
        assert abs(held.worst_error_pct) <= 5.0

    def test_a_target_given_that_it_is_not_at(self, shaker):
        shaker.on(10, 30)
        held = shaker.hold(0.0, velocity=5.0)
        assert not held.held

    def test_refused_when_off_or_with_no_target(self, shaker):
        with pytest.raises(ConfigurationError, match="off"):
            shaker.hold(0.0)
        shaker.on(10, 30)
        with pytest.raises(ConfigurationError, match="target"):
            shaker.hold(0.0)


class TestPluginReference:
    def test_a_reference_from_a_plugin(self, monkeypatch):
        opened = {}

        def factory(**options):
            opened.update(options)
            return FailingReference()

        plugin = Plugin(name="fake", path="fake")
        plugin.add_hook(REFERENCE_HOOK, factory)
        monkeypatch.setitem(REGISTRY.plugins, "fake", plugin)
        monkeypatch.setattr(module, "_is_simulated", lambda resource: False)
        real = module.Pico2TestBoard.connect
        monkeypatch.setattr(module.Pico2TestBoard, "connect",
                            classmethod(lambda cls, resource, timeout: real("sim://")))
        shaker = Shaker.connect("COM99", reference={"plugin": "fake", "address": "E4"})
        try:
            assert opened == {"address": "E4"}
            assert "kind=failing" in shaker.identity()
        finally:
            shaker.close()

    def test_errors_name_what_is_loaded(self, monkeypatch):
        plugin = Plugin(name="fake", path="fake")
        plugin.add_hook(REFERENCE_HOOK, lambda: None)
        monkeypatch.setitem(REGISTRY.plugins, "fake", plugin)
        with pytest.raises(ConfigurationError, match="not loaded"):
            module._open_reference({"plugin": "absent"})  # pylint: disable=protected-access
        with pytest.raises(ConfigurationError, match="does not take"):
            module._open_reference({"plugin": "fake", "x": 1})  # pylint: disable=protected-access
        with pytest.raises(ConfigurationError, match="mapping"):
            module._open_reference({"address": 1})  # pylint: disable=protected-access
        other = Plugin(name="bare", path="bare")
        monkeypatch.setitem(REGISTRY.plugins, "bare", other)
        with pytest.raises(ConfigurationError, match="provides no"):
            module._open_reference({"plugin": "bare"})  # pylint: disable=protected-access

    def test_a_failure_opening_the_reference_closes_the_generator(self, monkeypatch):
        def broken(**_):
            raise RuntimeError("no dongle")

        plugin = Plugin(name="broken", path="broken")
        plugin.add_hook(REFERENCE_HOOK, broken)
        monkeypatch.setitem(REGISTRY.plugins, "broken", plugin)
        monkeypatch.setattr(module, "_is_simulated", lambda resource: False)
        generators = []
        real = module.Pico2TestBoard.connect

        def fake_connect(cls, resource, timeout):  # pylint: disable=unused-argument
            generators.append(real("sim://"))
            return generators[-1]

        monkeypatch.setattr(module.Pico2TestBoard, "connect", classmethod(fake_connect))
        with pytest.raises(InstrumentError, match="no dongle"):
            Shaker.connect("COM99", reference={"plugin": "broken"})
        assert not generators[0].is_open


class TestSimulatedReference:  # pylint: disable=too-few-public-methods
    def test_it_reads_what_the_board_generates(self, shaker):
        reference = shaker.reference
        assert isinstance(reference, SimulatedReference)
        assert reference.describe()["kind"] == "simulated"
        shaker.on(20, 40)
        capture = reference.capture(20)
        assert capture.rate_hz == 200 and len(capture.samples) == 1024
        assert max(capture.samples) > 0.5 * ExciterModel().acceleration_g(20, 40)
