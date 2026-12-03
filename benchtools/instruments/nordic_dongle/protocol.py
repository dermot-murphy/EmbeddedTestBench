"""Parsing the dongle's line protocol.

Grammar, in full:

======================  ====================================================
``ok [key=value ...]``  the previous command succeeded
``err <code> <text>``   the previous command failed
``+<name> key=value``   an unsolicited event; always carries ``t=``
anything else           not ours - a boot banner, a stray newline
======================  ====================================================

No I/O happens here and nothing is remembered, so every shape can be tested
directly. That matters more than it sounds: the awkward cases in a protocol
like this are the empty value (``name=``), the value containing an ``=``, the
advertised name containing a space, and the line that is not ours at all, and
each is a one-line test here rather than a hardware session.

Traces to: BLE-FR-001, BLE-DD-PROTOCOL.
"""

from __future__ import annotations

import binascii
import re
from dataclasses import dataclass, field
from typing import Dict, List, Optional, Tuple, Union

from ...core.errors import InstrumentError
from .constants import AddressType, DongleError

__all__ = [
    "Reply",
    "Event",
    "Line",
    "parse_line",
    "parse_fields",
    "name_has_space",
    "NAME_FIELD",
    "to_hex",
    "from_hex",
    "manufacturer_id",
    "encode_payload",
    "format_address",
    "normalise_address",
    "DongleProtocolError",
]

#: An address as the firmware writes it, most significant octet first, with an
#: optional ``/<type>`` suffix.
_ADDRESS = re.compile(r"^([0-9A-Fa-f]{2}(?::[0-9A-Fa-f]{2}){5})(?:/([0-3]))?$")

#: One space-separated token of a line.
_TOKEN = re.compile(r"\S+")

#: The field whose value may hold a space: the advertised name (#415).
NAME_FIELD = "name"

#: The ``name=`` token where it starts a field.
_NAME_TOKEN = re.compile(r"(?:^|(?<=\s))name=")

#: Events whose ``name=`` is the last field, so it takes the rest of the line:
#: ``+sensor`` (``cmd_parser.c`` writes it last on purpose, #241, #415).
_NAME_LAST_EVENTS = frozenset({"sensor"})

#: The fields the firmware writes straight after the name, each as the last
#: field of its line and with a value that holds no space: ``data=`` in
#: ``+adv`` (``ble_scanner.c``), ``known=`` in the ``select`` reply and
#: ``connected=`` in the ``selected`` reply (``cmd_parser.c``). A line that
#: ends in one of them has the name between ``name=`` and it (#430).
_FIELDS_AFTER_NAME = frozenset({"data", "known", "connected"})

#: The line terminators the firmware may end a line with. Only these are
#: taken off the end of a line, so a name's own trailing spaces survive (#430).
_LINE_END = "\r\n"


class DongleProtocolError(InstrumentError):
    """A line from the dongle that does not fit the grammar."""


@dataclass
class Reply:
    """The answer to a command.

    :param ok: True for ``ok``, False for ``err``.
    :param fields: Parsed ``key=value`` pairs.
    :param error: The code from an ``err`` reply.
    :param text: The message from an ``err`` reply.
    :param raw: The line as received.
    :param repeated: Each key the line carried more than once; the last
        value is the one in *fields* (#430).
    """

    ok: bool
    fields: Dict[str, str] = field(default_factory=dict)
    error: Optional[DongleError] = None
    text: str = ""
    raw: str = ""
    repeated: Tuple[str, ...] = ()

    def __str__(self) -> str:
        return self.raw


@dataclass
class Event:
    """An unsolicited event.

    :param name: Event name without the ``+``.
    :param fields: Parsed ``key=value`` pairs.
    :param timestamp_us: The dongle's microsecond timestamp, from ``t=``.
    :param host_time: The host's own arrival time, filled in by the session.
    :param monotonic_s: The same arrival on :func:`time.perf_counter`, the
        clock the S2-LP driver stamps its packets with, so an event and a
        radio frame can be compared within one run (#243).
    :param raw: The line as received.
    :param repeated: Each key the line carried more than once; the last
        value is the one in *fields* (#430).
    """

    name: str
    fields: Dict[str, str] = field(default_factory=dict)
    timestamp_us: Optional[int] = None
    host_time: Optional[float] = None
    monotonic_s: Optional[float] = None
    raw: str = ""
    repeated: Tuple[str, ...] = ()

    def __str__(self) -> str:
        return self.raw

    def get(self, key: str, default: str = "") -> str:
        """The value of *key*, or *default*."""
        return self.fields.get(key, default)

    def integer(self, key: str, default: int = 0) -> int:
        """The value of *key* as an integer, accepting ``0x`` forms."""
        text = self.fields.get(key)
        if text is None or text == "":
            return default
        try:
            return int(text, 0)
        except ValueError:
            return default


#: Either kind of line.
Line = Union[Reply, Event]


def parse_fields(text: str) -> Dict[str, str]:
    """Split ``key=value key=value`` into a mapping.

    A value may be empty (``name=`` for a sensor that advertises no name) and
    may itself contain ``=``; only the first ``=`` of each token separates.
    A token with no ``=`` at all is kept under its own name with an empty
    value, so nothing is silently discarded.

    The advertised name is the one value the firmware writes as it was
    received, so it may hold a space, an ``=`` or a trailing space (#415,
    #430). Where the line ends in the field the firmware writes after the
    name (``data=`` in ``+adv``, ``known=`` in the ``select`` reply,
    ``connected=`` in the ``selected`` reply), the name is everything
    between ``name=`` and the single space before that field. Where no later
    token holds an ``=``, the name is the rest of the line. A ``+sensor``
    line, whose name is always last, is parsed by :func:`parse_line` so
    that its name is whole whatever it holds.

    Only a line of some other shape, with a field after the name that the
    firmware does not write there, is read the older way: each word with no
    ``=`` after ``name=`` is joined back onto the name with its spacing, and
    a part holding ``=`` is read as a field. :func:`parse_line` reports a
    key that such a part repeats (``repeated``), so it does not overwrite a
    field silently.
    """
    return _parse_fields(text)[0]


def _parse_fields(text: str, name_last: bool = False) -> Tuple[Dict[str, str], Tuple[str, ...]]:
    """The fields of *text*, and each key it carries more than once.

    :param name_last: The name is the last field, so it takes the rest of
        the line, ``=`` and all.
    """
    fields: Dict[str, str] = {}
    repeated: List[str] = []
    match = _NAME_TOKEN.search(text)
    if match is None:
        _add_tokens(text, fields, repeated)
        return fields, tuple(repeated)

    _add_tokens(text[:match.start()], fields, repeated)
    name, after = _split_name(text, match.end(), name_last)
    if NAME_FIELD in fields:
        repeated.append(NAME_FIELD)
    fields[NAME_FIELD] = name
    _add_tokens(after, fields, repeated)
    return fields, tuple(repeated)


def _split_name(text: str, start: int, name_last: bool) -> Tuple[str, str]:
    """The name that starts at *start* in *text*, and the text after it."""
    if name_last:
        return text[start:], ""
    later = [token for token in _TOKEN.finditer(text, start) if token.start() > start]
    holding = [token for token in later if "=" in token.group(0)]
    if not holding:
        return text[start:], ""
    final = later[-1]
    if holding[-1] is final and final.group(0).partition("=")[0] in _FIELDS_AFTER_NAME:
        # The firmware writes one space between the name and this field.
        return text[start:max(start, final.start() - 1)], final.group(0)
    # A shape the firmware does not write: join the words with no '='.
    end = start
    for token in _TOKEN.finditer(text, start):
        if token.start() > start and "=" in token.group(0):
            return text[start:end], text[token.start():]
        end = token.end()
    return text[start:end], ""


def _add_tokens(text: str, fields: Dict[str, str], repeated: List[str]) -> None:
    """Add each ``key=value`` token of *text* to *fields*."""
    for match in _TOKEN.finditer(text):
        token = match.group(0)
        key, separator, value = token.partition("=")
        if not separator:
            key, value = token, ""
        if key in fields:
            repeated.append(key)
        fields[key] = value


def name_has_space(name: Optional[str]) -> bool:
    """True when an advertised *name* holds a space, a tab or other whitespace.

    The line protocol splits on whitespace, so such a name is a breach of the
    rule that an advertised name holds none (#415). The driver reports it
    rather than trusting it silently.
    """
    return any(character.isspace() for character in (name or ""))


def parse_line(line: str) -> Optional[Line]:
    """Parse one line from the dongle.

    Only the line terminator is taken off the end of the line, not other
    whitespace, so a name's own trailing spaces are kept (#430). In a
    ``+sensor`` line everything after the first ``name=`` token is the name,
    ``=`` and all, so a name such as ``KAPPA a=b`` is kept whole (#415).

    :returns: A :class:`Reply`, an :class:`Event`, or ``None`` for a line that
        is not part of the protocol.
    """
    text = (line or "").rstrip(_LINE_END).lstrip()
    if not text.strip():
        return None

    if text.startswith("+"):
        name, _, remainder = text[1:].partition(" ")
        fields, repeated = _parse_fields(remainder, name_last=name in _NAME_LAST_EVENTS)
        timestamp = None
        if "t" in fields:
            try:
                timestamp = int(fields["t"])
            except ValueError:
                timestamp = None
        return Event(name=name, fields=fields, timestamp_us=timestamp, raw=text,
                     repeated=repeated)

    if text == "ok" or text.startswith("ok "):
        fields, repeated = _parse_fields(text[2:])
        return Reply(ok=True, fields=fields, raw=text, repeated=repeated)

    if text.startswith("err"):
        parts = text.split(None, 2)
        code = DongleError.coerce(parts[1]) if len(parts) > 1 else DongleError.UNKNOWN
        message = parts[2] if len(parts) > 2 else ""
        return Reply(ok=False, error=code, text=message, raw=text)

    return None


def to_hex(data: bytes) -> str:
    """Encode bytes as lower-case hex, as the firmware expects."""
    return binascii.hexlify(bytes(data)).decode("ascii")


def from_hex(text: str) -> bytes:
    """Decode hex from the firmware.

    :raises DongleProtocolError: if *text* is not valid hex, naming the value.
    """
    try:
        return binascii.unhexlify(text.strip())
    except (binascii.Error, ValueError) as exc:
        raise DongleProtocolError(
            "the dongle sent %r where hex was expected: %s" % (text, exc)
        ) from exc


def manufacturer_id(payload: bytes) -> Optional[int]:
    """The company ID opening the first manufacturer-specific record, or None.

    Advertising data is a run of (length, type, data) records; a
    manufacturer-specific record (type 0xFF) starts with the company ID, least
    significant byte first. This is what the firmware reports as ``mfr=``.
    """
    index = 0
    while index + 1 < len(payload):
        length = payload[index]
        if length == 0:
            return None
        if payload[index + 1] == 0xFF and length >= 3 and index + 3 < len(payload):
            return payload[index + 2] | (payload[index + 3] << 8)
        index += length + 1
    return None


def encode_payload(payload) -> str:
    """Encode a command payload as hex.

    Accepts ``bytes`` or ``str``; text is encoded as UTF-8, because a firmware
    console speaks text and making every caller encode it by hand invites the
    mistake of sending the repr of a string.
    """
    if isinstance(payload, (bytes, bytearray)):
        return to_hex(bytes(payload))
    return to_hex(str(payload).encode("utf-8"))


def format_address(address: str, address_type: Optional[int] = None) -> str:
    """Render an address, with its type when one is known.

    The type travels with the address because connecting with the wrong one
    fails by never finding the device, which is the least diagnosable failure
    in BLE.
    """
    normalised = normalise_address(address)
    if address_type is None:
        return normalised
    return "%s/%d" % (normalised, int(address_type))


def normalise_address(address: str) -> str:
    """Validate and upper-case an address, dropping any type suffix.

    :raises DongleProtocolError: if it is not six colon-separated octets.
    """
    match = _ADDRESS.match((address or "").strip())
    if match is None:
        raise DongleProtocolError(
            "%r is not a BLE address; expected six colon-separated octets "
            "such as E4:1C:7B:02:9A:11, optionally with /0 to /3 for the "
            "address type" % address
        )
    return match.group(1).upper()


def address_type_of(address: str) -> Optional[AddressType]:
    """The type from an ``AA:BB:CC:DD:EE:FF/<n>`` string, if it carries one."""
    match = _ADDRESS.match((address or "").strip())
    if match is None or match.group(2) is None:
        return None
    return AddressType.coerce(match.group(2))
