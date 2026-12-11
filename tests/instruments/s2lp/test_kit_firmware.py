"""The S2-LP driver on the ETB kit firmware (#84).

Traces to: SWE4-UT-S2LPKITHOST, S2LP-FR-098 .. S2LP-FR-101.
"""

from __future__ import annotations

import time

import pytest

from benchtools.core.errors import ConfigurationError, InstrumentError, ProtocolError
from benchtools.core.transport.base import Transport
from benchtools.core.transport.mock import MockTransport
from benchtools.instruments.s2lp import (
    KitSession,
    S2lpDevkit,
    SimulatedKitFirmware,
    SimulatedS2lp,
)
from benchtools.instruments.s2lp.session import S2lpSession
from benchtools.core.errors import TransportTimeoutError
from benchtools.instruments.s2lp import kit_driver, kit_firmware
from benchtools.instruments.s2lp.kit_firmware import KitRefusal, parse_identity, parse_record

RSSI, PQI, SQI, AFC = 0xA2, 0x9F, 0xA0, 0x9E


#: The end of ST's start-up banner, with no line end, as left in the kit's USB
#: serial buffer on 2026-12-09 (#465).
_BANNER = b"2-LP CLI test ap"


class _FakeSerial(Transport):
    """A faked serial port in front of a simulated *board*.

    Like a real one, and unlike :class:`MockTransport`, it never says a reply
    has ended: bytes with no line end stay in the receive buffer after a read
    times out. *waiting* is what the board sent before the host opened the
    port, still in the operating system's buffer.
    """

    def __init__(self, board, waiting: bytes = b"") -> None:
        super().__init__(timeout=1.0)
        self.board = board
        self.incoming = bytearray(waiting)

    def _open_link(self) -> None:
        pass

    def _close_link(self) -> None:
        pass

    def _send(self, data: bytes) -> None:
        self.incoming.extend(self.board.respond(data) or b"")

    def _recv_chunk(self, max_bytes: int):
        chunk = bytes(self.incoming[:max_bytes])
        del self.incoming[:max_bytes]
        return chunk, False

    def discard_input(self) -> int:
        dropped = super().discard_input() + len(self.incoming)
        self.incoming = bytearray()
        return dropped


class _Answer:  # pylint: disable=too-few-public-methods  # a responder needs only respond
    """A faked serial port that answers every line with *line*."""

    def __init__(self, line: str) -> None:
        self.line = line

    def respond(self, _message: bytes):
        return (self.line + "\r\n").encode("latin-1")


class _Prefixed:  # pylint: disable=too-few-public-methods  # a responder needs only respond
    """*board*, with the end of ST's banner joined to the front of its ``id`` answer."""

    def __init__(self, board) -> None:
        self.board = board

    def respond(self, message: bytes):
        answer = self.board.respond(message)
        if message.strip() == b"id":
            return _BANNER + answer
        return answer


class _LeftReceiving:  # pylint: disable=too-few-public-methods  # a responder needs only respond
    """ST's firmware left inside its receive loop by an earlier session (#483).

    As on the bench on 2026-12-11: inside the loop the firmware reads the port
    only for ``S``. Anything else is dropped. The ``S`` ends the loop with
    ``StopCmd``, and the rest of the line it came in goes to the command line.
    """

    def __init__(self, board) -> None:
        self.board = board
        self.receiving = True
        self.dropped = []

    def respond(self, message: bytes):
        if not self.receiving:
            return self.board.respond(message)
        if not message.startswith(b"S"):
            self.dropped.append(message)
            return None
        self.receiving = False
        answer = b"{{(StopCmd)} API call...}\r\n>"
        rest = message[1:].strip()
        if rest:
            answer += rest + b"\r\nno such command\r\n>"
        return answer


class _Partial:  # pylint: disable=too-few-public-methods  # a responder needs only respond
    """*board*, whose command line holds *text* an earlier session sent with no line end."""

    def __init__(self, board, text: str) -> None:
        self.board = board
        self.pending = text.encode("ascii")

    def respond(self, message: bytes):
        message, self.pending = self.pending + message, b""
        return self.board.respond(message)


class _Silent:  # pylint: disable=too-few-public-methods  # a responder needs only respond
    """A board that answers nothing at all."""

    def __init__(self) -> None:
        self.received = []

    def respond(self, message: bytes):
        self.received.append(message)
        return None


def _kit(simulated, **kwargs) -> S2lpDevkit:
    instrument = S2lpDevkit(MockTransport(responder=simulated), **kwargs)
    instrument.initialise()
    return instrument


@pytest.fixture
def board() -> SimulatedKitFirmware:
    return SimulatedKitFirmware()


@pytest.fixture
def kit(board):
    instrument = _kit(board)
    yield instrument
    instrument.close()


class TestLines:
    def test_a_frame_record_with_registers(self):
        record = parse_record("f 7 123456 3 a218 0a0b0c")
        assert (record.kind, record.seq, record.time_us, record.length) == ("f", 7, 123456, 3)
        assert record.registers == b"\xa2\x18" and record.payload == b"\x0a\x0b\x0c"

    def test_a_frame_record_without_registers(self):
        record = parse_record("f 0 5 2 - beef")
        assert record.registers == b"" and record.payload == b"\xbe\xef"

    def test_a_rejection_record(self):
        record = parse_record("r 3 99 00000002")
        assert (record.kind, record.seq, record.irq) == ("r", 3, 2)

    @pytest.mark.parametrize("line", ["ok", "f 1 2", "f x 2 3 - 00", "r 1 2 zz", "frames=3"])
    def test_anything_else_is_not_a_record(self, line):
        assert parse_record(line) is None

    def test_the_identity(self):
        identity = parse_identity("ok etb-s2lp-kit V1.01.0000 proto=2 silicon=c1")
        assert (identity.version, identity.protocol, identity.silicon) == ("V1.01.0000", 2, 0xC1)
        assert parse_identity("no such command") is None


class TestChoosingTheFirmware:
    def test_the_kit_firmware_is_found_by_asking(self, kit, board):
        assert kit.kit_firmware
        assert isinstance(kit.session, KitSession)
        assert board.command_log[0] == "id"
        assert kit.identify().firmware == "etb-s2lp-kit V1.01.0000"
        assert kit.silicon_version == 0xC1

    def test_st_firmware_answers_id_with_an_error_and_is_kept(self):
        simulator = SimulatedS2lp()
        radio = _kit(simulator)
        try:
            assert not radio.kit_firmware
            assert simulator.command_log[0] == "id"
            assert simulator.command_log[1].startswith("SdkEvalRfboardIdentification")
        finally:
            radio.close()

    def test_firmware_st_does_not_ask(self):
        simulator = SimulatedS2lp()
        radio = _kit(simulator, firmware="st")
        try:
            assert "id" not in simulator.command_log
        finally:
            radio.close()

    def test_firmware_kit_on_st_firmware_is_refused(self):
        radio = S2lpDevkit(MockTransport(responder=SimulatedS2lp()), firmware="kit")
        with pytest.raises(InstrumentError, match="ETB kit firmware"):
            radio.initialise()

    def test_an_unknown_firmware_choice_is_refused(self):
        with pytest.raises(ConfigurationError):
            S2lpDevkit(MockTransport(responder=SimulatedKitFirmware()), firmware="other")

    def test_protocol_1_is_still_spoken(self):
        radio = _kit(SimulatedKitFirmware(version="V1.00.0001", protocol=1))
        try:
            assert radio.kit_firmware and not radio.can_transmit
            assert radio.identify().firmware == "etb-s2lp-kit V1.00.0001"
        finally:
            radio.close()

    def test_another_protocol_version_is_refused(self):
        board = SimulatedKitFirmware()
        board._do_id = lambda _words: "ok etb-s2lp-kit V9.00.0000 proto=9 silicon=c1"
        radio = S2lpDevkit(MockTransport(responder=board))
        with pytest.raises(InstrumentError, match="protocol 9"):
            radio.initialise()

    def test_a_board_left_receiving_is_stopped(self, board):
        board.running = True
        radio = _kit(board)
        try:
            assert not board.running
            assert "rx stop" in board.command_log
        finally:
            radio.close()

    def test_a_banner_left_in_the_buffer_is_discarded_before_id(self, tmp_path):
        # #465: the end of ST's start-up banner, with no line end, still in the
        # serial buffer on the first connection after the kit firmware is flashed.
        path = tmp_path / "kit.log"
        radio = S2lpDevkit(_FakeSerial(SimulatedKitFirmware(), waiting=_BANNER))
        radio.session.log_to(str(path))
        radio.initialise()
        try:
            assert radio.kit_firmware and isinstance(radio.session, KitSession)
            assert radio.identify().firmware == "etb-s2lp-kit V1.01.0000"
        finally:
            radio.close()
        assert "discarded %d bytes the board sent before id" % len(_BANNER) in \
            path.read_text(encoding="utf-8")

    def test_an_id_answer_after_leading_garbage_is_recognised(self, tmp_path):
        # The bytes can also arrive after the discard, joined to the answer:
        # the line seen on the bench on 2026-12-09.
        path = tmp_path / "kit.log"
        radio = S2lpDevkit(MockTransport(responder=_Prefixed(SimulatedKitFirmware())))
        radio.session.log_to(str(path))
        radio.initialise()
        try:
            assert radio.kit_firmware
            assert radio.session.identity.raw == "ok etb-s2lp-kit V1.01.0000 proto=2 silicon=c1"
            assert (radio.session.identity.protocol, radio.silicon_version) == (2, 0xC1)
        finally:
            radio.close()
        assert "id answer found after '2-LP CLI test ap'" in path.read_text(encoding="utf-8")

    def test_st_firmware_with_a_banner_in_the_buffer_is_still_st(self):
        simulator = SimulatedS2lp()
        radio = S2lpDevkit(_FakeSerial(simulator, waiting=_BANNER))
        radio.initialise()
        try:
            assert not radio.kit_firmware
            assert simulator.command_log[0] == "id"
            assert simulator.command_log[1].startswith("SdkEvalRfboardIdentification")
        finally:
            radio.close()

    def test_st_refusal_after_leading_garbage_ends_the_probe_at_once(self):
        session = S2lpSession(MockTransport(responder=_Answer("2-LP CLI test apno such command")))
        session.start()
        started = time.monotonic()
        assert kit_firmware.probe(session, timeout=5.0) is None
        assert time.monotonic() - started < 1.0

    @pytest.mark.parametrize("line", [
        "ok etb-s2lp-kit V1.01.0000 proto=2 silicon=c1",
        "2-LP CLI test apok etb-s2lp-kit V1.01.0000 proto=2 silicon=c1",
        "\x00\xffok etb-s2lp-kit V1.01.0000 proto=2 silicon=c1",
    ])
    def test_probe_finds_the_answer_anywhere_in_the_line(self, line):
        session = S2lpSession(MockTransport(responder=_Answer(line)))
        session.start()
        identity = kit_firmware.probe(session, timeout=1.0)
        assert identity is not None and identity.version == "V1.01.0000"
        assert identity.raw == "ok etb-s2lp-kit V1.01.0000 proto=2 silicon=c1"

    def test_st_firmware_left_inside_its_receive_loop_is_stopped(self, tmp_path):
        # #483, reproduced on the bench on 2026-12-11: the loop dropped id, and
        # the S of SdkEvalRfboardIdentification stopped it, leaving the rest to
        # be refused as "no such command".
        path = tmp_path / "kit.log"
        simulator = SimulatedS2lp()
        board = _LeftReceiving(simulator)
        radio = S2lpDevkit(MockTransport(responder=board))
        radio.session.log_to(str(path))
        radio.initialise()
        try:
            assert not radio.kit_firmware
            assert board.dropped == [b"\n", b"id\n"]
            assert simulator.command_log[0].startswith("SdkEvalRfboardIdentification")
            assert radio.identify().firmware
        finally:
            radio.close()
        text = path.read_text(encoding="utf-8")
        assert "no answer to id: sending ST's stop character S" in text
        assert "ST's firmware acknowledged the stop" in text

    def test_the_kit_firmware_with_a_partial_line_left_is_still_found(self, tmp_path):
        # Without the line end first, "xid" is answered "err unknown command"
        # and the kit firmware is taken for ST's (#483).
        path = tmp_path / "kit.log"
        board = SimulatedKitFirmware()
        radio = S2lpDevkit(MockTransport(responder=_Partial(board, "x")))
        radio.session.log_to(str(path))
        radio.initialise()
        try:
            assert radio.kit_firmware
            assert board.command_log[:2] == ["x", "id"]
        finally:
            radio.close()
        assert "ending any partial command line the board holds" in             path.read_text(encoding="utf-8")

    def test_st_firmware_with_a_partial_line_left_is_still_st(self):
        simulator = SimulatedS2lp()
        radio = S2lpDevkit(MockTransport(responder=_Partial(simulator, "abc")))
        radio.initialise()
        try:
            assert not radio.kit_firmware
            assert simulator.command_log[:2] == ["abc", "id"]
            assert simulator.command_log[2].startswith("SdkEvalRfboardIdentification")
        finally:
            radio.close()

    def test_a_silent_board_gets_the_stop_then_a_line_end_and_no_retry(self):
        board = _Silent()
        session = S2lpSession(MockTransport(responder=board))
        session.start()
        started = time.monotonic()
        assert kit_firmware.probe(session, timeout=0.3) is None
        assert time.monotonic() - started < 2.0
        assert board.received == [b"\n", b"id\n", b"S", b"\n"]

    def test_the_session_log_carries_on(self, board, tmp_path):
        path = tmp_path / "kit.log"
        radio = S2lpDevkit(MockTransport(responder=board))
        radio.session.log_to(str(path))
        radio.initialise()
        radio.read_register("PCKTLEN0")
        radio.close()
        text = path.read_text(encoding="utf-8")
        assert "> id" in text and "< ok etb-s2lp-kit" in text and "> rd 32 1" in text


class TestRegistersAndCommands:
    def test_registers_read_and_write(self, kit, board):
        kit.write_registers("SYNC3", [0x12, 0x34])
        assert kit.read_registers("SYNC3", 2) == [0x12, 0x34]
        assert board.command_log[-2:] == ["wr 33 1234", "rd 33 2"]

    def test_a_long_read_is_split_to_the_firmware_limit(self, kit, board):
        assert len(kit.read_registers(0x00, 200)) == 200
        assert board.command_log[-2:] == ["rd 00 128", "rd 80 72"]

    def test_a_strobe_and_a_power_cycle(self, kit, board):
        kit.strobe("ready")
        kit.power_cycle(settle=0)
        assert board.command_log[-3:] == ["cmd 62", "sdn 1", "sdn 0"]

    def test_an_err_answer_is_a_protocol_error(self, kit, board):
        board.running = True
        with pytest.raises(ProtocolError, match="receiving"):
            kit.read_register("QI")

    def test_an_err_answer_carries_the_firmware_text(self, kit, board):
        board.running = True
        with pytest.raises(KitRefusal) as caught:
            kit.session.ask("rd 50 1")
        assert (caught.value.command, caught.value.reason) == ("rd 50 1", "receiving")

    def test_st_commands_are_refused_naming_the_firmware(self, kit):
        with pytest.raises(InstrumentError, match="needs ST's CLI firmware.*etb-s2lp-kit"):
            kit.frequency_hz()
        with pytest.raises(InstrumentError, match="S2LPSendNBytesBatch.*etb-s2lp-kit.*"
                                                  "single-packet transmit"):
            kit.transmit_batch(b"ping", count=2)
        with pytest.raises(InstrumentError, match="etb-s2lp-kit"):
            kit.receive(timeout=0.1)


class TestTransmit:
    """``transmit`` on the kit firmware's ``tx`` (#463)."""

    @staticmethod
    def _ready(kit):
        kit.write_field("PCKTCTRL1", "TXSOURCE", 0)

    def test_a_packet_is_sent_and_recorded(self, kit, board):
        self._ready(kit)
        assert kit.can_transmit
        packet = kit.transmit(b"ETB", note="test")
        assert board.transmitted == [b"ETB"]
        assert board.command_log[-1] == "tx 455442"
        assert (packet.direction, packet.data, packet.note) == ("tx", b"ETB", "test")

    def test_the_configured_length_is_left_as_it_was(self, kit):
        # The firmware restores PCKTLEN after the send (F1, review round 1),
        # so neither the register nor the driver's record of it changes.
        self._ready(kit)
        kit.write_registers("PCKTLEN1", [0, 20])
        kept = kit._payload_length
        kit.transmit(b"ETB")
        assert kit.read_registers("PCKTLEN1", 2) == [0, 20]
        assert kit._payload_length == kept

    @pytest.mark.parametrize("size", [1, 20, 128])
    def test_payload_sizes_up_to_the_fifo(self, kit, board, size):
        self._ready(kit)
        kit.transmit(bytes(range(size)))
        assert board.transmitted == [bytes(range(size))]

    def test_more_than_the_fifo_is_refused_unsent(self, kit, board):
        self._ready(kit)
        with pytest.raises(ConfigurationError, match="129 bytes.*128"):
            kit.transmit(bytes(129))
        assert board.transmitted == [] and not any(
            line.startswith("tx") for line in board.command_log)

    def test_the_pn9_tx_source_is_refused_unsent(self, kit, board):
        kit.write_field("PCKTCTRL1", "TXSOURCE", 3)
        with pytest.raises(ConfigurationError, match="TXSOURCE"):
            kit.transmit(b"x")
        assert board.transmitted == []

    @pytest.mark.parametrize("outcome, reason", [("timeout", "tx timeout"),
                                                 ("fifo", "tx fifo error")])
    def test_a_send_the_radio_does_not_finish_is_an_error(self, kit, board, outcome, reason):
        self._ready(kit)
        board.tx_outcome = outcome
        with pytest.raises(InstrumentError, match=reason + ".*aborted the radio"):
            kit.transmit(b"x")
        assert board.transmitted == []

    @pytest.mark.parametrize("reason", sorted(kit_driver.TX_REFUSALS))
    def test_each_refusal_is_mapped_from_the_firmware_text(self, kit, board, reason):
        self._ready(kit)
        board._do_tx = lambda _words: "err " + reason
        with pytest.raises(KitRefusal) as caught:
            kit.session.transmit(b"x")
        assert caught.value.reason == reason
        with pytest.raises(InstrumentError) as raised:
            kit.transmit(b"x")
        assert str(raised.value) == kit_driver.TX_REFUSALS[reason]

    def test_shutdown_is_refused_at_once(self, kit, board):
        self._ready(kit)
        kit.session.shutdown(True)
        with pytest.raises(InstrumentError, match="held in shutdown"):
            kit.transmit(b"x")
        assert board.transmitted == [] and board.command_log[-1] == "tx 78"

    def test_a_radio_out_of_ready_is_refused(self, kit, board):
        self._ready(kit)
        kit.session.command(0x61)
        with pytest.raises(InstrumentError, match="not in READY"):
            kit.transmit(b"x")
        kit.strobe("ready")                     # READY does not leave RX
        with pytest.raises(InstrumentError, match="SABORT"):
            kit.transmit(b"x")
        kit.strobe("abort")
        kit.transmit(b"x")
        assert board.transmitted == [b"x"]

    def test_the_wait_is_never_shorter_than_the_firmware_s(self, kit, monkeypatch):
        self._ready(kit)
        waits = []
        ask = kit.session.ask
        monkeypatch.setattr(kit.session, "ask",
                            lambda line, timeout=None: waits.append(timeout) or ask(line, timeout))
        kit.transmit(b"x", timeout=0.01)
        assert waits[-1] == kit_firmware.TX_TIMEOUT + kit_firmware.TX_MARGIN

    def test_a_late_answer_is_not_taken_for_the_next_command(self, kit, board, monkeypatch):
        self._ready(kit)
        monkeypatch.setattr(kit_firmware, "TX_TIMEOUT", 0.05)
        monkeypatch.setattr(kit_firmware, "TX_MARGIN", 0.05)
        kit.session.timeout = 0.1
        board.tx_outcome = "late"
        with pytest.raises(InstrumentError, match="did not answer.*resynchronises"):
            kit.transmit(b"x")
        assert kit.session.resync_needed
        board.registers[0x32] = 0x2A
        assert kit.read_register("PCKTLEN0") == 0x2A
        assert not kit.session.resync_needed
        assert "ok" in kit.session.unclaimed
        assert board.command_log[-2:] == ["id", "rd 32 1"]

    def test_receiving_refuses_it(self, kit, board):
        self._ready(kit)
        board.running = True
        with pytest.raises(ProtocolError, match="receiving"):
            kit.session.transmit(b"x")
        assert board.transmitted == []

    def test_a_receive_after_a_transmit_works(self, kit, board):
        self._ready(kit)
        kit.transmit(b"x")
        board.queue_frame(b"\x01")
        packets = list(kit.stream(count=1, timeout=2))
        assert [packet.data for packet in packets] == [b"\x01"]

    def test_protocol_1_refuses_it_naming_the_firmware(self):
        board = SimulatedKitFirmware(version="V1.00.0001", protocol=1)
        radio = _kit(board)
        try:
            with pytest.raises(InstrumentError, match="etb-s2lp-kit V1.00.0001.*cannot transmit"):
                radio.transmit(b"ping")
            assert not any(line.startswith("tx") for line in board.command_log)
            assert board.respond(b"tx 01\n") == b"err unknown command\r\n"
        finally:
            radio.close()

    def test_st_firmware_can_transmit(self):
        radio = _kit(SimulatedS2lp())
        try:
            assert radio.can_transmit
        finally:
            radio.close()


class TestStream:
    def test_frames_with_their_registers_and_decode(self, kit, board):
        board.queue_frame(b"\x01\x02", {RSSI: 0x60, PQI: 40, SQI: 0x9F, AFC: 0xFE})
        board.queue_frame(b"\x03")
        packets = list(kit.stream(decoder=lambda data: {"n": len(data)}, count=2, timeout=2))
        assert [packet.data for packet in packets] == [b"\x01\x02", b"\x03"]
        first = packets[0]
        assert first.registers == {"AFC_CORR": 0xFE, "LINK_QUALIF2": 40,
                                   "LINK_QUALIF1": 0x9F, "RSSI_LEVEL": 0x60}
        assert (first.extra["pqi"], first.extra["sqi"], first.extra["afc_corr"]) == (40, 31, -2)
        assert first.extra["carrier_sense"] == 1
        assert first.rssi_dbm is not None and first.decoded == {"n": 2}
        assert [packet.extra["seq"] for packet in packets] == [0, 1]
        assert packets[1].board_time_us > first.board_time_us
        assert board.command_log[-3].startswith("rx start 9e,9f,a0,a2")
        assert not board.running
        assert kit.kit_counters["frames"] == 2

    def test_registers_may_be_named_in_batch_mode(self, kit, board):
        board.queue_frame(b"\x01", {RSSI: 0x55})
        packet = next(iter(kit.stream(count=1, timeout=2, registers=["RSSI_LEVEL"])))
        assert packet.registers == {"RSSI_LEVEL": 0x55}

    def test_more_than_eight_registers_are_refused(self, kit):
        with pytest.raises(ConfigurationError, match="at most 8"):
            kit.stream(registers=["RSSI_LEVEL"] * 9)

    def test_the_pqi_check_is_on_while_receiving_and_restored(self, kit, board):
        board.queue_frame(b"\x01")
        list(kit.stream(count=1, timeout=2))
        assert "wr 37 03" in board.command_log
        assert board.registers[0x37] == 0x01

    def test_a_lost_record_is_counted_on_the_next(self, kit, board):
        board.queue_frame(b"\x01")
        board.queue_frame(b"\x02", dropped=True)
        board.queue_frame(b"\x03")
        packets = list(kit.stream(count=2, timeout=2))
        assert [packet.extra["seq"] for packet in packets] == [0, 2]
        assert packets[1].extra["lost_before"] == 1
        assert kit.kit_counters["overflows"] == 1

    def test_a_rejection_is_yielded_undecoded(self, kit, board):
        board.queue_reject(0x02)
        packet = next(iter(kit.stream(decoder=lambda data: {}, count=1, timeout=2)))
        assert not packet.ok and packet.error == 2 and packet.decoded is None
        assert packet.extra["irq_status"] == 2

    def test_the_rest_are_set_aside_when_the_count_is_reached(self, kit, board):
        for payload in (b"\x01", b"\x02", b"\x03"):
            board.queue_frame(payload)
        assert [p.data for p in kit.stream(count=1, timeout=2)] == [b"\x01"]
        assert [p.data for p in kit._take_set_aside()] == [b"\x02", b"\x03"]

    def test_a_caller_that_stops_iterating_stops_the_board(self, kit, board):
        board.queue_frame(b"\x01")
        board.queue_frame(b"\x02")
        stream = kit.stream(timeout=2)
        next(stream)
        stream.close()
        assert not board.running and board.command_log[-1] != "rx start"

    def test_until_ends_it_and_what_the_board_still_held_is_yielded(self, kit, board):
        for payload in (b"", b"", b""):
            board.queue_frame(payload)
        taken = []
        for packet in kit.stream(timeout=2, until=lambda: len(taken) >= 1):
            taken.append(packet)
        assert [packet.data for packet in taken] == [b"", b"", b""]
        assert [packet.extra["seq"] for packet in taken] == [0, 1, 2]
        assert not board.running and kit.kit_counters["frames"] == 3

    def test_a_failed_start_still_stops_the_board_and_restores_qi(self, kit, board):
        def refuse(words):
            if words[0] == "start":
                raise ValueError(words)
            return SimulatedKitFirmware._do_rx(board, words)
        board._do_rx = refuse
        with pytest.raises(ProtocolError, match="bad argument"):
            list(kit.stream(timeout=1))
        assert board.command_log[-2:] == ["rx stop", "wr 37 01"]
        assert board.registers[0x37] == 0x01

    def test_a_stop_that_times_out_is_raised_and_tried_again(self, kit, board, monkeypatch):
        monkeypatch.setattr(kit_firmware, "STOP_TIMEOUT", 0.2)
        kit.session.timeout = 0.2
        answer = board.respond
        silent = {"on": True}
        board.respond = lambda message: (
            None if silent["on"] and message.strip() == b"rx stop" else answer(message))
        with pytest.raises(TransportTimeoutError):
            list(kit.stream(timeout=0.2))
        assert board.running and kit.session.receiving    # QI cannot be written now
        assert "wr 37 01" not in board.command_log
        silent["on"] = False
        kit.stop()
        assert not board.running and not kit.session.receiving

    def test_a_record_lost_after_the_last_sent_is_noted(self, board, tmp_path):
        path = tmp_path / "kit.log"
        radio = S2lpDevkit(MockTransport(responder=board))
        radio.session.log_to(str(path))
        radio.initialise()
        board.queue_frame(b"")
        board.queue_frame(b"", dropped=True)
        list(radio.stream(count=1, timeout=1))
        radio.close()
        assert "1 record(s) lost after the last one sent" in path.read_text(encoding="utf-8")

    def test_a_timeout_with_nothing_heard_ends_cleanly(self, kit, board):
        assert not list(kit.stream(timeout=0.2))
        assert not board.running
        assert kit.kit_counters == {"frames": 0, "rejects": 0, "overflows": 0, "deaf_max_us": 0}
