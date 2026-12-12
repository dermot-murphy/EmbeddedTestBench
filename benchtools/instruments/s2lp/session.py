"""The command/reply session with ST's CLI firmware, and its log.

Two things here are not obvious from the protocol alone.

**Where a reply ends.** ST's firmware does not terminate a reply with a sentinel
line. It opens a brace, writes tags, and closes it - sometimes on one line, and
sometimes over five. So a reply is complete when the braces balance, and that is
what this session waits for. Waiting for a fixed number of lines would work for
half the commands and truncate the other half.

**Stopping a batch.** A capture command runs on the board for as long as it was
asked to. ST's firmware polls the serial port inside that loop for a single
character, ``S``. Sending it is the only way to end a capture early without
resetting the board, and it is what :meth:`S2lpSession.stop` does.

The log written here is the **raw session log**: every line, both directions,
host-timestamped, flushed per line. It is the evidence for anything measured
through this driver. The structured packet log is a different file and lives in
:mod:`packets`.

Traces to: S2LP-FR-001 .. S2LP-FR-004, S2LP-FR-045, S2LP-DD-SESSION.
"""

from __future__ import annotations

import logging
import time
from collections import deque
from typing import Callable, Deque, Iterator, List, Optional

from ...core.events import SourceLogger
from ...core.errors import (
    ConnectionFailedError,
    ProtocolError,
    TransportError,
    TransportTimeoutError,
)
from ...core.transport.base import Transport
from .constants import DEFAULT_TIMEOUT, STOP_CHARACTER
from .protocol import Reply, firmware_error, format_command, parse_reply

#: How many unclaimed lines to keep. The firmware echoes every command, so an
#: unbounded list grows by one line per command for the life of the session.
UNCLAIMED_LIMIT = 200

#: How many of the last lines sent are kept, to recognise a late answer to one.
LINES_SENT_KEPT = 8

#: Seconds each read waits for a line before the session checks its deadline.
#: Fixed, so the port is configured once rather than on every read.
READ_POLL = 0.05

#: Seconds to wait when a link reports at once that nothing is pending (the
#: simulated kit), so a long receive does not spin.
IDLE_SLEEP = 0.01

#: The prompt the firmware prints after each reply.
PROMPT = ">"

#: How every reply begins: ``{{(Command)} API call...``.
REPLY_START = "{{"

#: The command name the firmware acknowledges a stop with.
STOP_ACK = "StopCmd"

__all__ = ["S2lpSession", "ReadCancelled"]


class ReadCancelled(TransportTimeoutError):
    """A wait for a reply ended because the caller asked it to.

    A kind of timeout, so code that already stops the board on a timeout does
    the same on a cancel.
    """



class S2lpSession:  # pylint: disable=too-many-instance-attributes
    """Commands in, replies out, everything logged.

    :param transport: The link to the board, usually its USB serial port.
    :param timeout: Seconds to wait for a reply to complete.
    """

    def __init__(self, transport: Transport, timeout: float = DEFAULT_TIMEOUT) -> None:
        #: Bound to the owning instrument's event-log name (#126).
        self._logger = SourceLogger(logging.getLogger(__name__))
        self._transport = transport
        self._timeout = float(timeout)
        self._log = None
        self._log_path: Optional[str] = None
        #: Lines the firmware sent that were not part of any reply, most recent
        #: last: the echo of each command, and anything nobody expected. Kept
        #: rather than dropped, because a line nobody expected is evidence. The
        #: session log keeps all of them; this keeps the latest.
        self.unclaimed: Deque[str] = deque(maxlen=UNCLAIMED_LIMIT)
        #: Commands sent since the session was made. The stop character is not
        #: a command. Lets a caller tell whether anything was asked of the
        #: board since a given moment (#293).
        self.commands_sent = 0
        #: Whether the last :meth:`stop` was acknowledged with ``StopCmd``, so a
        #: loop really was running and has ended (#299).
        self.last_stop_acknowledged = False
        #: The last lines sent, most recent last: an interpreter error after
        #: the echo of one of them, other than the command's, is that line's
        #: late answer (#483).
        self._lines_sent: Deque[str] = deque(maxlen=LINES_SENT_KEPT)

    # ------------------------------------------------------------------
    @property
    def transport(self) -> Transport:
        """The link this session speaks over; the session does not own it."""
        return self._transport

    @property
    def timeout(self) -> float:
        """Seconds to wait for a reply; setting a negative value gives 0."""
        return self._timeout

    @timeout.setter
    def timeout(self, value: float) -> None:
        self._timeout = max(0.0, float(value))

    @property
    def log_path(self) -> Optional[str]:
        """Where the raw session log is being written, if anywhere."""
        return self._log_path

    # ------------------------------------------------------------------
    def start(self) -> None:
        """Open the link and discard anything the board was mid-sentence on."""
        if not self._transport.is_open:
            self._transport.open()
        self._drain()

    def close(self) -> None:
        """Stop logging. The transport belongs to whoever opened it."""
        self.stop_log()

    # ------------------------------------------------------------------
    # Logging
    # ------------------------------------------------------------------
    def log_to(self, path: str) -> str:
        """Log every line, both directions, to a text file.

        Flushed per line, so the log of a session that then hung is complete up
        to the moment it hung - which is the log worth having.

        :returns: The path written.
        """
        self.stop_log()
        self._log = open(  # pylint: disable=consider-using-with  # open until stop_log()
            path, "a", encoding="utf-8")
        self._log_path = path
        self._write_log("#", "session opened on %s" % self._transport.description)
        return path

    def stop_log(self) -> None:
        """Close the log file, if one is open. Idempotent."""
        if self._log is not None:
            self._write_log("#", "session closed")
            try:
                self._log.close()
            finally:
                self._log = None
                self._log_path = None

    def note(self, text: str) -> None:
        """Write a comment into the log, for whoever reads it later."""
        self._write_log("#", text)

    def _write_log(self, direction: str, text: str) -> None:
        if self._log is None:
            return
        self._log.write("%.6f %s %s\n" % (time.time(), direction, text))
        self._log.flush()

    def adopt_log(self, previous: "S2lpSession") -> None:
        """Take over *previous*'s open log, so one file covers both sessions.

        Used when the driver finds the board runs the ETB kit firmware and
        changes session (#84): the log the caller asked for carries on.
        """
        self.stop_log()
        self._log, self._log_path = previous.hand_over_log()

    def hand_over_log(self):
        """The open log file and its path, which this session stops writing to."""
        handed = self._log, self._log_path
        self._log, self._log_path = None, None
        return handed

    # ------------------------------------------------------------------
    # Lines
    # ------------------------------------------------------------------
    def write_line(self, line: str) -> None:
        """Send one line as it is, logged and counted as a command.

        The transport's receive buffer is kept: a line already on its way from
        the board is not dropped by a write (#84).
        """
        self.commands_sent += 1
        self._lines_sent.append(line)
        self._logger.debug(">> %s", line)
        self._write_log(">", line)
        self._transport.write(line.encode("ascii"), keep_buffer=True)

    def read_line(self) -> Optional[str]:
        """One line from the board, or ``None`` if none completed in :data:`READ_POLL`."""
        return self._read_line()

    def drain(self) -> None:
        """Discard whatever the board is saying, until it says nothing."""
        self._drain()

    # ------------------------------------------------------------------
    # Commands
    # ------------------------------------------------------------------
    def send(self, name: str, *arguments) -> str:
        """Format and send one command, without waiting for its reply."""
        line = format_command(name, *arguments)
        self.commands_sent += 1
        self._lines_sent.append(line)
        self._logger.debug(">> %s", line)
        self._write_log(">", line)
        self._transport.write(line.encode("ascii"))
        return line

    def execute(self, name: str, *arguments, timeout: Optional[float] = None) -> Reply:
        """Send one command and return its reply.

        :raises TransportTimeoutError: if the reply does not complete in time,
            saying what was received so far - a half-finished reply is the most
            useful thing to look at when a command hangs.
        """
        line = self.send(name, *arguments)
        return self._read_reply(timeout, name, name, None, sent=line)

    def read_reply(
        self, timeout: Optional[float] = None, command: str = "", expect: str = "",
        cancel: Optional[Callable[[], bool]] = None,
    ) -> Reply:
        """Read the next reply, and parse it.

        :param command: What to call the command in an error message.
        :param expect: Skip replies from any other command, keeping them in
            :attr:`unclaimed`. On a kit, a send interrupted by a stop printed
            its own acknowledgement *after* the stop's, which would otherwise
            have been taken as the answer to whatever was sent next.
        :param cancel: Checked between reads, every :data:`READ_POLL` seconds;
            when it returns true the wait ends with :class:`ReadCancelled`.
        :raises ProtocolError: at once, when the command interpreter rejects the
            command (``no such command``, ``wrong number of arguments``, ...).
            It sends that line instead of a reply, so waiting would only turn a
            named error into a timeout.
        """
        return self._read_reply(timeout, command, expect, cancel)

    def _read_reply(  # pylint: disable=too-many-arguments,too-many-positional-arguments
        self, timeout: Optional[float], command: str, expect: str,
        cancel: Optional[Callable[[], bool]], sent: str = "",
    ) -> Reply:
        """:meth:`read_reply`, matching an interpreter error to the line *sent*.

        ST's firmware echoes each line character by character before it
        answers it (bench, 2026-12-11, #483). An interpreter error that follows
        the echo of a line sent earlier is that line's answer, arriving late: it
        is logged and skipped. One that follows an echo of *sent* cut short, or
        joined to other characters, is raised with the echo in the message,
        since the firmware did not receive the command as sent. With no echo
        seen, or no *sent*, an error is raised as before.
        """
        limit = self._timeout if timeout is None else float(timeout)
        deadline = time.monotonic() + limit
        while True:
            reply = self._read_one_reply(deadline, limit, command, cancel, sent)
            if not expect or not reply.command or reply.command == expect:
                return reply
            self._logger.debug("skipping a stale reply from %s", reply.command)
            self._write_log("#", "stale reply from %s skipped" % reply.command)
            self.unclaimed.append(reply.raw)

    def _read_one_reply(  # pylint: disable=too-many-arguments,too-many-positional-arguments
            self, deadline: float, limit: float, command: str,
            cancel: Optional[Callable[[], bool]] = None, sent: str = "") -> Reply:
        """Read lines until the braces balance, and parse them."""
        lines: List[str] = []
        depth = 0
        started = False
        # The last line before the reply that was not an error: an echo.
        echo: Optional[str] = None

        while True:
            if cancel is not None and not lines and cancel():
                raise ReadCancelled("the wait for %s was cancelled" % (command or "a reply"))
            remaining = deadline - time.monotonic()
            if remaining <= 0:
                raise TransportTimeoutError(
                    "the board did not finish answering %s within %.3f s. "
                    "Received so far: %s"
                    % (command or "the command", limit,
                       " / ".join(lines) if lines else "(nothing)")
                )
            line = self._read_line()
            if line is None:
                continue
            if not started and not line.lstrip().startswith("{") and REPLY_START in line:
                # The echo of the command ran into the reply. Seen on a kit
                # with SdkEvalRfboardIdentification, whose echo arrives
                # truncated and without its line end.
                head, _, tail = line.partition(REPLY_START)
                self.unclaimed.append(head)
                line = REPLY_START + tail
            if not started and not line.lstrip().startswith("{"):
                if line == PROMPT:
                    continue
                error = firmware_error(line)
                if error:
                    if self._answers_an_earlier_line(echo, sent):
                        self._write_log("#", "%r answers %r, sent before %s: skipped"
                                        % (error, echo, command or "the command"))
                        echo = None
                        continue
                    raise ProtocolError(
                        "the firmware rejected %s: %s%s"
                        % (command or "the command", error, _echo_note(echo, sent))
                    )
                # The command's echo, or output from before it. Keep it.
                self.unclaimed.append(line)
                echo = line
                continue
            started = True
            lines.append(line)
            depth += line.count("{") - line.count("}")
            if depth <= 0:
                break

        return parse_reply(lines)

    def collect(
        self,
        count: int,
        timeout: Optional[float] = None,
        per_reply_timeout: Optional[float] = None,
    ) -> Iterator[Reply]:
        """Read up to *count* replies, for a batch command.

        Yields as they arrive rather than returning a list, so a caller can log
        each packet as it lands rather than after the capture. Stops early when
        the overall *timeout* expires, because a batch that was cut short is a
        fact the caller needs, not an exception.
        """
        overall = time.monotonic() + (self._timeout if timeout is None else float(timeout))
        produced = 0
        while produced < count:
            remaining = overall - time.monotonic()
            if remaining <= 0:
                return
            try:
                yield self.read_reply(
                    timeout=min(remaining, per_reply_timeout or remaining)
                )
            except TransportTimeoutError:
                return
            produced += 1

    def stop(self, wait: float = 2.0) -> List[Reply]:
        """End a batch or blocking command early, and wait for it to end.

        ST's firmware polls the port for one character, ``S``, inside its
        receive and transmit loops. It is sent without a terminator on purpose:
        the firmware reads a character, not a line.

        Sending it is only safe while such a loop is running. On a kit it was
        seen that an ``S`` sent to an idle board sits in the command buffer and
        turns the next command into ``no such command``. So this waits for the
        firmware's ``StopCmd`` acknowledgement, and when none comes it ends the
        line and swallows the error it produces.

        :param wait: Seconds to wait for the acknowledgement. 0 sends the
            character and returns, for a caller that reads the replies itself.
        :returns: Replies that arrived before the acknowledgement - a packet
            that landed while the stop was on its way is still a packet.
        """
        self.last_stop_acknowledged = False
        self._logger.debug(">> (stop)")
        self._write_log(">", "(stop)")
        self._transport.write(STOP_CHARACTER, append_terminator=False, keep_buffer=True)
        if wait <= 0:
            return []

        arrived: List[Reply] = []
        deadline = time.monotonic() + float(wait)
        while time.monotonic() < deadline:
            try:
                reply = self.read_reply(timeout=deadline - time.monotonic(),
                                        command="the stop")
            except TransportTimeoutError:
                break
            if reply.command == STOP_ACK:
                self.last_stop_acknowledged = True
                return arrived
            arrived.append(reply)

        # Nothing was running, so the character is sitting in the firmware's
        # command buffer. End the line so the next command starts clean.
        self._write_log(">", "(end the line left by the stop)")
        self._transport.write(b"")
        try:
            self.read_reply(timeout=min(1.0, self._timeout), command="the stop")
        except ProtocolError:
            pass                        # "no such command": the expected answer
        except TransportTimeoutError:
            self._logger.debug("no answer to the line ended after a stop")
        return arrived

    # ------------------------------------------------------------------
    def _read_line(self, keep_blank: bool = False) -> Optional[str]:
        """Read one line, or ``None`` if none completed within :data:`READ_POLL`.

        A blank line is ``None`` too, unless *keep_blank*: then it is ``""``,
        so :meth:`_drain` can tell a blank line from a quiet board.

        The transport's timeout is set once, to :data:`READ_POLL`, and left
        there. Setting it per read - as this did - reconfigures a serial port on
        every assignment, and on Windows that loses bytes: on a kit, a stop
        acknowledgement arrived as ``{{)} Acall...}`` and the next reply lost its
        opening braces, while the same exchange over a port left alone came
        back clean every time. A line cut short by the poll stays in the
        transport's buffer and is finished by the next read.
        """
        if self._transport.timeout != READ_POLL:
            self._transport.timeout = READ_POLL
        try:
            raw = self._transport.read_message()
        except TransportTimeoutError:
            return None
        except ConnectionFailedError:
            raise
        except TransportError:
            # A link with nothing pending that says so at once - the simulated
            # kit - rather than waiting out READ_POLL.
            time.sleep(IDLE_SLEEP)
            return None

        text = raw.decode("ascii", errors="replace").strip()
        if not text:
            return "" if keep_blank else None
        self._logger.debug("<< %s", text)
        self._write_log("<", text)
        return text

    def _answers_an_earlier_line(self, echo: Optional[str], sent: str) -> bool:
        """Whether an error after *echo* answers a line sent before *sent* (#483).

        True only when the echo is exactly one of the lines this session sent
        earlier, and not *sent*. Any other echo, a corrupted one included, is
        not evidence of a late answer, so the error stays the command's.
        """
        if not sent or echo is None:
            return False
        text = _echo_text(echo)
        return bool(text) and text != sent and text in self._lines_sent

    def _drain(self) -> None:
        """Discard whatever the board says, until it says nothing for :data:`READ_POLL`.

        A blank line is something said: ST's firmware echoes a line end as a
        blank line, and the answer to the line comes after it (#483).
        """
        while self._read_line(keep_blank=True) is not None:
            pass


def _echo_text(line: str) -> str:
    """An echoed line without the prompts the firmware printed before it."""
    return line.lstrip(PROMPT + " ").strip()


def _echo_note(echo: Optional[str], sent: str) -> str:
    """For an error message: how the echo shows the line differed from *sent*."""
    if not sent or echo is None or _echo_text(echo) == sent:
        return ""
    return " (the board echoed %r, not the line sent, %r)" % (_echo_text(echo), sent)
