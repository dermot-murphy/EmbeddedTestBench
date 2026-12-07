# pylint: disable=too-many-lines  # one instrument and its records; split is its own change
"""The Nordic BLE dongle as a bench instrument.

What it is for: making a sensor's radio behaviour assertable. Four things the
bench needs and cannot get from a phone app:

* **Scan and select.** Find the sensors in range, pick the one under test, and
  keep that choice for the rest of the suite.
* **Command and response over BLE UART.** Drive the sensor's console the way
  firmware does, and read what it answers.
* **Time until response.** Measured on the dongle's microsecond clock, with the
  connection interval reported beside it so the figure can be read correctly.
* **Advertising profile.** Every beacon timestamped at the radio, so intervals,
  gaps and duty cycle are about the sensor rather than about USB.

It is not a SCPI instrument, so it implements
:class:`~benchtools.core.instrument.Instrument` directly - the same seam the
J-Link probe uses.

Traces to: BLE-FR-001 .. BLE-FR-062, BLE-FR-122, BLE-ARC-001, BLE-DD-DONGLE, BLE-DD-FIRMWARE.
"""

from __future__ import annotations

import logging
import math
import re
import time
from dataclasses import dataclass
from typing import Any, Callable, Dict, List, Optional, Tuple, Union

from ...analysis.samples import NUMBER, SampleSet, extract_number
from ...core.events import log_event
from ...core.errors import (
    BenchToolsError,
    ConfigurationError,
    InstrumentError,
    MeasurementError,
)
from ...core.instrument import Instrument, InstrumentIdentity
from ...core.paths import input_paths
from ...core.transport.base import Transport
from ...core.transport.factory import open_transport
from .script import CommandScript, load_script
from .script_run import EventLog, ScriptRun, run_script
from .firmware import (
    PACKAGE_HINT,
    FirmwareBuild,
    FirmwareStatus,
    FirmwareUpdateError,
    load_build,
    parse_build_date,
    run_nrfutil,
)
from .constants import (
    DEFAULT_BAUDRATE,
    DEFAULT_COMMAND_TIMEOUT,
    DEFAULT_SCAN_MS,
    COMMAND_TIMEOUT_RANGE,
    CONNECT_ATTEMPTS,
    CONNECT_RECOVERABLE,
    CONNECT_TIMEOUT_RANGE,
    DEFAULT_CONNECT_TIMEOUT,
    DISCONNECT_EVENT_TIMEOUT,
    DONGLE_RESET_SETTLE,
    FIRMWARE_COMMAND_TIMEOUT,
    SERVICE_DISCOVERY_TIMEOUT,
    DONGLE_LIMITS,
    PROTOCOL_VERSION,
    REASON_NOT_ESTABLISHED,
    AddressType,
    DongleLimits,
    ScanFilter,
)
from .dfu import (DEFAULT_RETRIES, DfuError, DfuImage, DfuResult, SecureDfu, load_package,
                  run_images)
from .latency import LatencySource, ResponseSample, ResponseTiming
from .profile import AdvertisingEvent, AdvertisingProfile
from .protocol import (
    Event,
    encode_payload,
    format_address,
    from_hex,
    name_has_space,
    normalise_address,
)
from .session import DongleCommandError, DongleSession
from .simulator import SimulatedDongle

__all__ = ["DisconnectSample", "LinkLostError", "NordicDongle", "Sensor"]


class LinkLostError(InstrumentError):
    """A connection attempt the dongle ended with ``+disc``, and why.

    :param reason: The reason the dongle gave, as it wrote it - ``0x3e``,
        ``timeout`` - or empty if it gave none.
    """

    def __init__(self, message: str, reason: str = "") -> None:
        super().__init__(message)
        self.reason = reason

    @property
    def not_established(self) -> bool:
        """Whether the link failed to establish (HCI 0x3E): worth another try."""
        return self.reason.lower() == REASON_NOT_ESTABLISHED


@dataclass
class DisconnectSample:
    """A command after which the sensor was expected to drop the link.

    :param dongle_us: Write to disconnection, on the dongle's clock.
    :param host_s: The same, as the host saw it, including USB.
    """

    request: str
    disconnected: bool
    dongle_us: Optional[int] = None
    host_s: float = 0.0
    transmitted_us: Optional[int] = None
    disconnected_us: Optional[int] = None
    reason: str = ""


@dataclass
class Sensor:  # pylint: disable=too-many-instance-attributes
    """One device seen while scanning.

    :param index: Position in the dongle's table, which is what ``select``
        takes.
    :param seen: Advertising reports from this address during the scan.
    :param manufacturer_id: The company ID of a manufacturer-specific record
        in either payload, e.g. 0x0F55 for Sensoteq; None if none was seen.
        Protocol 1.6 (#241).
    :param scan_response: The latest scan-response payload. Empty unless the
        scan was active (``scan(active=True)``) and the sensor answered.
    """

    address: str
    name: str = ""
    address_type: AddressType = AddressType.RANDOM_STATIC
    rssi: int = 0
    index: int = 0
    seen: int = 0
    manufacturer_id: Optional[int] = None
    scan_response: bytes = b""

    @property
    def qualified_address(self) -> str:
        """Address with its type, which is what connecting needs."""
        return format_address(self.address, int(self.address_type))

    def as_dict(self) -> dict:
        """The sensor as a plain dictionary, for JSON output and reports."""
        return {
            "index": self.index,
            "address": self.address,
            "address_type": int(self.address_type),
            "name": self.name,
            "rssi": self.rssi,
            "seen": self.seen,
            "manufacturer_id": self.manufacturer_id,
            "scan_response": self.scan_response.hex(),
        }

    def __str__(self) -> str:
        return "%d: %s %-12s %4d dBm" % (
            self.index, self.address, self.name or "(no name)", self.rssi
        )


def _sleep_until(due: float) -> None:
    """Sleep until ``perf_counter`` reaches *due*, however early a sleep returns."""
    wait = due - time.perf_counter()
    while wait > 0:
        time.sleep(wait)
        wait = due - time.perf_counter()


def _poll_slots(interval: float, duration: float) -> int:
    """How many polls ``poll_states`` makes: at 0, *interval*, ... up to *duration*."""
    try:
        interval, duration = float(interval), float(duration)
    except (TypeError, ValueError) as exc:
        raise ConfigurationError("poll_states: interval and duration are seconds") from exc
    if not math.isfinite(interval) or interval <= 0.0:
        raise ConfigurationError("poll_states: interval must be a positive number of "
                                 "seconds, not %r" % interval)
    if not math.isfinite(duration) or duration < 0.0:
        raise ConfigurationError("poll_states: duration must be a finite number of seconds, "
                                 "0 or more, not %r" % duration)
    return int(duration / interval + 1e-9) + 1


def _state_pattern(pattern: Optional[str]) -> Optional["re.Pattern[str]"]:
    """``poll_states``'s *pattern*, compiled, or None for the whole reply."""
    try:
        return re.compile(pattern) if pattern else None
    except re.error as exc:
        raise ConfigurationError("poll_states: pattern %r is not a regular expression: %s"
                                 % (pattern, exc)) from exc


def _next_slot(slot: int, slots: int, elapsed: float, interval: float) -> int:
    """The next poll after *slot*: the first whose time has not passed already.

    A slot due exactly now is still due; one due any earlier is skipped.
    """
    first_still_due = math.ceil(elapsed / interval - 1e-9)
    return max(slot + 1, min(first_still_due, slots))


def _state_of(text: str, pattern: Optional["re.Pattern[str]"]) -> Optional[str]:
    """The state a reply gives: *pattern*'s first group, or the whole reply.

    None when the pattern does not match, or its group took no part in the match.
    """
    text = text.strip()
    if pattern is None:
        return text
    match = pattern.search(text)
    if match is None:
        return None
    found = match.group(1) if pattern.groups else match.group(0)
    return None if found is None else found.strip()


def _optional_integer(text: Optional[str]) -> Optional[int]:
    """A reply or event field as an integer; None when absent or not a number."""
    try:
        return int(text) if text else None
    except ValueError:
        return None


def _smallest(values: Any) -> Optional[int]:
    """The smallest of *values* that is not None; None when there is none."""
    present = [value for value in values if value is not None]
    return min(present) if present else None


class NordicDongle(Instrument):  # pylint: disable=too-many-instance-attributes,too-many-public-methods  # one method per dongle capability, one field per link fact
    """A Nordic nRF52840 dongle running the BenchTools bench firmware.

    :param transport: An open transport to the dongle's serial port.
    :param timeout: Default seconds to wait for a reply.
    :param limits: The firmware's capability envelope.
    :param auto_check_errors: Unused here; the link reports every failure in
        its reply, so there is no error queue to poll.
    """

    SIMULATOR_CLASS = SimulatedDongle
    MODEL_NAME = "Nordic dongle"
    EVENT_SOURCE = "BLE"

    def __init__(
        self,
        transport: Transport,
        timeout: float = 5.0,
        limits: Optional[DongleLimits] = None,
        auto_check_errors: bool = True,
    ) -> None:
        super().__init__(auto_check_errors=auto_check_errors)
        self._transport = transport
        self._limits = limits if limits is not None else DONGLE_LIMITS
        self._session = DongleSession(transport, timeout=timeout)
        self._adopt(transport, self._session)
        self._sensors: List[Sensor] = []
        self._selected: Optional[Sensor] = None
        self._connected = False
        self._connection_interval_us = 0
        #: When the last link became ready, on the clock the S2-LP driver
        #: stamps its packets with (#243).
        self._link_opened_s: Optional[float] = None
        self._firmware_protocol = ""
        self._firmware_version = ""
        self._firmware_built = ""
        self._expected_firmware: Optional[FirmwareBuild] = None
        self._allow_incompatible_protocol = False

    # ------------------------------------------------------------------
    # Connection
    # ------------------------------------------------------------------
    @classmethod
    @input_paths("firmware")
    def connect(  # pylint: disable=too-many-arguments,too-many-positional-arguments  # connect options of the instrument API
        cls,
        resource: str = "sim://",
        baudrate: int = DEFAULT_BAUDRATE,
        timeout: float = 5.0,
        log_path: Optional[str] = None,
        limits: Optional[DongleLimits] = None,
        firmware: Union[str, "FirmwareBuild", None] = None,
        require_firmware: bool = False,
        update_firmware: bool = False,
        initialise: bool = True,
        **_ignored,
    ) -> "NordicDongle":
        """Open a dongle.

        :param resource: ``sim://`` for the simulator, or a serial port:
            ``COM5``, ``serial://COM5``, ``/dev/ttyACM0``,
            ``serial://socket://bench-pc:4001`` for a port published over TCP,
            which is how a container reaches a dongle on another machine.
        :param baudrate: Line rate. A USB CDC port ignores it.
        :param log_path: Start logging the session to this file immediately, so
            the connection dialogue is in the log too.
        :param firmware: The build the dongle is expected to be running: a
            :class:`~benchtools.instruments.nordic_dongle.firmware.FirmwareBuild`,
            a manifest path, or a directory containing one. A bench
            configuration usually names the firmware build directory here.
        :param require_firmware: Refuse to connect to a dongle running anything
            else. Use on a bench whose results are evidence.
        :param update_firmware: Flash the expected build when the dongle is
            running something else. Implies *require_firmware*.
        :param initialise: Open the link and identify. False to construct
            without talking to it.
        """
        target = cls._normalise_resource(resource)
        transport = open_transport(
            target,
            timeout=timeout,
            open_now=False,
            responder_factory=cls.SIMULATOR_CLASS,
            **({"baudrate": baudrate} if target.startswith("serial://") else {}),
        )
        instrument = cls(transport, timeout=timeout, limits=limits)
        instrument._expected_firmware = load_build(firmware)
        # A dongle too old to talk to is still a dongle that can be updated.
        instrument._allow_incompatible_protocol = bool(update_firmware)
        if log_path:
            instrument._session.log_to(log_path)
        if initialise:
            instrument.initialise()
            if update_firmware:
                instrument.ensure_firmware()
            elif require_firmware:
                status = instrument.check_firmware()
                if not status.matches:
                    instrument.close()
                    raise InstrumentError(
                        "the dongle is not running the expected firmware: %s. "
                        "Flash it (make dfu, then nrfutil dfu usb-serial), or "
                        "pass update_firmware=True to have the driver do it."
                        % status.describe()
                    )
        return instrument

    @staticmethod
    def _normalise_resource(resource: str) -> str:
        """Accept a bare port name as a serial port rather than a host name.

        Without this, ``COM5`` would be parsed as a network host, because that
        is the sensible default for instruments generally and exactly wrong for
        this one.
        """
        text = (resource or "").strip()
        if not text:
            return "sim://"
        lowered = text.lower()
        if "://" in text or lowered in ("sim", "mock"):
            return text
        return "serial://%s" % text

    @property
    def transport(self) -> Transport:
        """The link to the dongle."""
        return self._transport

    def _open(self) -> None:
        self.transport.open()
        self._session.start()

    def _close(self) -> None:
        try:
            if self._connected:
                self._session.execute("disconnect", allow_error=True, timeout=1.0)
        except BenchToolsError:                 # pragma: no cover - best effort
            self._logger.debug("could not disconnect cleanly", exc_info=True)
        self._session.close()
        self.transport.close()

    @property
    def is_open(self) -> bool:
        return self.transport.is_open

    def _post_open(self) -> None:
        """Identify the firmware and check it speaks a protocol we know."""
        identity = self._read_identity()
        self._identity = identity
        self._check_protocol()

    def _check_protocol(self) -> None:
        """Refuse an incompatible protocol; report a merely different one.

        Compared by major version. A differing minor means one side has commands
        the other has not, which is survivable: the missing ones fail
        individually with "unknown command", which says what is wrong. A
        differing major means a command means something else, which is not.

        A dongle running old firmware must stay reachable enough to be
        *updated*, so an incompatible one is still opened when the caller has
        asked for an update - otherwise the driver could refuse to talk to the
        very dongle it is meant to fix.
        """
        reported = self._firmware_protocol
        if not reported or reported == PROTOCOL_VERSION:
            return

        theirs = reported.split(".")[0]
        ours = PROTOCOL_VERSION.split(".", maxsplit=1)[0]
        advice = (
            "Rebuild and reflash firmware/nordic_dongle - or connect with "
            "update_firmware=True and a firmware= build, and the driver will "
            "do it."
        )
        if theirs != ours:
            if self._allow_incompatible_protocol:
                self._logger.warning(
                    "the dongle speaks protocol %s and this driver speaks %s; "
                    "continuing because an update was requested",
                    reported, PROTOCOL_VERSION,
                )
                return
            raise InstrumentError(
                "the dongle speaks protocol %s and this driver speaks %s, "
                "which are not compatible. %s" % (reported, PROTOCOL_VERSION, advice)
            )

        self._logger.warning(
            "the dongle speaks protocol %s and this driver speaks %s: commands "
            "one side lacks will be refused individually. %s",
            reported, PROTOCOL_VERSION, advice,
        )

    def _read_identity(self) -> InstrumentIdentity:
        reply = self._session.execute("ver")
        fields = reply.fields
        self._firmware_protocol = fields.get("proto", "")
        self._firmware_version = fields.get("fw", "")
        self._firmware_built = fields.get("built", "")
        # "ok Nordic PCA10059 proto=1.0 uptime_us=... dropped=..." - the first
        # two tokens are positional, so they arrive as valueless keys.
        positional = [key for key, value in fields.items() if value == ""]
        manufacturer = positional[0] if positional else "Nordic"
        model = positional[1] if len(positional) > 1 else self._limits.model
        # The firmware field is the build, not the protocol: it is what a
        # reader of a report needs to know which dongle produced the numbers.
        firmware = self._firmware_version or self._firmware_protocol
        if self._firmware_version and self._firmware_built:
            firmware = "%s (built %s)" % (self._firmware_version, self._firmware_built)
        return InstrumentIdentity(
            raw=reply.raw[3:] if reply.raw.startswith("ok ") else reply.raw,
            manufacturer=manufacturer,
            model=model,
            serial_number="",
            firmware=firmware,
        )

    # ------------------------------------------------------------------
    @property
    def session(self) -> DongleSession:
        """The command session, for anything this driver does not wrap."""
        return self._session

    @property
    def limits(self) -> DongleLimits:
        """The firmware's capability envelope."""
        return self._limits

    @property
    def protocol_version(self) -> str:
        """The protocol version the dongle reported."""
        return self._firmware_protocol

    def _start_connect(self, connect_timeout: float) -> int:
        """Check the window, clear stale link events, and send ``connect``.

        A refusal that says the dongle is in the wrong state is recovered from
        here (:meth:`_recover_connect`); any other refusal raises.

        :returns: The dongle's clock just before the ``connect`` that was
            accepted. A link event stamped earlier belongs to an earlier link.
        """
        low, high = CONNECT_TIMEOUT_RANGE
        if not low <= connect_timeout <= high:
            raise ConfigurationError(
                "connect_timeout must be between %.0f and %.0f s, not %r"
                % (low, high, connect_timeout)
            )
        if not self._protocol_at_least(1, 2):
            self._logger.warning(
                "the dongle speaks protocol %s, which has a fixed 5 s connect "
                "window; update its firmware to set one",
                self._firmware_protocol or "unknown",
            )

        started_us, reply = self._send_connect(connect_timeout)
        if not reply.ok and reply.error in CONNECT_RECOVERABLE:
            started_us, reply = self._recover_connect(connect_timeout, reply)
        if not reply.ok:
            raise DongleCommandError("connect", reply.error, reply.text)
        return started_us

    def _send_connect(self, connect_timeout: float):
        """Clear stale link events and send ``connect`` once.

        :returns: ``(started_us, reply)``: the dongle's clock just before the
            command, and its reply, which may be a refusal.
        """
        # Read what has already arrived before discarding it: a +disc still in
        # the port's buffer would otherwise be read as this attempt's outcome.
        self._session.poll()
        self._session.take_events("conn")
        self._session.take_events("disc")
        started_us = self.dongle_time_us()
        if self._protocol_at_least(1, 2):
            reply = self._session.execute(
                "connect", "timeout=%d" % round(connect_timeout * 1000.0), allow_error=True
            )
        else:
            reply = self._session.execute("connect", allow_error=True)
        return started_us, reply

    def _recover_connect(self, connect_timeout: float, refusal):
        """Bring a dongle that refused ``connect`` back to a state that accepts it.

        Seen on hardware (#251): after a sensor reset, a connection the host had
        given up on was still being made in the dongle, and every ``connect``
        was refused until the dongle was reset by hand. First ``disconnect``,
        which ends a link and, from protocol 1.5, a connection still being made.
        If ``connect`` is still refused, reset the dongle and select the sensor
        again. Each step is logged as a ``ble_connect_recovery`` record.

        :returns: ``(started_us, reply)`` of the last ``connect`` sent.
        """
        sensor = self._require_selected()

        def record(text: str, step: str, reply) -> None:
            log_event(self._logger, "ble_connect_recovery", text,
                      {"address": sensor.address, "step": step,
                       "refusal": reply.error.name if reply.error else "",
                       "text": reply.text},
                      level=logging.WARNING)
            self._session.note(text)

        record("the dongle refused 'connect' (%s); sending 'disconnect' and trying again"
               % refusal.text, "disconnect", refusal)
        self._disconnect()
        started_us, reply = self._send_connect(connect_timeout)
        if reply.ok or reply.error not in CONNECT_RECOVERABLE:
            return started_us, reply

        record("the dongle still refused 'connect' (%s); resetting it and selecting %s again"
               % (reply.text, sensor.address), "reset", reply)
        self.reset(reselect=True)
        return self._send_connect(connect_timeout)

    def _protocol_at_least(self, major: int, minor: int) -> bool:
        """True when the dongle reported protocol *major*.*minor* or later."""
        try:
            reported = tuple(int(part) for part in self._firmware_protocol.split(".")[:2])
        except (AttributeError, ValueError):
            return False
        return reported >= (major, minor)

    @property
    def protocol_is_compatible(self) -> bool:
        """True when the dongle's protocol major version matches the driver's."""
        if not self._firmware_protocol:
            return False
        ours = PROTOCOL_VERSION.split(".", maxsplit=1)[0]
        return self._firmware_protocol.split(".")[0] == ours

    @property
    def firmware_version(self) -> str:
        """The firmware version the dongle reported, e.g. ``"1.4.0"``.

        Empty for firmware older than protocol 1.1, which did not report one -
        which is itself an answer: that dongle needs updating.
        """
        return self._firmware_version

    @property
    def firmware_built(self) -> str:
        """When the running firmware was built, as the dongle reports it.

        ISO 8601 UTC for a build that injected a date; a ``local:`` string for
        one that did not.
        """
        return self._firmware_built

    @property
    def firmware_built_at(self):
        """The build instant, or ``None`` if the dongle reported no clear one."""
        return parse_build_date(self._firmware_built)

    @property
    def expected_firmware(self) -> Optional[FirmwareBuild]:
        """The build this dongle is expected to be running, if one was given."""
        return self._expected_firmware

    @input_paths("firmware")
    def expect_firmware(self, firmware: Union[str, FirmwareBuild]) -> FirmwareBuild:
        """Set the build to compare against, after connecting.

        :param firmware: A build, a manifest path, or a directory holding one.
        """
        build = load_build(firmware)
        if build is None:
            raise ConfigurationError("no firmware build given")
        self._expected_firmware = build
        return build

    # ------------------------------------------------------------------
    # Firmware identity and refresh
    # ------------------------------------------------------------------
    @input_paths("firmware")
    def check_firmware(
        self,
        firmware: Union[str, FirmwareBuild, None] = None,
    ) -> FirmwareStatus:
        """Compare what the dongle is running against what was built.

        Both the version and the build date are compared. Two builds of one
        version are different firmware, and during development that is the
        common case - so comparing versions alone would call a stale dongle
        up to date.

        :param firmware: The build to compare against; the one given at connect
            time when omitted.
        :returns: A :class:`FirmwareStatus`, whose fields are plain types so a
            declarative test can assert on them.
        """
        build = load_build(firmware) or self._expected_firmware
        self.identify(refresh=True)

        status = FirmwareStatus(
            installed_version=self._firmware_version,
            installed_built=self._firmware_built,
        )
        if build is None:
            status.reason = (
                "no expected build was given, so nothing was compared. Pass "
                "firmware=<manifest or build directory> to connect(), or name "
                "it in the bench configuration."
            )
            return status

        status.expected_version = build.version
        status.expected_built = build.built
        status.package = build.package
        status.compared = True
        status.reason = status.describe()
        return status

    def enter_dfu(self, timeout: float = 2.0) -> bool:
        """Ask the dongle to reset into its bootloader.

        The link goes down and comes back as the bootloader's, so this closes
        the session. A dongle that does not answer is reported rather than
        assumed: it may already be in the bootloader, or it may be dead, and
        those need different actions from whoever is at the bench.

        :returns: True if the dongle acknowledged before resetting.
        """
        try:
            self._session.execute("dfu", timeout=timeout)
            acknowledged = True
        except BenchToolsError:
            acknowledged = False
        finally:
            self._connected = False
            try:
                self.transport.close()
            except BenchToolsError:            # pragma: no cover - already down
                pass
        return acknowledged

    @input_paths("firmware")
    def update_firmware(
        self,
        firmware: Union[str, FirmwareBuild, None] = None,
        port: Optional[str] = None,
        timeout: float = 180.0,
        settle: float = 3.0,
        flasher=None,
    ) -> FirmwareStatus:
        """Flash the expected build onto the dongle and reconnect.

        The sequence is: ask the dongle into its bootloader, run the flashing
        tool, wait for it to re-enumerate, reopen the link, and read back what
        is now running - because "the tool reported success" is not the same
        fact as "the dongle runs the build I wanted".

        :param port: Serial port the bootloader appears on. Defaults to the
            port this dongle was opened on, which is right on Linux and often
            wrong on Windows, where the bootloader takes a different COM number.
        :param timeout: Seconds ``nrfutil`` may take to flash the package
            before it is stopped and the update fails. A supplied *flasher*
            keeps its own time limit.
        :param settle: Seconds to allow for re-enumeration before reconnecting.
        :param flasher: Called as ``flasher(package, port)``; ``nrfutil`` by
            default. A test supplies its own.
        :raises FirmwareUpdateError: if the update cannot be carried out, or the
            dongle comes back running something other than the expected build.
        """
        build = load_build(firmware) or self._expected_firmware
        if build is None:
            raise ConfigurationError(
                "no firmware build given, so there is nothing to flash. Pass "
                "firmware=<manifest or build directory>."
            )
        package = build.require_package(hint=PACKAGE_HINT)
        target_port = port or getattr(self.transport, "port", None)
        if (not target_port) and (flasher is not None):
            # A supplied flasher does its own addressing - a simulated dongle
            # has no port, and requiring one would make the path untestable.
            target_port = self.transport.description
        if not target_port:
            raise ConfigurationError(
                "no serial port to flash: this dongle was opened on %r. Give "
                "port=... explicitly." % self.transport.description
            )

        self._session.note("updating firmware to %s from %s" % (build, package))
        self.enter_dfu()
        time.sleep(settle)

        if flasher is None:
            output = run_nrfutil(package, str(target_port), timeout=timeout)
        else:
            output = flasher(package, str(target_port))
        self._logger.info("nrfutil: %s", str(output).strip()[:400])

        time.sleep(settle)
        self._reopen()

        status = self.check_firmware(build)
        status.updated = True
        if not status.matches:
            raise FirmwareUpdateError(
                "the dongle was flashed but is running %s (built %s), not %s "
                "(built %s). Check the package is the one just built."
                % (
                    status.installed_version or "?",
                    status.installed_built or "unknown",
                    build.version,
                    build.built,
                )
            )
        self._session.note("firmware updated to %s" % build)
        return status

    @input_paths("firmware")
    def ensure_firmware(
        self,
        firmware: Union[str, FirmwareBuild, None] = None,
        update: bool = True,
        **update_arguments,
    ) -> FirmwareStatus:
        """Make the dongle run the expected build, flashing it if it does not.

        The call a bench makes at the start of a run: check, refresh if stale,
        and report what happened either way.

        :param update: False to check without flashing, in which case a
            mismatch raises rather than being corrected.
        """
        status = self.check_firmware(firmware)
        if status.matches or not status.compared:
            return status
        if not update:
            raise InstrumentError(
                "the dongle is not running the expected firmware and updating "
                "was not permitted: %s" % status.describe()
            )
        return self.update_firmware(firmware, **update_arguments)

    def _reopen(self) -> None:
        """Close and reopen the link, after the dongle has restarted."""
        try:
            self.transport.close()
        except BenchToolsError:                # pragma: no cover - already closed
            pass
        self._initialised = False
        self._identity = None
        self.initialise()

    # ------------------------------------------------------------------
    # Logging
    # ------------------------------------------------------------------
    def start_log(self, path: str) -> str:
        """Log every line of the session to a text file.

        Both directions, host-timestamped, flushed per line. This is the record
        a measurement is defended with, so it includes the lines the driver
        ignored as well as the ones it acted on.
        """
        return self._session.log_to(path)

    def stop_log(self) -> None:
        """Stop logging. Idempotent."""
        self._session.stop_log()

    def log_note(self, text: str) -> None:
        """Write a comment into the log."""
        self._session.note(text)

    @property
    def log_path(self) -> Optional[str]:
        """Where the session is being logged, if it is."""
        return self._session.log_path

    # ------------------------------------------------------------------
    # Discovery
    # ------------------------------------------------------------------
    def scan(
        self,
        duration: float = DEFAULT_SCAN_MS / 1000.0,
        name: Optional[str] = None,
        address: Optional[str] = None,
        active: bool = False,
        min_rssi: Optional[int] = None,
    ) -> List[Sensor]:
        """Scan for sensors and return what was found.

        :param duration: Seconds to scan.
        :param name: Keep only names containing this text.
        :param address: Keep only this address.
        :param active: Request scan responses. Needed when the name is only in
            the scan response, and it makes the dongle transmit.
        :param min_rssi: Reject anything weaker than this, in dBm.
        """
        if duration <= 0.0:
            raise ConfigurationError("scan duration must be positive, got %r" % (duration,))

        scan_filter = ScanFilter(
            name=name,
            address=normalise_address(address) if address else None,
            active=active,
            min_rssi=min_rssi,
        )
        milliseconds = int(duration * 1000.0)
        self._session.discard_events()
        self._session.execute("scan", "start", milliseconds, *scan_filter.as_arguments())
        try:
            # The scan ends when the *dongle* says it ended: the firmware stops
            # on its own timeout and reports it. Waiting for that rather than
            # for the host's clock keeps the window on the clock that the radio
            # is actually on - and lets a simulated scan complete as fast as it
            # can be read instead of sleeping for the duration.
            self._session.collect(
                duration + 1.0,
                stop=lambda event: event.name == "scan" and event.get("state") == "stopped",
            )
        finally:
            self._session.execute("scan", "stop", allow_error=True)

        return self.refresh_sensors()

    def refresh_sensors(self) -> List[Sensor]:
        """Re-read the dongle's sensor table."""
        self._session.take_events("sensor")     # discard any stale entries
        self._session.execute("list")
        found = [self._sensor_from_event(event) for event in self._session.take_events("sensor")]
        for sensor in found:
            self._report_spaced_name(sensor)
        self._sensors = sorted(found, key=lambda sensor: sensor.index)
        return list(self._sensors)

    def _report_spaced_name(self, sensor: Sensor) -> None:
        """Warn when *sensor*'s advertised name holds a space (#415).

        The host parses such a name whole, but the line protocol splits on
        spaces, so the name breaks the rule that it holds none, and a line of
        a shape the parser does not know could still cut it. It is reported
        rather than trusted silently (BLE-FR-001). A name of spaces only, or
        with a trailing space, is reported too (#430).
        """
        if not name_has_space(sensor.name):
            return
        text = ("the advertised name %r of %s contains a space; an advertised name "
                "should hold none, because the dongle's line protocol splits on "
                "spaces" % (sensor.name, sensor.address))
        log_event(self._logger, "ble_name_with_space", text,
                  {"address": sensor.address, "name": sensor.name},
                  level=logging.WARNING)
        self._session.note(text)

    @staticmethod
    def _sensor_from_event(event: Event) -> Sensor:
        return Sensor(
            index=event.integer("idx"),
            address=event.get("addr"),
            address_type=AddressType.coerce(event.integer("type", 1)),
            rssi=event.integer("rssi"),
            seen=event.integer("seen"),
            name=event.get("name"),
            manufacturer_id=int(event.get("mfr"), 16) if event.get("mfr") else None,
            scan_response=from_hex(event.get("sr")) if event.get("sr") else b"",
        )

    @property
    def sensors(self) -> List[Sensor]:
        """Sensors from the last scan."""
        return list(self._sensors)

    def find_sensor(self, text: str) -> Optional[Sensor]:
        """A sensor from the last scan, by address or by name."""
        for sensor in self._sensors:
            if sensor.name == text:
                return sensor
        try:
            wanted = normalise_address(text)
        except BenchToolsError:
            return None
        for sensor in self._sensors:
            if sensor.address.upper() == wanted:
                return sensor
        return None

    def strongest(self, sensors: Optional[List[Sensor]] = None) -> Sensor:
        """The sensor heard most strongly in the last scan.

        "Strongest" is the highest RSSI, which is received power at the
        *dongle*. It is a statement about this link at this moment - antenna
        orientation, what is between the two, and the board's own transmit
        power all move it - and not about which board is nearest or which is
        transmitting hardest. A test that needs a particular board should say
        which board (:meth:`find_sensor`); this is for the case where the
        bench holds one board and the strongest signal is the way to say so
        without writing its address into the specification.

        Ties are broken by scan index, so repeating a scan over two boards at
        equal strength selects the same one rather than alternating.

        :param sensors: Choose among these rather than the last scan's table.
        :raises InstrumentError: Nothing was heard. Selecting from an empty
            scan would otherwise fail later, at the point of connecting, and
            look like a link problem rather than an empty room.
        """
        candidates = list(self._sensors if sensors is None else sensors)
        if not candidates:
            raise InstrumentError(
                "no sensor to choose from: the last scan found nothing. Check "
                "the board is powered and advertising, and that the scan was "
                "long enough and not filtered to exclude it."
            )
        return max(candidates, key=lambda found: (found.rssi, -found.index))

    def select(self, sensor: Union[int, str, Sensor]) -> Sensor:
        """Choose the sensor later commands apply to.

        :param sensor: A :class:`Sensor`, its index in the last scan, its
            address, or its advertised name.
        """
        if isinstance(sensor, Sensor):
            target: Union[int, str] = sensor.qualified_address
        elif isinstance(sensor, int):
            target = sensor
        else:
            known = self.find_sensor(sensor)
            if known is not None:
                target = known.qualified_address
            else:
                # Not in the table: an address is still usable, a name is not,
                # because only the scan can turn a name into an address.
                target = format_address(normalise_address(sensor), None)

        reply = self._session.execute("select", target)
        chosen = Sensor(
            address=reply.fields.get("addr", ""),
            address_type=AddressType.coerce(reply.fields.get("type", 1)),
            name=reply.fields.get("name", ""),
            index=sensor if isinstance(sensor, int) else 0,
        )
        known = self.find_sensor(chosen.address) if chosen.address else None
        if known is not None:
            # The +sensor line keeps the whole name; the table entry is the
            # one the scan reported (#415).
            if known.name:
                chosen.name = known.name
            chosen.rssi = known.rssi
            chosen.seen = known.seen
            chosen.index = known.index
            chosen.manufacturer_id = known.manufacturer_id
            chosen.scan_response = known.scan_response
        self._selected = chosen
        return chosen

    def select_by_name(self, fragment: str, ignore_case: bool = True) -> Sensor:
        """Choose the strongest sensor in the last scan whose name contains *fragment*.

        The firmware's own name filter (``scan(name=...)``) is case-sensitive;
        this matches on the host, so ``"kappa"`` finds ``KAPPA_5C1712``. Scan
        first, and without a name filter if the case is not known.

        :raises ConfigurationError: if *fragment* is empty.
        :raises InstrumentError: if no sensor in the last scan matches.
        """
        if not fragment:
            raise ConfigurationError("a name fragment is needed to select by name")
        wanted = fragment.casefold() if ignore_case else fragment

        def name_of(sensor: Sensor) -> str:
            name = sensor.name or ""
            return name.casefold() if ignore_case else name

        matches = [sensor for sensor in self._sensors if wanted in name_of(sensor)]
        if not matches:
            heard = ", ".join(sensor.name for sensor in self._sensors if sensor.name) or "none"
            raise InstrumentError(
                "no sensor in the last scan has a name containing %r%s. Named "
                "sensors heard: %s. A sensor that advertises rarely needs a scan "
                "longer than its advertising interval."
                % (fragment, " (ignoring case)" if ignore_case else "", heard)
            )
        return self.select(max(matches, key=lambda sensor: sensor.rssi))

    @property
    def selected(self) -> Optional[Sensor]:
        """The sensor chosen by :meth:`select`."""
        return self._selected

    def _require_selected(self) -> Sensor:
        if self._selected is None:
            raise ConfigurationError(
                "no sensor is selected. Call scan() then select(...) first, or "
                "select an address directly."
            )
        return self._selected

    # ------------------------------------------------------------------
    # Connection to the sensor
    # ------------------------------------------------------------------
    def open_link(
        self,
        timeout: Optional[float] = None,
        connect_timeout: float = DEFAULT_CONNECT_TIMEOUT,
        attempts: int = CONNECT_ATTEMPTS,
    ) -> Sensor:
        """Connect to the selected sensor and wait for its UART service.

        On any failure the dongle is told to disconnect before this raises, so
        a half-open link cannot refuse the next attempt.

        A link that fails to establish - the dongle ends it with HCI reason
        0x3E - is tried again, up to *attempts* in all, as a command
        document's ``connect`` step does. Each failed attempt that is tried
        again is logged as a warning and a ``ble_connect_attempt`` record, so a
        flaky link stays visible (#180). Every other failure raises at once:
        a closed connect window or a missing service is about the sensor.

        :param timeout: Longest to wait for each attempt. Defaults to the
            connect window plus time for the UART service to be found.
        :param connect_timeout: How long the dongle listens for the sensor.
            Needs protocol 1.2; an older dongle keeps its own 5 s window, and
            that is logged. A sensor that advertises rarely needs longer than
            its advertising interval.
        :param attempts: Most links to try on 0x3E; 1 tries once.
        :raises ConfigurationError: if *connect_timeout* is out of range.
        :raises InstrumentError: if the sensor does not link, or links but
            does not become ready, in time. The message says which.
        """
        sensor = self._require_selected()
        self._retry_not_established(
            sensor, attempts, lambda: self._open_link_once(sensor, timeout, connect_timeout))
        return sensor

    def _retry_not_established(self, sensor: Sensor, attempts: int,
                               connect: Callable[[], object]) -> None:
        """Run *connect* again while the link fails to establish (HCI 0x3E).

        Up to *attempts* in all. Each failed attempt that is tried again is
        logged as a warning and a ``ble_connect_attempt`` record, and noted in
        the session log (#180). Every other failure, and the last attempt's,
        is raised. Used for a UART link and a bootloader's DFU link (#275).
        """
        attempts = max(1, int(attempts))
        for attempt in range(1, attempts):
            try:
                connect()
                return
            except LinkLostError as exc:
                if not exc.not_established:
                    raise
                text = ("connection attempt %d of %d to %s failed to establish (reason %s); "
                        "trying again" % (attempt, attempts, sensor.address, exc.reason))
                log_event(self._logger, "ble_connect_attempt", text,
                          {"address": sensor.address, "attempt": attempt,
                           "attempts": attempts, "reason": exc.reason},
                          level=logging.WARNING)
                self._session.note(text)
        connect()

    def _open_link_once(self, sensor: Sensor, timeout: Optional[float],
                        connect_timeout: float) -> Sensor:
        """One connection attempt: :meth:`open_link` without the retry."""
        started_us = self._start_connect(connect_timeout)
        if timeout is None:
            timeout = connect_timeout + SERVICE_DISCOVERY_TIMEOUT

        deadline = time.monotonic() + timeout
        linked = False
        try:
            while True:
                event = self._next_link_event(deadline, started_us)
                state = event.get("state")
                if event.name == "disc":
                    raise LinkLostError(
                        "could not connect to %s: the dongle reported %s%s. "
                        "A sensor that advertises rarely can fall outside the "
                        "connect window; try again, or check it is in range and "
                        "not connected to something else."
                        % (
                            sensor.address,
                            "the connection lost" if linked else "no connection",
                            " (reason %s)" % event.get("reason") if event.get("reason") else "",
                        ),
                        reason=str(event.get("reason") or ""),
                    )
                if state == "linked":
                    linked = True
                elif state == "failed":
                    raise InstrumentError(
                        "linked to %s but the dongle could not start looking for "
                        "its UART service (error %s)." % (sensor.address, event.get("error"))
                    )
                elif state == "ready":
                    ready = event
                    break
        except BenchToolsError as exc:
            self._disconnect()
            if isinstance(exc, InstrumentError):
                raise
            if linked:
                raise InstrumentError(
                    "linked to %s but its UART service did not become ready "
                    "within %.1f s. Check the sensor offers Nordic's UART service."
                    % (sensor.address, timeout)
                ) from exc
            raise InstrumentError(
                "could not connect to %s within %.1f s: the dongle reported "
                "neither a link nor a failure." % (sensor.address, timeout)
            ) from exc
        self._connected = True
        self._link_opened_s = ready.monotonic_s
        # The connection interval comes from the event, not from a later query:
        # it is the floor under every latency measured on this link, and a
        # latency reported without it cannot be read correctly.
        self._connection_interval_us = ready.integer("interval_us", 0)
        if self._connection_interval_us == 0:
            for earlier in self._session.take_events("conn"):
                self._connection_interval_us = earlier.integer("interval_us", 0)
                if self._connection_interval_us:
                    break
        return sensor

    def _next_link_event(self, deadline: float, started_us: int) -> Event:
        """The next ``+conn`` or ``+disc`` of the connection started at *started_us*.

        An event stamped earlier is the end of an earlier link, reported after
        the driver stopped waiting for it (#251), and is skipped.
        """
        while True:
            event = self._session.wait_for_event(
                ("conn", "disc"), timeout=max(deadline - time.monotonic(), 0.0)
            )
            if event.timestamp_us is None or event.timestamp_us >= started_us:
                return event
            self._logger.info("ignoring a link event from before this connect: %s", event.raw)
            self._session.note("ignored, from before this connect: %s" % event.raw)

    # ------------------------------------------------------------------
    # Firmware update of a sensor (#244)
    # ------------------------------------------------------------------
    @input_paths("package")
    def send_package(  # pylint: disable=too-many-arguments,too-many-positional-arguments,too-many-locals
        self,
        package: str,
        target: str,
        timeout: float = 180.0,
        scan_seconds: float = 5.0,
        connect_timeout: float = 15.0,
        chunk: int = 244,
        retries: int = DEFAULT_RETRIES,
        prn: int = 8,
        create_pause: float = 0.0,
        connect_attempts: int = CONNECT_ATTEMPTS,
    ) -> DfuResult:
        """Send a DFU package to a sensor in its bootloader, by Nordic Secure DFU.

        The sensor must already be in its bootloader - a Kepler sensor enters
        it on the BLE UART command ``SESSION SWDL``. Each image of the package
        (a SoftDevice and bootloader, an application) is sent over its own
        link: the bootloader resets after executing one, and is found again
        for the next.

        A refusal is a result: ``result`` is the bootloader's verdict as text -
        ``Success``, ``InvalidObject``, ``ExtendedError`` - and
        ``extended_error`` its reason, e.g. ``HwVersionFailure``, so a test can
        expect a package to be refused.

        :param package: The zip ``nrfutil pkg generate`` writes.
        :param target: The bootloader's address, or the start of its name -
            ``KAPPA_5C1712`` finds ``KAPPA_5C1712-0FDFU`` and ``KAPPA_5C1712_0FDFU``.
        :param timeout: Longest the whole transfer may take.
        :param scan_seconds: How long to look for the bootloader before each
            image; a Kepler bootloader advertises every 211 ms.
        :param connect_timeout: The connect window for each link attempt.
        :param chunk: Bytes per Packet write.
        :param retries: Times an object is sent again when its receipts or
            CRC show data was lost on the link; each retry is logged, and
            ``retries`` in the result counts them (#271).
        :param connect_attempts: Most attempts at each bootloader link when it
            fails to establish (HCI 0x3E), as :meth:`open_link` makes; each
            failed attempt is logged (#275).
        :raises InstrumentError: if the bootloader is not found, offers no DFU
            service, or stops answering, or an object is still lost after
            every retry.

        The result also says what the links allowed: ``att_mtu`` and
        ``piece_size``, the smallest the dongle reported, and per image in
        ``links``. A dongle before protocol 1.8 reports neither, and both are
        None (#274).

        Traces to: BLE-FR-121.
        """
        images = load_package(package)
        deadline = time.monotonic() + float(timeout)

        def remaining() -> float:
            left = deadline - time.monotonic()
            if left <= 0.0:
                raise DfuError("the DFU transfer did not finish within %.0f s" % timeout)
            return left

        def control(request: bytes, wait: float) -> bytes:
            return self._dfu_control(request, min(wait, remaining()))

        links: List[Dict[str, object]] = []

        def packet(data: bytes) -> None:
            remaining()
            reply = self._session.execute("dfupkt", data.hex())
            piece = _optional_integer(reply.fields.get("piece"))
            if not links or piece is None:
                return
            # The write's own ATT MTU and piece, kept together: the MTU
            # exchange can end after +dfu state=ready reported 23.
            link = links[-1]
            if link["piece_size"] is None or piece < link["piece_size"]:  # type: ignore[operator]
                link["piece_size"] = piece
                link["att_mtu"] = _optional_integer(reply.fields.get("att_mtu")) or piece + 3

        def receipts() -> List[bytes]:
            # Only what was read with a reply: a poll after every Packet write
            # would wait 10 ms each time. A receipt read later is checked
            # after the next write, and the object's CRC covers the last.
            return [from_hex(event.get("data") or "") for event in self._session.take_events("rx")]

        def on_retry(reason: str) -> None:
            self._logger.warning("DFU data lost, sending again: %s", reason)
            self._session.note("DFU data lost, sending again: %s" % reason)

        found: List[str] = []

        def connect(image: DfuImage, index: int) -> None:
            sensor = self._find_dfu_target(target, min(scan_seconds, remaining()))
            found.append("%s %s" % (sensor.address, sensor.name))
            self._session.note("DFU image %d of %d (%s) to %s %s"
                               % (index + 1, len(images), image.kind, sensor.address, sensor.name))

            def attempt() -> None:
                remaining()
                ready = self._open_dfu_link(sensor, connect_timeout)
                links.append({"image": image.kind,
                              "att_mtu": _optional_integer(ready.fields.get("att_mtu")),
                              "piece_size": None})

            self._retry_not_established(sensor, connect_attempts, attempt)

        def disconnect(image: DfuImage, index: int) -> None:
            self._disconnect()
            self._connected = False
            # After the image, so the note gives what its writes used.
            link = links[-1]
            if link["att_mtu"] is None:
                allowed = "not reported (dongle protocol %s)" % (
                    self._firmware_protocol or "unknown")
            elif link["piece_size"] is None:
                allowed = "%s, no Packet write" % link["att_mtu"]
            else:
                allowed = "%s, %s-byte pieces" % (link["att_mtu"], link["piece_size"])
            self._session.note("DFU image %d of %d (%s): ATT MTU %s"
                               % (index + 1, len(images), image.kind, allowed))

        dfu = SecureDfu(control=control, packet=packet, chunk=chunk,
                        receipts=receipts, retries=retries, on_retry=on_retry,
                        prn=prn, create_pause=create_pause)
        result = run_images(dfu, images, connect, disconnect)
        result.target = "; ".join(found)
        result.links = links
        result.att_mtu = _smallest(link["att_mtu"] for link in links)
        result.piece_size = _smallest(link["piece_size"] for link in links)
        log_event(self._logger, "ble_dfu", "DFU of %s to %s: %s%s, %d bytes in %.1f s%s"
                  % (package, result.target, result.result,
                     " (%s)" % result.extended_error if result.extended_error else "",
                     result.bytes_sent, result.seconds,
                     ", ATT MTU %d, %d-byte pieces" % (result.att_mtu, result.piece_size)
                     if result.att_mtu is not None and result.piece_size is not None else ""),
                  result.as_dict(),
                  level=logging.INFO if result.succeeded else logging.WARNING)
        return result

    def _find_dfu_target(self, target: str, seconds: float) -> Sensor:
        """The bootloader named or addressed by *target*, from a fresh scan."""
        try:
            wanted_address: Optional[str] = normalise_address(target)
        except BenchToolsError:
            wanted_address = None
        heard = self.scan(max(seconds, 1.0))
        if wanted_address is not None:
            matches = [sensor for sensor in heard if sensor.address.upper() == wanted_address]
        else:
            matches = [sensor for sensor in heard
                       if (sensor.name or "").startswith(target)
                       and (sensor.name or "").upper().endswith("DFU")]
        if not matches:
            raise InstrumentError(
                "no bootloader matching %r was heard in %.0f s. Heard: %s. A sensor "
                "enters its bootloader on SESSION SWDL and leaves it after 30 s idle."
                % (target, seconds, ", ".join(
                    "%s %s" % (sensor.address, sensor.name) for sensor in heard) or "nothing"))
        chosen = max(matches, key=lambda sensor: sensor.rssi)
        self.select(chosen)
        return chosen

    def _open_dfu_link(self, sensor: Sensor, connect_timeout: float) -> Event:
        """Connect to a bootloader and wait for its DFU service.

        :returns: The ``+dfu state=ready`` event; from protocol 1.8 it
            carries the link's ``att_mtu`` (#274).
        """
        started_us = self._start_connect(connect_timeout)
        deadline = time.monotonic() + connect_timeout + SERVICE_DISCOVERY_TIMEOUT
        try:
            while True:
                event = self._session.wait_for_event(
                    ("conn", "disc", "dfu"), timeout=max(deadline - time.monotonic(), 0.0))
                if event.timestamp_us is not None and event.timestamp_us < started_us:
                    continue
                if event.name == "disc":
                    raise LinkLostError("could not connect to the bootloader at %s (reason %s)"
                                        % (sensor.address, event.get("reason")),
                                        reason=str(event.get("reason") or ""))
                if event.name == "dfu":
                    if event.get("state") == "ready":
                        self._connected = True
                        return event
                    raise DfuError("linked to %s but its DFU service is %s"
                                   % (sensor.address, event.get("state")))
        except BenchToolsError:
            self._disconnect()
            raise

    def _dfu_control(self, request: bytes, timeout: float) -> bytes:
        """Write the Control Point and return the bootloader's response."""
        milliseconds = int(min(max(timeout, 0.1), 60.0) * 1000)
        reply = self._session.execute("dfucp", request.hex(), "timeout=%d" % milliseconds,
                                      timeout=milliseconds / 1000.0 + 2.0, allow_error=True)
        if not reply.ok:
            raise DfuError("the bootloader did not answer the Control Point request %s: %s"
                           % (request.hex(), reply.text))
        return from_hex(reply.fields.get("data", ""))

    def close_link(self) -> None:
        """Disconnect from the sensor. Idempotent."""
        reply = self._disconnect()
        self._connected = False
        self._connection_interval_us = 0
        if not reply.ok and reply.error is not None and reply.error.name != "NOT_CONNECTED":
            raise DongleCommandError("disconnect", reply.error, reply.text)

    def check_link(self):
        """Whether the link has dropped without being asked to, and how.

        Reads what the dongle has already reported and sends nothing. A drop
        found here marks the link down, so :attr:`is_linked` is true only while
        it is.

        :returns: The ``+disc`` event, with the dongle's time and the reason,
            or None while the link is up or when none was open.
        """
        if not self._connected:
            return None
        self._session.poll()
        dropped = self._session.take_events("disc")
        if not dropped:
            return None
        self._connected = False
        self._connection_interval_us = 0
        return dropped[-1]

    def _disconnect(self):
        """Send ``disconnect`` and, if accepted, consume the ``+disc`` it causes.

        The event arrives after the reply. Left queued, it would be read by the
        next :meth:`open_link` as that attempt's own failure.
        """
        reply = self._session.execute("disconnect", allow_error=True)
        if reply.ok:
            try:
                self._session.wait_for_event("disc", timeout=DISCONNECT_EVENT_TIMEOUT)
            except BenchToolsError:
                self._logger.warning("no '+disc' followed an accepted disconnect")
        return reply

    def link_times(self) -> Dict[str, Optional[float]]:
        """When the last link became ready, and when it ended, in seconds.

        ``opened_s`` is the arrival of the dongle's ``+conn state=ready``;
        ``closed_s`` that of the latest ``+disc`` since - the host's close,
        a drop, or a sensor reset a command caused - or None while the link
        is open. Both are on :func:`time.perf_counter`, the clock the S2-LP
        driver stamps each packet with as ``monotonic_s``, so a ``compute``
        step can time a frame from a link event within one run (#243). None
        for a link that has not happened.

        The dongle's lines are read first, so a ``+disc`` already sent is
        counted. Each event is stamped when the host reads it: one that waited
        in the port's buffer is stamped late by that wait, which a ``+disc``
        read only here does. Read ``link_times`` straight after the link
        event, or take the dongle's own ``t=`` for the exact time.

        Traces to: BLE-FR-123.
        """
        self._session.poll()
        closed = self._session.last_disconnect_s
        opened = self._link_opened_s
        if opened is None or closed is None or closed < opened:
            closed = None
        return {"opened_s": opened, "closed_s": closed}

    @property
    def is_linked(self) -> bool:
        """True while connected to a sensor."""
        return self._connected

    @property
    def connection_interval_us(self) -> int:
        """The connection interval, which bounds every latency measured."""
        return self._connection_interval_us

    # ------------------------------------------------------------------
    # UART over BLE
    # ------------------------------------------------------------------
    def command_expecting_disconnect(
        self,
        request: Union[str, bytes],
        timeout: float = DEFAULT_COMMAND_TIMEOUT,
    ) -> DisconnectSample:
        """Send a command after which the sensor should drop the link, and time it.

        The command is written without waiting for a reply - a sensor that is
        resetting sends none - and the time to the ``+disc`` is taken on the
        dongle's clock, from the write to the disconnection.

        :param timeout: Seconds to wait for the link to drop.
        :returns: Whether it dropped, and when. A sensor that stays connected is
            a result, not an exception.
        :raises InstrumentError: if the command could not be sent.
        """
        encoded = self._encode(request)
        self._session.take_events("disc")
        started = time.perf_counter()
        reply = self._session.execute("uart", encoded)
        transmitted_us = int(reply.fields.get("t", 0))
        try:
            event = self._session.wait_for_event("disc", timeout=timeout)
        except BenchToolsError:
            return DisconnectSample(
                request=request if isinstance(request, str) else from_hex(encoded).hex(),
                disconnected=False,
                host_s=time.perf_counter() - started,
                transmitted_us=transmitted_us,
            )
        self._connected = False
        self._connection_interval_us = 0
        disconnected_us = event.integer("t", 0)
        return DisconnectSample(
            request=request if isinstance(request, str) else from_hex(encoded).hex(),
            disconnected=True,
            dongle_us=(disconnected_us - transmitted_us) if transmitted_us else None,
            host_s=time.perf_counter() - started,
            transmitted_us=transmitted_us,
            disconnected_us=disconnected_us,
            reason=str(event.get("reason") or ""),
        )

    def write(self, payload: Union[str, bytes]) -> int:
        """Send bytes to the sensor without waiting for a reply.

        :returns: Bytes written.
        """
        encoded = self._encode(payload)
        reply = self._session.execute("uart", encoded)
        return int(reply.fields.get("len", 0))

    def command(
        self,
        request: Union[str, bytes],
        timeout: float = DEFAULT_COMMAND_TIMEOUT,
        frame_window: float = 0.0,
    ) -> ResponseSample:
        """Send a command and wait for the sensor's reply, timing both.

        The dongle times the radio exchange on its microsecond clock; this
        method also records the host's own round trip, which includes USB. The
        two are kept separately because quoting the second as the first would
        report a millisecond of host scheduling as sensor latency.

        :param frame_window: Seconds to go on listening after the reply, to count
            the notifications the command produced. A sensor that answers twice
            leaves every later command reading the previous one's reply; with no
            window, a surplus notification is not looked for.
        :param timeout: Seconds the dongle waits for the reply, 0.1 to 60. Sent
            to a protocol 1.3 dongle; an older one waits its own fixed 2 s,
            and a longer wait asked of it is logged as not honoured.
        :raises ConfigurationError: if *timeout* is out of range.
        :raises InstrumentError: if the sensor does not reply.
        """
        encoded = self._encode(request)
        low, high = COMMAND_TIMEOUT_RANGE
        if not low <= timeout <= high:
            raise ConfigurationError(
                "a command timeout must be between %g and %g s, not %r" % (low, high, timeout)
            )
        arguments = [encoded]
        if self._protocol_at_least(1, 3):
            arguments.append("timeout=%d" % round(timeout * 1000.0))
        elif timeout > FIRMWARE_COMMAND_TIMEOUT:
            self._logger.warning(
                "the dongle speaks protocol %s and waits %.0f s for a reply, not "
                "the %.1f s asked; update its firmware to set one",
                self._firmware_protocol or "unknown", FIRMWARE_COMMAND_TIMEOUT, timeout,
            )
        started = time.perf_counter()
        reply = self._session.execute("cmd", *arguments, timeout=timeout + 1.0)
        elapsed = time.perf_counter() - started
        received_us = int(reply.fields["t_rx"]) if "t_rx" in reply.fields else None
        extra = self._extra_frames(received_us, frame_window)
        interval = reply.fields.get("interval_us")
        if interval:
            self._connection_interval_us = int(interval)

        return ResponseSample(
            request=request if isinstance(request, str) else from_hex(encoded).hex(),
            response=from_hex(reply.fields.get("data", "")),
            dongle_us=int(reply.fields["dt_us"]) if "dt_us" in reply.fields else None,
            host_s=elapsed,
            transmitted_us=int(reply.fields["t_tx"]) if "t_tx" in reply.fields else None,
            received_us=received_us,
            extra_frames=extra,
        )

    def _extra_frames(self, received_us: Optional[int], window: float) -> Tuple[bytes, ...]:
        """Notifications after the reply, listening for *window* seconds.

        The firmware reports every notification as ``+rx``, the reply's own
        stamped at exactly ``t_rx``: the extra ones are those after it. Older
        ones, left from an earlier command, are before it and are dropped.
        """
        deadline = time.monotonic() + window
        while window > 0.0 and time.monotonic() < deadline:
            try:
                self._session.wait_for_event("rx", timeout=max(deadline - time.monotonic(), 0.0),
                                             match=lambda event: False)
            except BenchToolsError:
                break
        events = self._session.take_events("rx")
        if received_us is None:
            return ()
        return tuple(from_hex(event.get("data") or "") for event in events
                     if event.integer("t", 0) > received_us)

    def sample_command(  # pylint: disable=too-many-arguments,too-many-positional-arguments
        self,
        request: str,
        pattern: str = NUMBER,
        count: int = 5,
        interval: float = 1.0,
        scale: float = 1.0,
        unit: str = "",
        timeout: float = DEFAULT_COMMAND_TIMEOUT,
    ) -> SampleSet:
        """Send the same command *count* times, *interval* seconds apart, and
        take a number from each reply.

        For a reading repeated to see how steady it is - ``RD TEMPERATURE``
        five times a second apart - and to compare with another source.

        :param pattern: Regular expression whose first group is the number,
            e.g. ``= (-?[0-9]+)mC``. The default takes the first number.
        :param interval: Seconds from the start of one command to the start of
            the next; a reply slower than that is followed at once.
        :param scale: Multiplies each number, e.g. ``0.001`` for mC to degrees C.
        :param unit: The unit after scaling, for the report.
        :raises MeasurementError: naming the reply, when one carries no number -
            a ``NACK`` is not a reading to average in.

        Traces to: BLE-FR-117.
        """
        samples = SampleSet(name=request, unit=unit, requested=int(count))
        # perf_counter, not monotonic: before Python 3.13, monotonic on
        # Windows is GetTickCount64 at 15.6 ms, which can send a command up
        # to one tick before it is due and quantises the times (#214).
        started = time.perf_counter()
        for index in range(int(count)):
            due = started + index * float(interval)
            wait = due - time.perf_counter()
            while wait > 0:
                time.sleep(wait)
                wait = due - time.perf_counter()
            text = self.command(request, timeout=timeout).text
            value = extract_number(text, pattern)
            if value is None:
                raise MeasurementError(
                    "reply %d of %d to %r was %r, which %r finds no number in"
                    % (index + 1, count, request, text, pattern))
            samples.add(value * float(scale), source=text, at=time.perf_counter() - started)
        return samples

    def poll_states(  # pylint: disable=too-many-arguments,too-many-positional-arguments
        self,
        request: str,
        interval: float = 1.0,
        duration: float = 10.0,
        pattern: Optional[str] = None,
        timeout: float = DEFAULT_COMMAND_TIMEOUT,
    ) -> Dict[str, Any]:
        """Send *request* every *interval* seconds for *duration*, and keep the
        states its replies go through, in order.

        For a sensor that moves through phases on its own - ``RD PHASE`` going
        DETECT, then IGNORE, then DETECT again - where each reply is a state
        and the test is the order they come in (#242). A state is kept when it
        differs from the one before, so ``sequence`` reads
        ``"DETECT,IGNORE,DETECT"`` however many polls each lasted.

        The polls are due at 0, *interval*, 2 x *interval* ... up to and
        including *duration*, counted before the first is sent, so the last one
        is not lost to rounding. A poll whose time has passed while an earlier
        reply was slow is skipped rather than sent late: the next is the first
        still due, so the states keep their spacing. A command that fails is
        counted in ``failed`` and the states seen so far are kept.

        :param pattern: Regular expression whose first group is the state; the
            whole stripped reply if None. A reply it does not match is counted
            in ``unmatched`` and changes nothing.
        :param interval: Seconds from the start of one command to the start of
            the next.
        :returns: ``states`` (each distinct state in order), ``times`` (seconds
            from the first command to the reply that first showed it),
            ``sequence`` (``states`` joined by commas, for a text limit),
            ``count`` (how many states), ``polls`` (commands sent),
            ``skipped``, ``unmatched`` and ``failed``.
        :raises ConfigurationError: for a *pattern* that is not a regular
            expression, an *interval* that is not a positive finite number, or a
            *duration* that is not a finite number of seconds, 0 or more.

        Traces to: BLE-FR-122.
        """
        slots = _poll_slots(interval, duration)
        compiled = _state_pattern(pattern)
        states: List[str] = []
        times: List[float] = []
        counts = {"polls": 0, "skipped": 0, "unmatched": 0, "failed": 0}
        started = time.perf_counter()
        slot = 0
        while slot < slots:
            _sleep_until(started + slot * float(interval))
            state = self._poll_once(request, timeout, compiled, counts)
            if state is not None and (not states or states[-1] != state):
                states.append(state)
                times.append(round(time.perf_counter() - started, 3))
            following = _next_slot(slot, slots, time.perf_counter() - started, float(interval))
            counts["skipped"] += following - slot - 1
            slot = following
        return dict({"states": states, "times": times, "sequence": ",".join(states),
                     "count": len(states)}, **counts)

    def _poll_once(self, request: str, timeout: float, pattern, counts: Dict[str, int]
                   ) -> Optional[str]:
        """One ``poll_states`` command: its state, or None, counted in *counts*."""
        try:
            state = _state_of(self.command(request, timeout=timeout).text, pattern)
        except InstrumentError as exc:
            self._logger.warning("poll_states: %r failed: %s", request, exc)
            counts["failed"] += 1
            return None
        counts["polls"] += 1
        if state is None:
            counts["unmatched"] += 1
        return state

    @input_paths("source")
    def run_script(  # pylint: disable=too-many-arguments,too-many-positional-arguments
        self,
        source,
        report: Optional[str] = None,
        timeout: float = DEFAULT_COMMAND_TIMEOUT,
        listen: float = 0.5,
        variables: Optional[Dict[str, str]] = None,
        events: Optional[str] = None,
        timeouts: Optional[Dict[str, object]] = None,
    ) -> ScriptRun:
        """Run a command document against the connected sensor.

        The document specifies the command set; running it is how the sensor is
        tested against what was written down. Copying those commands into a
        test specification would make two things that must agree, and they stop
        agreeing the first time someone adds a command to one of them - so the
        document is the test. See
        :mod:`~benchtools.instruments.nordic_dongle.script` for its shape.

        Every command goes through :meth:`command`, so the session log carries
        the whole exchange with both clocks whatever the report says, and each
        test's heading is marked in that log as it starts.

        :param source: Path to the document, or a parsed
            :class:`~benchtools.instruments.nordic_dongle.script.CommandScript`.
        :param report: Where to write the markdown report, if anywhere.
        :param timeout: Seconds to wait for a reply the document expects. A
            step that times out **fails**: the document said it would answer.
        :param listen: Seconds to listen after a command the document expects
            no reply to. Whatever arrives is recorded; the step is still
            skipped, because the document made no claim to check.
        :param variables: Values for the document's ``${NAME}`` variables,
            overriding its defaults - ``{"SENSOR_ID": "kappa"}``, say.
        :param events: Where to write the event log - one line per TX, RX,
            delay, connect, disconnect and error, with the time it happened.
        :param timeouts: Timeouts in milliseconds by command prefix for this
            run - ``{"WR": 45000}`` - over the document's own Command prefix
            table. A step's Timeout cell still wins.
        :raises ConfigurationError: if the document cannot be read, or a
            variable it needs has no value.
        :raises InstrumentError: if no link is open and the document does not
            connect before its first command. Every step would fail identically
            for a reason that has nothing to do with the sensor.

        Traces to: BLE-FR-100 .. BLE-FR-108, BLE-FR-119.
        """
        if isinstance(source, CommandScript):
            if variables or timeouts:
                raise ConfigurationError(
                    "variables and timeouts apply when a document is read; this one "
                    "is already parsed"
                )
            script = source
        else:
            script = load_script(str(source), variables=variables, timeouts=timeouts)
        if not self.is_linked and not script.connects:
            raise InstrumentError(
                "no link is open, so no command could reach a sensor. Start the "
                "document with 'connect <sensor>', or select a sensor and "
                "open_link() first; otherwise every step would fail for the same "
                "reason and none of the failures would be about the sensor."
            )
        log = EventLog(events)
        try:
            run = run_script(self, script, timeout=timeout, listen=listen, events=log)
        finally:
            log.close()
        if report:
            run.write(report)
            self._logger.info("command document results written to %s", report)
        return run

    def measure_response_time(
        self,
        request: Union[str, bytes],
        repeat: int = 1,
        timeout: float = DEFAULT_COMMAND_TIMEOUT,
        source: Union[LatencySource, str] = LatencySource.DONGLE,
    ) -> ResponseTiming:
        """Time a command, repeated, and return the statistics.

        :param repeat: Exchanges to perform. More than one is usually right: a
            single figure cannot show the spread that a connection interval
            imposes.
        :param source: Which clock to take the statistics from.
        """
        if repeat < 1:
            raise ConfigurationError("repeat must be at least 1, got %r" % (repeat,))
        chosen = source if isinstance(source, LatencySource) else LatencySource(str(source).upper())

        samples = [self.command(request, timeout=timeout) for _ in range(int(repeat))]
        return ResponseTiming(
            samples=samples,
            source=chosen,
            connection_interval_us=self._connection_interval_us,
            request=request if isinstance(request, str) else repr(request),
        )

    def _encode(self, payload: Union[str, bytes]) -> str:
        encoded = encode_payload(payload)
        if len(encoded) > self._limits.max_hex_payload:
            raise ConfigurationError(
                "payload is %d bytes; the firmware accepts at most %d "
                "(PROTOCOL_MAX_PAYLOAD). Split it, or raise the limit in the "
                "firmware and reflash."
                % (len(encoded) // 2, self._limits.max_payload_bytes)
            )
        return encoded

    # ------------------------------------------------------------------
    # Advertising profile
    # ------------------------------------------------------------------
    def measure_advertising_profile(
        self,
        duration: float = 10.0,
        address: Optional[str] = None,
        expected_interval: Optional[float] = None,
        on_event: Optional[Callable[[AdvertisingEvent], None]] = None,
    ) -> AdvertisingProfile:
        """Capture advertising events and derive the profile.

        The capture window is measured on the *dongle's* clock, which is the
        same clock the intervals are measured on. The host's wall clock bounds
        it as well, so a sensor that goes silent still ends the capture.

        :param duration: Seconds of advertising to capture.
        :param address: Address to profile; the selected sensor by default.
        :param expected_interval: The sensor's nominal interval in seconds,
            when the specification names one. Given rather than inferred, the
            missed-event arithmetic is against the specification instead of
            against the sensor's own behaviour.
        :param on_event: Called for each advertising event as it arrives.
        """
        if duration <= 0.0:
            raise ConfigurationError("duration must be positive, got %r" % (duration,))

        target = address or self._require_selected().qualified_address
        plain = normalise_address(target)

        self._session.discard_events()
        self._session.execute("scan", "start", int(duration * 1000.0) + 1000, "addr=%s" % plain)
        self._session.execute("adv", "start", target)
        try:
            events = self._capture(duration, on_event)
        finally:
            self._session.execute("adv", "stop", allow_error=True)
            self._session.execute("scan", "stop", allow_error=True)

        statistics_reply = self._session.execute("adv", "stats", allow_error=True)
        radio_events = None
        dropped = 0
        if statistics_reply.ok:
            radio_events = int(statistics_reply.fields.get("received", 0))
            dropped = int(statistics_reply.fields.get("dropped", 0))

        span = 0.0
        if len(events) > 1:
            span = events[-1].timestamp_s - events[0].timestamp_s

        return AdvertisingProfile(
            events=events,
            address=plain,
            duration_s=span if span > 0.0 else duration,
            expected_interval_s=expected_interval,
            radio_events=radio_events,
            dongle_dropped=max(dropped, self._session.dropped_notices),
        )

    def _capture(
        self,
        duration: float,
        on_event: Optional[Callable[[AdvertisingEvent], None]],
    ) -> List[AdvertisingEvent]:
        """Collect advertising events until *duration* has passed on the dongle."""
        collected: List[AdvertisingEvent] = []
        first_us: Optional[int] = None
        wall_deadline = time.monotonic() + duration

        def keep(event: Event) -> bool:
            """Record an advertising event; true once the window is covered."""
            nonlocal first_us
            if event.name != "adv":
                return False
            advertising = self._advertising_from_event(event)
            if first_us is None:
                first_us = advertising.timestamp_us
            collected.append(advertising)
            if on_event is not None:
                on_event(advertising)
            return ((advertising.timestamp_us - first_us) / 1.0e6) >= duration

        while time.monotonic() < wall_deadline:
            remaining = max(wall_deadline - time.monotonic(), 0.01)
            before = len(collected)
            self._session.collect(min(0.25, remaining), stop=keep)
            if collected and first_us is not None:
                span = (collected[-1].timestamp_us - first_us) / 1.0e6
                if span >= duration:
                    break
            if len(collected) == before and not self._session.pending_events:
                continue

        for event in self._session.take_events("adv"):
            keep(event)
        return collected

    @staticmethod
    def _advertising_from_event(event: Event) -> AdvertisingEvent:
        return AdvertisingEvent(
            timestamp_us=event.timestamp_us or 0,
            address=event.get("addr"),
            address_type=AddressType.coerce(event.integer("type", 1)),
            rssi=event.integer("rssi"),
            channel=event.integer("ch"),
            scan_response=bool(event.integer("pdu")),
            name=event.get("name"),
            payload=from_hex(event.get("data")) if event.get("data") else b"",
            host_time=event.host_time,
        )

    # ------------------------------------------------------------------
    # Miscellany
    # ------------------------------------------------------------------
    def dongle_time_us(self) -> int:
        """The dongle's microsecond timestamp now.

        Useful for relating a host-side action to the dongle's timeline: take
        it either side of the action and the dongle's own view of when it
        happened is bracketed.
        """
        reply = self._session.execute("time")
        return int(reply.fields.get("t", 0))

    def reset(self, reselect: bool = False, settle: Optional[float] = None) -> None:
        """Reset the dongle's firmware, reopen its port and forget local state.

        The dongle leaves USB when it resets, so its port is closed, given
        *settle* seconds to re-enumerate, and opened again.

        :param reselect: Select the sensor that was selected before, by its
            address, so the next :meth:`open_link` connects to it.
        :param settle: Seconds to allow for re-enumeration;
            ``DONGLE_RESET_SETTLE`` when omitted.
        """
        previous = self._selected
        self._session.execute("reset", allow_error=True, timeout=2.0)
        self._sensors = []
        self._selected = None
        self._connected = False
        self._connection_interval_us = 0
        try:
            self.transport.close()
        except BenchToolsError:                # pragma: no cover - already down
            pass
        time.sleep(DONGLE_RESET_SETTLE if settle is None else settle)
        self._reopen()
        if reselect and previous is not None:
            self.select(previous)

    def read_event_queue(self) -> List[str]:
        """Unsolicited events queued but not consumed.

        The dongle has no error queue - every failure arrives in the reply to
        the command that caused it - so this returns the event backlog, which
        is what a caller actually wants to inspect after a step.
        """
        return [event.raw for event in self._session.take_events()]
