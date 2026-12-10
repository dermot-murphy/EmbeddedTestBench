"""The Kepler specifications, end to end on the simulated bench (#121, #122).

The four ``specs/kepler_*.yaml`` select sensor 5C1712, talk to it over the
dongle, read its RTT log through the probe and set its supply, then check what
its radio transmits with the S2-LP kit. On the simulated bench one simulated
sensor stands behind all of them, and the simulated kit hears its frames.

As with the bring-up specification, passing is half of it. Each fact the
specifications check is then broken in the simulated sensor, to confirm the
specification would notice.

Traces to: BLE-FR-120, S2LP-FR-087, SWE4-UT-KEPLERSIM.
"""

from __future__ import annotations

import pathlib
import re

import pytest

from benchtools.instruments.jlink import JLinkProbe
from benchtools.runner.bench import Bench, load_bench
from benchtools.runner.results import Status
from benchtools.runner.runner import BenchRunner
from benchtools.runner.spec import load_spec
from benchtools.simulated import kepler_sensor, reset_world

# The specifications and the bench are YAML, an optional extra.
yaml = pytest.importorskip("yaml", reason="pyyaml is not installed (it is an optional extra)")

ROOT = pathlib.Path(__file__).resolve().parents[2]
BENCH = ROOT / "benches" / "simulated_bench.yaml"
#: The probe on the simulated Kepler sensor, for a specification whose guard
#: compares the two (#471).
KEPLER_BENCH = ROOT / "benches" / "simulated_kepler_bench.yaml"
SPECS = ["kepler_version.yaml", "kepler_battery.yaml", "kepler_preamble.yaml",
         "kepler_temperature.yaml"]

#: Waits that are about the sensor's real timing, shortened so a run takes
#: seconds. Nothing checked depends on them.
FAST = {"settle_s": 0.0, "interval_s": 0.05}

#: A receive that will hear nothing waits out its timeout in real time; a
#: test that expects that shortens it to this.
QUIET_S = 1.0

#: The Kepler plugin the specifications name (#238).
KEPLER_PLUGIN = ROOT / "plugins" / "kepler"


@pytest.fixture(autouse=True)
def clean_world():
    """Every test starts with a sensor fresh from the factory, and the air at 0."""
    reset_world()
    yield
    reset_world()


def run(  # pylint: disable=too-many-arguments,too-many-positional-arguments
        spec_name: str, tmp_path: pathlib.Path, only=(), quiet: bool = False,
        regs: str = "", bench_file: pathlib.Path = BENCH):
    """Run *spec_name* on the simulated bench, with its waits shortened.

    :param quiet: Shorten the S2-LP receive timeouts, for a test in which the
        frames will not come.
    :param regs: Apply this register file instead of the specification's.
    :param bench_file: The bench to run on.
    """
    data = yaml.safe_load((ROOT / "specs" / spec_name).read_text())
    data["plugins"] = [str(KEPLER_PLUGIN)]      # the copy is not beside plugins/
    for name, value in FAST.items():
        if name in data.get("parameters", {}):
            data["parameters"][name] = value
    for step in _all_steps(data):
        if quiet and step.get("do", "").startswith("s2lp.") and "timeout" in step.get("with", {}):
            step["with"]["timeout"] = QUIET_S
        if regs and step.get("do") == "s2lp.apply_configuration":
            step["with"]["source"] = regs
    if quiet and "frame_timeout_s" in data.get("parameters", {}):
        data["parameters"]["frame_timeout_s"] = QUIET_S
    path = tmp_path / spec_name
    path.write_text(yaml.safe_dump(data, sort_keys=False))
    bench = Bench(load_bench(str(bench_file)))
    try:
        return BenchRunner(bench).run(load_spec(str(path)), selection=only)
    finally:
        bench.close()


def _all_steps(data):
    for section in ("setup", "teardown"):
        yield from data.get(section) or []
    for case in data.get("tests") or []:
        yield from case.get("steps") or []


def steps(record):
    for case in record.cases:
        for step in case.steps:
            yield case, step


def measurement(record, name: str, action: str = ""):
    """The first measurement called *name*, from a step doing *action* if given."""
    for _, step in steps(record):
        if action and step.action != action:
            continue
        for measured in step.measurements:
            if measured.name == name:
                return measured
    raise AssertionError("no measurement called %r" % name)


def step_doing(record, action: str):
    """The first step doing *action*."""
    for _, step in steps(record):
        if step.action == action:
            return step
    raise AssertionError("no step did %s" % action)


def corrupt(monkeypatch, frame: str, offset: int, value: int) -> None:
    """Make every *frame* (``version_frame`` or ``alive_frame``) the sensor
    sends carry *value* at byte *offset*, and nothing else change."""
    model = kepler_sensor()
    original = getattr(model, frame)

    def changed(repeat: int = 0) -> bytes:
        payload = bytearray(original(repeat))
        payload[offset] = value
        return bytes(payload)

    monkeypatch.setattr(model, frame, changed)


@pytest.mark.parametrize("spec_name", SPECS)
def test_every_step_passes(spec_name, tmp_path):
    """Done when, #122: all four specifications pass on the simulated bench."""
    record = run(spec_name, tmp_path)
    assert not record.setup_error, record.setup_error
    ran = list(steps(record))
    assert any(step.action.startswith("s2lp.dut_") or step.action == "s2lp.check_preamble"
               for _, step in ran), "no radio step ran"
    failed = ["%s: %s %s %s" % (case.name, step.action, step.status, step.error)
              for case, step in ran if step.status is not Status.PASS]
    assert not failed, "\n".join(failed)


class TestBrokenFactsAreNoticed:
    """Each fact checked over BLE or RTT, made false in the simulated sensor."""

    def test_a_battery_that_does_not_follow_the_supply(self, tmp_path):
        model = kepler_sensor()
        model.supply = None
        model.battery_mv = 3000                # 0.3 V below the 3.3 V setting
        record = run("kepler_battery.yaml", tmp_path)
        assert measurement(record, "ble_lowest").status is Status.FAIL

    def test_an_alive_period_the_sensor_does_not_acknowledge(self, tmp_path):
        model = kepler_sensor()
        model.ALIVE_PERIOD_RANGE = (60, 900)   # 10 s is now out of range
        record = run("kepler_battery.yaml", tmp_path)
        # In setup, so nothing after it runs: no supply step is trusted to a
        # sensor that did not take the setting.
        assert "dongle.command" in record.setup_error
        assert "expectation was not met" in record.setup_error

    def test_a_machine_temperature_that_wanders(self, tmp_path, monkeypatch):
        model = kepler_sensor()
        readings = iter(range(20000, 40000, 1500))      # 1.5 C a reading
        original = model.respond

        def wandering(request):
            if request.strip().upper() == "RD TEMPERATURE":
                model.temperature_mc = next(readings)
            return original(request)

        monkeypatch.setattr(model, "respond", wandering)
        record = run("kepler_temperature.yaml", tmp_path,
                     only=("The machine temperature read over BLE is steady",))
        assert measurement(record, "machine_spread").status is Status.FAIL

    def test_an_mcu_far_from_the_machine_temperature(self, tmp_path):
        kepler_sensor().mcu_above_machine_mc = 6000      # the limit is 5 C
        record = run("kepler_temperature.yaml", tmp_path)
        assert measurement(record, "mcu_highest_from_machine").status is Status.FAIL

    def test_a_reset_the_sensor_does_not_acknowledge(self, tmp_path, monkeypatch):
        model = kepler_sensor()
        original = model.respond
        monkeypatch.setattr(model, "respond", lambda request: (
            "NACK Invalid Command" if "ECURESET" in request.upper() else original(request)))
        record = run("kepler_version.yaml", tmp_path)
        assert measurement(record, "reset_acknowledged").status is Status.FAIL

    def test_a_loaded_battery_reading_in_another_format(self, tmp_path, monkeypatch):
        model = kepler_sensor()
        original = model.respond
        monkeypatch.setattr(model, "respond", lambda request: (
            original(request).replace("mV", " volts")
            if request.strip().upper() == "RD BATTERY-LOADED" else original(request)))
        record = run("kepler_version.yaml", tmp_path)
        sampled = [step for _, step in steps(record) if step.action == "dongle.sample_command"]
        assert sampled[0].status is Status.ERROR
        assert "finds no number" in sampled[0].error

    def test_a_silent_rtt_log_is_not_an_mcu_reading(self, tmp_path, monkeypatch):
        """A probe wired to nothing reads no MCU temperature, and says so."""
        monkeypatch.setattr("benchtools.instruments.jlink.probe.rtt_source",
                            lambda target: (lambda: "something else"))
        data = yaml.safe_load((ROOT / "specs" / "kepler_temperature.yaml").read_text())
        data["plugins"] = [str(KEPLER_PLUGIN)]
        data["parameters"].update(FAST)
        for step in data["tests"][1]["steps"]:
            if step.get("do") == "rtt.rtt_samples":
                step["with"]["timeout"] = 2.0
        (tmp_path / "quiet.yaml").write_text(yaml.safe_dump(data, sort_keys=False))
        bench = Bench(load_bench(str(BENCH)))
        try:
            record = BenchRunner(bench).run(load_spec(str(tmp_path / "quiet.yaml")))
        finally:
            bench.close()
        assert measurement(record, "readings", action="rtt.rtt_samples").status is Status.FAIL


class TestBrokenRadioFactsAreNoticed:
    """Each fact checked over the air, made false in the simulated sensor (#122)."""

    # -- kepler_version.yaml ---------------------------------------------
    def test_a_version_frame_with_the_sha_appended(self, tmp_path):
        """What the captured V11.00.0000-95 build sends, against the V11 rule."""
        kepler_sensor().frame_version_with_sha = True
        record = run("kepler_version.yaml", tmp_path)
        assert measurement(record, "version_as_rd_version").status is Status.FAIL
        assert measurement(record, "sha_as_start_of_rd_sha").status is Status.PASS

    def test_a_version_frame_with_another_sha(self, tmp_path, monkeypatch):
        corrupt(monkeypatch, "version_frame", 9, ord("d"))      # c051f36 -> d051f36
        record = run("kepler_version.yaml", tmp_path)
        assert measurement(record, "sha_as_start_of_rd_sha").status is Status.FAIL

    def test_a_version_frame_after_a_reset_that_is_not_a_soft_reset(self, tmp_path,
                                                                     monkeypatch):
        model = kepler_sensor()
        original = model.reset

        def power_on_reset():
            original()
            model.reset_reason = 1

        monkeypatch.setattr(model, "reset", power_on_reset)
        record = run("kepler_version.yaml", tmp_path)
        assert measurement(record, "reset_reason").status is Status.FAIL

    def test_a_version_frame_from_another_pcb(self, tmp_path):
        kepler_sensor().pcb_code = 4
        record = run("kepler_version.yaml", tmp_path)
        assert measurement(record, "pcb_version").status is Status.FAIL

    def test_a_version_frame_whose_loaded_battery_is_not_the_ble_reading(self, tmp_path,
                                                                         monkeypatch):
        corrupt(monkeypatch, "version_frame", 77, 150)          # 3000 mV, not 3280
        record = run("kepler_version.yaml", tmp_path)
        assert (measurement(record, "battery_loaded_as_rd_battery_loaded").status
                is Status.FAIL)

    def test_no_version_frame_after_the_reset(self, tmp_path, monkeypatch):
        model = kepler_sensor()
        original = model.reset

        def reset_without_version():
            original()
            model._next_version_at = None       # pylint: disable=protected-access

        monkeypatch.setattr(model, "reset", reset_without_version)
        record = run("kepler_version.yaml", tmp_path, quiet=True)
        frame = step_doing(record, "s2lp.dut_frame")
        assert frame.status is Status.ERROR
        assert "no VERSION frame from 5C1712" in frame.error

    def test_frames_from_another_sensor(self, tmp_path, monkeypatch):
        """The receiver hears a sensor, but not the one the specification names."""
        corrupt(monkeypatch, "version_frame", 0, 0x5D)          # 5C1712 -> 5D1712
        record = run("kepler_version.yaml", tmp_path, quiet=True)
        assert step_doing(record, "s2lp.dut_frame").status is Status.ERROR

    # -- the receiver's configuration ------------------------------------
    @pytest.mark.parametrize("register, value", [
        ("SYNT0", "0xF4"),                  # another frequency
        ("MOD3", "0x26"),                   # another data rate
        ("PCKT_FLT_GOALS0", "0xB0"),        # the sensor's sync word, one bit off
    ])
    def test_a_receiver_not_set_up_for_the_sensor_hears_nothing(self, tmp_path, register,
                                                                 value):
        """The configuration step proves nothing if a wrong one also hears."""
        source = KEPLER_PLUGIN / "configs" / "s2lp_kepler_433_rx.regs"
        lines = []
        for line in source.read_text().splitlines():
            if line.split() and line.split()[0] == register:
                line = "%-22s %s" % (register, value)
            lines.append(line)
        regs = tmp_path / "wrong.regs"
        regs.write_text("\n".join(lines) + "\n")
        record = run("kepler_temperature.yaml", tmp_path, quiet=True, regs=str(regs),
                     only=("The ALIVE frame carries the temperature read over BLE",))
        assert measurement(record, "frames").status is Status.FAIL

    # -- kepler_battery.yaml ---------------------------------------------
    def test_an_alive_battery_that_does_not_follow_the_supply(self, tmp_path, monkeypatch):
        corrupt(monkeypatch, "alive_frame", 11, 165)            # 3.3 V whatever is set
        record = run("kepler_battery.yaml", tmp_path)
        first = [case for case in record.cases if case.name.startswith("At 3.3 V")][0]
        later = [case for case in record.cases if case.name.startswith("At 3.0 V")][0]
        assert all(step.status is Status.PASS for step in first.steps)
        assert any(measured.name == "alive_lowest_from_ble" and measured.status is Status.FAIL
                   for step in later.steps for measured in step.measurements)

    def test_a_sensor_that_sends_nothing(self, tmp_path):
        kepler_sensor().transmitting = False
        record = run("kepler_battery.yaml", tmp_path, quiet=True,
                     only=("At 3.3 V the sensor reads the supply, and the ALIVE frame carries it",))
        assert measurement(record, "alive_frames").status is Status.FAIL

    # -- kepler_temperature.yaml -----------------------------------------
    def test_an_alive_temperature_far_from_the_ble_reading(self, tmp_path, monkeypatch):
        corrupt(monkeypatch, "alive_frame", 10, 0xDF)           # 22.3 C, not 21.2 C
        record = run("kepler_temperature.yaml", tmp_path,
                     only=("The machine temperature read over BLE is steady",
                           "The ALIVE frame carries the temperature read over BLE"))
        assert measurement(record, "alive_highest_from_ble").status is Status.FAIL

    # -- kepler_preamble.yaml --------------------------------------------
    def test_a_preamble_setting_the_radio_does_not_take(self, tmp_path, monkeypatch):
        """The setting is stored, but the radio keeps sending 32 pairs."""
        model = kepler_sensor()
        original = model.reset

        def reset_keeping_the_preamble():
            kept = model.radio_preamble_length
            original()
            model.radio_preamble_length = kept

        monkeypatch.setattr(model, "reset", reset_keeping_the_preamble)
        record = run("kepler_preamble.yaml", tmp_path,
                     only=("A 48-pair preamble is heard as 48 pairs",))
        assert measurement(record, "preamble_as_set").status is Status.FAIL
        assert measurement(record, "best_pqi").status is Status.FAIL

    def test_a_preamble_longer_than_set(self, tmp_path, monkeypatch):
        model = kepler_sensor()
        original = model.reset

        def reset_with_a_longer_preamble():
            original()
            model.radio_preamble_length += 4

        monkeypatch.setattr(model, "reset", reset_with_a_longer_preamble)
        record = run("kepler_preamble.yaml", tmp_path,
                     only=("The default 32-pair preamble is restored and heard as 32 pairs",))
        assert measurement(record, "preamble_as_set").status is Status.FAIL


#: Replies captured from 5C1712, in the two forms its firmware has used (#314):
#: V11.00.0000 writes the unit straight after the number (2026-10-04
#: qualification), V11.02.0000 develop puts a space before it (bench,
#: 2026-10-28).
CAPTURED_REPLIES = {
    "RD BATTERY": ("ACK RD BATTERY = 2789mV", "ACK rd battery = 3307 mV"),
    "RD BATTERY-LOADED": ("ACK RD BATTERY-LOADED = 2769mV",
                          "ACK rd battery-loaded = 3293 mV"),
    "RD TEMPERATURE": ("ACK RD TEMPERATURE = 21187mC", "ACK rd temperature = 21000 mC"),
}


@pytest.mark.parametrize("spec_name", SPECS)
def test_every_reading_pattern_reads_both_reply_forms(spec_name):
    """#314: a pattern written for one firmware's replies reads nothing from the other's."""
    from benchtools.analysis.samples import extract_number  # pylint: disable=import-outside-toplevel

    data = yaml.safe_load((ROOT / "specs" / spec_name).read_text())
    checked = 0
    for step in _all_steps(data):
        arguments = step.get("with") or {}
        if step.get("do") != "dongle.sample_command" or "pattern" not in arguments:
            continue
        for reply in CAPTURED_REPLIES[str(arguments["request"]).upper()]:
            assert extract_number(reply, arguments["pattern"]) is not None, (reply, arguments)
            checked += 1
    assert checked or spec_name == "kepler_preamble.yaml"


def answer_as_v11_02(monkeypatch) -> None:
    """Make the simulated sensor answer as V11.02.0000 did on the bench (#314).

    It echoes the command in lower case, puts a space before ``mV`` and
    ``mC``, writes ``Sec`` for ``Secs``, and upper-cases the RD VERSION and
    RD SHA values, while the VERSION frame keeps git's lower case:
    ``ACK rd version = V11.02.0000-262-G8F547A592``, ``ACK rd battery = 3307
    mV``, ``ACK wr alive-period 10 Sec``, ``ACK ecureset hard``.
    """
    model = kepler_sensor()
    original = model.respond

    def respond(request: str) -> str:
        reply = original(request)
        text = " ".join(request.split())
        if not reply.startswith("ACK " + text):
            return reply
        rest = reply[len("ACK " + text):]
        if text.upper() in ("RD VERSION", "RD SHA"):
            rest = rest.upper()
        rest = re.sub(r"(\d)(mV|mC)$", r"\1 \2", rest)
        rest = re.sub(r" Secs$", " Sec", rest)
        return "ACK " + text.lower() + rest

    monkeypatch.setattr(model, "respond", respond)


@pytest.mark.parametrize("spec_name", SPECS)
def test_every_step_passes_on_v11_02_replies(spec_name, tmp_path, monkeypatch):
    """#314: the specifications' text limits and patterns read the V11.02 replies."""
    answer_as_v11_02(monkeypatch)
    record = run(spec_name, tmp_path)
    assert not record.setup_error, record.setup_error
    failed = ["%s: %s %s %s" % (case.name, step.action, step.status, step.error)
              for case, step in steps(record) if step.status is not Status.PASS]
    assert not failed, "\n".join(failed)


def test_a_frame_is_timed_from_the_link_closing(tmp_path):
    """#243: the dongle's link times and the S2-LP frame's time are on one
    clock, so ``compute`` gives the time from closing the link to the first
    VERSION frame after the reset. On the simulated bench the frames are on an
    air clock the receive moves on, so only the sign is checked here."""
    data = {
        "name": "Time from a link event to a frame",
        "plugins": [str(KEPLER_PLUGIN)],
        "instruments": {"dongle": "ble-dongle", "s2lp": "s2lp"},
        "setup": [
            {"do": "s2lp.apply_configuration",
             "with": {"source": "plugin:kepler/s2lp_kepler_433_rx.regs", "reset": "defaults"}},
            {"do": "dongle.scan", "with": {"duration": 5.0}},
            {"do": "dongle.select", "with": {"sensor": "D1:8D:3B:4C:19:96"}},
        ],
        "tests": [{"name": "VERSION after the link closes", "steps": [
            {"do": "dongle.open_link"},
            {"do": "dongle.command", "with": {"request": "ECURESET HARD", "timeout": 45.0}},
            {"do": "dongle.close_link"},
            {"do": "dongle.link_times", "save": "link",
             "expect": [{"name": "link_closed", "measure": "closed_s", "min": 0}]},
            {"do": "s2lp.dut_frame", "save": "version",
             "with": {"decoder": "kepler", "frame_type": "VERSION", "source": "5C1712",
                      "timeout": 60.0}},
            {"do": "compute", "save": "delay",
             "with": {"operation": "difference", "a": {"from": "version.monotonic_s"},
                      "b": {"from": "link.closed_s"}},
             "expect": [{"name": "version_after_close", "measure": "", "unit": "s",
                         "min": 0, "max": 60}]},
        ]}],
    }
    path = tmp_path / "timing.yaml"
    path.write_text(yaml.safe_dump(data, sort_keys=False))
    bench = Bench(load_bench(str(BENCH)))
    try:
        record = BenchRunner(bench).run(load_spec(str(path)))
    finally:
        bench.close()
    failed = ["%s %s %s" % (step.action, step.status, step.error)
              for _, step in steps(record) if step.status is not Status.PASS]
    assert not record.setup_error and not failed, (record.setup_error, failed, [
        (s.action, [m.as_dict() for m in s.measurements]) for _, s in steps(record)])
    assert measurement(record, "version_after_close").value >= 0


class TestBackupAndRestore:
    """``kepler_backup_restore.yaml``: the J-Link backup, the restore from it,
    and the restore check over BLE (#239). The backup is written under the
    directory the run starts in, so each test starts in its own."""

    SPEC = "kepler_backup_restore.yaml"

    def test_every_step_passes(self, tmp_path, monkeypatch):
        monkeypatch.chdir(tmp_path)
        record = run(self.SPEC, tmp_path, bench_file=KEPLER_BENCH)
        assert not record.setup_error, record.setup_error
        failed = ["%s: %s %s %s" % (case.name, step.action, step.status, step.error)
                  for case, step in steps(record) if step.status is not Status.PASS]
        assert not failed, "\n".join(failed)
        backups = list((tmp_path / "results" / "kepler_backup").iterdir())
        assert len(backups) == 1 and (backups[0] / "jlink_backup.json").is_file()

    @pytest.mark.parametrize("attribute, value, check", [
        ("version", "V11.00.0000-96-g0000000", "version_as_before"),
        ("sha", "0000000", "sha_as_before"),
        ("config", "FACTORY", "config_as_before"),
    ])
    def test_a_sensor_that_comes_back_different_is_noticed(
            self, tmp_path, monkeypatch, attribute, value, check):
        """The restore check fails when the sensor reports something else
        after the restore than it did before the backup."""
        monkeypatch.chdir(tmp_path)
        original = JLinkProbe.restore

        def restore_changing_the_sensor(self, *args, **kwargs):
            result = original(self, *args, **kwargs)
            setattr(kepler_sensor(), attribute, value)
            return result

        monkeypatch.setattr(JLinkProbe, "restore", restore_changing_the_sensor)
        record = run(self.SPEC, tmp_path, bench_file=KEPLER_BENCH)
        assert measurement(record, check).status is Status.FAIL
        assert measurement(record, "id_as_before").status is Status.PASS

    def test_a_probe_on_another_sensor_stops_the_run_before_the_backup(
            self, tmp_path, monkeypatch):
        """The guard (#471): on the generic simulated bench the probe holds
        0x0A1B2C, not the Kepler sensor 5C1712 the dongle talks to, so setup
        fails and nothing is backed up or erased."""
        monkeypatch.chdir(tmp_path)
        record = run(self.SPEC, tmp_path, bench_file=BENCH)
        assert "expectation was not met" in str(record.setup_error)
        assert not list(steps(record))
        assert not (tmp_path / "results" / "kepler_backup").exists()


class TestDestructiveSpecGuard:
    """QS-01 and QS-01b chip-erase the part: their setup reads the probe's UICR
    ID and stops unless it is the approved sensor, ``sensor_id`` (#471)."""

    SPECS = ["qualification/qs01_bringup.yaml", "qualification/qs01b_debug.yaml"]

    @staticmethod
    def _setup_only(spec_name, tmp_path, sensor_id):
        data = yaml.safe_load((ROOT / "specs" / spec_name).read_text())
        data["plugins"] = [str(KEPLER_PLUGIN)]
        data["parameters"]["sensor_id"] = sensor_id
        data["tests"] = [{"name": "nothing", "steps": [
            {"do": "probe.read_u8", "with": {"address": 0x10001080}}]}]
        data.pop("teardown", None)
        path = tmp_path / "guard.yaml"
        path.write_text(yaml.safe_dump(data, sort_keys=False))
        bench = Bench(load_bench(str(BENCH)))
        try:
            return BenchRunner(bench).run(load_spec(str(path)))
        finally:
            bench.close()

    @pytest.mark.parametrize("spec_name", SPECS)
    def test_the_approved_sensor_is_5c168b(self, spec_name):
        data = yaml.safe_load((ROOT / "specs" / spec_name).read_text())
        assert data["parameters"]["sensor_id"] == 0x5C168B

    @pytest.mark.parametrize("spec_name", SPECS)
    def test_a_probe_on_another_sensor_stops_the_run(self, spec_name, tmp_path):
        """The simulated probe holds 0x0A1B2C, not 0x5C168B."""
        record = self._setup_only(spec_name, tmp_path, 0x5C168B)
        assert "expectation was not met" in str(record.setup_error)
        assert not list(steps(record))

    @pytest.mark.parametrize("spec_name", SPECS)
    def test_a_probe_on_the_approved_sensor_goes_on(self, spec_name, tmp_path):
        record = self._setup_only(spec_name, tmp_path, 0x0A1B2C)
        assert not record.setup_error, record.setup_error
