"""The host side of the ETB S2-LP kit firmware's line protocol (#84).

The kit can run either of two firmwares: ST's CLI firmware, which the rest of
this package drives, or the ETB kit firmware in ``firmware/s2lp_kit``. The
second exists because ST's re-arms the radio from the host, one frame at a time,
and is deaf for the round trip; the ETB firmware re-arms inside the radio's
interrupt, reads the registers the host asked for after each frame, and
numbers every record so a lost one shows as a gap.

:class:`~.s2lp.S2lpDevkit` asks which firmware the board runs when it connects
(:func:`probe`). ``id`` is the ETB firmware's identification; ST's command
interpreter answers it with ``no such command``, which costs nothing. On the
ETB firmware the driver then talks through :class:`KitSession` instead of
:class:`~.session.S2lpSession`: registers, strobes, shutdown, receiving and,
from line protocol 2, sending one packet work; ST's own commands (its radio
library calls, its batch transmit, the board EEPROM) are refused with a
message naming the firmware.

The protocol, one command per line, each answered by one line::

    id                      ok etb-s2lp-kit V1.01.0000 proto=2 silicon=c1
    rd <addr> <count>       ok <hex>
    wr <addr> <hex>         ok
    cmd <code>              ok <MC_STATE1><MC_STATE0>
    sdn <0|1>               ok
    tx <hex>                ok, once the radio reports the packet sent;
                            err tx timeout, err tx fifo error (protocol 2, #463)
    rx start [<addr>,...]   ok
    rx stop                 (records still queued, then)
                            ok frames=<n> rejects=<n> overflows=<n> deaf_max_us=<n>
    stat                    ok running=<0|1> ... queued=<n> uart_overruns=<n>

and, unasked, while receiving::

    f <seq> <time_us> <length> <registers hex or -> <payload hex>
    r <seq> <time_us> <irq status hex>

Traces to: S2LP-FR-098, S2LP-FR-099, S2LP-FR-100, S2LP-FR-101, S2LP-DD-KITHOST.
"""

from __future__ import annotations

import time
from collections import deque
from dataclasses import dataclass, field
from typing import Callable, Deque, Dict, List, Optional, Sequence, Tuple

from ...core.errors import InstrumentError, ProtocolError, TransportTimeoutError
from .constants import STOP_CHARACTER
from .registers import BY_ADDRESS
from .session import STOP_ACK, S2lpSession

__all__ = [
    "KIT_FIRMWARE_NAME",
    "KIT_PROTOCOL",
    "KIT_PROTOCOLS",
    "TX_PROTOCOL",
    "KitIdentity",
    "KitRecord",
    "KitRefusal",
    "KitSession",
    "SimulatedKitFirmware",
    "parse_identity",
    "parse_record",
    "probe",
]

#: The name the ETB kit firmware gives in its ``id`` answer.
KIT_FIRMWARE_NAME = "etb-s2lp-kit"

#: The newest line protocol version this driver speaks.
KIT_PROTOCOL = 2

#: Every line protocol version this driver speaks: 1 has no ``tx``.
KIT_PROTOCOLS = (1, 2)

#: The first line protocol version with ``tx`` (#463).
TX_PROTOCOL = 2

#: Seconds the firmware waits for the radio to report a packet sent before it
#: answers ``err tx timeout`` (``TX_TIMEOUT_US`` in ``src/tx.h``).
TX_TIMEOUT = 3.0

#: Seconds the host waits for ``tx``'s answer beyond :data:`TX_TIMEOUT`, for
#: the line and the USB link. The wait is never shorter than the two together,
#: whatever the caller asks, so the answer cannot be left for the next command.
TX_MARGIN = 1.0

#: Seconds :func:`probe` waits for an answer to ``id``. ST's firmware answers
#: ``no such command`` at once, so this is reached only by a board that says
#: nothing at all.
PROBE_TIMEOUT = 1.0

#: Seconds to wait for ``rx stop``: the firmware sends every queued record
#: first, up to 16 lines of about 300 characters at 115200 baud.
STOP_TIMEOUT = 5.0

#: Most registers the firmware reads after each frame.
MAX_REGISTERS = 8

#: Largest payload the firmware reports, in bytes.
MAX_PAYLOAD = 128

#: Longest command line the firmware accepts, without its line end.
LINE_MAX = 300

_ID_PREFIX = "ok " + KIT_FIRMWARE_NAME + " "


class KitRefusal(ProtocolError):
    """The kit firmware answered a command with ``err``.

    :param command: The command line it refused.
    :param reason: The firmware's text after ``err``, such as
        ``"tx timeout"`` or ``"shutdown"``: compare this, not the message.
    """

    def __init__(self, command: str, reason: str) -> None:
        super().__init__("the kit firmware refused %r: %s" % (command, reason))
        self.command = command
        self.reason = reason


@dataclass
class KitIdentity:
    """What the firmware's ``id`` answer says."""

    name: str
    version: str
    protocol: int
    silicon: int
    raw: str


@dataclass
class KitRecord:  # pylint: disable=too-many-instance-attributes
    """One record the firmware sent while receiving.

    :param kind: ``"f"`` for a frame received intact, ``"r"`` for a reception
        the radio discarded (CRC, a filter, a FIFO error).
    :param seq: The record's number since ``rx start``. Every record is
        numbered, sent or dropped, so a gap is a record the board lost.
    :param time_us: The board's microsecond timer when the radio's interrupt
        was taken, modulo 2^32.
    :param length: The payload length the radio reported.
    :param registers: The registers read after the frame, in the order asked.
    :param payload: The frame's payload.
    :param irq: A rejection's IRQ status.
    """

    kind: str
    seq: int
    time_us: int
    length: int = 0
    registers: bytes = b""
    payload: bytes = b""
    irq: int = 0
    raw: str = ""


def parse_identity(line: str) -> Optional[KitIdentity]:
    """The ETB firmware's ``id`` answer, or ``None`` if *line* is not one."""
    if not line.startswith(_ID_PREFIX):
        return None
    words = line.split()
    fields = dict(word.split("=", 1) for word in words[3:] if "=" in word)
    try:
        return KitIdentity(name=words[1], version=words[2] if len(words) > 2 else "",
                           protocol=int(fields.get("proto", "0")),
                           silicon=int(fields.get("silicon", "0"), 16), raw=line)
    except ValueError:
        return None


def _find_identity(line: str) -> Optional[KitIdentity]:
    """The ``id`` answer anywhere in *line*, after whatever came before it (#465)."""
    index = line.find(_ID_PREFIX)
    if index < 0:
        return None
    return parse_identity(line[index:])


def parse_record(line: str) -> Optional[KitRecord]:
    """A record line as a :class:`KitRecord`, or ``None`` if it is not one.

    A line that starts like a record but does not parse is not a record:
    ``None``, so the caller keeps it as an unclaimed line rather than guess.
    """
    words = line.split(" ")
    try:
        if words[0] == "f" and len(words) in (5, 6):
            payload = bytes.fromhex(words[5]) if len(words) == 6 else b""
            registers = b"" if words[4] == "-" else bytes.fromhex(words[4])
            return KitRecord(kind="f", seq=int(words[1]), time_us=int(words[2]),
                             length=int(words[3]), registers=registers,
                             payload=payload, raw=line)
        if words[0] == "r" and len(words) == 4:
            return KitRecord(kind="r", seq=int(words[1]), time_us=int(words[2]),
                             irq=int(words[3], 16), raw=line)
    except ValueError:
        return None
    return None


def probe(session: S2lpSession, timeout: float = PROBE_TIMEOUT) -> Optional[KitIdentity]:
    """Ask the board for the ETB firmware's ``id``; its identity, or ``None``.

    ``None`` means the board is not running the ETB firmware: ST's answers
    ``no such command``, and its prompt is read and dropped so the next
    command starts clean.

    Whatever the board sent before ``id`` is discarded first, a line cut short
    included, and the answer is looked for anywhere in a line: on the first
    connection after the kit firmware is flashed over ST's, the end of ST's
    start-up banner can still be in the USB serial buffer, and it arrived
    joined to the answer (``2-LP CLI test apok etb-s2lp-kit ...``, #465).
    ST's firmware never sends the ETB firmware's ``id`` answer, so finding it
    inside a line cannot take ST's firmware for the ETB one. ST's refusal is
    recognised anywhere in a line too, so a banner joined to it does not make
    the probe wait out *timeout*.

    Two states an earlier session can leave the board in are dealt with
    before the board is trusted to answer (#483):

    - **A partial command line**, sent with no line end. A line end is sent
      before ``id``, so ``id`` starts a line of its own. Both firmwares answer
      an empty line with nothing; a partial line is answered and drained.
    - **ST's receive or transmit loop, left running.** Inside it ST's firmware
      reads the port only for its stop character ``S`` and drops everything
      else, ``id`` included. Taken for silence, the board was once believed
      idle, and the ``S`` of the next command, ``SdkEvalRfboardIdentification``,
      stopped the loop, leaving ``dkEvalRfboardIdentification 0`` to be refused
      as ``no such command``. So when ``id`` gets no answer, the stop
      character is sent (:func:`_stop_a_loop_left_running`). The board is
      then taken for ST's firmware, as before: a board that is really silent
      fails at its first ST command with a timeout.
    """
    session.note("asking which firmware the board runs")
    session.drain()
    session.note("ending any partial command line the board holds")
    session.write_line("")
    session.drain()
    dropped = session.transport.discard_input()
    if dropped:
        session.note("discarded %d bytes the board sent before id" % dropped)
    session.write_line("id")
    deadline = time.monotonic() + float(timeout)
    answered = False
    while time.monotonic() < deadline:
        line = session.read_line()
        if line is None:
            continue
        identity = _find_identity(line)
        if identity is not None:
            if identity.raw != line:
                session.note("id answer found after %r" % line[:len(line) - len(identity.raw)])
            return identity
        if "no such command" in line.lower() or line.startswith("err"):
            answered = True
            break
    if not answered:
        _stop_a_loop_left_running(session, timeout)
    session.drain()
    return None


def _stop_a_loop_left_running(session: S2lpSession, timeout: float) -> None:
    """Send ST's stop character after ``id`` went unanswered, and say what came of it.

    Written to the transport directly, not through :meth:`S2lpSession.stop`,
    because the session may be a :class:`KitSession` from an earlier
    connection, which refuses ST's commands. ST's acknowledgement is
    ``{{(StopCmd)} API call...}``; anything else is kept in the log only. With
    no acknowledgement the ``S`` is left in ST's command line, so the line is
    ended and its ``no such command`` drained.
    """
    session.note("no answer to id: sending ST's stop character S, in case the board "
                 "was left inside ST's receive or transmit loop")
    session.transport.write(STOP_CHARACTER, append_terminator=False, keep_buffer=True)
    deadline = time.monotonic() + float(timeout)
    while time.monotonic() < deadline:
        line = session.read_line()
        if line is not None and "(" + STOP_ACK + ")" in line:
            session.note("ST's firmware acknowledged the stop: the board was inside "
                         "a loop an earlier session left running")
            return
    session.note("no acknowledgement of the stop: ending the line it was left in")
    session.write_line("")


class KitSession(S2lpSession):
    """Commands to the ETB kit firmware, its records, and the same raw log.

    A :class:`~.session.S2lpSession` for the logging, line reading and command
    count, with the ETB protocol in place of ST's. ST's commands are refused:
    :meth:`execute`, :meth:`send` and :meth:`read_reply` raise
    :class:`~benchtools.core.errors.InstrumentError` naming the firmware, so a
    method of the driver that needs ST's firmware says so rather than hang.

    Writes keep the transport's receive buffer: records arrive unasked while
    receiving, and a write that dropped them would lose frames.
    """

    def __init__(self, previous: S2lpSession, identity: KitIdentity) -> None:
        super().__init__(previous.transport, timeout=previous.timeout)
        self.identity = identity
        self.adopt_log(previous)
        self.commands_sent = previous.commands_sent
        #: Records read while waiting for an answer, oldest first.
        self.records: Deque[KitRecord] = deque()
        #: Whether ``rx start`` has been answered and ``rx stop`` not sent.
        self.receiving = False
        #: The counters ``rx stop`` last answered with.
        self.last_counters: Dict[str, int] = {}
        #: Set when a ``tx`` went unanswered: its answer may still come, so
        #: the next command first resynchronises on ``id`` (:meth:`_resync`).
        self.resync_needed = False

    # ------------------------------------------------------------------
    # ST's commands: refused
    # ------------------------------------------------------------------
    @property
    def can_transmit(self) -> bool:
        """Whether the firmware has ``tx``: line protocol 2 or later (#463)."""
        return self.identity.protocol >= TX_PROTOCOL

    def _provides(self) -> str:
        """What this firmware provides, for a refusal."""
        if self.can_transmit:
            return "registers, strobes, shutdown, receiving and single-packet transmit only"
        return ("registers, strobes, shutdown and receiving only; it cannot transmit "
                "(line protocol %d; transmit needs %d)" % (self.identity.protocol, TX_PROTOCOL))

    def _refuse(self, name: str) -> InstrumentError:
        return InstrumentError(
            "%s needs ST's CLI firmware; this kit runs %s %s, which provides %s"
            % (name or "that", self.identity.name, self.identity.version, self._provides()))

    def send(self, name: str, *arguments) -> str:
        raise self._refuse(name)

    def execute(self, name: str, *arguments, timeout: Optional[float] = None):
        raise self._refuse(name)

    def read_reply(self, timeout: Optional[float] = None, command: str = "", expect: str = "",
                   cancel: Optional[Callable[[], bool]] = None):
        raise self._refuse(command)

    # ------------------------------------------------------------------
    # The ETB protocol
    # ------------------------------------------------------------------
    def ask(self, line: str, timeout: Optional[float] = None) -> str:
        """Send one command line, and return its answer after ``ok``.

        Records that arrive first are kept in :attr:`records`.

        :raises ProtocolError: when the firmware answers ``err``.
        :raises TransportTimeoutError: when it does not answer in time.
        """
        if len(line) > LINE_MAX:
            raise ProtocolError("%r is longer than the firmware's %d characters"
                                % (line[:40] + "...", LINE_MAX))
        if self.resync_needed:
            self._resync()
        self.write_line(line)
        limit = self.timeout if timeout is None else float(timeout)
        deadline = time.monotonic() + limit
        while time.monotonic() < deadline:
            text = self.read_line()
            if text is None:
                continue
            record = parse_record(text)
            if record is not None:
                self.records.append(record)
            elif text == "ok" or text.startswith("ok "):
                return text[3:]
            elif text.startswith("err"):
                raise KitRefusal(line, text[4:])
            else:
                self.unclaimed.append(text)
        raise TransportTimeoutError("the kit firmware did not answer %r within %.3f s"
                                    % (line, limit))

    def _resync(self) -> None:
        """Skip a late answer to an unanswered ``tx``, up to ``id``'s answer.

        ``id`` is answered whatever the firmware is doing, and its answer is
        unlike any other, so every ``ok`` or ``err`` line before it is the late
        answer and is set aside in :attr:`unclaimed`.

        :raises TransportTimeoutError: if ``id`` is not answered either; the
            next command tries again.
        """
        self.write_line("id")
        limit = max(self.timeout, TX_TIMEOUT + TX_MARGIN)
        deadline = time.monotonic() + limit
        while time.monotonic() < deadline:
            text = self.read_line()
            if text is None:
                continue
            record = parse_record(text)
            if record is not None:
                self.records.append(record)
            elif text.startswith(_ID_PREFIX):
                self.resync_needed = False
                return
            else:
                self.unclaimed.append(text)
        raise TransportTimeoutError("the kit firmware did not answer 'id' within %.3f s "
                                    "after a 'tx' that went unanswered" % limit)

    def read(self, address: int, count: int) -> List[int]:
        """*count* registers from *address*, in reads of up to 128."""
        values: List[int] = []
        for start in range(address, address + count, MAX_PAYLOAD):
            wanted = min(MAX_PAYLOAD, address + count - start)
            chunk = bytes.fromhex(self.ask("rd %02x %d" % (start, wanted)))
            if len(chunk) != wanted:
                raise ProtocolError("asked for %d register(s) from 0x%02X and got %d"
                                    % (wanted, start, len(chunk)))
            values += chunk
        return values

    def write(self, address: int, values: Sequence[int]) -> None:
        """Write consecutive registers from *address*, in writes of up to 128."""
        data = bytes(values)
        for offset in range(0, len(data), MAX_PAYLOAD):
            self.ask("wr %02x %s" % (address + offset, data[offset:offset + MAX_PAYLOAD].hex()))

    def command(self, code: int) -> int:
        """Send a command strobe; the radio's MC_STATE1/MC_STATE0 after it."""
        return int(self.ask("cmd %02x" % code), 16)

    def shutdown(self, held: bool) -> None:
        """Hold the radio in shutdown, or release it."""
        self.ask("sdn %d" % (1 if held else 0))

    def transmit(self, payload: bytes, timeout: Optional[float] = None) -> None:
        """Send one packet of 1 to 128 bytes; returns once the radio reports it sent.

        The firmware sets the packet handler's length (PCKTLEN) to the
        payload's for the send and restores it afterwards, so the radio sends
        exactly these bytes and the register setup is left as it was. On a
        timeout or a TX FIFO error it aborts the radio to READY and flushes its
        TX FIFO before answering ``err``.

        The answer is awaited for at least :data:`TX_TIMEOUT` +
        :data:`TX_MARGIN` seconds, whatever *timeout* says: a shorter wait could
        give up while the firmware is still sending, and its answer would then
        be read as the next command's. If even that wait runs out, the next
        command first resynchronises on ``id``.

        :raises InstrumentError: on a firmware older than line protocol 2,
            which has no ``tx``, naming the firmware.
        :raises KitRefusal: when the firmware answers ``err``: its
            :attr:`~KitRefusal.reason` is ``receiving``, ``shutdown``,
            ``not ready``, ``tx timeout`` or ``tx fifo error``.
        :raises ProtocolError: when *payload* is empty or longer than the FIFO.
        :raises TransportTimeoutError: when no answer comes at all.
        """
        if not self.can_transmit:
            raise InstrumentError(
                "transmit is not available: this kit runs %s %s, which provides %s"
                % (self.identity.name, self.identity.version, self._provides()))
        data = bytes(payload)
        if not 0 < len(data) <= MAX_PAYLOAD:
            raise ProtocolError("the firmware sends 1 to %d bytes, not %d"
                                % (MAX_PAYLOAD, len(data)))
        wait = max(TX_TIMEOUT + TX_MARGIN, self.timeout if timeout is None else float(timeout))
        try:
            self.ask("tx " + data.hex(), timeout=wait)
        except TransportTimeoutError:
            self.resync_needed = True
            raise

    def stat(self) -> Dict[str, int]:
        """The firmware's counters, from ``stat``."""
        return _counters(self.ask("stat"))

    def rx_start(self, addresses: Sequence[int]) -> None:
        """Start receiving, reading *addresses* after each frame."""
        if len(addresses) > MAX_REGISTERS:
            raise ProtocolError("the firmware reads at most %d registers per frame, not %d"
                                % (MAX_REGISTERS, len(addresses)))
        self.records.clear()
        line = "rx start"
        if addresses:
            line += " " + ",".join("%02x" % address for address in addresses)
        self.ask(line)
        self.receiving = True

    def rx_stop(self) -> Tuple[List[KitRecord], Dict[str, int]]:
        """Stop receiving: the records not yet taken, and the firmware's counters.

        :attr:`receiving` is cleared only once the board has answered, so a
        stop that timed out is tried again by :meth:`stop` (#348 review).
        """
        counters = _counters(self.ask("rx stop", timeout=max(self.timeout, STOP_TIMEOUT)))
        self.receiving = False
        self.last_counters = counters
        left = list(self.records)
        self.records.clear()
        return left, counters

    def next_record(self, timeout: Optional[float],
                    cancel: Optional[Callable[[], bool]] = None) -> Optional[KitRecord]:
        """The next record, or ``None`` when *timeout* runs out or *cancel* says so."""
        if self.records:
            return self.records.popleft()
        deadline = None if timeout is None else time.monotonic() + float(timeout)
        while deadline is None or time.monotonic() < deadline:
            if cancel is not None and cancel():
                return None
            text = self.read_line()
            if text is None:
                continue
            record = parse_record(text)
            if record is not None:
                return record
            self.unclaimed.append(text)
        return None

    def stop(self, wait: float = 2.0) -> list:
        """End a receive, if one is running. Nothing is returned: no ST replies."""
        if self.receiving:
            self.rx_stop()
        return []


def _counters(text: str) -> Dict[str, int]:
    """``name=value`` pairs as integers."""
    counters: Dict[str, int] = {}
    for word in text.split():
        name, _, value = word.partition("=")
        if value:
            counters[name] = int(value)
    return counters


# ----------------------------------------------------------------------
# A simulated kit running the ETB firmware, for tests
# ----------------------------------------------------------------------
@dataclass
class _Queued:
    kind: str
    payload: bytes = b""
    irq: int = 0
    registers: Dict[int, int] = field(default_factory=dict)
    dropped: bool = False


class SimulatedKitFirmware:  # pylint: disable=too-many-instance-attributes
    """The ETB kit firmware's protocol, answered in process.

    ``tx`` (line protocol 2) records the payload in :attr:`transmitted`, and
    leaves PCKTLEN as it was, as the board does; :attr:`tx_outcome` makes it
    fail instead, or answer late. It is refused with the radio in shutdown
    (``err shutdown``) or out of READY after ``cmd 61`` (``err not ready``).
    With ``protocol=1`` there is no ``tx``, as on firmware V1.00.

    Frames are queued with :meth:`queue_frame` and :meth:`queue_reject`, and
    sent one per poll while receiving; those still queued at ``rx stop`` are
    sent before its answer, as the board's ring is. A queued record marked ``dropped``
    takes a sequence number and is not sent, as one the board's ring could
    not hold. Registers start at their documented reset values; the ones a
    frame sets (RSSI, PQI, ...) are given with the frame.
    """

    def __init__(self, version: str = "V1.01.0000", silicon: int = 0xC1,
                 protocol: int = KIT_PROTOCOL) -> None:
        self.version = version
        self.silicon = silicon
        self.protocol = protocol
        #: Payloads ``tx`` sent, oldest first.
        self.transmitted: List[bytes] = []
        #: How the next ``tx`` ends: ``"sent"``, ``"timeout"``, ``"fifo"``, or
        #: ``"late"``: no answer until the next command, whose answer follows it.
        self.tx_outcome = "sent"
        #: An answer held back by ``"late"``, sent before the next one.
        self.late_answer = ""
        #: Whether the radio is in READY; ``cmd 61`` (RX) takes it out, and only
        #: ``cmd 67`` (SABORT) brings it back, as on the kit.
        self.ready = True
        self.registers: Dict[int, int] = {address: entry.reset
                                          for address, entry in BY_ADDRESS.items()}
        self.registers[0xF0] = 0x03            # DEVICE_INFO1: S2-LP part number
        self.registers[0xF1] = silicon
        self.command_log: List[str] = []
        self.running = False
        self.shutdown = False
        self.addresses: List[int] = []
        self.inbound: List[_Queued] = []
        self._seq = 0
        self._time_us = 1000
        self.frames = 0
        self.rejects = 0
        self.overflows = 0

    def queue_frame(self, payload: bytes, registers: Optional[Dict[int, int]] = None,
                    dropped: bool = False) -> None:
        """Have a frame arrive while receiving."""
        self.inbound.append(_Queued("f", payload=bytes(payload),
                                    registers=dict(registers or {}), dropped=dropped))

    def queue_reject(self, irq: int = 0x02) -> None:
        """Have the radio discard a reception while receiving."""
        self.inbound.append(_Queued("r", irq=irq))

    def respond(self, message: bytes) -> Optional[bytes]:
        """Answer one command line, as the firmware does."""
        text = message.decode("ascii", errors="replace").strip()
        if not text:
            return None
        self.command_log.append(text)
        words = text.split()
        handler = getattr(self, "_do_" + words[0], None)
        late, self.late_answer = self.late_answer, ""
        answer: Optional[str]
        if handler is None or (words[0] == "tx" and self.protocol < TX_PROTOCOL):
            answer = "err unknown command"
        elif self.running and words[0] in ("rd", "wr", "cmd", "sdn", "tx"):
            answer = "err receiving"
        else:
            try:
                answer = handler(words[1:])
            except (IndexError, ValueError):
                answer = "err bad argument"
        if answer is None:
            return late.encode("ascii") or None
        return (late + answer + "\r\n").encode("ascii")

    def poll(self) -> Optional[bytes]:
        """The next record, while receiving."""
        while self.running and self.inbound:
            line = self._next_line()
            if line:
                return (line + "\r\n").encode("ascii")
        return None

    def _next_line(self) -> str:
        record = self.inbound.pop(0)
        seq, self._seq = self._seq, self._seq + 1
        self._time_us = (self._time_us + 25000) & 0xFFFFFFFF
        if record.dropped:
            self.overflows += 1
            return ""
        if record.kind == "r":
            self.rejects += 1
            return "r %d %d %08x" % (seq, self._time_us, record.irq)
        self.frames += 1
        self.registers.update(record.registers)
        values = bytes(self.registers.get(address, 0) for address in self.addresses)
        return "f %d %d %d %s %s" % (seq, self._time_us, len(record.payload),
                                     values.hex() if self.addresses else "-",
                                     record.payload.hex())

    def _counters(self) -> str:
        return "frames=%d rejects=%d overflows=%d deaf_max_us=%d" % (
            self.frames, self.rejects, self.overflows, 0)

    def _do_id(self, _words: List[str]) -> str:
        return "ok %s %s proto=%d silicon=%02x" % (KIT_FIRMWARE_NAME, self.version,
                                                   self.protocol, self.silicon)

    def _do_rd(self, words: List[str]) -> str:
        address, count = int(words[0], 16), int(words[1])
        if not 1 <= count <= MAX_PAYLOAD:
            raise ValueError(count)
        return "ok " + bytes(self.registers.get((address + index) & 0xFF, 0)
                             for index in range(count)).hex()

    def _do_wr(self, words: List[str]) -> str:
        address, data = int(words[0], 16), bytes.fromhex(words[1])
        for index, value in enumerate(data):
            self.registers[(address + index) & 0xFF] = value
        return "ok"

    def _do_cmd(self, words: List[str]) -> str:
        code = int(words[0], 16)
        if code == 0x61:
            self.ready = False
        elif code == 0x67:
            self.ready = True
        return "ok 0000"

    def _do_tx(self, words: List[str]) -> Optional[str]:
        if len(words) != 1:
            raise ValueError(words)
        data = bytes.fromhex(words[0])
        if not 1 <= len(data) <= MAX_PAYLOAD or len(words[0]) != 2 * len(data):
            raise ValueError(words[0])
        if self.shutdown:
            return "err shutdown"
        if not self.ready:
            return "err not ready"
        if self.tx_outcome == "timeout":
            return "err tx timeout"
        if self.tx_outcome == "fifo":
            return "err tx fifo error"
        self.transmitted.append(data)
        if self.tx_outcome == "late":
            self.late_answer = "ok\r\n"
            return None
        return "ok"

    def _do_sdn(self, words: List[str]) -> str:
        if words[0] not in ("0", "1"):
            raise ValueError(words[0])
        self.shutdown = words[0] == "1"
        self.ready = True
        if not self.shutdown:
            for address, entry in BY_ADDRESS.items():
                if entry.writable:
                    self.registers[address] = entry.reset
        return "ok"

    def _do_rx(self, words: List[str]) -> str:
        if words[0] == "start" and len(words) <= 2:
            addresses = [int(word, 16) for word in words[1].split(",")] if len(words) == 2 else []
            if len(addresses) > MAX_REGISTERS:
                raise ValueError(addresses)
            self.addresses = addresses
            self._seq = self.frames = self.rejects = self.overflows = 0
            self.running = True
            return "ok"
        if words[0] == "stop" and len(words) == 1:
            # What is still inbound counts as queued on the board: sent first.
            lines = [line for line in (self._next_line() for _ in list(self.inbound)) if line]
            self.running = False
            return "\r\n".join(lines + ["ok " + self._counters()])
        raise ValueError(words)

    def _do_stat(self, _words: List[str]) -> str:
        return "ok running=%d %s queued=0 uart_overruns=0" % (int(self.running),
                                                              self._counters())
