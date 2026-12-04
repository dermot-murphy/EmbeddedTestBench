"""The dongle driver, against the simulated dongle and its sensors.

Traces to: BLE-FR-002 .. BLE-FR-062, SWE4-UT-BLE.
"""

from __future__ import annotations

import time

import pytest

from benchtools.core.errors import (
    ConfigurationError,
    InstrumentError,
    MeasurementError,
)
from benchtools.core.instrument import Instrument
from benchtools.core.transport.mock import MockTransport
from benchtools.instruments.nordic_dongle.constants import (
    CONNECT_ATTEMPTS,
    DISCONNECT_EVENT_TIMEOUT,
)
from benchtools.instruments.nordic_dongle import (
    AddressType,
    DongleCommandError,
    LatencySource,
    LinkLostError,
    NordicDongle,
    Sensor,
    SimulatedDongle,
    SimulatedSensor,
)
from benchtools.instruments.nordic_dongle.protocol import manufacturer_id

from .conftest import (
    CONNECTION_INTERVAL_US,
    FAST_LATENCY_US,
    FLAKY_ADDRESS,
    FLAKY_INTERVAL_S,
    FLAKY_NAME,
    MEAN_INTERVAL_S,
    NOMINAL_INTERVAL_S,
    SENSOR_ADDRESS,
    SENSOR_NAME,
    SLOW_LATENCY_US,
)


class TestConnection:
    def test_identity(self, dongle):
        identity = dongle.identify()
        assert identity.manufacturer == "Nordic"
        assert identity.model == "PCA10059"
        # The firmware field carries the build on the dongle, not the protocol
        # it speaks: the build is what decides what a measurement means.
        assert identity.firmware.startswith(SimulatedDongle.DEFAULT_FIRMWARE_VERSION)
        assert SimulatedDongle.DEFAULT_FIRMWARE_BUILT in identity.firmware
        assert dongle.protocol_version == "1.8"

    def test_it_is_an_instrument_but_not_scpi(self, dongle):
        """The runner drives it through the same contract as every other
        instrument, without it pretending to speak SCPI."""
        from benchtools.core.scpi import ScpiInstrument

        assert isinstance(dongle, Instrument)
        assert not isinstance(dongle, ScpiInstrument)

    def test_a_bare_port_name_is_a_serial_port(self):
        """COM5 must not be parsed as a network host, which is the sensible
        default everywhere else in this package and wrong here."""
        assert NordicDongle._normalise_resource("COM5") == "serial://COM5"
        assert NordicDongle._normalise_resource("/dev/ttyACM0") == "serial:///dev/ttyACM0"

    @pytest.mark.parametrize(
        "resource,expected",
        [("sim://", "sim://"), ("sim", "sim"), ("", "sim://"),
         ("serial://COM5", "serial://COM5"),
         ("serial://socket://bench:4001", "serial://socket://bench:4001")],
    )
    def test_resource_forms(self, resource, expected):
        assert NordicDongle._normalise_resource(resource) == expected

    def test_connect_through_the_factory(self):
        with NordicDongle.connect("sim://") as instrument:
            assert instrument.identify().model == "PCA10059"

    def test_a_firmware_speaking_another_protocol_is_reported(self, simulator):
        """Better here than as a confusing failure three commands later.

        Only the major version is fatal: a minor difference means one side has
        commands the other lacks, which fails per command and is recoverable.
        """
        simulator.protocol = "9.9"
        instrument = NordicDongle(MockTransport(responder=simulator))
        with pytest.raises(InstrumentError, match="9.9"):
            instrument.initialise()

    def test_closing_is_idempotent(self, dongle):
        dongle.close()
        dongle.close()

    def test_the_dongle_clock_can_be_read(self, dongle):
        assert dongle.dongle_time_us() > 0


class TestScanning:
    def test_scan_finds_the_sensors(self, dongle):
        sensors = dongle.scan(1.0)
        assert [sensor.name for sensor in sensors[:2]] == [SENSOR_NAME, FLAKY_NAME]
        assert sensors[0].address == SENSOR_ADDRESS
        assert sensors[0].rssi == -62
        assert sensors[0].address_type is AddressType.RANDOM_STATIC

    def test_a_sensor_with_no_name_is_still_listed(self, dongle):
        """"No name" is a fact about the device, not a reason to hide it."""
        sensors = dongle.scan(1.0)
        assert any(sensor.name == "" for sensor in sensors)

    def test_filtering_by_name(self, dongle):
        sensors = dongle.scan(1.0, name=FLAKY_NAME)
        assert [sensor.name for sensor in sensors] == [FLAKY_NAME]

    def test_filtering_by_signal_strength(self, dongle):
        sensors = dongle.scan(1.0, min_rssi=-80)
        assert all(sensor.rssi >= -80 for sensor in sensors)
        assert len(sensors) == 2

    def test_filtering_by_address(self, dongle):
        sensors = dongle.scan(1.0, address=FLAKY_ADDRESS)
        assert [sensor.address for sensor in sensors] == [FLAKY_ADDRESS]

    def test_a_name_filter_with_a_space_is_refused(self, dongle):
        """The link is space separated, so this could not be sent correctly."""
        with pytest.raises(ValueError, match="cannot contain a space"):
            dongle.scan(1.0, name="SENS 01")

    def test_a_malformed_address_filter_is_refused(self, dongle):
        with pytest.raises(InstrumentError, match="six colon-separated octets"):
            dongle.scan(1.0, address="not-an-address")

    def test_scan_duration_must_be_positive(self, dongle):
        with pytest.raises(ConfigurationError, match="must be positive"):
            dongle.scan(0.0)

    def test_sensors_are_remembered(self, dongle):
        dongle.scan(1.0)
        assert len(dongle.sensors) == 3

    def test_find_by_name_or_address(self, scanned):
        assert scanned.find_sensor(SENSOR_NAME).address == SENSOR_ADDRESS
        assert scanned.find_sensor(SENSOR_ADDRESS.lower()).name == SENSOR_NAME
        assert scanned.find_sensor("nothing here") is None


class TestStrongest:
    """Choosing by signal strength rather than by name.

    Worth its own class because "strongest" is a statement about a link at a
    moment, not about which board is nearest, and because the empty case has
    to fail here rather than three steps later at the point of connecting.
    """

    def test_the_highest_rssi_wins(self, dongle):
        dongle.scan(1.0)
        found = dongle.sensors
        assert len(found) > 1, "the fixture needs more than one sensor to choose between"
        assert dongle.strongest().rssi == max(sensor.rssi for sensor in found)

    def test_a_supplied_list_is_used_instead_of_the_last_scan(self, dongle):
        near = Sensor(address="AA:BB:CC:DD:EE:01", name="NEAR", rssi=-40, index=1)
        far = Sensor(address="AA:BB:CC:DD:EE:02", name="FAR", rssi=-90, index=0)
        assert dongle.strongest([far, near]).name == "NEAR"

    def test_a_tie_is_broken_by_scan_order(self, dongle):
        # Repeating a scan over two boards at equal strength must select the
        # same one, not alternate between them.
        first = Sensor(address="AA:BB:CC:DD:EE:01", name="FIRST", rssi=-55, index=0)
        second = Sensor(address="AA:BB:CC:DD:EE:02", name="SECOND", rssi=-55, index=1)
        assert dongle.strongest([first, second]).name == "FIRST"
        assert dongle.strongest([second, first]).name == "FIRST"

    def test_an_empty_scan_is_refused_where_it_happened(self, dongle):
        # Selecting from nothing would otherwise surface at connect time and
        # read as a link problem rather than as an empty room.
        with pytest.raises(InstrumentError) as excinfo:
            dongle.strongest([])
        message = str(excinfo.value)
        assert "found nothing" in message
        assert "advertising" in message


class TestSelection:
    def test_select_by_name(self, dongle):
        dongle.scan(1.0)
        sensor = dongle.select(SENSOR_NAME)
        assert sensor.address == SENSOR_ADDRESS
        assert dongle.selected.name == SENSOR_NAME

    def test_select_by_index(self, dongle):
        dongle.scan(1.0)
        assert dongle.select(0).address == SENSOR_ADDRESS

    def test_select_by_address(self, dongle):
        dongle.scan(1.0)
        assert dongle.select(FLAKY_ADDRESS).name == FLAKY_NAME

    def test_select_a_sensor_object(self, dongle):
        sensors = dongle.scan(1.0)
        assert dongle.select(sensors[1]).address == FLAKY_ADDRESS

    def test_the_address_type_travels_with_the_address(self, scanned):
        """Connecting with the wrong type simply never finds the device."""
        assert scanned.selected.qualified_address.endswith("/1")

    def test_selecting_an_unknown_address_is_allowed(self, dongle):
        """The host may know an address from an earlier run; requiring a scan
        first would make every suite start with one."""
        dongle.scan(1.0)
        assert dongle.select(SENSOR_ADDRESS).address == SENSOR_ADDRESS

    def test_a_name_fragment_selects_the_strongest_match(self, dongle):
        """Both simulated sensors are named SENS-...; the stronger is chosen."""
        dongle.scan(1.0)
        assert dongle.select_by_name("SENS").address == SENSOR_ADDRESS
        assert dongle.selected.address == SENSOR_ADDRESS

    def test_a_name_fragment_ignores_case_by_default(self, dongle):
        """The firmware's own name filter is case-sensitive; this is not."""
        dongle.scan(1.0)
        assert dongle.select_by_name("sens-0b2c").name == FLAKY_NAME

    def test_case_can_be_made_to_matter(self, dongle):
        dongle.scan(1.0)
        with pytest.raises(InstrumentError, match="containing 'sens'"):
            dongle.select_by_name("sens", ignore_case=False)

    def test_a_fragment_nothing_matches_names_what_was_heard(self, dongle):
        dongle.scan(1.0)
        with pytest.raises(InstrumentError, match="SENS-0A1B2C"):
            dongle.select_by_name("kappa")

    def test_an_empty_fragment_is_refused(self, dongle):
        dongle.scan(1.0)
        with pytest.raises(ConfigurationError):
            dongle.select_by_name("")

    def test_selecting_an_unknown_name_is_refused(self, dongle):
        dongle.scan(1.0)
        with pytest.raises(InstrumentError):
            dongle.select("NOT-A-SENSOR")

    def test_commands_need_a_selection(self, dongle):
        with pytest.raises(ConfigurationError, match="no sensor is selected"):
            dongle.open_link()


class TestLink:
    def test_connect_and_disconnect(self, scanned):
        scanned.open_link()
        assert scanned.is_linked is True
        scanned.close_link()
        assert scanned.is_linked is False

    def test_the_connection_interval_is_recorded(self, linked):
        """It is the floor under every latency measured on this link."""
        assert linked.connection_interval_us == CONNECTION_INTERVAL_US

    def test_disconnecting_twice_is_harmless(self, linked):
        linked.close_link()
        linked.close_link()

    def test_an_unconnectable_sensor_is_reported(self, dongle):
        dongle.scan(1.0)
        dongle.select(2)                        # the beacon-only device
        with pytest.raises(DongleCommandError, match="refused"):
            dongle.open_link()

    def test_a_sensor_that_never_links_is_reported_as_not_connected(self, simulator, scanned):
        """Observed against a sensor advertising every 9 s: the dongle's connect
        window closed with "+disc reason=timeout". That must not be reported as
        a link that failed to become ready, and must not wait out the timeout."""
        simulator.sensors[0].connect_outcome = "timeout"
        with pytest.raises(InstrumentError, match="could not connect") as caught:
            scanned.open_link(timeout=5.0)
        assert "ready" not in str(caught.value)
        assert scanned.is_linked is False

    def test_a_link_that_never_becomes_ready_is_reported_as_linked(self, simulator, scanned):
        simulator.sensors[0].connect_outcome = "no_service"
        with pytest.raises(InstrumentError, match="linked to .* did not become ready"):
            scanned.open_link(timeout=0.3)

    def test_a_failed_link_is_closed_so_the_next_attempt_is_not_refused(self, simulator, scanned):
        """Observed on hardware: a link left half-open refused every later
        connect with "not valid in this state"."""
        simulator.sensors[0].connect_outcome = "no_service"
        with pytest.raises(InstrumentError):
            scanned.open_link(timeout=0.3)

        simulator.sensors[0].connect_outcome = "ready"
        scanned.open_link()
        assert scanned.is_linked is True

    def test_the_connect_window_is_sent_to_the_dongle(self, simulator, scanned):
        """A sensor advertising every 9 s needs a window longer than that (#39)."""
        scanned.open_link()
        assert simulator.last_connect_timeout_ms == 15_000
        scanned.close_link()
        scanned.open_link(connect_timeout=30.0)
        assert simulator.last_connect_timeout_ms == 30_000

    def test_an_out_of_range_connect_window_is_refused_before_sending(self, simulator, scanned):
        with pytest.raises(ConfigurationError, match="connect_timeout"):
            scanned.open_link(connect_timeout=0.5)
        with pytest.raises(ConfigurationError, match="connect_timeout"):
            scanned.open_link(connect_timeout=61.0)
        assert simulator.last_connect_timeout_ms is None

    def test_an_older_dongle_is_sent_no_window(self, simulator):
        """Protocol 1.1 firmware reads any second argument as an address."""
        simulator.protocol = "1.1"
        instrument = NordicDongle(MockTransport(responder=simulator), timeout=5.0)
        instrument.initialise()
        try:
            instrument.scan(1.0)
            instrument.select(SENSOR_NAME)
            instrument.open_link()
            assert simulator.last_connect_timeout_ms == 15_000   # the simulator's default
            assert instrument.is_linked is True
        finally:
            instrument.close()

    def test_writing_without_a_link_is_reported(self, scanned):
        with pytest.raises(DongleCommandError, match="not connected"):
            scanned.write("version")


class TestLinkNotEstablished:
    """HCI reason 0x3E: tried again, as a ``connect`` step does (#180).

    Seen on hardware within a minute of a sensor reset: 2 of about 10 links
    failed to establish, and the next attempt linked each time.
    """

    @staticmethod
    def retries(caplog):
        return [record for record in caplog.records
                if getattr(record, "event_kind", None) == "ble_connect_attempt"]

    def test_a_link_that_fails_to_establish_is_tried_again(self, simulator, scanned, caplog):
        simulator.sensors[0].not_established = 2
        with caplog.at_level("WARNING"):
            scanned.open_link()
        assert scanned.is_linked is True
        assert simulator.sensors[0].not_established == 0

    def test_each_failed_attempt_is_in_the_event_log(self, simulator, scanned, caplog):
        simulator.sensors[0].not_established = 2
        with caplog.at_level("WARNING"):
            scanned.open_link()
        records = self.retries(caplog)
        assert [record.event_data["attempt"] for record in records] == [1, 2]
        assert all(record.levelname == "WARNING" for record in records)
        assert all(record.event_data["reason"] == "0x3e" for record in records)
        assert all(record.event_data["address"] == SENSOR_ADDRESS for record in records)
        assert "attempt 1 of 3" in records[0].getMessage()

    def test_each_failed_attempt_is_in_the_session_log(self, simulator, scanned, tmp_path):
        path = tmp_path / "ble.log"
        scanned.start_log(str(path))
        simulator.sensors[0].not_established = 1
        scanned.open_link()
        scanned.stop_log()
        assert "attempt 1 of 3" in path.read_text()

    def test_it_gives_up_after_the_attempts_allowed(self, simulator, scanned, caplog):
        simulator.sensors[0].not_established = 5
        with caplog.at_level("WARNING"):
            with pytest.raises(LinkLostError, match="reason 0x3e") as caught:
                scanned.open_link()
        assert caught.value.not_established
        assert scanned.is_linked is False
        assert simulator.sensors[0].not_established == 5 - CONNECT_ATTEMPTS
        # The last attempt is the error raised, not a retry.
        assert len(self.retries(caplog)) == CONNECT_ATTEMPTS - 1

    def test_the_number_of_attempts_can_be_set(self, simulator, scanned):
        simulator.sensors[0].not_established = 4
        with pytest.raises(LinkLostError):
            scanned.open_link(attempts=1)
        assert simulator.sensors[0].not_established == 3
        scanned.open_link(attempts=4)
        assert scanned.is_linked is True

    def test_a_closed_connect_window_is_not_tried_again(self, simulator, scanned, caplog):
        """Only 0x3E is retried: a sensor not heard in the window is about the sensor."""
        simulator.sensors[0].connect_outcome = "timeout"
        with caplog.at_level("WARNING"):
            with pytest.raises(LinkLostError, match="no connection") as caught:
                scanned.open_link(timeout=5.0)
        assert not caught.value.not_established
        assert len([line for line in simulator.command_log if line.startswith("connect")]) == 1
        assert self.retries(caplog) == []

    def test_a_link_that_never_becomes_ready_is_not_tried_again(self, simulator, scanned,
                                                                caplog):
        simulator.sensors[0].connect_outcome = "no_service"
        with caplog.at_level("WARNING"):
            with pytest.raises(InstrumentError, match="did not become ready"):
                scanned.open_link(timeout=0.3)
        assert self.retries(caplog) == []


class TestNameAndManufacturer:
    """A Kepler sensor's full name and the company ID in its scan response (#241).

    Since TX-941 the sensor advertises a 25-character name, which the firmware
    used to cut to 23, and carries the Sensoteq company ID 0x0F55 only in its
    scan response.
    """

    KEPLER_NAME = "KAPPA_5C1712_V11.00.0000X"
    KEPLER_ADDRESS = "D1:8D:3B:4C:19:96"
    SCAN_RESPONSE = bytes.fromhex("05ff550f0102")

    def kepler(self, protocol: str = None, advertised: str = KEPLER_NAME) -> NordicDongle:
        name = advertised.encode()
        simulator = SimulatedDongle(sensors=(SimulatedSensor(
            address=self.KEPLER_ADDRESS, name=advertised,
            payload=b"\x02\x01\x06" + bytes([len(name) + 1, 0x09]) + name,
            scan_response=self.SCAN_RESPONSE),))
        if protocol is not None:
            simulator.protocol = protocol
        instrument = NordicDongle(MockTransport(responder=simulator), timeout=5.0)
        instrument.initialise()
        return instrument

    def test_an_active_scan_reports_the_full_name_and_the_manufacturer(self):
        dongle = self.kepler()
        try:
            sensor = dongle.scan(1.0, active=True)[0]
            assert sensor.name == self.KEPLER_NAME
            assert sensor.manufacturer_id == 0x0F55
            assert sensor.scan_response == self.SCAN_RESPONSE
        finally:
            dongle.close()

    def test_a_passive_scan_hears_no_scan_response(self):
        dongle = self.kepler()
        try:
            sensor = dongle.scan(1.0)[0]
            assert sensor.name == self.KEPLER_NAME
            assert sensor.manufacturer_id is None
            assert sensor.scan_response == b""
        finally:
            dongle.close()

    def test_the_selection_carries_them(self):
        dongle = self.kepler()
        try:
            dongle.scan(1.0, active=True)
            chosen = dongle.select(self.KEPLER_ADDRESS)
            assert chosen.manufacturer_id == 0x0F55
            assert chosen.as_dict()["scan_response"] == "05ff550f0102"
        finally:
            dongle.close()

    def test_older_firmware_reports_neither(self):
        """Protocol 1.5 has no mfr= or sr=; the driver says none were seen."""
        dongle = self.kepler(protocol="1.5")
        try:
            sensor = dongle.scan(1.0, active=True)[0]
            assert sensor.manufacturer_id is None
            assert sensor.scan_response == b""
        finally:
            dongle.close()

    @staticmethod
    def spaced_name_warnings(caplog):
        return [record for record in caplog.records
                if getattr(record, "event_kind", "") == "ble_name_with_space"]

    def test_a_name_with_a_space_survives_the_scan_and_the_selection(self, caplog):
        """The line protocol splits on spaces; the name is joined back (#415)."""
        spaced = "KAPPA 5C1712  V11"
        dongle = self.kepler(advertised=spaced)
        try:
            with caplog.at_level("WARNING"):
                sensor = dongle.scan(1.0, active=True)[0]
            assert sensor.name == spaced
            assert dongle.select(self.KEPLER_ADDRESS).name == spaced
            warnings = self.spaced_name_warnings(caplog)
            assert len(warnings) == 1
            assert warnings[0].event_data == {"address": self.KEPLER_ADDRESS, "name": spaced}
        finally:
            dongle.close()

    def test_a_spaced_name_holding_an_equals_is_kept_whole_and_reported(self, caplog):
        """The case the parser cannot recover elsewhere is the one to report."""
        spaced = "KAPPA a=b"
        dongle = self.kepler(advertised=spaced)
        try:
            with caplog.at_level("WARNING"):
                sensor = dongle.scan(1.0, active=True)[0]
            assert sensor.name == spaced
            assert len(self.spaced_name_warnings(caplog)) == 1
            assert dongle.select(self.KEPLER_ADDRESS).name == spaced
        finally:
            dongle.close()

    @pytest.mark.parametrize("spaced", ["KAPPA ", "   "])
    def test_a_trailing_space_survives_the_scan_and_is_reported(self, caplog, spaced):
        """BLE-FR-001 keeps the whole name, a trailing space too (F3, #430)."""
        dongle = self.kepler(advertised=spaced)
        try:
            with caplog.at_level("WARNING"):
                sensor = dongle.scan(1.0, active=True)[0]
            assert sensor.name == spaced
            assert dongle.select(self.KEPLER_ADDRESS).name == spaced
            assert len(self.spaced_name_warnings(caplog)) == 1
        finally:
            dongle.close()

    def test_a_name_without_a_space_is_not_reported(self, caplog):
        dongle = self.kepler()
        try:
            with caplog.at_level("WARNING"):
                dongle.scan(1.0, active=True)
            assert self.spaced_name_warnings(caplog) == []
        finally:
            dongle.close()

    @pytest.mark.parametrize("payload,expected", [
        (bytes.fromhex("05ff550f0102"), 0x0F55),
        (bytes.fromhex("02010603ff5900"), 0x0059),
        (bytes.fromhex("020106"), None),
        (bytes.fromhex("02ff59"), None),            # too short to hold an ID
        (b"", None),
    ])
    def test_the_company_id_is_read_least_significant_byte_first(self, payload, expected):
        assert manufacturer_id(payload) == expected


class TestReconnectAfterSensorReset:
    """Seen on hardware (#251): after a write that reset the sensor, the
    dongle reported the end of the link 3.9 s after ``disconnect``; the
    driver had stopped waiting at 2 s, the next connect read that ``+disc``
    as its own failure, and the connection it had started went on being made,
    so the dongle refused every ``connect`` until it was reset by hand.
    """

    @staticmethod
    def recoveries(caplog):
        return [record for record in caplog.records
                if getattr(record, "event_kind", None) == "ble_connect_recovery"]

    def test_the_wait_for_disc_outlasts_the_supervision_timeout(self):
        assert DISCONNECT_EVENT_TIMEOUT > 4.0

    def test_a_late_disc_from_the_previous_link_is_not_this_attempts_failure(
            self, simulator, linked):
        linked.close_link()
        # The end of an earlier link, stamped before this connect, still unread.
        simulator._queue.append("+disc t=%d reason=0x22" % (simulator.clock_us - 1_000))
        linked.open_link(attempts=1)
        assert linked.is_linked is True

    def test_a_connection_still_being_made_is_stopped_and_the_link_made(
            self, simulator, scanned, caplog):
        simulator.connecting = simulator.sensors[0]
        with caplog.at_level("WARNING"):
            scanned.open_link()
        assert scanned.is_linked is True
        assert [record.event_data["step"] for record in self.recoveries(caplog)] == ["disconnect"]
        assert self.recoveries(caplog)[0].event_data["refusal"] == "BUSY"
        assert "reset" not in simulator.command_log

    def test_older_firmware_is_reset_and_the_sensor_selected_again(
            self, simulator, scanned, caplog):
        """Before protocol 1.5, disconnect cannot stop a connection being made."""
        simulator.protocol = "1.4"
        simulator.connecting = simulator.sensors[0]
        with caplog.at_level("WARNING"):
            scanned.open_link()
        assert scanned.is_linked is True
        assert [record.event_data["step"] for record in self.recoveries(caplog)] == [
            "disconnect", "reset"]
        assert "reset" in simulator.command_log
        assert scanned.selected.address == SENSOR_ADDRESS

    def test_a_dongle_still_linked_is_disconnected_first(self, linked, caplog):
        """A link the host did not know about answered "not valid in this state"."""
        linked._connected = False
        with caplog.at_level("WARNING"):
            linked.open_link()
        assert linked.is_linked is True
        assert self.recoveries(caplog)[0].event_data["refusal"] == "STATE"

    def test_a_refusal_that_survives_a_reset_is_raised(self, dongle):
        dongle.scan(1.0)
        dongle.select(2)                        # the beacon-only device
        with pytest.raises(DongleCommandError, match="refused"):
            dongle.open_link()


class TestUart:
    def test_a_command_and_its_reply(self, linked):
        sample = linked.command("version")
        assert sample.text == "1.4.2"
        assert sample.dongle_us == FAST_LATENCY_US

    def test_both_clocks_are_recorded(self, linked):
        """The dongle's figure is the measurement; the host's is the check."""
        sample = linked.command("temp")
        assert sample.dongle_us == FAST_LATENCY_US
        assert sample.host_s > 0.0
        assert sample.transmitted_us < sample.received_us

    def test_an_unknown_command_still_answers(self, linked):
        assert "unknown" in linked.command("nonsense").text

    def test_a_write_reports_what_it_sent(self, linked):
        assert linked.write("ping") == 4

    def test_binary_payloads(self, linked):
        assert linked.write(b"\x00\x01\x02") == 3

    def test_an_over_long_payload_is_refused_before_sending(self, linked):
        with pytest.raises(ConfigurationError, match="the firmware accepts at most 244"):
            linked.write("x" * 245)

    def test_the_longest_payload_one_write_carries_is_accepted(self, linked):
        """244 bytes: the ATT MTU of 247 less the write header (#52)."""
        assert linked.write("x" * 244) == 244


class TestResponseTiming:
    def test_a_measurable_latency(self, linked):
        timing = linked.measure_response_time("measure", repeat=5)
        assert timing.count == 5
        assert timing.microseconds == pytest.approx(SLOW_LATENCY_US)
        assert timing.is_trustworthy is True

    def test_a_latency_inside_the_connection_interval_is_flagged(self, linked):
        """12.5 ms on a 30 ms link is where the write landed, not firmware."""
        timing = linked.measure_response_time("version", repeat=3)
        assert timing.microseconds == pytest.approx(FAST_LATENCY_US)
        assert timing.is_trustworthy is False

    def test_the_host_clock_can_be_asked_for(self, linked):
        timing = linked.measure_response_time("measure", repeat=2, source="HOST")
        assert timing.source is LatencySource.HOST
        assert timing.resolution_s == pytest.approx(1e-3)

    def test_repeat_must_be_positive(self, linked):
        with pytest.raises(ConfigurationError, match="repeat must be at least 1"):
            linked.measure_response_time("version", repeat=0)

    def test_the_replies_are_kept(self, linked):
        responses = linked.measure_response_time("id", repeat=2).responses
        assert responses == ["SENS-0A1B2C", "SENS-0A1B2C"]


class TestAdvertisingProfile:
    def test_the_nominal_interval_is_recovered(self, scanned):
        """The bounds are exact; the mean depends on where in the simulated
        delay rotation the capture happened to start, as it would on a sensor
        whose advDelay is genuinely random."""
        profile = scanned.measure_advertising_profile(2.0, expected_interval=NOMINAL_INTERVAL_S)
        assert profile.minimum_interval_s == NOMINAL_INTERVAL_S
        assert profile.maximum_interval_s == pytest.approx(NOMINAL_INTERVAL_S + 0.010)
        assert profile.spread_s == pytest.approx(0.010)
        assert profile.mean_interval_s == pytest.approx(MEAN_INTERVAL_S, abs=0.002)
        assert profile.count >= 19

    def test_the_capture_covers_the_window_asked_for(self, scanned):
        profile = scanned.measure_advertising_profile(2.0, expected_interval=0.1)
        assert profile.duration_s >= 2.0

    def test_a_healthy_sensor_misses_nothing(self, scanned):
        profile = scanned.measure_advertising_profile(2.0, expected_interval=0.1)
        assert profile.missed_events == 0
        assert profile.duty_cycle == pytest.approx(1.0)
        assert profile.is_complete is True

    def test_a_sensor_that_skips_beacons_is_caught(self, dongle):
        dongle.scan(1.0)
        dongle.select(FLAKY_NAME)
        profile = dongle.measure_advertising_profile(3.0, expected_interval=FLAKY_INTERVAL_S)
        assert profile.missed_events >= 1
        assert profile.duty_cycle < 1.0

    def test_the_events_carry_what_was_advertised(self, scanned):
        profile = scanned.measure_advertising_profile(1.0, expected_interval=0.1)
        event = profile.advertising_events[0]
        assert event.address == SENSOR_ADDRESS
        assert event.rssi == -62
        assert event.channel in (37, 38, 39)
        assert event.payload.startswith(b"\x02\x01\x06")
        assert event.host_time is not None

    def test_profiling_a_named_address(self, scanned):
        profile = scanned.measure_advertising_profile(
            1.0, address=FLAKY_ADDRESS, expected_interval=FLAKY_INTERVAL_S
        )
        assert profile.address == FLAKY_ADDRESS

    def test_a_lossy_link_is_declared_rather_than_averaged(self, dongle):
        """A dongle that dropped lines must not look like a sensor that
        skipped beacons."""
        dongle.session.transport.responder.drop_every = 3
        dongle.scan(1.0)
        dongle.select(SENSOR_NAME)
        profile = dongle.measure_advertising_profile(2.0, expected_interval=0.1)
        assert profile.is_complete is False
        assert profile.dongle_dropped > 0

    def test_drop_notices_add_up_to_the_dongle_s_own_count(self, dongle):
        """Each +drop counts the lines lost since the last one, as the firmware
        sends it, so the notices sum to the total adv stats reports (#396)."""
        responder = dongle.session.transport.responder
        responder.drop_every = 3
        dongle.scan(1.0)
        dongle.select(SENSOR_NAME)
        profile = dongle.measure_advertising_profile(2.0, expected_interval=0.1)
        assert responder.dropped > 1
        assert dongle.session.dropped_notices == responder.dropped
        assert profile.dongle_dropped == responder.dropped

    def test_drop_notices_of_whole_runs_add_up_too(self, dongle):
        """A notice counting a run of lost lines, as the firmware sends after a
        burst, is added in full, not taken as one line (#429)."""
        responder = dongle.session.transport.responder
        responder.drop_every = 5
        responder.drop_burst = 3
        dongle.scan(1.0)
        dongle.select(SENSOR_NAME)
        profile = dongle.measure_advertising_profile(2.0, expected_interval=0.1)
        assert responder.dropped >= 6                 # two runs at least
        assert dongle.session.dropped_notices == responder.dropped
        assert profile.dongle_dropped == responder.dropped
        assert profile.is_complete is False

    def test_duration_must_be_positive(self, scanned):
        with pytest.raises(ConfigurationError, match="must be positive"):
            scanned.measure_advertising_profile(0.0)

    def test_profiling_needs_a_sensor(self, dongle):
        with pytest.raises(ConfigurationError, match="no sensor is selected"):
            dongle.measure_advertising_profile(1.0)

    def test_a_silent_sensor_gives_no_statistics_rather_than_zero(self):
        """Nothing heard is the absence of a measurement, not a rate of zero."""
        quiet = SimulatedSensor(address="AA:BB:CC:DD:EE:FF", name="QUIET",
                                interval_us=10_000_000)
        instrument = NordicDongle(MockTransport(responder=SimulatedDongle(sensors=(quiet,))))
        instrument.initialise()
        instrument.scan(11.0)                   # long enough to hear it once
        instrument.select("QUIET")
        profile = instrument.measure_advertising_profile(0.2, expected_interval=0.1)
        if profile.count < 2:
            with pytest.raises(MeasurementError):
                _ = profile.mean_interval_s
        instrument.close()


class TestLogging:
    def test_the_session_can_be_logged_to_a_file(self, scanned, tmp_path):
        path = tmp_path / "ble.log"
        scanned.start_log(str(path))
        scanned.measure_advertising_profile(1.0, expected_interval=0.1)
        scanned.stop_log()

        text = path.read_text()
        assert "> adv start" in text
        assert "+adv t=" in text
        assert text.count("\n") > 10

    def test_a_note_lands_in_the_log(self, dongle, tmp_path):
        path = tmp_path / "ble.log"
        dongle.start_log(str(path))
        dongle.log_note("FW-REQ-030 advertising profile")
        assert "FW-REQ-030" in path.read_text()

    def test_the_log_path_is_reported(self, dongle, tmp_path):
        path = str(tmp_path / "ble.log")
        dongle.start_log(path)
        assert dongle.log_path == path

    def test_connect_can_start_the_log(self, tmp_path):
        """So that the connection dialogue is in the log as well."""
        path = str(tmp_path / "ble.log")
        with NordicDongle.connect("sim://", log_path=path) as instrument:
            instrument.identify()
        with open(path, encoding="utf-8") as log:
            assert "> ver" in log.read()


class TestMiscellany:
    def test_reset_clears_local_state(self, scanned):
        scanned.reset()
        assert scanned.selected is None
        assert scanned.sensors == []

    def test_reset_reopens_the_dongle(self, scanned):
        scanned.reset()
        assert scanned.identify().model

    def test_reset_can_keep_the_selection(self, scanned):
        scanned.reset(reselect=True)
        assert scanned.selected.address == SENSOR_ADDRESS
        scanned.open_link()
        assert scanned.is_linked is True

    def test_the_event_backlog_can_be_read(self, scanned):
        scanned.session.execute("scan", "start", 500)
        scanned.session.collect(0.1)
        scanned.read_event_queue()              # must not raise

    def test_there_is_no_error_queue_to_poll(self, dongle):
        """Every failure arrives in the reply to the command that caused it."""
        assert dongle.read_event_queue() == []

    def test_a_sensor_renders_readably(self):
        sensor = Sensor(address=SENSOR_ADDRESS, name=SENSOR_NAME, rssi=-62, index=0)
        assert "SENS-0A1B2C" in str(sensor)
        assert sensor.as_dict()["rssi"] == -62


class TestCommandTimeout:
    """Some commands take longer than others (#46)."""

    def test_the_wait_is_sent_to_the_dongle(self, simulator, linked):
        linked.command("rd version", timeout=9.0)
        assert simulator.last_command_timeout_ms == 9000

    def test_an_out_of_range_wait_is_refused_before_sending(self, linked):
        with pytest.raises(ConfigurationError, match="command timeout"):
            linked.command("rd version", timeout=0.05)
        with pytest.raises(ConfigurationError, match="command timeout"):
            linked.command("rd version", timeout=61.0)

    def test_an_older_dongle_is_sent_no_wait(self, simulator):
        """Protocol 1.2 firmware would refuse the extra argument."""
        simulator.protocol = "1.2"
        instrument = NordicDongle(MockTransport(responder=simulator), timeout=5.0)
        instrument.initialise()
        try:
            instrument.scan(1.0)
            instrument.select(SENSOR_NAME)
            instrument.open_link()
            assert instrument.command("rd version", timeout=1.0).text == "1.4.2"
            assert simulator.last_command_timeout_ms == 2000     # the firmware's own
        finally:
            instrument.close()

    def test_a_reply_slower_than_the_wait_is_a_timeout(self, simulator, linked):
        simulator.sensors[0].latency_overrides["rd version"] = 3_000_000
        with pytest.raises(InstrumentError, match="did not reply"):
            linked.command("rd version", timeout=2.0)
        assert linked.command("rd version", timeout=4.0).dongle_us == 3_000_000


class TestExpectingADisconnect:
    def test_the_drop_is_timed_from_the_write(self, simulator, linked):
        simulator.sensors[0].disconnect_on = {"wr mode normal": 350_000}
        sample = linked.command_expecting_disconnect("wr mode normal", timeout=2.0)
        assert sample.disconnected is True
        assert sample.dongle_us == 350_000
        assert sample.reason == "0x13"
        assert linked.is_linked is False

    def test_a_sensor_that_stays_is_reported_not_raised(self, linked):
        sample = linked.command_expecting_disconnect("rd version", timeout=0.2)
        assert sample.disconnected is False
        assert linked.is_linked is True


class TestTheLinkDropping:
    """A link lost without being asked is noticed, and the driver says so (#51)."""

    def test_nothing_is_reported_while_the_link_is_up(self, linked):
        assert linked.check_link() is None
        assert linked.is_linked is True

    def test_a_crash_is_reported_with_its_reason_and_the_link_marked_down(self, simulator, linked):
        simulator.sensors[0].crash_on = {"rd version": 5_000_000}
        linked.command("rd version")
        event = linked.check_link()
        assert event is not None and event.get("reason") == "0x08"
        assert linked.is_linked is False
        assert linked.check_link() is None      # reported once

    def test_nothing_to_report_with_no_link(self, scanned):
        assert scanned.check_link() is None


class TestLinkTimes:
    """When a link opened and ended, on the S2-LP packets' clock (#243).

    Traces to: BLE-FR-123.
    """

    def test_no_link_has_no_times(self, scanned):
        assert scanned.link_times() == {"opened_s": None, "closed_s": None}

    def test_a_link_opened_then_closed(self, scanned):
        before = time.perf_counter()
        scanned.open_link()
        opened = scanned.link_times()
        assert before <= opened["opened_s"] <= time.perf_counter()
        assert opened["closed_s"] is None
        scanned.close_link()
        closed = scanned.link_times()
        assert closed["opened_s"] == opened["opened_s"]
        assert opened["opened_s"] <= closed["closed_s"] <= time.perf_counter()

    def test_a_disconnect_still_in_the_port_is_read_first(self, simulator, linked):
        simulator.sensors[0].crash_on = {"rd version": 5_000_000}
        linked.command("rd version")
        # Nothing has read the +disc yet: link_times reads it.
        assert linked.link_times()["closed_s"] is not None

    def test_a_link_lost_is_timed_by_its_disconnect_event(self, simulator, linked):
        simulator.sensors[0].crash_on = {"rd version": 5_000_000}
        linked.command("rd version")
        event = linked.check_link()
        assert linked.link_times()["closed_s"] == event.monotonic_s

    def test_a_new_link_forgets_the_last_ones_end(self, scanned):
        scanned.open_link()
        scanned.close_link()
        scanned.open_link()
        assert scanned.link_times()["closed_s"] is None


class TestReplyFrames:
    """Notifications after the reply, counted when asked (#53)."""

    def test_no_window_looks_for_no_extra_frames(self, simulator, linked):
        simulator.sensors[0].extra_frames = {"rd version": ("again",)}
        sample = linked.command("rd version")
        assert sample.frames == 1 and sample.extra_frames == ()

    def test_a_window_counts_the_frames_after_the_reply(self, simulator, linked):
        simulator.sensors[0].extra_frames = {"rd version": ("again", "and again")}
        sample = linked.command("rd version", frame_window=0.2)
        assert sample.text == "1.4.2"
        assert sample.frames == 3
        assert sample.extra_frames == (b"again", b"and again")

    def test_a_frame_left_from_an_earlier_command_is_not_counted(self, simulator, linked):
        simulator.sensors[0].extra_frames = {"temp": ("stale",)}
        linked.command("temp")                  # its extra frame is left queued
        assert linked.command("rd version", frame_window=0.2).frames == 1
