"""The dongle's line protocol.

Traces to: BLE-FR-001, SWE4-UT-BLEPROTO.
"""

from __future__ import annotations

import re
from pathlib import Path

import pytest

from benchtools.instruments.nordic_dongle import protocol
from benchtools.instruments.nordic_dongle.constants import AddressType, DongleError
from benchtools.instruments.nordic_dongle.protocol import (
    DongleProtocolError,
    Event,
    Reply,
    address_type_of,
    encode_payload,
    format_address,
    from_hex,
    name_has_space,
    normalise_address,
    parse_fields,
    parse_line,
    to_hex,
)


class TestReplies:
    def test_bare_ok(self):
        reply = parse_line("ok")
        assert isinstance(reply, Reply) and reply.ok and reply.fields == {}

    def test_ok_with_fields(self):
        reply = parse_line("ok scanning=1 ms=3000")
        assert reply.ok
        assert reply.fields == {"scanning": "1", "ms": "3000"}

    def test_error_carries_code_and_text(self):
        reply = parse_line("err 6 not connected")
        assert reply.ok is False
        assert reply.error is DongleError.NOT_CONNECTED
        assert reply.text == "not connected"

    def test_an_unknown_error_code_does_not_crash_the_driver(self):
        """Newer firmware may invent a code this driver has not met."""
        assert parse_line("err 99 something new").error is DongleError.UNKNOWN

    def test_error_without_text(self):
        assert parse_line("err 2").error is DongleError.ARGS

    def test_the_raw_line_is_kept(self):
        assert parse_line("ok t=5").raw == "ok t=5"


class TestEvents:
    def test_an_advertising_event(self):
        event = parse_line("+adv t=1234567 addr=E4:1C:7B:02:9A:11 rssi=-62 ch=37 data=020106")
        assert isinstance(event, Event)
        assert event.name == "adv"
        assert event.timestamp_us == 1234567
        assert event.get("addr") == "E4:1C:7B:02:9A:11"
        assert event.integer("rssi") == -62

    def test_an_empty_value_is_kept(self):
        """A sensor that advertises no name sends name= and that is a fact."""
        event = parse_line("+sensor t=1 idx=0 rssi=-90 name=")
        assert event.get("name") == ""
        assert "name" in event.fields

    def test_a_hex_value_is_not_mangled(self):
        event = parse_line("+disc t=9 reason=0x16")
        assert event.integer("reason") == 0x16

    def test_a_missing_integer_falls_back(self):
        assert parse_line("+scan t=1 state=started").integer("count", 7) == 7

    def test_an_unparsable_integer_falls_back(self):
        assert parse_line("+adv t=1 rssi=strong").integer("rssi", -1) == -1

    def test_a_missing_timestamp_is_none(self):
        assert parse_line("+scan state=started").timestamp_us is None

    def test_a_malformed_timestamp_is_none(self):
        assert parse_line("+scan t=soon").timestamp_us is None


@pytest.mark.parametrize("line", ["", "   ", "\n", "SEGGER banner", "ready."])
def test_a_non_protocol_line_is_ignored(line):
    """A dongle may print something before anyone is listening."""
    assert parse_line(line) is None


class TestFields:
    def test_value_containing_an_equals(self):
        assert parse_fields("data=a=b")["data"] == "a=b"

    def test_token_without_a_value_is_kept(self):
        """"ok Nordic PCA10059 proto=1.0" carries two positional tokens."""
        fields = parse_fields("Nordic PCA10059 proto=1.0")
        assert fields["Nordic"] == "" and fields["PCA10059"] == ""
        assert fields["proto"] == "1.0"


class TestNameWithASpace:
    """The line protocol splits on spaces; an advertised name may hold one (#415)."""

    def test_a_sensor_line_keeps_the_whole_name(self):
        """+sensor writes the name last."""
        event = parse_line("+sensor t=1 idx=0 addr=E4:1C:7B:02:9A:11 type=1 rssi=-60 "
                           "seen=3 mfr= sr= name=KAPPA 5C1712 V11")
        assert event.get("name") == "KAPPA 5C1712 V11"
        assert set(event.fields) == {"t", "idx", "addr", "type", "rssi", "seen",
                                     "mfr", "sr", "name"}

    def test_an_advertising_line_keeps_the_name_and_the_data_after_it(self):
        """+adv writes data= after the name."""
        event = parse_line("+adv t=1 addr=E4:1C:7B:02:9A:11 type=1 rssi=-60 pdu=0 ch=37 "
                           "name=KAPPA X data=020106")
        assert event.get("name") == "KAPPA X"
        assert event.get("data") == "020106"
        assert "X" not in event.fields

    def test_a_select_reply_keeps_the_name_and_the_field_after_it(self):
        reply = parse_line("ok addr=E4:1C:7B:02:9A:11 type=1 name=KAPPA X known=1")
        assert reply.fields["name"] == "KAPPA X"
        assert reply.fields["known"] == "1"

    def test_the_spacing_inside_the_name_is_kept(self):
        assert parse_fields("name=A  B   C")["name"] == "A  B   C"

    def test_trailing_spaces_of_a_last_name_are_kept(self):
        """Only the line end comes off a line, not the name's own spaces (#430)."""
        assert parse_fields("name=A B   ")["name"] == "A B   "

    def test_positional_words_before_the_name_are_still_their_own_tokens(self):
        fields = parse_fields("Nordic PCA10059 name=A B")
        assert fields["Nordic"] == "" and fields["PCA10059"] == ""
        assert fields["name"] == "A B"

    def test_an_empty_name_followed_by_a_field_stays_empty(self):
        fields = parse_fields("name= rssi=-90")
        assert fields["name"] == "" and fields["rssi"] == "-90"

    def test_a_name_part_holding_an_equals_in_a_line_of_another_shape_is_read_as_a_field(self):
        """The limit of the recovery, for a shape the firmware does not write."""
        fields = parse_fields("name=KAPPA a=b")
        assert fields["name"] == "KAPPA" and fields["a"] == "b"

    def test_a_name_part_reusing_a_real_key_does_not_overwrite_it_in_an_advertising_line(self):
        """+adv ends in data=, so everything before it is the name (#430)."""
        event = parse_line("+adv t=1 addr=E4:1C:7B:02:9A:11 name=A data=zz data=0201")
        assert event.get("name") == "A data=zz"
        assert event.get("data") == "0201"
        assert event.repeated == ()

    def test_a_name_part_holding_t_does_not_overwrite_the_timestamp(self):
        """The case the QA review of PR #416 found (F2, #430)."""
        event = parse_line("+adv t=1 addr=E4:1C:7B:02:9A:11 type=1 rssi=-60 pdu=0 ch=37 "
                           "name=A t=99 data=ff")
        assert event.timestamp_us == 1
        assert event.get("name") == "A t=99"
        assert event.get("data") == "ff"
        assert event.repeated == ()

    @pytest.mark.parametrize("line,key", [
        ("ok addr=E4:1C:7B:02:9A:11 type=1 name=A known=9 known=1", "known"),
        ("ok addr=E4:1C:7B:02:9A:11 type=1 name=A type=2 connected=1", "type"),
    ])
    def test_a_name_part_holding_a_reply_key_is_kept_in_the_name(self, line, key):
        """The select and selected replies end in known= and connected= (#430)."""
        reply = parse_line(line)
        assert reply.fields["name"].startswith("A %s=" % key)
        assert reply.fields["type"] == "1"
        assert reply.repeated == ()

    def test_a_repeated_key_in_a_line_of_another_shape_is_reported(self):
        """Where the name's end cannot be found, an overwrite is not silent (#430)."""
        event = parse_line("+adv t=1 name=A t=99 rssi=-60")
        assert event.repeated == ("t",)
        assert event.get("name") == "A"

    def test_a_line_with_each_key_once_reports_nothing(self):
        assert parse_line("+adv t=1 addr=E4:1C:7B:02:9A:11 name=A B data=ff").repeated == ()
        assert parse_line("ok scanning=1 ms=3000").repeated == ()

    @pytest.mark.parametrize("line,name", [
        ("+sensor t=1 idx=0 sr= name=A \n", "A "),
        ("+sensor t=1 idx=0 sr= name=A  \r\n", "A  "),
        ("+sensor t=1 idx=0 sr= name=   ", "   "),
        ("+adv t=1 name=A  data=ff", "A "),
        ("+adv t=1 name=   data=ff", "  "),
        ("ok addr=E4:1C:7B:02:9A:11 type=1 name=A  known=1", "A "),
    ])
    def test_trailing_spaces_of_a_name_are_kept(self, line, name):
        """BLE-FR-001: the host keeps the whole name, trailing spaces too (F3, #430)."""
        parsed = parse_line(line)
        assert parsed.fields["name"] == name
        assert name_has_space(parsed.fields["name"])

    def test_a_name_of_spaces_only_is_not_the_same_as_no_name(self):
        assert parse_line("+sensor t=1 idx=0 name= ").get("name") == " "
        assert parse_line("+sensor t=1 idx=0 name=").get("name") == ""

    def test_a_sensor_line_keeps_a_name_part_holding_an_equals(self):
        """+sensor writes the name last, so the rest of the line is the name."""
        event = parse_line("+sensor t=1 idx=0 addr=E4:1C:7B:02:9A:11 type=1 rssi=-60 "
                           "seen=3 mfr= sr= name=KAPPA a=b  c")
        assert event.get("name") == "KAPPA a=b  c"
        assert "a" not in event.fields

    def test_a_sensor_line_with_an_empty_name_keeps_it_empty(self):
        event = parse_line("+sensor t=1 idx=0 addr=E4:1C:7B:02:9A:11 sr= name=")
        assert event.get("name") == "" and event.get("sr") == ""

    def test_a_sensor_line_with_no_name_field_still_parses(self):
        event = parse_line("+sensor t=1 idx=0 addr=E4:1C:7B:02:9A:11")
        assert "name" not in event.fields and event.integer("idx") == 0

    def test_a_key_ending_in_name_is_not_the_name(self):
        """Only a token that starts with name= is the name field."""
        event = parse_line("+sensor t=1 idx=0 surname=X name=A B")
        assert event.get("surname") == "X" and event.get("name") == "A B"

    @pytest.mark.parametrize("name,expected", [
        ("KAPPA_5C1712_V11.00.0000X", False),
        ("", False),
        (None, False),
        ("KAPPA 5C1712", True),
        ("KAPPA\t5C1712", True),
    ])
    def test_a_spaced_name_is_recognised(self, name, expected):
        assert name_has_space(name) is expected


#: The dongle firmware's sources, which write every line that carries a name.
_FIRMWARE = Path(__file__).resolve().parents[3] / "firmware" / "nordic_dongle" / "src"

#: A C string literal holding a ``name=`` field.
_NAMED_FORMAT = re.compile(r'"([^"\n]*\bname=[^"\n]*)"')


def _named_formats():
    """Each format string in the firmware that writes a ``name=`` field."""
    found = []
    for source in ("cmd_parser.c", "ble_scanner.c"):
        text = (_FIRMWARE / source).read_text(encoding="utf-8")
        found.extend((source, match.group(1)) for match in _NAMED_FORMAT.finditer(text))
    return found


class TestFirmwareFieldOrder:
    """The parser relies on where the firmware writes the name (F5, #430).

    A firmware change that adds a field after ``name=`` in ``+sensor``, or a
    new line shape around the name, fails here rather than being absorbed
    into the name without notice.
    """

    def test_the_firmware_formats_are_found(self):
        sources = {source for source, _ in _named_formats()}
        assert sources == {"cmd_parser.c", "ble_scanner.c"}

    def test_the_sensor_line_writes_the_name_last(self):
        sensor = [text for _, text in _named_formats() if text.startswith("+sensor ")]
        assert len(sensor) == 1
        assert sensor[0].endswith(" name=%s")
        assert protocol._NAME_LAST_EVENTS == frozenset({"sensor"})

    def test_every_other_name_is_followed_by_one_known_last_field(self):
        """Each other line ends in one field the parser knows comes after the name."""
        after = []
        for source, text in _named_formats():
            if text.startswith("+sensor "):
                continue
            tail = re.split(r"\bname=(?:%s)?", text, maxsplit=1)[1]
            assert re.fullmatch(r" (\w+)=\S*", tail), (source, text)
            after.append(tail.split("=")[0].strip())
        assert set(after) == protocol._FIELDS_AFTER_NAME


class TestHex:
    def test_round_trip(self):
        assert from_hex(to_hex(b"\x00\xff\x10")) == b"\x00\xff\x10"

    def test_text_is_encoded_as_utf8(self):
        assert encode_payload("version") == b"version".hex()

    def test_bytes_are_encoded_directly(self):
        assert encode_payload(b"\x01\x02") == "0102"

    def test_bad_hex_names_the_value(self):
        with pytest.raises(DongleProtocolError, match="where hex was expected"):
            from_hex("nothex")

    def test_odd_length_hex_is_rejected(self):
        with pytest.raises(DongleProtocolError):
            from_hex("abc")


class TestAddresses:
    def test_normalised_to_upper_case(self):
        assert normalise_address("e4:1c:7b:02:9a:11") == "E4:1C:7B:02:9A:11"

    def test_a_type_suffix_is_dropped_from_the_address(self):
        assert normalise_address("E4:1C:7B:02:9A:11/1") == "E4:1C:7B:02:9A:11"

    def test_the_type_can_be_read_back(self):
        assert address_type_of("E4:1C:7B:02:9A:11/0") is AddressType.PUBLIC
        assert address_type_of("E4:1C:7B:02:9A:11") is None

    def test_formatting_appends_the_type(self):
        assert format_address("e4:1c:7b:02:9a:11", 1) == "E4:1C:7B:02:9A:11/1"

    @pytest.mark.parametrize(
        "text",
        ["", "not an address", "E4:1C:7B:02:9A", "E4:1C:7B:02:9A:11:22", "GG:1C:7B:02:9A:11"],
    )
    def test_a_malformed_address_says_what_was_expected(self, text):
        with pytest.raises(DongleProtocolError, match="six colon-separated octets"):
            normalise_address(text)
