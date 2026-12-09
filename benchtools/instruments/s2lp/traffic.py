"""Sending and receiving, for the S2-LP development kit driver.

Split from :mod:`s2lp` so that the driver's register and configuration
handling and its traffic can each be read on their own. :class:`TrafficMixin`
is not used alone: :class:`~.s2lp.S2lpDevkit` provides the session, the board
clock, the packet log and the register access it relies on.

Three things matter on a real kit, and each was found on one:

* **The radio's interrupt has to be routed first.** ST's send and receive
  commands wait for an interrupt that, out of reset, reaches nothing.
  :meth:`TrafficMixin.prepare_traffic` routes it, once per session, and again
  after anything that puts the registers back at their defaults (#179).
* **The packet handler has to be set up.** Out of reset the radio's TX source
  is a PN9 test pattern, so a send transmits that indefinitely and never the
  payload. A send is refused until TXSOURCE is the FIFO.
* **The packet length has to match what is sent.** The radio sends exactly
  PCKTLEN bytes; given fewer it waits in TX for the rest, indefinitely.
* **Nothing the firmware starts ends by itself.** A receive waits for as long
  as it takes, so every wait here is the host's, and ends with a stop.

Traces to: S2LP-FR-040 .. S2LP-FR-046, S2LP-FR-088, S2LP-FR-101, CORE-FR-067,
S2LP-DD-TRAFFIC.
"""

from __future__ import annotations

import time
from typing import Any, Callable, Dict, Iterator, List, Optional, Sequence, Union

from ...analysis import frames as fr
from ...analysis.samples import SampleSet
from ...core import plugins
from ...core.errors import (
    ConfigurationError,
    InstrumentError,
    MeasurementError,
    TransportTimeoutError,
)
from .constants import MAX_PAYLOAD, Strobe
from . import registers as reg
from .packets import Capture, Packet, packet_from_reply, rssi_dbm_from_register
from .preamble import PreambleMeasurement, check_preamble
from .kit_firmware import MAX_REGISTERS as KIT_MAX_REGISTERS, KitSession
from .session import STOP_ACK

__all__ = ["TrafficMixin", "IRQ_GPIO", "TRAFFIC_IRQS", "FRAME_REGISTERS", "ANY_LENGTH",
           "DecoderChoice"]

#: A frame decoder, or the name of one a loaded plugin provides (#238), or
#: None for the only one loaded.
DecoderChoice = Union[None, str, Callable[[bytes], Dict[str, Any]]]


def _decoder(choice: DecoderChoice) -> Callable[[bytes], Dict[str, Any]]:
    """The decoder *choice* names: itself if callable, else a plugin's."""
    if callable(choice):
        return choice
    return plugins.decoder(choice)

#: Registers a stream reads after each frame by default: AFC correction, PQI,
#: carrier sense with SQI, and the RSSI level. They are read in one command.
FRAME_REGISTERS = ("AFC_CORR", "LINK_QUALIF2", "LINK_QUALIF1", "RSSI_LEVEL")

#: ``S2LPGetNBytes`` length that means "one packet, whatever its length": ST's
#: receive takes the packet-by-packet path, ending on data-ready, for 0xFFFF.
ANY_LENGTH = 0xFFFF

#: PQI's register. Reading it needs the PQI check on (QI.PQI_TH > 0): with the
#: check off it reads 0 whatever was sent (#89).
PQI_REGISTER = "LINK_QUALIF2"

#: The PQI threshold set when PQI is wanted and the check is off.
PQI_THRESHOLD = 1

#: ``S2LPGetNBytesBatch`` count for "until stopped", as ST's GUI sends it.
BATCH_FOREVER = 0xFFFFFFFF

#: A wait with no timeout, in seconds: a year.
FOREVER_S = 365 * 86400.0

#: The S2-LP GPIO the board takes its interrupt from. GPIO3 worked on a
#: NUCLEO-L053R8 kit on 2026-09-27. GPIO0 did not, but the radio was stuck in
#: TX at the time, so whether GPIO0 is wired is not established.
IRQ_GPIO = 3

#: ``S2LPGpioInit`` arguments: digital output, low power; the nIRQ signal. The
#: mode is the GPIO_MODE register field's own encoding (1 input, 2 output low
#: power, 3 output high power). The CLI's help text numbers them one lower,
#: and following it makes the pin an input: on a kit that read back as
#: GPIO3_CONF = 0x01 and no interrupt ever reached the board.
GPIO_OUTPUT_LOW_POWER = 2
GPIO_NIRQ = 0

#: PCKTCTRL1.TXSOURCE for "send what is in the FIFO". Its power-on value is 3,
#: a PN9 test pattern, which the radio sends indefinitely while the FIFO waits.
TX_SOURCE_FIFO = 0

#: The interrupts ST's send and receive loops wait for: RX data ready, RX data
#: discarded, TX data sent, CRC error, valid sync and RX timeout. The FIFO
#: thresholds they need they enable themselves.
TRAFFIC_IRQS = 0x00000001 | 0x00000002 | 0x00000004 | 0x00000010 | 0x00002000 | 0x10000000

#: The interrupts among :data:`TRAFFIC_IRQS` that a host stop with nothing in
#: progress leaves pending: IRQ_STATUS read 0x09605002 after 300 of 300 such
#: stops on the bench kit (#299). Anything more - 0x09607003 after a stop
#: part-way through a reception (#99) - and the line is checked as well.
CLEAN_STOP_IRQS = 0x09605002 & TRAFFIC_IRQS


class TrafficMixin:
    """Transmit, receive and capture. See the module docstring."""

    _traffic_ready = False
    _receive_ready = False
    #: The frames reported while the board was stopping, after the caller of
    #: the last batch stream had what it wanted (#293). Logged, not yielded;
    #: ``dut_frame(since_last=True)`` offers them first, but only while no
    #: command has been sent to the board since: see :meth:`_take_set_aside`.
    #: Replaced, never changed in place, so the class's empty list is never
    #: shared.
    _set_aside: List[Packet] = []
    #: The session's command count when :attr:`_set_aside` was filled.
    _set_aside_at = -1
    #: Whether ``S2LPGetNBytesReportAll`` is on in the firmware. It stays on
    #: until the board's MCU resets, so it is sent once (#299).
    _report_all_on = False
    #: The session's command count straight after the host's own,
    #: acknowledged stop of a batch receive; -1 when there is none (#299).
    _own_stop_at = -1

    def prepare_traffic(self, gpio: int = IRQ_GPIO) -> None:
        """Route the radio's interrupt to the board, so traffic can complete.

        ST's send and receive commands wait for an interrupt from the radio,
        and out of reset nothing routes one to the board. This puts the radio's
        nIRQ on *gpio*, enables the board's interrupt input on that line, and
        unmasks the interrupts the firmware waits for - then reads the board's
        pin, which must be high: nIRQ is active low, and a line that reads low
        here is not connected, or is already asserted, and would never deliver
        the edge the firmware waits for. It writes the GPIO and IRQ_MASK
        registers, so it runs on the first send or receive, not on
        connecting, and again on the first one after the registers are put
        back at their defaults, which undo it (#179).

        :raises InstrumentError: if the line does not read high at the board.
        """
        self._session.execute("S2LPGpioInit", int(gpio), GPIO_OUTPUT_LOW_POWER, GPIO_NIRQ)
        self._session.execute("S2LPIrq", TRAFFIC_IRQS, 1)
        self._session.execute("S2LPIrqGetStatus")          # reading clears it
        self._session.execute("S2MGpioIrqConfiguration", int(gpio), 1)
        self._check_interrupt_line(gpio, "after routing")
        self._traffic_ready = True

    def clear_interrupt(self, gpio: int = IRQ_GPIO) -> None:
        """Clear the radio's pending interrupts, and confirm its line is high again.

        Stopping a receive part-way leaves interrupts pending in IRQ_STATUS,
        and while they are pending nIRQ stays asserted. The next send or
        receive then waits for an edge that never comes, and hears nothing
        (seen on the kit, #99: IRQ_STATUS ``09607003`` after a stop). Reading
        IRQ_STATUS clears it. Done before every send and receive after the
        first; the first is covered by :meth:`prepare_traffic`.

        :raises InstrumentError: if the line still reads low.
        """
        self._session.execute("S2LPIrqGetStatus")          # reading clears it
        self._check_interrupt_line(gpio, "after clearing IRQ_STATUS")

    def _check_interrupt_line(self, gpio: int, when: str) -> None:
        """Raise unless the board reads the radio's nIRQ line high."""
        level = self._session.execute("S2MGpioGetValue", int(gpio)).hex_number("value")
        if level != 1:
            raise InstrumentError(
                "the radio's interrupt line (GPIO%d) reads %d at the board %s; "
                "it should idle high. Traffic would wait forever for an "
                "interrupt that cannot arrive." % (gpio, level, when)
            )

    def _check_tx_source(self) -> None:
        """Refuse to send while the radio's TX source is not its FIFO."""
        source = self.read_field("PCKTCTRL1", "TXSOURCE")
        if source != TX_SOURCE_FIFO:
            raise ConfigurationError(
                "PCKTCTRL1.TXSOURCE is %d, not 0 (the FIFO). 3 is a PN9 test "
                "pattern and the radio's power-on value: it would transmit that "
                "indefinitely and never send the payload. Set up the packet "
                "handler first (configure_packets, or a register file)." % source
            )

    def _forget_traffic_setup(self) -> None:
        """Mark the interrupt routing and the receive setup as gone.

        Called by whatever puts the radio's registers back at their defaults
        (:meth:`restore_defaults`, :meth:`power_cycle`). The defaults undo
        everything :meth:`prepare_traffic` and :meth:`prepare_receive` wrote:
        GPIO3_CONF goes back to 0xA2, a digital output driving GND, so the
        line reads 0 whatever IRQ_STATUS holds; IRQ_MASK goes back to 0; and
        TIMERS5 back to 1, a finite RX timer. Without this, the next send or
        receive trusts a routing that is no longer there and is refused (#179).
        The packet length is forgotten too: PCKTLEN goes back with the rest,
        and a send that trusted the old length would leave the radio waiting
        in TX for bytes that never come.
        """
        self._traffic_ready = False
        self._receive_ready = False
        self._payload_length = 0

    def _ready_for_traffic(self) -> None:
        if not self._traffic_ready:
            self.prepare_traffic()
        else:
            self.clear_interrupt()

    def prepare_receive(self) -> None:
        """Set up receiving the way ST's S2-LP DK GUI does before it listens.

        Read from the kit while the GUI was receiving (#87): it makes the RX
        timeout infinite (``S2LPTimerSetRxTimeoutUs 0``, which ST's firmware
        implements as ``SET_INFINITE_RX_TIMEOUT``) and turns the low-power
        receive off (``S2LPGetBatchLP 0``). Out of reset TIMERS5 is 1, a finite
        RX timer. Done on the first receive, and again on the first one after
        the registers are put back at their defaults (#179).
        """
        self._ready_for_traffic()
        self._session.execute("S2LPTimerSetRxTimeoutUs", 0)
        self._session.execute("S2LPGetBatchLP", 0)
        self._receive_ready = True

    def _ready_for_receive(self) -> None:
        """Make the radio ready to receive, as quickly as is safe.

        Straight after the host's own acknowledged stop of a batch stream,
        with no command sent since, IRQ_STATUS is read, which clears the
        interrupts the stop left pending (#99), and the interrupt line is
        checked only if more is pending than a clean stop leaves
        (:data:`CLEAN_STOP_IRQS`). The line is checked on every other path.
        On the bench kit the line read high after 300 of 300 clean stops, and
        the check cost about 7 ms of the time the radio is deaf between two
        receives (#299).
        """
        if not self._receive_ready:
            self.prepare_receive()
        elif self._session.commands_sent == self._own_stop_at:
            pending = self._session.execute("S2LPIrqGetStatus").hex_number("value")
            if pending & TRAFFIC_IRQS & ~CLEAN_STOP_IRQS:
                self._check_interrupt_line(IRQ_GPIO, "after clearing IRQ_STATUS")
        else:
            self.clear_interrupt()
        self._own_stop_at = -1

    def _forget_firmware_state(self) -> None:
        """Forget what the board's firmware was left doing, on connecting.

        Its MCU may have reset since the last connection, which turns
        ReportAll off and ends any receive the host stopped (#299).
        """
        self._report_all_on = False
        self._own_stop_at = -1

    def _turn_report_all_on(self) -> None:
        """Have the board re-arm before printing each report, once per connection.

        The firmware keeps the setting until its MCU resets. On the NUCLEO
        kit the serial port belongs to the ST-LINK, so a reset of the target
        MCU alone (its reset button, a brown-out, a watchdog) does not close
        the port: the driver does not see it, and until the next connection
        it does not send ReportAll again. A caller that sends
        ``S2LPGetNBytesReportAll 0`` through :attr:`session` is not seen
        either (#299).
        """
        if not self._report_all_on:
            self._session.execute("S2LPGetNBytesReportAll", 1)
            self._report_all_on = True

    def transmit(self, data: Union[bytes, str], note: str = "",
                 timeout: Optional[float] = None) -> Packet:
        """Send one packet, and record it.

        The packet handler's length is set to the payload's first, if it
        differs: the radio sends exactly that many bytes, and given fewer it
        waits in TX for the rest. The firmware acknowledges after the radio has
        finished sending; the acknowledgement carries no timer, so the packet
        has a host time only.

        On the ETB kit firmware (line protocol 2, #463) the board sends it
        with ``tx``: the firmware sets the length itself and polls the radio
        for the packet sent, so the interrupt routing is not touched. Kit
        firmware V1.00 (protocol 1) has no transmit, and it is refused naming
        the firmware.

        :raises ConfigurationError: if the radio's TX source is not its FIFO.
        :raises InstrumentError: if the radio never reports the packet sent.
            The send is stopped and the radio taken out of TX first, so the
            board is usable afterwards.
        """
        payload = self._payload(data)
        if isinstance(self._session, KitSession):
            return self._transmit_kit(self._session, payload, note, timeout)
        self._ready_for_traffic()
        self._check_tx_source()
        if len(payload) != self._payload_length:
            self.set_payload_length(len(payload))
        self._session.send("S2LPSendNBytes", payload)
        try:
            self._session.read_reply(
                timeout=timeout if timeout is not None else self._session.timeout,
                command="S2LPSendNBytes", expect="S2LPSendNBytes")
        except TransportTimeoutError:
            self._session.stop()
            self.strobe(Strobe.ABORT)
            self.strobe(Strobe.FLUSH_TX_FIFO)
            raise InstrumentError(
                "the radio did not report the packet sent. The send was "
                "stopped and the radio aborted. Check that nothing has "
                "re-routed its interrupt (prepare_traffic)."
            ) from None
        return self._record(Packet(direction="tx", data=payload, note=note))

    @staticmethod
    def _payload(data: Union[bytes, str]) -> bytes:
        """A payload the firmware's command can carry, or a clear refusal."""
        payload = data.encode("utf-8") if isinstance(data, str) else bytes(data)
        if not payload:
            raise ConfigurationError("there is no such thing as an empty transmission")
        if len(payload) > MAX_PAYLOAD:
            raise ConfigurationError(
                "%d bytes is more than the firmware's command carries (%d). "
                "Send it in parts." % (len(payload), MAX_PAYLOAD)
            )
        return payload

    def transmit_batch(
        self, data: Union[bytes, str], count: int, interval_ms: int = 100
    ) -> List[Packet]:
        """Send the same packet *count* times, *interval_ms* apart.

        The timing is the board's, not the host's: the loop runs in the firmware,
        so the interval is not at the mercy of the USB link. The firmware
        acknowledges each packet as it goes and the batch at the end, so each
        packet is recorded when its own acknowledgement arrives.

        ST's firmware only: the ETB kit firmware sends single packets
        (:meth:`transmit`), and a batch is refused naming it.
        """
        if isinstance(self._session, KitSession):
            self._session.send("S2LPSendNBytesBatch")     # refused, naming the firmware
        payload = self._payload(data)
        self._ready_for_traffic()
        self._check_tx_source()
        if len(payload) != self._payload_length:
            self.set_payload_length(len(payload))
        self._session.send("S2LPSendNBytesBatch", int(interval_ms), int(count), payload)
        timeout = max(self._session.timeout, interval_ms / 1000.0 + 5.0)
        sent: List[Packet] = []
        while True:
            reply = self._session.read_reply(timeout=timeout, command="S2LPSendNBytesBatch")
            if reply.command == "S2LPSendNBytes":
                sent.append(self._record(Packet(
                    direction="tx", data=payload,
                    note="batch %d of %d" % (len(sent) + 1, count))))
            elif reply.command in ("S2LPSendNBytesBatch", STOP_ACK):
                return sent

    def receive(
        self, length: Optional[int] = None, timeout: Optional[float] = None
    ) -> Optional[Packet]:
        """Arm the radio and wait for one packet of *length* bytes.

        ST's firmware has no time limit of its own, so when *timeout* runs out
        the receive is stopped on the board; otherwise the board would still be
        listening and the next command would be lost.

        :returns: The packet, or ``None`` if none arrived or the firmware
            rejected it (a rejection is still logged). ``None`` means nothing
            was heard *while listening*, not that the air was quiet.
        """
        wanted = int(length or self._payload_length or self.payload_length)
        self._ready_for_receive()
        self._session.send("S2LPGetNBytes", wanted)
        try:
            reply = self._session.read_reply(
                timeout=timeout if timeout is not None else self._session.timeout,
                command="S2LPGetNBytes",
            )
        except TransportTimeoutError:
            replies = self._session.stop()
            reply = next((r for r in replies if r.command == "S2LPGetNBytes"), None)
            if reply is None:
                return None
        packet = packet_from_reply(reply, self._clock)
        if packet is None:
            return None
        self._record(packet)
        return packet if packet.ok else None

    #: How :meth:`stream` can receive.
    STREAM_MODES = ("batch", "polled")

    def stream(  # pylint: disable=too-many-arguments
        self,
        decoder: Optional[Callable[[bytes], Dict[str, Any]]] = None,
        *,
        count: Optional[int] = None,
        timeout: Optional[float] = None,
        until: Optional[Callable[[], bool]] = None,
        mode: str = "batch",
        registers: Optional[Sequence[str]] = None,
    ) -> Iterator[Packet]:
        """Receive frames for as long as asked, and yield each as it arrives.

        Each frame is decoded with *decoder* when one is given, written to the
        packet log, and then yielded. A rejected reception (CRC, filter) is
        yielded too, with its error code; a payload the decoder cannot read is
        yielded with ``decode_error`` set and its raw bytes intact. However the
        stream ends - count, time, *until*, or the caller simply stopping
        iterating - the board is stopped.

        :param mode: How to receive.

            * ``"batch"`` (the default) - start ST's receive loop once
              (``S2LPGetNBytesBatch``), as ST's own GUI does, with
              ``S2LPGetNBytesReportAll`` on so the board re-arms the radio
              before printing each report. No host round trip falls in a gap,
              so close repeats are caught. Each frame carries the firmware's
              fields: RSSI, AGC word, CRC, addresses, sequence number, length.
              Registers cannot be read per frame while the loop runs.
            * ``"polled"`` - one ``S2LPGetNBytes`` per frame, then *registers*
              read straight after it (by default AFC correction, PQI, SQI with
              carrier sense, and RSSI, which the firmware does not report). The
              radio is deaf for the register read and a command round trip
              after every frame: on the bench, gaps under about 105 ms were
              missed.
        :param registers: Polled mode only: the registers to read after each
            frame. On the ETB kit firmware (#84) both modes are the same: the
            board re-arms the radio inside its interrupt and reads up to 8
            registers after each frame (by default as polled mode does), so
            registers may be asked for in either.
        :param count: Stop after this many receptions.
        :param timeout: Stop after this many seconds.
        :param until: Stop when this returns true; it is checked while waiting,
            so a stream can be ended from another thread.
        :raises ConfigurationError: for an unknown mode, or registers asked
            for in batch mode.
        """
        if mode not in self.STREAM_MODES:
            raise ConfigurationError(
                "%r is not a stream mode; they are %s" % (mode, ", ".join(self.STREAM_MODES)))
        if isinstance(self._session, KitSession):
            names = list(FRAME_REGISTERS if registers is None else registers)
            if len(names) > KIT_MAX_REGISTERS:
                raise ConfigurationError(
                    "the kit firmware reads at most %d registers per frame, not %d"
                    % (KIT_MAX_REGISTERS, len(names)))
            self._set_aside = []
            return self._stream_kit(self._session, decoder, count, timeout, until,
                                    [reg.lookup(name) for name in names])
        if mode == "batch" and registers:
            raise ConfigurationError(
                "registers cannot be read per frame while ST's receive loop runs; "
                "use mode=\"polled\" for them, at the cost of missing close frames")
        self._ready_for_receive()
        self._set_aside = []
        if mode == "batch":
            return self._stream_batch(decoder, count, timeout, until)
        return self._stream_polled(decoder, count, timeout, until,
                                   FRAME_REGISTERS if registers is None else registers)

    @staticmethod
    def _remaining(started: float, timeout: Optional[float]) -> Optional[float]:
        return None if timeout is None else timeout - (time.monotonic() - started)

    def _stream_batch(self, decoder, count, timeout, until) -> Iterator[Packet]:
        """ST's receive loop, reports read as they arrive."""
        started = time.monotonic()
        self._turn_report_all_on()
        self._session.send("S2LPGetNBytesBatch", 0, int(count) if count else BATCH_FOREVER)
        running = True
        received = 0
        try:
            while True:
                reply = self._next_batch_reply(started, timeout, until)
                if reply is None:
                    break                           # time is up, or until() said so
                if reply.command == "S2LPGetNBytesBatch":
                    running = False                 # the board ended the loop
                    return
                packet = self._frame_from(reply, decoder)
                if packet is None:
                    continue
                received += 1
                if count and received >= count:
                    running = not self._read_loop_end()
                yield self._record(packet)
                if not running:
                    return
            # Ended by the host: stop the board, and yield what arrived meanwhile.
            running = False
            leftover = self._stop_and_collect(decoder)
            stopped_at = self._session.commands_sent
            try:
                while leftover:
                    yield self._record(leftover.pop(0))
            finally:
                # The caller may stop at any one of them: the rest are set
                # aside, not lost (#293). They date from the stop, so a
                # command the caller sent while taking the others voids them.
                self._put_aside(leftover, stopped_at)
        finally:
            if running:
                # The caller stopped iterating. Stop the board; anything that
                # arrived meanwhile still goes to the packet log, and is set
                # aside for dut_frame(since_last=True) (#293).
                leftover = self._stop_and_collect(decoder)
                self._put_aside(leftover, self._session.commands_sent)

    def _put_aside(self, packets: List[Packet], stopped_at: int) -> None:
        """Log *packets*, which the caller did not take, and set them aside.

        *stopped_at* is the session's command count when the board stopped.
        """
        for packet in packets:
            self._record(packet)
        self._set_aside = list(packets)
        self._set_aside_at = stopped_at

    def _take_set_aside(self) -> List[Packet]:
        """The frames set aside, if no command has gone to the board since; and empty it.

        Any command - a send, a receive, a register write, a reset, the
        identification on reconnecting - means the frames were heard before
        something the caller did, so they are no longer the frames after the
        last one returned.
        """
        fresh = self._session.commands_sent == self._set_aside_at
        set_aside, self._set_aside = (self._set_aside if fresh else []), []
        return set_aside

    def _next_batch_reply(self, started: float, timeout: Optional[float],
                          until: Optional[Callable[[], bool]]):
        """The loop's next reply, or ``None`` when the host should end it."""
        remaining = self._remaining(started, timeout)
        if (remaining is not None and remaining <= 0) or (until is not None and until()):
            return None
        try:
            return self._session.read_reply(
                timeout=remaining if remaining is not None else FOREVER_S,
                command="S2LPGetNBytesBatch", cancel=until)
        except TransportTimeoutError:
            return None

    def _read_loop_end(self) -> bool:
        """Read the loop's closing reply after its last counted frame.

        Read before that frame is handed over, so a caller that stops there
        leaves nothing running and nothing unread.
        """
        try:
            self._session.read_reply(timeout=2.0, expect="S2LPGetNBytesBatch",
                                     command="S2LPGetNBytesBatch")
            return True
        except TransportTimeoutError:
            return False

    def _frame_from(self, reply, decoder) -> Optional[Packet]:
        packet = packet_from_reply(reply, self._clock)
        if packet is not None:
            self._annotate(packet, [], decoder)
        return packet

    def _stop_and_collect(self, decoder) -> List[Packet]:
        """Stop the board, and turn the reports that came with the stop into frames."""
        frames = [self._frame_from(reply, decoder) for reply in self._session.stop()]
        if self._session.last_stop_acknowledged:
            self._own_stop_at = self._session.commands_sent
        return [packet for packet in frames if packet is not None]

    def _stream_polled(self, decoder, count, timeout, until, registers) -> Iterator[Packet]:
        """One receive per frame, with registers read after each.

        When PQI is among the registers and the radio's PQI check is off, the
        check is switched on for the stream and QI put back afterwards: with it
        off PQI reads 0, which would look like a result.
        """
        addresses = sorted(reg.lookup(name).address for name in registers)
        restore_qi = self._enable_pqi() if reg.lookup(PQI_REGISTER).address in addresses else None
        started = time.monotonic()
        received = 0
        try:
            while count is None or received < count:
                remaining = self._remaining(started, timeout)
                if (remaining is not None and remaining <= 0) or (until is not None and until()):
                    return
                self._session.send("S2LPGetNBytes", ANY_LENGTH)
                try:
                    reply = self._session.read_reply(
                        timeout=remaining if remaining is not None else FOREVER_S,
                        command="S2LPGetNBytes", cancel=until)
                except TransportTimeoutError:
                    replies = self._session.stop()
                    reply = next((r for r in replies if r.command == "S2LPGetNBytes"), None)
                    if reply is None:
                        return
                packet = packet_from_reply(reply, self._clock)
                if packet is None:
                    continue
                received += 1
                self._annotate(packet, addresses, decoder)
                yield self._record(packet)
        finally:
            if restore_qi is not None:
                self.write_register("QI", restore_qi)

    def _enable_pqi(self) -> Optional[int]:
        """Switch the PQI check on if it is off; return QI to restore, or None."""
        qi = self.read_register("QI")
        if reg.lookup("QI").field("PQI_TH").extract(qi):
            return None
        self.write_field("QI", "PQI_TH", PQI_THRESHOLD)
        return qi

    def measure_preamble(
        self,
        source: Optional[str] = None,
        count: Optional[int] = None,
        timeout: float = 120.0,
        decoder: DecoderChoice = None,
    ) -> Dict[str, PreambleMeasurement]:
        """Measure transmitters' preamble lengths from PQI, per source.

        Receives in polled mode - PQI is read after each frame - with the PQI
        check on. Frames are attributed by the decoder's ``sensor_id``.

        :param source: Only count frames from this source, e.g. ``"5C1712"``.
        :param count: Stop after this many frames from *source* (or from anyone).
        :param decoder: A decoder a loaded plugin provides, by name, e.g.
            ``"kepler"``; or None for the only one loaded.
        :returns: Source to its :class:`~.preamble.PreambleMeasurement`.
        """
        results: Dict[str, PreambleMeasurement] = {}
        frames = 0
        for packet in self.stream(decoder=_decoder(decoder), timeout=timeout, mode="polled",
                                  registers=(PQI_REGISTER, "LINK_QUALIF1", "RSSI_LEVEL")):
            if not packet.ok:
                continue
            who = str((packet.decoded or {}).get("sensor_id", "unknown"))
            if source is not None and who != source:
                continue
            results.setdefault(who, PreambleMeasurement(who)).pqi.append(packet.extra["pqi"])
            frames += 1
            if count is not None and frames >= count:
                break
        return results

    def dut_samples(  # pylint: disable=too-many-arguments,too-many-positional-arguments,too-many-locals
        self,
        field: str,
        source: Optional[str] = None,
        frame_type: Optional[str] = None,
        count: int = 5,
        timeout: float = 60.0,
        scale: float = 1.0,
        unit: str = "",
        decoder: DecoderChoice = None,
        where: Optional[Dict[str, Any]] = None,
    ) -> SampleSet:
        """Take *field* from the next *count* frames *source* sends.

        The frames are decoded by *decoder*, a decoder a loaded plugin
        provides, by name (#238); or by the only one loaded, if None. *field*
        is a key of the decoded frame, or a field name the plugin defines.

        A sensor may send each frame several times; each reading here is one
        transmission, not one copy of it. The copies are told apart by the
        repeat number the decoder gives as ``frame["repeat"]``. On Kepler it is
        read from wherever the frame type keeps it (byte 8, or byte 9 behind
        TWF's and CONFIG's permute control byte). A copy starts a new
        transmission when its repeat number is not higher than the last one's.
        The bytes cannot be compared instead: on V11.00.0000 and V11.01.0000,
        ALIVE_STATUS's "SI updated"
        bit is set in the first copy only, so the copies of one ALIVE differ
        (#95). Kepler TX-1049 (V11.02.0000) sends the same bit in every copy
        (#252), but the older firmware is still in use. One case is counted as
        one transmission when it was two: only an early copy of one heard, then
        only later copies of the next.

        :param field: A key of the decoded frame, e.g. ``temperature_c``, or a
            dotted path into it, e.g. ``status.phase`` (#243).
        :param source: Only frames from this sensor, e.g. ``"5C1712"``.
        :param frame_type: Only frames of this type, e.g. ``"ALIVE"``.
        :param where: Only frames whose decode has these values, each named
            by a dotted path: ``{mux: 3}``, ``{status.phase: [1, 2]}`` (a list
            is any of them). Text matches ignoring case (#243).
        :param decoder: The decoder, by name, e.g. ``"kepler"``.
        :param timeout: Seconds to wait for all *count*. Fewer is returned
            rather than raised, with ``count`` saying how many came.
        :param scale: Multiplies each value.
        :raises MeasurementError: if a matching frame has no *field*, which is
            a specification naming the wrong field rather than a result.

        Each reading's time on the host's monotonic clock is kept in the
        set's ``instants`` (#243).

        Traces to: S2LP-FR-072, S2LP-FR-088, CORE-FR-067.
        """
        key = plugins.REGISTRY.field(field)
        where = fr.check_where(where)
        samples = SampleSet(name=field, unit=unit, requested=int(count))
        started = time.monotonic()
        last_repeat: Optional[int] = None
        for packet in self.stream(decoder=_decoder(decoder), timeout=timeout,
                                  until=lambda: samples.count >= samples.requested):
            decoded = packet.decoded or {}
            if not packet.ok or not decoded:
                continue
            if source is not None and str(decoded.get("sensor_id")) != source:
                continue
            if frame_type is not None and decoded.get("type") != frame_type:
                continue
            if not fr.matches(decoded, where):
                continue
            repeat = (decoded.get("frame") or {}).get("repeat")
            same = repeat is not None and last_repeat is not None and repeat > last_repeat
            last_repeat = repeat
            if same:
                continue
            value = fr.field_value(decoded, key)
            if value is fr.MISSING:
                raise MeasurementError(
                    "a %s frame from %s has no field %r; it has %s"
                    % (decoded.get("type"), decoded.get("sensor_id"), key,
                       ", ".join(sorted(decoded))))
            samples.add(float(value) * float(scale),
                        source=bytes(packet.data).hex(" ").upper(),
                        at=time.monotonic() - started, when=packet.monotonic_s)
            if samples.complete:
                break
        return samples

    def dut_frame(  # pylint: disable=too-many-arguments,too-many-positional-arguments
        self,
        frame_type: str,
        source: Optional[str] = None,
        timeout: float = 60.0,
        decoder: DecoderChoice = None,
        since_last: bool = False,
        where: Optional[Dict[str, Any]] = None,
    ) -> Dict[str, Any]:
        """The decode of the next *frame_type* frame *source* sends, whole.

        Decoded by *decoder*, as for :meth:`dut_samples` (#238).

        For a frame whose fields are compared with each other or with text -
        a VERSION frame's version string and SHA against ``RD VERSION`` and
        ``RD SHA`` (#102) - where :meth:`dut_samples`, which takes one
        number from each of several frames, does not fit. The first copy heard
        is returned; the copies of one transmission carry the same fields.

        Each call starts its own receive and stops it on return, and frames
        that arrive while the board stops are logged but not returned: the
        next call starts after them. A frame close behind the one returned -
        the next copy of the same packet, 31 to 229 ms later on 5C1712 - is
        among them only if it arrives during the stop, which takes about 4 ms
        (#293). *since_last* asks for those frames too.

        :param frame_type: The type, e.g. ``"VERSION"``.
        :param source: Only frames from this sensor, e.g. ``"5C1712"``.
        :param where: Only a frame whose decode has these values, as for
            :meth:`dut_samples`: ``{mux: 3}`` picks CONFIG multiplex 3 (#243).
        :param since_last: Look first at the frames that arrived while the
            last receive was being stopped, after its caller had what it
            wanted, so that consecutive calls get consecutive frames. They
            are offered only if no command has gone to the S2-LP board since.
            Only frames that arrive while the board stops are kept: a frame
            that arrives after the stop and before this call's receive starts
            is still missed. On the bench kit that gap was 11 to 12 ms for
            back-to-back calls (#299, 2026-10-27; 26 to 27 ms before); anything the caller
            does between two calls adds to it. Leave it off when the frame
            must be sent after this call, such as one answering a command
            sent to the sensor since the last call: a frame set aside was
            sent before it.
        :returns: The decoded fields, plus ``raw``: the payload in hex, and
            ``monotonic_s``: when the host read it, on the clock the BLE
            dongle's ``link_times`` use, for a ``compute`` step to time the
            frame from a link event (#243).
        :raises MeasurementError: if no such frame arrives within *timeout*.

        Traces to: S2LP-FR-073, S2LP-FR-085, S2LP-FR-088, CORE-FR-067.
        """
        decoder = _decoder(decoder)
        where = fr.check_where(where)
        set_aside = self._take_set_aside()
        if since_last:
            for index, packet in enumerate(set_aside):
                self._annotate(packet, [], decoder)
                if self._is_frame(packet, frame_type, source, where):
                    self._set_aside = set_aside[index + 1:]
                    self._set_aside_at = self._session.commands_sent
                    return self._whole_frame(packet)
        for packet in self.stream(decoder=decoder, timeout=timeout):
            if self._is_frame(packet, frame_type, source, where):
                return self._whole_frame(packet)
        missed = "" if since_last else self._set_aside_note(set_aside, decoder, frame_type,
                                                             source, where)
        raise MeasurementError(
            "no %s frame%s%s in %g s%s"
            % (frame_type, "" if source is None else " from %s" % source,
               "" if not where else " with %s" % ", ".join(
                   "%s %s" % (path, value) for path, value in sorted(where.items())),
               timeout, missed))

    @staticmethod
    def _is_frame(packet: Packet, frame_type: str, source: Optional[str],
                  where: Optional[Dict[str, Any]] = None) -> bool:
        """Whether *packet* is a *frame_type* frame from *source* (any, if None) with *where*."""
        decoded = packet.decoded or {}
        if not packet.ok or decoded.get("type") != frame_type:
            return False
        if source is not None and str(decoded.get("sensor_id")) != source:
            return False
        return fr.matches(decoded, where)

    @staticmethod
    def _whole_frame(packet: Packet) -> Dict[str, Any]:
        frame = dict(packet.decoded or {})
        frame["raw"] = bytes(packet.data).hex(" ").upper()
        frame["monotonic_s"] = packet.monotonic_s
        return frame

    def _set_aside_note(  # pylint: disable=too-many-arguments,too-many-positional-arguments
            self, set_aside: List[Packet], decoder, frame_type: str,
            source: Optional[str], where: Optional[Dict[str, Any]] = None) -> str:
        """Why a frame may have been missed: matching frames that were set aside."""
        matching = 0
        for packet in set_aside:
            self._annotate(packet, [], decoder)
            matching += self._is_frame(packet, frame_type, source, where)
        if not matching:
            return ""
        one = matching == 1
        return ("; %d such frame%s arrived while the last receive was stopping, and "
                "%s logged but not offered: since_last takes %s"
                % (matching, "" if one else "s", "was" if one else "were",
                   "it" if one else "them"))

    def check_preamble(  # pylint: disable=too-many-arguments,too-many-positional-arguments
            self, expected_pairs: int, source: str, count: Optional[int] = None,
            timeout: float = 120.0, tolerance_pairs: int = 2,
            decoder: DecoderChoice = None) -> Dict[str, Any]:
        """Measure *source*'s preamble and compare it with *expected_pairs*.

        :param decoder: As for :meth:`measure_preamble`.
        :returns: The check as a dictionary: ``verdict`` (pass, fail or
            unmeasurable), ``passed``, ``max_pqi``, ``expected_pqi``,
            ``preamble_bits`` and the reason.
        """
        measured = self.measure_preamble(source=source, count=count, timeout=timeout,
                                         decoder=decoder)
        measurement = measured.get(source, PreambleMeasurement(source))
        return check_preamble(measurement, expected_pairs, tolerance_pairs).as_dict()

    def kepler_samples(self, field: str, **kwargs: Any) -> SampleSet:
        """:meth:`dut_samples` with the ``kepler`` decoder.

        Kept for one release so existing Kepler specifications keep running
        (#238); write ``s2lp.dut_samples`` with ``decoder: kepler`` instead.
        With no ``kepler`` plugin loaded, the checkout's is loaded, with a
        warning (:func:`~benchtools.core.plugins.ensure_legacy_kepler`).
        """
        plugins.ensure_legacy_kepler("s2lp.kepler_samples")
        kwargs.setdefault("decoder", "kepler")
        return self.dut_samples(field, **kwargs)

    def kepler_frame(self, frame_type: str, **kwargs: Any) -> Dict[str, Any]:
        """:meth:`dut_frame` with the ``kepler`` decoder.

        Kept for one release, as :meth:`kepler_samples` is.
        """
        plugins.ensure_legacy_kepler("s2lp.kepler_frame")
        kwargs.setdefault("decoder", "kepler")
        return self.dut_frame(frame_type, **kwargs)

    def _annotate(self, packet: Packet, addresses: List[int],
                  decoder: Optional[Callable[[bytes], Dict[str, Any]]]) -> None:
        """Add the registers read after *packet*, and its decode."""
        if addresses:
            start = addresses[0]
            values = self.read_registers(start, addresses[-1] - start + 1)
            for address in addresses:
                packet.registers[reg.BY_ADDRESS[address].name] = values[address - start]
            self._interpret_registers(packet)
        if decoder is not None and packet.ok:
            try:
                packet.decoded = decoder(packet.data)
            except Exception as exc:  # pylint: disable=broad-except
                packet.decode_error = str(exc) or type(exc).__name__
            else:
                packet.decoder = plugins.REGISTRY.decoder_name(decoder)

    @staticmethod
    def _interpret_registers(packet: Packet) -> None:
        """RSSI, PQI, SQI, carrier sense and AFC from the registers read after *packet*."""
        regs = packet.registers
        if "RSSI_LEVEL" in regs:
            packet.rssi_dbm = rssi_dbm_from_register(regs["RSSI_LEVEL"])
        if "LINK_QUALIF2" in regs:
            packet.extra["pqi"] = regs["LINK_QUALIF2"]
        if "LINK_QUALIF1" in regs:
            packet.extra["sqi"] = regs["LINK_QUALIF1"] & 0x7F
            packet.extra["carrier_sense"] = regs["LINK_QUALIF1"] >> 7
        if "AFC_CORR" in regs:
            value = regs["AFC_CORR"]
            packet.extra["afc_corr"] = value - 256 if value & 0x80 else value

    def capture(
        self,
        count: int = 10,
        timeout: float = 30.0,
        length: Optional[int] = None,
        continuous: bool = True,
        attempts: Optional[int] = None,
    ) -> Capture:
        """Receive up to *count* packets, and record every one.

        :param continuous: Let ST's batch loop re-arm the radio, with
            ``S2LPGetNBytesReportAll`` on so it re-arms *before* printing each
            report rather than after. Gaps remain (see
            :attr:`Capture.is_continuous`), but no USB round trip is in them.
            With ``continuous=False`` the host re-arms between packets.
        :param attempts: Polled capture only: how many times to arm the radio
            before giving up.
        """
        wanted = int(length or self._payload_length or self.payload_length)
        started = time.monotonic()
        capture = Capture(requested=int(count), rearm="firmware" if continuous else "host")
        if continuous:
            self._capture_batch(capture, started, timeout)
        else:
            self._capture_polled(capture, started, timeout, wanted, attempts)
        capture.duration_s = time.monotonic() - started
        return capture

    def _capture_batch(self, capture: Capture, started: float, timeout: float) -> None:
        """Let ST's batch loop receive, and read its reports as they come."""
        self._ready_for_receive()
        self._turn_report_all_on()
        self._session.send("S2LPGetNBytesBatch", 0, capture.requested)
        finished = False
        receptions = 0
        while not finished and time.monotonic() - started < timeout:
            try:
                replies = [self._session.read_reply(
                    timeout=max(0.01, timeout - (time.monotonic() - started)),
                    command="S2LPGetNBytesBatch")]
            except TransportTimeoutError:
                replies = self._session.stop()
                capture.stopped_early = True
                finished = True
            for reply in replies:
                if reply.command == "S2LPGetNBytesBatch":
                    finished = True
                    continue
                packet = packet_from_reply(reply, self._clock)
                if packet is None:
                    continue
                receptions += 1
                self._record(packet)
                (capture.packets if packet.ok else capture.rejected).append(packet)
        capture.gaps = max(0, receptions - 1)

    def _capture_polled(self, capture: Capture, started: float, timeout: float,
                        length: int, attempts: Optional[int]) -> None:
        """Arm the radio from the host once per packet."""
        count = capture.requested
        limit = int(attempts) if attempts else max(2 * count, count + 8)
        listens = 0
        while (capture.count < count and listens < limit
               and time.monotonic() - started < timeout):
            packet = self.receive(
                length=length,
                timeout=max(0.01, timeout - (time.monotonic() - started)))
            listens += 1
            if packet is not None:
                capture.packets.append(packet)
        # Every arm after the first is preceded by an interval in which the
        # radio was not listening. That is what a gap is.
        capture.gaps = max(0, listens - 1)
        capture.stopped_early = capture.count < count

    def stop(self) -> None:
        """End a capture or a batch transmission early."""
        self._session.stop()
