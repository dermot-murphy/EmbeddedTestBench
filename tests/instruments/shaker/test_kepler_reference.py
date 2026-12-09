"""The Kepler plugin's reference accelerometer, against a scripted dongle.

The plugin reads a Kepler sensor's KX134 with the screen routine and its live
data download (#246). These tests give it the replies the bench sensor
5C314E gave, and check the requests it sends, that it sends only reads and
the screen routine, and how it turns the download into g.

Traces to: SHAKER-FR-012, SWE4-UT-SHAKERKEP.
"""

from __future__ import annotations

import math
import importlib

import pytest

from benchtools.core.errors import ConfigurationError, InstrumentError
from benchtools.instruments.nordic_dongle.latency import ResponseSample
from benchtools.instruments.shaker import REFERENCE_HOOK, Shaker, check_reference
from tests.kepler_plugin import PLUGIN

reference = importlib.import_module(PLUGIN.module + ".reference")


def frames_of(counts):
    """Big-endian int16 counts split into 244-byte notifications."""
    data = b"".join(int(value).to_bytes(2, "big", signed=True) for value in counts)
    return tuple(data[index:index + 244] for index in range(0, len(data), 244))


class ScriptedDongle:  # pylint: disable=too-many-instance-attributes
    """Answers as the sensor does; records what it was asked."""

    def __init__(self, peak_counts=200, frequency=10.0, short=0, scale="1"):
        self.requests = []
        self.peak = peak_counts
        self.frequency = frequency
        self.short = short
        self.scale = scale
        self.settings = "200,4096"
        self.is_linked = False
        self.closed = False
        self.scanned = None

    def scan(self, duration, address):
        self.scanned = (duration, address)

    def select(self, address):
        self.selected = address  # pylint: disable=attribute-defined-outside-init

    def open_link(self, connect_timeout):
        self.is_linked = connect_timeout > 0

    def close_link(self):
        self.is_linked = False

    def close(self):
        self.closed = True

    def command(self, request, timeout=3.0, frame_window=0.0):
        self.requests.append((request, timeout, frame_window))
        replies = {
            "RD ID": "ACK rd id = 0x5C314E",
            "RD VERSION": "ACK rd version = V11.05.0000",
            "RD SHA": "ACK rd sha = 2f34ccd99",
            "RD MODE": "ACK rd mode = NORMAL",
            "RD SCREEN-SETTINGS": "ACK rd screen-settings = %s" % self.settings,
            "ROUTINE SCREEN RESULTS": "ACK routine screen = COMPLETE",
            "RD LIVEDATA-SAMP-SCALE": "ACK rd livedata-samp-scale = %s" % self.scale,
            "RD SCREEN-VEL-RMS": "ACK rd screen-vel-rms = 0.74,0.61,5.42 mm/s",
        }
        if request.startswith("ROUTINE SCREEN START"):
            _, _, _, rate, count = request.split()
            self.rate, self.count = int(rate), int(count)  # pylint: disable=attribute-defined-outside-init
            self.settings = "%s,%s" % (rate, count)
            return ResponseSample(request, b"ACK routine screen = STARTED")
        if request.startswith("RD LIVEDATA-") and request != "RD LIVEDATA-SAMP-SCALE":
            counts = [self.peak * math.sin(2 * math.pi * self.frequency * n / self.rate)
                      for n in range(self.count)]
            frames = frames_of(counts)
            if self.short:
                frames = frames[:-1]
                self.short -= 1
            text = "ACK rd livedata-%s = %d Samples" % (request[-1].lower(), self.count)
            return ResponseSample(request, text.encode(), extra_frames=frames)
        return ResponseSample(request, replies[request].encode())


def opened(dongle, **options):
    """A reference on *dongle*, opened through the plugin's hook."""
    return PLUGIN.hooks[REFERENCE_HOOK](dongle=dongle, address="E4:69:B9:0F:6B:3C", **options)


class TestReference:
    def test_the_hook_is_registered(self):
        assert PLUGIN.hooks[REFERENCE_HOOK] is reference.open_reference

    def test_opening_links_and_reads_the_sensor(self):
        dongle = ScriptedDongle()
        found = opened(dongle)
        assert dongle.scanned == (20.0, "E4:69:B9:0F:6B:3C") and dongle.is_linked
        assert [item[0] for item in dongle.requests] == [
            "RD ID", "RD VERSION", "RD SHA", "RD MODE", "RD SCREEN-SETTINGS"]
        assert found.settings_found == (200, 4096)
        assert found.describe() == {"kind": "kepler-screen", "axis": "z",
                                    "id": "ACK rd id = 0x5C314E",
                                    "version": "ACK rd version = V11.05.0000",
                                    "traceable": False}
        assert check_reference(found) is found

    def test_a_capture_at_10_hz(self):
        dongle = ScriptedDongle(peak_counts=100, frequency=10.0)
        found = opened(dongle)
        capture = found.capture(10.0)
        sent = [item[0] for item in dongle.requests[5:]]
        assert sent == ["ROUTINE SCREEN START 200 1024", "ROUTINE SCREEN RESULTS",
                        "RD LIVEDATA-SAMP-SCALE", "RD LIVEDATA-Z", "RD SCREEN-VEL-RMS"]
        assert dongle.requests[6][1] == pytest.approx(1024 / 200 + 15)
        assert capture.rate_hz == 200 and len(capture.samples) == 1024
        assert capture.range_g == 16.0
        assert max(capture.samples) == pytest.approx(100 * 16 / 32768, rel=1e-3)
        assert capture.details["sensor_velocity_rms_mm_s"] == [0.74, 0.61, 5.42]

    def test_a_capture_at_159_hz_and_another_scale(self):
        dongle = ScriptedDongle(frequency=159.2, scale="2")
        capture = opened(dongle, axis="x").capture(159.2)
        assert "ROUTINE SCREEN START 1600 8192" in [item[0] for item in dongle.requests]
        assert "RD LIVEDATA-X" in [item[0] for item in dongle.requests]
        assert capture.range_g == 32.0 and capture.axis == "x"

    def test_a_short_download_is_asked_again(self):
        dongle = ScriptedDongle(short=1)
        capture = opened(dongle).capture(10.0)
        asked = [item for item in dongle.requests if item[0] == "RD LIVEDATA-Z"]
        assert len(asked) == 2 and asked[1][2] == 2 * asked[0][2]
        assert len(capture.samples) == 1024

    def test_a_download_that_stays_short_is_an_error(self):
        with pytest.raises(InstrumentError, match="bytes of live data"):
            opened(ScriptedDongle(short=2)).capture(10.0)

    def test_restoring_the_settings_found(self):
        dongle = ScriptedDongle()
        found = opened(dongle)
        found.capture(10.0)
        assert found.restore_settings() == (200, 4096)
        assert dongle.settings == "200,4096"

    def test_only_reads_and_the_screen_routine_are_sent(self):
        found = opened(ScriptedDongle())
        for request in ("WR RMS-FMIN 7", "ECURESET HARD", "ROUTINE CONFIG START FACTORY"):
            with pytest.raises(ConfigurationError):
                found.ask(request)

    @pytest.mark.parametrize("options, message", [
        ({"address": ""}, "address"), ({"address": "E4", "resource": ""}, "resource"),
        ({"address": "E4", "dongle": ScriptedDongle(), "axis": "w"}, "axis")])
    def test_refused(self, options, message):
        with pytest.raises(ConfigurationError, match=message):
            reference.open_reference(**options)

    def test_a_dongle_given_is_left_open(self):
        dongle = ScriptedDongle()
        opened(dongle).close()
        assert not dongle.closed

    def test_counts_to_g(self):
        assert reference.counts_to_g(b"\x7f\xff\x80\x00", 16.0) == [
            pytest.approx(16.0 * 32767 / 32768), -16.0]
        with pytest.raises(InstrumentError):
            reference.counts_to_g(b"\x00", 16.0)

    def test_unexpected_replies(self):
        dongle = ScriptedDongle(scale="9")
        with pytest.raises(InstrumentError, match="scale"):
            opened(dongle).capture(10.0)


class TestWithTheShaker:  # pylint: disable=too-few-public-methods
    def test_the_shaker_measures_through_the_kepler_reference(self):
        found = opened(ScriptedDongle(peak_counts=93, frequency=10.0))
        shaker = Shaker.connect("sim://", settle_s=0.0)
        shaker.reference = found
        try:
            result = shaker.measure(10.0)
        finally:
            shaker.close()
        # 93 counts at 16 g / 32768 = 0.0454 g peak at 10 Hz: 5.01 mm/s RMS.
        assert result.velocity_rms_mm_s == pytest.approx(5.01, rel=0.01)
