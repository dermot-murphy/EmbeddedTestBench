"""A Kepler sensor as the shaker's reference accelerometer (#246).

The bench's shaker regulates against a reference accelerometer
(:mod:`benchtools.instruments.shaker.reference`). On the bench PC the only
accelerometer on the exciter is a Kepler sensor, 5C314E, so this plugin
provides one: :func:`open_reference`, registered as the hook
``reference_accelerometer``. It reaches the sensor through a Nordic dongle
and records the sensor's KX134 with Kepler's own screen routine, read-only:

1. ``ROUTINE SCREEN START <rate> <count>`` - ``ACK routine screen = STARTED``;
   the sensor records *count* samples at *rate* Hz (50 to 3200 Hz, 1024 to
   16384 samples, 2 s to 60 s, a power of two), at its fixed +/-16 g scale;
2. ``ROUTINE SCREEN RESULTS`` - answered only when the recording ends:
   ``ACK routine screen = COMPLETE`` (``COMPLETE MACHINE OFF`` below its own
   running threshold, which is no fault here);
3. ``RD LIVEDATA-SAMP-SCALE`` - the scale index, range ``8 << index`` g;
4. ``RD LIVEDATA-<axis>`` - ``ACK rd livedata-z = <n> Samples``, then the
   samples as notifications of up to 244 bytes, big-endian signed 16-bit
   counts, ``range / 32768`` g each, as Kepler's ``gen_screen_reference.py``
   converts them;
5. ``RD SCREEN-VEL-RMS`` - the sensor's own velocity RMS per axis, kept with
   the capture for comparison.

Nothing is written to the sensor: no ``WR``, no reset, no mode change. The
screen routine does replace the sensor's last screen result and its
``RD SCREEN-SETTINGS``; :meth:`KeplerScreenReference.restore_settings`
records again with the settings found when it was opened.

Traces to: SHAKER-FR-012, CORE-FR-066, SHAKER-DD-KEPLERREF.
"""

from __future__ import annotations

import math
import re
from typing import Any, Dict, List, Optional, Tuple

from benchtools.core.errors import ConfigurationError, InstrumentError
from benchtools.instruments.shaker.reference import AccelerationCapture, capture_settings

__all__ = ["KeplerScreenReference", "open_reference", "counts_to_g", "SCREEN_RATES_HZ"]

#: The KX134 rates the screen routine takes (``APP_SCREEN_CFG_ODR_TABLE``).
SCREEN_RATES_HZ = (50, 100, 200, 400, 800, 1600, 3200)

#: Its sample counts, and how long a recording may be, in seconds.
SCREEN_SAMPLES = (1024, 16384)
SCREEN_SECONDS = (2.0, 60.0)

#: Bytes in one full sample notification.
FRAME_BYTES = 244

_SAMPLES_REPLY = re.compile(r"^ACK rd livedata-([xyz]) = (\d+) Samples$")
_SCALE_REPLY = re.compile(r"^ACK rd livedata-samp-scale = (\d+)$")
_SETTINGS_REPLY = re.compile(r"^ACK rd screen-settings = (\d+),(\d+)$")
_VEL_REPLY = re.compile(r"^ACK rd screen-vel-rms = ([-0-9.]+),([-0-9.]+),([-0-9.]+) mm/s$")


def counts_to_g(data: bytes, range_g: float) -> List[float]:
    """Big-endian signed 16-bit counts in *data* as g, at full scale *range_g*."""
    if len(data) % 2:
        raise InstrumentError("live data of %d bytes is not whole samples" % len(data))
    scale = range_g / 32768.0
    return [int.from_bytes(data[index:index + 2], "big", signed=True) * scale
            for index in range(0, len(data), 2)]


class KeplerScreenReference:
    """A Kepler sensor's accelerometer, read with its screen routine.

    :param dongle: An open :class:`~benchtools.instruments.nordic_dongle.NordicDongle`
        linked to the sensor.
    :param axis: ``x``, ``y`` or ``z``: the axis along the exciter's motion.
    :param min_seconds: The shortest recording asked for.
    :param reply_timeout: Seconds to wait for an ordinary reply.
    :param owns_dongle: Close the dongle on :meth:`close`.
    """

    #: The shaker's reference interface version this meets.
    interface_version = "1"

    def __init__(self, dongle, axis: str = "z", min_seconds: float = 5.0,
                 reply_timeout: float = 20.0, owns_dongle: bool = True) -> None:
        axis = str(axis).lower()
        if axis not in ("x", "y", "z"):
            raise ConfigurationError("the reference axis must be x, y or z, not %r" % axis)
        self.dongle = dongle
        self.axis = axis
        self.min_seconds = float(min_seconds)
        self.reply_timeout = float(reply_timeout)
        self.owns_dongle = owns_dongle
        self.found: Dict[str, str] = {}
        self.settings_found: Optional[Tuple[int, int]] = None

    # ------------------------------------------------------------------
    def ask(self, request: str, timeout: Optional[float] = None, frame_window: float = 0.0):
        """Send a read-only request and return the reply."""
        if not request.upper().startswith(("RD ", "ROUTINE SCREEN ")):
            raise ConfigurationError("the reference sends only reads and the screen "
                                     "routine, not %r" % request)
        return self.dongle.command(request, timeout=timeout or self.reply_timeout,
                                   frame_window=frame_window)

    def read_identity(self) -> Dict[str, str]:
        """``RD ID``, ``RD VERSION``, ``RD SHA``, ``RD MODE`` and ``RD SCREEN-SETTINGS``."""
        for name in ("ID", "VERSION", "SHA", "MODE", "SCREEN-SETTINGS"):
            self.found[name.lower()] = self.ask("RD %s" % name).text.strip()
        match = _SETTINGS_REPLY.match(self.found["screen-settings"])
        self.settings_found = (int(match.group(1)), int(match.group(2))) if match else None
        return dict(self.found)

    def settings_for(self, frequency_hz: float) -> Tuple[int, int]:
        """The rate and count for a tone at *frequency_hz* (the shaker's rule)."""
        rate, count = capture_settings(frequency_hz, rates=SCREEN_RATES_HZ,
                                       min_seconds=self.min_seconds, samples_range=SCREEN_SAMPLES)
        seconds = count / rate
        if not SCREEN_SECONDS[0] <= seconds <= SCREEN_SECONDS[1]:
            raise ConfigurationError("%d samples at %d Hz is %.2f s; the screen routine "
                                     "takes %g s to %g s" % ((count, rate, seconds)
                                                             + SCREEN_SECONDS))
        return rate, count

    def record(self, rate: int, count: int) -> str:
        """Run the screen routine; returns its result's text."""
        reply = self.ask("ROUTINE SCREEN START %d %d" % (rate, count)).text.strip()
        if reply != "ACK routine screen = STARTED":
            raise InstrumentError("the sensor did not start a recording: %r" % reply)
        wait = min(count / float(rate) + 15.0, 60.0)
        result = self.ask("ROUTINE SCREEN RESULTS", timeout=wait).text.strip()
        if not result.startswith("ACK routine screen = COMPLETE"):
            raise InstrumentError("the recording did not complete: %r" % result)
        return result

    def download(self, count: int) -> Tuple[List[float], float, int]:
        """The axis's samples in g, the range in g and the scale index."""
        scale = self.ask("RD LIVEDATA-SAMP-SCALE").text.strip()
        match = _SCALE_REPLY.match(scale)
        if match is None or int(match.group(1)) > 3:
            raise InstrumentError("unexpected scale reply %r" % scale)
        index = int(match.group(1))
        range_g = float(8 << index)
        frames = int(math.ceil(2.0 * count / FRAME_BYTES))
        window = 2.0 + 0.15 * frames
        for _ in range(2):
            reply = self.ask("RD LIVEDATA-%s" % self.axis.upper(), frame_window=window)
            match = _SAMPLES_REPLY.match(reply.text.strip())
            if match is None or int(match.group(2)) != count:
                raise InstrumentError("unexpected live data reply %r for %d samples"
                                      % (reply.text, count))
            data = b"".join(reply.extra_frames)
            if len(data) == 2 * count:
                return counts_to_g(data, range_g), range_g, index
            window *= 2.0
        raise InstrumentError("%d of %d bytes of live data arrived" % (len(data), 2 * count))

    def capture(self, frequency_hz: float) -> AccelerationCapture:
        """Record and download the axis, settings chosen for *frequency_hz*."""
        rate, count = self.settings_for(frequency_hz)
        result = self.record(rate, count)
        samples, range_g, index = self.download(count)
        details: Dict[str, Any] = {"rate_hz": rate, "samples": count, "result": result,
                                   "scale_index": index}
        velocity = self.ask("RD SCREEN-VEL-RMS").text.strip()
        match = _VEL_REPLY.match(velocity)
        if match:
            details["sensor_velocity_rms_mm_s"] = [float(value) for value in match.groups()]
        return AccelerationCapture(tuple(samples), float(rate), self.axis, range_g, details)

    def restore_settings(self) -> Optional[Tuple[int, int]]:
        """Record once with the screen settings found when opened, so that
        ``RD SCREEN-SETTINGS`` reads as it did. Returns them, or None."""
        if self.settings_found is not None:
            self.record(*self.settings_found)
        return self.settings_found

    def describe(self) -> Dict[str, Any]:
        """What this reference is: the sensor's identity and the axis.

        A Kepler sensor is a product, not a reference accelerometer with a
        calibration certificate: it is not traceable, and its mass and its
        own uncertainty are not known."""
        return {"kind": "kepler-screen", "axis": self.axis,
                "id": self.found.get("id", ""), "version": self.found.get("version", ""),
                "traceable": False}

    def close(self) -> None:
        """Close the link and the dongle if this reference opened them."""
        if not self.owns_dongle:
            return
        try:
            self.dongle.close_link()
        except Exception:  # pylint: disable=broad-exception-caught  # close never raises
            pass
        self.dongle.close()


def open_reference(resource: str = "", address: str = "", axis: str = "z",  # pylint: disable=too-many-arguments
                   *, dongle=None, scan_s: float = 20.0, connect_s: float = 60.0,
                   timeout: float = 10.0, min_seconds: float = 5.0,
                   reply_timeout: float = 20.0) -> KeplerScreenReference:
    """Open a Kepler sensor as a reference: the hook ``reference_accelerometer``.

    :param resource: The dongle's port (``COM10``), opened here; or
    :param dongle: an open dongle to use, left open on close.
    :param address: The sensor's BLE address, such as ``E4:69:B9:0F:6B:3C``.
    :param axis: The sensor axis along the exciter's motion.
    """
    if not address:
        raise ConfigurationError("a Kepler reference needs the sensor's BLE 'address'")
    owns = dongle is None
    if owns:
        if not resource:
            raise ConfigurationError("a Kepler reference needs the dongle's 'resource'")
        from benchtools.instruments.nordic_dongle import NordicDongle  # pylint: disable=import-outside-toplevel
        dongle = NordicDongle.connect(resource, timeout=timeout)
    reference = KeplerScreenReference(dongle, axis=axis, min_seconds=min_seconds,
                                      reply_timeout=reply_timeout, owns_dongle=owns)
    try:
        if owns or not dongle.is_linked:
            dongle.scan(duration=scan_s, address=address)
            dongle.select(address)
            dongle.open_link(connect_timeout=connect_s)
        reference.read_identity()
    except Exception:
        reference.close()
        raise
    return reference
