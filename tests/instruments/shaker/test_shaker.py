"""The shaker driver against the simulated generator, exciter and accelerometer.

Traces to: SHAKER-FR-001 .. SHAKER-FR-010, SHAKER-FR-012,
SWE4-UT-SHAKER.
"""

from __future__ import annotations

import hashlib
import logging
import math

import pytest

from benchtools.core.errors import ConfigurationError, InstrumentError
from benchtools.core.plugins import REGISTRY, Plugin
from benchtools.instruments.shaker import (
    REFERENCE_HOOK,
    Calibration,
    ExciterModel,
    ReferenceAccelerometer,
    Shaker,
    ShakerLimitError,
    SimulatedReference,
    check_reference,
    expectation_for,
)
from benchtools.instruments.shaker import shaker as module


def connect(**options) -> Shaker:
    """A simulated shaker that does not wait to settle."""
    options.setdefault("amp_max_pct", 80.0)
    options.setdefault("settle_s", 0.0)
    options.setdefault("shaker_id", "sim-1")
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
    interface_version = "1"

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
        shaker = Shaker(generator, None, amp_max_pct=50, shaker_id="sim-1")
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
        assert len(calibration.points) == 16 and shaker.state["on"] is False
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


class TestModes:
    def test_the_mode_follows_the_reference(self):
        generator = connect().generator
        assert Shaker(generator, None, shaker_id="sim-1").mode == "use"
        assert Shaker(generator, SimulatedReference(generator, 2)).mode == "calibration"
        generator.close()

    def test_sim_is_calibration_unless_use_is_asked(self):
        with connect() as calibrating:
            assert calibrating.mode == "calibration" and calibrating.reference is not None
            assert "calibration mode; reference" in calibrating.identify().raw
        with connect(mode="use") as using:
            assert using.mode == "use" and using.reference is None and using.check is not None
            assert "use mode; check" in using.identify().raw

    @pytest.mark.parametrize("options, message", [
        ({"mode": "test"}, "mode must be"),
        ({"repeats": 0}, "repeats"),
        ({"mounted_mass_g": -1}, "mounted_mass_g"),
        ({"colour": "red"}, "no option colour"),
    ])
    def test_refused(self, options, message):
        with pytest.raises(ConfigurationError, match=message):
            connect(**options)

    def test_use_mode_refuses_a_reference(self):
        generator = connect().generator
        with pytest.raises(ConfigurationError, match="check"):
            Shaker(generator, SimulatedReference(generator, 2), mode="use")
        with pytest.raises(ConfigurationError, match="reference"):
            Shaker(generator, None, mode="calibration", check=object())
        generator.close()

    def test_hardware_calibration_needs_a_reference(self):
        with pytest.raises(ConfigurationError, match="needs a 'reference'"):
            Shaker.connect("COM99", mode="calibration")

    def test_hardware_use_refuses_a_reference(self):
        with pytest.raises(ConfigurationError, match="'check'"):
            Shaker.connect("COM99", mode="use", reference={"plugin": "kepler"})

    def test_the_use_mode_does_not_calibrate_or_regulate(self):
        with connect(mode="use") as shaker:
            with pytest.raises(ConfigurationError, match="use mode"):
                shaker.calibrate([10], [20, 40])
            with pytest.raises(ConfigurationError, match="use mode"):
                shaker.regulate(10, 1.0)

    def test_the_use_mode_with_no_check_does_not_measure(self):
        generator = connect().generator
        shaker = Shaker(generator, None, amp_max_pct=80, settle_s=0, shaker_id="sim-1")
        shaker.initialise()
        try:
            with pytest.raises(ConfigurationError, match="no 'check'"):
                shaker.measure(10)
        finally:
            shaker.close()


#: Settings close enough for the simulated exciter's uncertainty to be within
#: the default max_uncertainty_pct of 10 %.
GRID = [20, 30, 40, 50, 60, 70, 80]


@pytest.fixture(name="calibration_file")
def fixture_calibration_file(tmp_path):
    """A calibration at 10 Hz and 50 Hz on the simulated exciter, mass 40 g."""
    path = str(tmp_path / "shaker.json")
    with connect(shaker_id="sim-1", mounted_mass_g=40.0, calibration=path) as shaker:
        shaker.calibrate([10, 50], GRID)
    return path


def using(path, **options):
    options.setdefault("shaker_id", "sim-1")
    options.setdefault("mounted_mass_g", 40.0)
    return connect(mode="use", calibration=path, **options)


class TestSetVelocity:
    def test_open_loop_from_the_calibration(self, calibration_file):
        with using(calibration_file) as shaker:
            setting = shaker.set_velocity(10, 5.0)
            assert setting.mode == "use" and shaker.state["on"] is True
            assert shaker.state["amplitude_pct"] == setting.amplitude_pct
            expected = expectation_for(shaker.calibration, 10, 5.0, amp_max_pct=80)
            fit = shaker.calibration.fit(10)
            assert setting.amplitude_pct == pytest.approx(expected.amplitude_pct, abs=1e-3)
            assert setting.uncertainty_pct == pytest.approx(fit.uncertainty_pct, abs=1e-3)
            assert setting.basis == "calibrated" and setting.coverage_factor > 1.9
            assert not setting.checked and setting.measured_mm_s is None

    def test_the_result_names_the_calibration(self, calibration_file):
        with open(calibration_file, "rb") as handle:
            digest = hashlib.sha256(handle.read()).hexdigest()
        with using(calibration_file) as shaker:
            setting = shaker.set_velocity(10, 5.0)
        assert setting.calibration["file"] == calibration_file
        assert setting.calibration["sha256"] == digest and setting.calibration["created"]
        assert setting.calibration["mounted_mass_g"] == 40.0
        assert setting.calibration["shaker"] == {"id": "sim-1"}
        assert setting.calibration["reference"]["kind"] == "simulated"
        assert any("not known" in note for note in setting.uncertainty_notes)

    def test_verified_by_the_check_within_the_uncertainty(self, calibration_file):
        with using(calibration_file) as shaker:
            setting = shaker.set_velocity(10, 5.0, verify=True)
        assert setting.checked and setting.checked_by == "check"
        assert setting.within_uncertainty, setting.as_dict()

    def test_verified_by_the_reference_in_the_calibration_mode(self, calibration_file):
        with connect(calibration=calibration_file, shaker_id="sim-1") as shaker:
            setting = shaker.set_velocity(50, 2.0, verify=True)
        assert setting.mode == "calibration" and setting.checked_by == "reference"

    def test_verify_needs_something_to_read(self, calibration_file):
        generator = connect().generator
        shaker = Shaker(generator, None, amp_max_pct=80, settle_s=0, shaker_id="sim-1",
                        calibration=Calibration.load(calibration_file))
        shaker.initialise()
        try:
            with pytest.raises(ConfigurationError, match="neither"):
                shaker.set_velocity(10, 5.0, verify=True)
        finally:
            shaker.close()

    @pytest.mark.parametrize("frequency, velocity, message", [
        (10, 100.0, "beyond the bench's amp_max_pct"),
        (10, 0.001, "least setting"),
    ])
    def test_what_the_bench_cannot_reach_sends_nothing(self, calibration_file, frequency,
                                                        velocity, message):
        with using(calibration_file) as shaker:
            sent = len(board(shaker).command_log)
            with pytest.raises(ShakerLimitError, match=message):
                shaker.set_velocity(frequency, velocity)
            assert len(board(shaker).command_log) == sent and shaker.state["on"] is False

    def test_a_frequency_not_calibrated_is_interpolated(self, calibration_file):
        with using(calibration_file) as shaker:
            setting = shaker.set_velocity(20, 2.0, verify=True)
        assert setting.basis == "interpolated" and setting.from_frequencies_hz == [10.0, 50.0]
        assert shaker.state["on"] is False and setting.amplitude_pct > 0
        assert setting.uncertainty_pct > 0

    def test_a_velocity_beyond_those_measured_is_extrapolated_with_a_warning(
            self, calibration_file):
        with using(calibration_file, amp_max_pct=100) as shaker:
            top = shaker.calibration.fit(10).velocity_range_mm_s[1]
            setting = shaker.set_velocity(10, top * 1.1)
        assert setting.amplitude_pct > 80
        assert any("extrapolated in proportion" in item for item in setting.warnings)

    def test_beyond_the_bench_limit_is_refused(self, calibration_file):
        with using(calibration_file, amp_max_pct=50) as shaker:
            top = shaker.calibration.fit(10).velocity_range_mm_s[1]
            with pytest.raises(ShakerLimitError):
                shaker.set_velocity(10, top)

    def test_no_calibration_is_refused(self, tmp_path):
        with using(str(tmp_path / "none.json")) as shaker:
            status = shaker.calibration_status()
            assert not status["valid"] and "does not exist yet" in status["problems"][0]
            with pytest.raises(ConfigurationError, match="no valid shaker calibration"):
                shaker.set_velocity(10, 1.0)

    @pytest.mark.parametrize("options, message", [
        ({"shaker_id": "sim-2"}, "shaker 'sim-1'"),
        ({"channel": 1}, "channel 2, not 1"),
        ({"measure": "band"}, "measured the tone"),
        ({"calibration_max_age_days": 1e-9}, "days old"),
    ])
    def test_an_invalid_calibration_is_refused(self, calibration_file, options, message):
        with using(calibration_file, **options) as shaker:
            status = shaker.calibration_status()
            assert not status["valid"] and message in "; ".join(status["problems"])
            with pytest.raises(ConfigurationError, match="no valid shaker calibration"):
                shaker.set_velocity(10, 1.0)

    def test_a_status_when_valid(self, calibration_file):
        with using(calibration_file) as shaker:
            status = shaker.calibration_status()
        assert status["valid"] and not status["problems"]
        assert status["frequencies_hz"] == [10.0, 50.0] and status["age_days"] < 1
        assert all(fit["uncertainty_pct"] > 0 for fit in status["fits"])

    @pytest.mark.parametrize("mass, warned", [(44.0, False), (60.0, True), (None, True)])
    def test_a_mass_unlike_the_calibration_warns(self, calibration_file, mass, warned):
        with using(calibration_file, mounted_mass_g=mass) as shaker:
            setting = shaker.set_velocity(10, 3.0)
        assert any("mass" in warning for warning in setting.warnings) is warned

    def test_the_setting_is_logged(self, calibration_file, caplog):
        with using(calibration_file) as shaker:
            with caplog.at_level(logging.INFO):
                shaker.set_velocity(10, 3.0)
        assert any("open loop" in record.getMessage() for record in caplog.records)

    def test_the_calibration_records_what_it_was_made_with(self, calibration_file):
        calibration = Calibration.load(calibration_file)
        assert calibration.shaker == {"id": "sim-1"} and calibration.mounted_mass_g == 40.0
        assert calibration.generator["channel"] == 2 and calibration.repeats == 2
        assert calibration.created.endswith("Z")
        assert len(calibration.points) == 28

    def test_the_reference_may_state_its_mass_and_uncertainty(self, tmp_path):
        class Stated(SimulatedReference):
            def describe(self):
                return dict(super().describe(), mass_g=30.0, uncertainty_pct=4.0)

        generator = connect().generator
        shaker = Shaker(generator, Stated(generator, 2), amp_max_pct=80, settle_s=0,
                        shaker_id="sim-1")
        shaker.initialise()
        try:
            calibration = shaker.calibrate([10], [20, 40], path=str(tmp_path / "c.json"),
                                           repeats=1)
        finally:
            shaker.close()
        assert calibration.mounted_mass_g == 30.0
        assert calibration.reference_uncertainty_pct == 4.0


class TestReviewRoundOne:
    """The findings of the first review (pre-push), 2026-12-09."""

    def test_connecting_without_initialise_still_stops_the_channel(self):
        shaker = connect(initialise=False)
        try:
            assert "routine freq abort 2" in board(shaker).command_log
        finally:
            shaker.close()

    def test_verify_with_nothing_to_read_sends_nothing(self, calibration_file):
        generator = connect().generator
        shaker = Shaker(generator, None, amp_max_pct=80, settle_s=0, shaker_id="sim-1",
                        calibration=Calibration.load(calibration_file))
        shaker.initialise()
        try:
            sent = len(board(shaker).command_log)
            with pytest.raises(ConfigurationError, match="neither"):
                shaker.set_velocity(10, 5.0, verify=True)
            assert len(board(shaker).command_log) == sent and shaker.state["on"] is False
        finally:
            shaker.close()

    def test_hold_is_refused_in_the_use_mode(self, calibration_file):
        with using(calibration_file) as shaker:
            shaker.set_velocity(10, 5.0)
            with pytest.raises(ConfigurationError, match="use mode"):
                shaker.hold(0.0)

    def test_the_use_mode_needs_the_exciter_named(self, calibration_file):
        with pytest.raises(ConfigurationError, match="shaker_id"):
            using(calibration_file, shaker_id="")

    def test_calibrating_needs_the_exciter_named(self):
        with connect(shaker_id="") as shaker:
            with pytest.raises(ConfigurationError, match="shaker_id"):
                shaker.calibrate([10], [20, 40])

    def test_an_unmatched_board_serial_is_a_warning(self, calibration_file):
        with using(calibration_file) as shaker:
            status = shaker.calibration_status()
            setting = shaker.set_velocity(10, 5.0)
        assert status["valid"] and "cannot be matched" in status["warnings"][0]
        assert any("cannot be matched" in warning for warning in setting.warnings)

    def test_the_setting_says_what_it_was_calibrated_against(self, calibration_file):
        with using(calibration_file) as shaker:
            setting = shaker.set_velocity(10, 5.0)
            status = shaker.calibration_status()
        assert setting.calibrated_against == "simulated" and setting.traceable is False
        assert setting.calibration["reference"]["traceable"] is False
        assert status["calibrated_against"] == "simulated" and status["traceable"] is False
        assert any("not traceable" in note for note in setting.uncertainty_notes)

    def test_a_deviation_above_the_limit_is_a_warning(self, calibration_file, caplog):
        with using(calibration_file, max_uncertainty_pct=0.01) as shaker:
            status = shaker.calibration_status()
            with caplog.at_level(logging.WARNING):
                setting = shaker.set_velocity(10, 5.0)
        assert shaker.state["on"] is False and setting.amplitude_pct > 0
        assert any("max_uncertainty_pct" in item for item in setting.warnings)
        assert any(record.levelno == logging.WARNING and "max_uncertainty_pct"
                   in record.getMessage() for record in caplog.records)
        assert status["valid"] and not any(fit["within_max_uncertainty"]
                                           for fit in status["fits"])
        assert "max_uncertainty_pct" in status["fits"][0]["warning"]

    def test_50_hz_is_set_with_both_warnings(self, calibration_file, caplog):
        with using(calibration_file, max_uncertainty_pct=0.01) as shaker:
            status = shaker.calibration_status()
            with caplog.at_level(logging.WARNING):
                setting = shaker.set_velocity(50, 2.0)
        assert setting.frequency_hz == 50 and setting.amplitude_pct > 0
        for words in ("mains", "max_uncertainty_pct"):
            assert any(words in item for item in setting.warnings), words
            assert any(record.levelno == logging.WARNING and words in record.getMessage()
                       for record in caplog.records), words
        at_50 = [fit for fit in status["fits"] if fit["frequency_hz"] == 50.0][0]
        assert "mains" in at_50["warning"]

    def test_mains_is_a_warning_in_the_calibration_mode(self, calibration_file):
        calibration = Calibration.load(calibration_file)
        assert len(calibration.notes) == 1 and "50 Hz" in calibration.notes[0]
        with connect(calibration=calibration_file) as shaker:
            setting = shaker.set_velocity(50, 2.0)
        assert any("mains" in warning for warning in setting.warnings)

    def test_mains_can_be_switched_off(self, calibration_file):
        with using(calibration_file, mains_hz=0) as shaker:
            setting = shaker.set_velocity(50, 2.0)
        assert not any("mains" in item for item in setting.warnings)

    def test_a_negative_mains_is_refused(self):
        with pytest.raises(ConfigurationError, match="mains_hz"):
            connect(mains_hz=-50)

    def test_a_plugin_reference_missing_a_member_is_refused_and_closed(self, monkeypatch):
        closed = []

        class Partial:  # pylint: disable=too-few-public-methods
            axis = "z"
            interface_version = "1"

            @staticmethod
            def close():
                closed.append(True)

        plugin = Plugin(name="partial", path="partial")
        plugin.add_hook(REFERENCE_HOOK, lambda **_: Partial())
        monkeypatch.setitem(REGISTRY.plugins, "partial", plugin)
        with pytest.raises(ConfigurationError, match="capture, describe missing"):
            module._open_reference({"plugin": "partial"})  # pylint: disable=protected-access
        assert closed == [True]

    def test_a_plugin_reference_of_another_version_is_refused(self, monkeypatch):
        class Newer(FailingReference):
            interface_version = "2"

        plugin = Plugin(name="newer", path="newer")
        plugin.add_hook(REFERENCE_HOOK, lambda **_: Newer())
        monkeypatch.setitem(REGISTRY.plugins, "newer", plugin)
        with pytest.raises(ConfigurationError, match="version '2'"):
            module._open_reference({"plugin": "newer"}, "check")  # pylint: disable=protected-access

    def test_the_protocol_and_the_check_agree(self):
        reference = FailingReference()
        assert isinstance(reference, ReferenceAccelerometer)
        assert check_reference(reference) is reference


class TestExpect:
    """The expected setting and deviation, without moving anything (SHAKER-FR-013)."""

    def test_nothing_is_sent(self, calibration_file):
        with using(calibration_file) as shaker:
            sent = len(board(shaker).command_log)
            found = shaker.expect(15, 2.0)
            assert len(board(shaker).command_log) == sent and shaker.state["on"] is False
        assert found.basis == "interpolated" and found.amplitude_pct > 0
        assert found.uncertainty_pct > 0 and found.coverage_probability == 0.95
        assert found.calibration["sha256"] and found.calibrated_against == "simulated"
        assert found.traceable is False
        assert found.tone_frequency_deviation["measured"]
        assert any("excludes the reproducibility" in note for note in found.notes)

    def test_the_same_as_the_setting(self, calibration_file):
        with using(calibration_file) as shaker:
            found = shaker.expect(30, 2.0)
            setting = shaker.set_velocity(30, 2.0)
        assert setting.amplitude_pct == pytest.approx(found.amplitude_pct, abs=1e-3)
        assert setting.uncertainty_pct == found.uncertainty_pct
        assert any("excludes the reproducibility" in note for note in setting.uncertainty_notes)

    def test_without_a_velocity_each_setting(self, calibration_file):
        with using(calibration_file) as shaker:
            found = shaker.expect(10)
        assert found.amplitude_pct is None and found.table
        assert found.table[-1]["amplitude_pct"] == 80
        assert found.max_velocity_mm_s == found.table[-1]["velocity_mm_s"]

    def test_logged(self, calibration_file, caplog):
        with using(calibration_file) as shaker:
            with caplog.at_level(logging.INFO):
                shaker.expect(10, 2.0)
        assert any("shaker expects" in record.getMessage() for record in caplog.records)

    def test_refused_outside_the_bench_or_with_no_valid_calibration(self, calibration_file,
                                                                     tmp_path):
        with using(calibration_file) as shaker:
            with pytest.raises(ShakerLimitError):
                shaker.expect(500, 2.0)
        with using(str(tmp_path / "none.json")) as shaker:
            with pytest.raises(ConfigurationError, match="no valid shaker calibration"):
                shaker.expect(10, 2.0)

    def test_the_calibration_records_the_mounting_and_tone_frequency(self, tmp_path):
        path = str(tmp_path / "c.json")
        with connect(mounting="magnet") as shaker:
            shaker.calibrate([10], [20, 40], path=path, repeats=1)
            status = shaker.calibration_status()
        calibration = Calibration.load(path)
        assert calibration.mounting == "magnet" and status["mounting"] == "magnet"
        assert all(point.tone_frequency_hz for point in calibration.points)
