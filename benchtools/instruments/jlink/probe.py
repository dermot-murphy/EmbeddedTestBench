# pylint: disable=too-many-lines  # one driver class spans the probe's whole feature set
"""SEGGER J-Link debug probe driver.

Drives a target over the J-Link GDB Server using GDB's machine interface. One
backend covers the whole feature set a test bench needs - flash, verify, run
control, breakpoints, memory, symbol-aware variable access, call stacks - and
RTT arrives over the same server on a TCP port.

Why GDB/MI rather than the J-Link DLL: reading a variable *by name* and
unwinding a *call stack* both need DWARF debug information and stack unwinding.
GDB already has both, correct and maintained. Going straight to the DLL would
mean reimplementing them, which is a large job with a long tail of wrong answers.

Why this matters for the container plan: both links are TCP. The probe is USB, so
the GDB Server runs where the USB port is; the tests can run anywhere that can
reach it. Moving this into a container changes a host name and nothing else::

    JLinkProbe.connect("jlink://192.168.1.9:2331", elf="build/app.elf")

That is the ``gdb`` backend, and the default. ``backend="segger"`` selects the
other one (#71): SEGGER's own J-Link Commander and RTT Logger, with no GDB,
for a bench that needs flash, verify, erase, memory, reset and RTT only. It is
:class:`~benchtools.instruments.jlink.segger.SeggerJLinkProbe`, and
:meth:`JLinkProbe.connect` returns one when asked.

Traces to: JLINK-FR-001 .. JLINK-FR-100, JLINK-ARC-001, JLINK-DD-PROBE.
"""

from __future__ import annotations

import datetime
import os
import re
import time
from dataclasses import dataclass, field
from typing import Any, Callable, Dict, List, Optional, Sequence, Tuple, Union

from ... import __version__
from ...analysis.samples import SampleSet, extract_number
from ...core.errors import (
    BenchToolsError,
    ConfigurationError,
    ConnectionFailedError,
    MeasurementError,
    ProtocolError,
)
from ...core.firmware import MANIFEST_NAME, FirmwareBuild
from ...core.instrument import Instrument, InstrumentIdentity
from ...core.paths import input_paths
from ...core.transport.base import Transport
from ...core.transport.mock import MockTransport
from ...simulated.world import rtt_source, target_sensor_id
from ...core.transport.process import ProcessTransport
from .constants import (
    DEFAULT_GDB_PORT,
    DEFAULT_RTT_PORT,
    DEMCR,
    DEMCR_TRCENA,
    DWT_CTRL,
    DWT_CTRL_CYCCNTENA,
    DWT_CYCCNT,
    BreakpointKind,
    DebugInterface,
    HaltReason,
    JLINK_LIMITS,
    ProbeLimits,
    TimingMethod,
    WatchpointKind,
)
from .backup import (
    NRF52_BACKUP_REGIONS,
    NRF52_UICR_RANGE,
    NRF52_WHOLE_PART,
    BackupRegion,
    BackupResult,
    backup_regions,
    covered,
    file_sha256,
    load_backup,
    new_backup_directory,
    not_held,
    region_bytes,
    sha256_of,
)
from .image import write_intel_hex
from .rtt import RttClient, SimulatedRttBackend, SocketRttBackend
from .server import GdbServer, find_gdb
from .session import GdbError, GdbMiSession
from .simulator import SimulatedJLink
from .swo import ItmDecoder, SwoStream
from .timing import TimingResult, TimingSample

__all__ = [
    "JLinkProbe",
    "Breakpoint",
    "Watchpoint",
    "StackFrame",
    "HaltInfo",
    "FlashResult",
    "RestoreResult",
    "BackupResult",
    "VerifyResult",
    "SectionVerdict",
    "NRF52_UICR",
    "BACKENDS",
    "backend_opener",
    "register_backend",
]

#: The nRF52840's UICR, as ``(address, size)``: the sensor ID at 0x10001080
#: and the bootloader address at 0x10001014 live here, and an image holding a
#: UICR record erases the whole page (#69).
NRF52_UICR = (0x10001000, 0x310)

#: An expression that may change the target when evaluated: an increment or
#: decrement, an assignment (compound ones included, not a comparison), or
#: anything with a parenthesis - a call, but also a cast or a parenthesised
#: name, which are skipped too. The address-0 check (#352) would evaluate it a
#: second time, so it is not checked.
_MAY_HAVE_SIDE_EFFECT = re.compile(r"\+\+|--|<<=|>>=|(?<![=!<>])=(?!=)|\(")

#: The J-Link backends ``connect`` accepts, the default first (#71).
BACKENDS = ("gdb", "segger")

#: How each backend other than ``gdb`` opens a link, by name. The module that
#: implements one registers it, so this module need not import that one,
#: which builds on it.
_BACKEND_OPENERS: Dict[str, Callable[..., "JLinkProbe"]] = {}


def register_backend(name: str, opener: Callable[..., "JLinkProbe"]) -> None:
    """Make *opener* what ``connect(backend=name)`` calls."""
    _BACKEND_OPENERS[name.lower()] = opener


def backend_opener(backend: Optional[str]) -> Optional[Callable[..., "JLinkProbe"]]:
    """The opener for *backend*, or ``None`` for ``gdb``, which is this module.

    :raises ConfigurationError: for a backend that is not one of
        :data:`BACKENDS`, or one whose module was never imported.
    """
    chosen = str(backend or "gdb").strip().lower()
    if chosen not in BACKENDS:
        raise ConfigurationError(
            "unknown J-Link backend %r: choose %s" % (backend, " or ".join(BACKENDS)))
    if chosen == "gdb":
        return None
    if chosen not in _BACKEND_OPENERS:  # pragma: no cover - the package imports it
        raise ConfigurationError("the J-Link %r backend is not loaded" % chosen)
    return _BACKEND_OPENERS[chosen]


#: Matches "Loading section .text, size 0x1234 lma 0x08000000".
_LOAD_RE = re.compile(
    r"Loading section (?P<name>\S+), size (?P<size>0x[0-9a-fA-F]+) lma (?P<lma>0x[0-9a-fA-F]+)"
)
#: Matches "Section .text, range 0x08000000 -- 0x08004000: matched."
_COMPARE_RE = re.compile(
    r"Section (?P<name>\S+), range (?P<start>0x[0-9a-fA-F]+) -- (?P<end>0x[0-9a-fA-F]+): "
    r"(?P<verdict>matched|MIS-MATCHED)",
    re.IGNORECASE,
)


# ---------------------------------------------------------------------------
# Result types
# ---------------------------------------------------------------------------
@dataclass(frozen=True)
class Breakpoint:  # pylint: disable=too-many-instance-attributes  # a record of GDB's fields
    """A code breakpoint set on the target."""

    number: int
    location: str
    address: int = 0
    function: str = ""
    file: str = ""
    line: int = 0
    kind: BreakpointKind = BreakpointKind.SOFTWARE
    condition: str = ""

    @property
    def is_temporary(self) -> bool:
        """``True`` for a breakpoint GDB deletes when it is hit."""
        return self.kind is BreakpointKind.TEMPORARY


@dataclass(frozen=True)
class Watchpoint:
    """A data watchpoint set on the target."""

    number: int
    expression: str
    kind: WatchpointKind = WatchpointKind.WRITE


@dataclass(frozen=True)
class StackFrame:
    """One frame of the target's call stack."""

    level: int
    function: str
    file: str = ""
    line: int = 0
    address: int = 0

    def __str__(self) -> str:
        where = "%s:%d" % (self.file, self.line) if self.file else "0x%08x" % self.address
        return "#%d  %s at %s" % (self.level, self.function or "??", where)


@dataclass(frozen=True)
class HaltInfo:
    """Why and where the target stopped."""

    reason: HaltReason
    function: str = ""
    file: str = ""
    line: int = 0
    address: int = 0
    breakpoint_number: Optional[int] = None
    signal: str = ""

    @property
    def location(self) -> str:
        """``file:line`` when known, otherwise the address."""
        if self.file and self.line:
            return "%s:%d" % (self.file, self.line)
        return "0x%08x" % self.address

    def __str__(self) -> str:
        return "%s at %s in %s" % (self.reason.value, self.location, self.function or "??")


@dataclass(frozen=True)
class SectionVerdict:
    """Whether one image section on the target matches the file."""

    name: str
    start: int
    end: int
    matched: bool

    @property
    def size(self) -> int:
        """Section size in bytes."""
        return self.end - self.start


@dataclass
class VerifyResult:
    """Outcome of comparing the target's flash against an image file."""

    sections: List[SectionVerdict] = field(default_factory=list)
    output: str = ""
    #: The J-Link backend that compared, so a report says which did (#71).
    backend: str = "gdb"

    @property
    def matched(self) -> bool:
        """``True`` only when every section matched.

        An empty result is **not** a pass: it means nothing was compared, which
        usually means the file had no loadable sections or the command failed.
        Reporting that as success would pass a test that verified nothing.
        """
        return bool(self.sections) and all(section.matched for section in self.sections)

    @property
    def mismatched(self) -> List[str]:
        """Names of the sections that did not match."""
        return [section.name for section in self.sections if not section.matched]

    def as_dict(self) -> dict:
        """The result as plain data, for a report."""
        return {
            "backend": self.backend,
            "matched": self.matched,
            "sections": {
                section.name: {
                    "start": section.start, "size": section.size, "matched": section.matched,
                }
                for section in self.sections
            },
            "mismatched": self.mismatched,
        }


@dataclass
class RestoreResult:  # pylint: disable=too-many-instance-attributes  # a record
    """Outcome of :meth:`JLinkProbe.restore`: every image, and the ranges kept.

    Traces to: JLINK-FR-025.
    """

    #: Written with hex keys in the event log (#239); not a field.
    HEX_KEYED_FIELDS = ("kept",)

    images: List[str] = field(default_factory=list)
    flashes: List["FlashResult"] = field(default_factory=list)
    #: Each kept range as read before programming, ``address -> hex bytes``.
    kept: Dict[int, str] = field(default_factory=dict)
    #: Whether every kept range read the same afterwards. False never returns:
    #: restore raises instead.
    unchanged: bool = True
    seconds: float = 0.0
    #: The J-Link backend that programmed the images (#71).
    backend: str = "gdb"
    #: The backup's manifest, when the images came from a backup (#239).
    backup: str = ""
    #: Whether the part was chip-erased before programming.
    erased: bool = False
    #: Each backed-up region read back afterwards, ``name -> {address, size,
    #: sha256, matched}``. A region that does not match never returns:
    #: restore raises instead.
    regions: Dict[str, Dict[str, Any]] = field(default_factory=dict)
    #: The manifest of the backup taken before the restore touched the part
    #: (#239), or ``""`` if none was.
    pre_restore: str = ""

    @property
    def verified(self) -> Optional[bool]:
        """Whether every image verified, or ``None`` if verification was off."""
        verdicts = [flash.verified for flash in self.flashes]
        return None if any(verdict is None for verdict in verdicts) else all(verdicts)

    @property
    def bytes_written(self) -> int:
        """Total size of everything programmed."""
        return sum(flash.bytes_written for flash in self.flashes)

    def as_dict(self) -> dict:
        """The result as plain data, for a report."""
        return {
            "backend": self.backend,
            "images": list(self.images),
            "bytes_written": self.bytes_written,
            "verified": self.verified,
            "unchanged": self.unchanged,
            "kept": {"0x%08x" % address: data for address, data in self.kept.items()},
            "seconds": self.seconds,
            "flashes": [flash.as_dict() for flash in self.flashes],
            "backup": self.backup,
            "erased": self.erased,
            "regions": {name: dict(region) for name, region in self.regions.items()},
            "pre_restore": self.pre_restore,
        }


@dataclass
class FlashResult:
    """Outcome of programming an image onto the target."""

    #: Written with hex keys in the event log (#239); not a field.
    HEX_KEYED_FIELDS = ("preserved",)

    sections: Dict[str, Tuple[int, int]] = field(default_factory=dict)
    output: str = ""
    seconds: float = 0.0
    verify: Optional[VerifyResult] = None
    #: Ranges kept across the flash, as ``address -> hex bytes`` written back.
    preserved: Dict[int, str] = field(default_factory=dict)
    #: The J-Link backend that programmed the image (#71).
    backend: str = "gdb"

    @property
    def bytes_written(self) -> int:
        """Total size of the sections programmed."""
        return sum(size for _, size in self.sections.values())

    @property
    def verified(self) -> Optional[bool]:
        """Whether verification passed, or ``None`` if it was not run."""
        return None if self.verify is None else self.verify.matched

    def as_dict(self) -> dict:
        """The result as plain data, for a report; verification and preserved
        ranges appear only when there are any."""
        summary = {
            "backend": self.backend,
            "bytes_written": self.bytes_written,
            "seconds": self.seconds,
            "sections": {
                name: {"address": address, "size": size}
                for name, (address, size) in self.sections.items()
            },
        }
        if self.verify is not None:
            summary["verify"] = self.verify.as_dict()
        if self.preserved:
            summary["preserved"] = {
                "0x%08x" % address: data for address, data in self.preserved.items()
            }
        return summary


# ---------------------------------------------------------------------------
# Driver
# ---------------------------------------------------------------------------
class JLinkProbe(Instrument):  # pylint: disable=too-many-instance-attributes,too-many-public-methods  # the probe's API
    """A SEGGER J-Link driving a target over the GDB Server.

    :param session: An open or unopened GDB/MI session.
    :param server: The GDB Server to manage, if this driver started one.
    :param rtt: RTT client, if RTT is available on this link.
    :param elf: Path to the ELF file providing symbols.
    :param limits: Capability envelope used to validate requests.
    :param target_address: ``host:port`` GDB should attach to.
    """

    SIMULATOR_CLASS = SimulatedJLink
    MODEL_NAME = "J-Link"
    EVENT_SOURCE = "JLINK"
    #: Which mechanism produced a result, recorded in each result (#71).
    backend = "gdb"

    def __init__(  # pylint: disable=too-many-arguments,too-many-positional-arguments  # see connect()
        self,
        session: GdbMiSession,
        server: Optional[GdbServer] = None,
        rtt: Optional[RttClient] = None,
        elf: Optional[str] = None,
        limits: ProbeLimits = JLINK_LIMITS,
        target_address: str = "",
        auto_check_errors: bool = True,
        firmware: Optional[str] = None,
    ) -> None:
        super().__init__(auto_check_errors=auto_check_errors)
        self._session = session
        self._server = server
        if rtt is None:
            # Constructed directly over a simulator - as a test or a small script
            # does - should behave like connect() and still have RTT, rather than
            # failing later with "RTT is not available".
            responder = getattr(session.transport, "responder", None)
            if isinstance(responder, SimulatedJLink):
                rtt = RttClient(SimulatedRttBackend(responder))
        self._rtt = rtt
        self._elf = elf
        self._firmware = firmware
        self._limits = limits
        self._target_address = target_address
        self._attached = False
        self._halted = True
        self._cycle_counter_ready = False
        self._itm = ItmDecoder()
        self._adopt(session, session.transport, server, rtt, self._itm)
        #: Leave the core halted when the link closes. Off by default: the
        #: core is halted on attach (#95, #349) and the GDB Server does not
        #: resume it on detach, so without a resume every read or verify
        #: leaves the target stopped.
        self.leave_halted = False
        #: Attach to the target when the link opens. ``False`` is RTT only;
        #: see :meth:`connect`.
        self.attach_on_open = True

    # ------------------------------------------------------------------
    # Construction
    # ------------------------------------------------------------------
    @classmethod
    @input_paths("elf", "firmware")
    def connect(  # pylint: disable=too-many-arguments,too-many-positional-arguments,too-many-locals
        # One keyword per probe, server and backend option; callers pass them by name.
        cls,
        resource: str = "sim://",
        device: Optional[str] = None,
        elf: Optional[str] = None,
        firmware: Optional[str] = None,
        interface: Union[DebugInterface, str] = DebugInterface.SWD,
        speed_khz: int = 4000,
        serial_number: Optional[str] = None,
        rtt_port: int = DEFAULT_RTT_PORT,
        gdb_executable: Optional[str] = None,
        server_executable: Optional[str] = None,
        core_clock_hz: Optional[float] = None,
        limits: ProbeLimits = JLINK_LIMITS,
        timeout: float = 20.0,
        auto_check_errors: bool = True,
        initialise: bool = True,
        start_server: bool = True,
        attach: bool = True,
        simulated_target: Optional[str] = None,
        backend: str = "gdb",
        commander_executable: Optional[str] = None,
        rtt_logger_executable: Optional[str] = None,
        **_ignored,
    ) -> "JLinkProbe":
        """Open a link to a target through a J-Link.

        :param resource: ``sim://`` for the simulator, or ``jlink://[host][:port]``
            for a real probe. A host other than localhost attaches to a GDB
            Server already running there and never tries to spawn one - which is
            how a containerised bench reaches a probe on another machine.
        :param device: Target device name, e.g. ``"nRF52840_xxAA"``. Required
            when spawning a server.
        :param elf: ELF file providing symbols. Without it, variables by name and
            source-line breakpoints are unavailable; everything else still works.
        :param firmware: Where the target build's manifest is - a directory or
            the manifest itself. Only :meth:`image_build` uses it, so that a
            specification can ask what version it flashed without naming a path
            that belongs to the bench rather than to the test. Defaults to
            beside *elf*.
        :param core_clock_hz: Core clock, for converting cycles to time. Defaults
            to the value in *limits*.
        :param start_server: Spawn a local GDB Server if none is listening.
        :param attach: ``False`` reads RTT and nothing else, without ever
            stopping the target: the GDB Server is started with ``-nohalt`` and
            GDB never attaches. A GDB attach halts the core even with
            ``-nohalt``, and a Nordic SoftDevice halted during a BLE link drops
            the link and then faults (seen on 5C1712, #95), so a test that
            talks to the target over BLE while reading its log needs this.
            Anything but RTT needs the attach, and fails with GDB's own
            "no target" error.
        :param simulated_target: ``sim://`` only: the simulated device the
            probe is wired to, whose RTT log it reads - ``kepler-5C1712``, the
            Kepler sensor the simulated dongle also talks to (#121) - and whose
            ID its UICR holds (#471). Ignored for a real probe, which is wired
            to whatever is on the bench.
        :param backend: ``gdb`` (the default: the J-Link GDB Server and an ARM
            GDB) or ``segger`` (J-Link Commander and RTT Logger only, #71),
            in any case. The ``segger`` backend returns a
            :class:`~benchtools.instruments.jlink.segger.SeggerJLinkProbe`,
            which refuses every operation that needs GDB by name.
        :param commander_executable: ``segger`` only: ``JLink.exe``, searched
            for when omitted.
        :param rtt_logger_executable: ``segger`` only: ``JLinkRTTLogger.exe``,
            searched for when omitted.
        :raises ConfigurationError: for a backend that is neither.
        """
        text = (resource or "sim://").strip()
        if core_clock_hz is not None:
            limits = ProbeLimits(**{**limits.__dict__, "core_clock_hz": float(core_clock_hz)})
        opener = backend_opener(backend)
        if opener is not None:
            return opener(
                resource, device=device, elf=elf, firmware=firmware, interface=interface,
                speed_khz=speed_khz, serial_number=serial_number,
                commander_executable=commander_executable,
                rtt_logger_executable=rtt_logger_executable, limits=limits,
                timeout=timeout, auto_check_errors=auto_check_errors,
                initialise=initialise, attach=attach, simulated_target=simulated_target,
            )

        if text.lower().startswith(("sim://", "mock://")) or text.lower() in ("sim", "mock"):
            simulator = SimulatedJLink()
            if simulated_target:
                try:
                    simulator.periodic_rtt = rtt_source(simulated_target)
                    # The probe sits on that sensor, so its UICR carries the
                    # sensor's ID, as a real one does (#471).
                    simulator.set_device_id(target_sensor_id(simulated_target))
                except ValueError as exc:
                    raise ConfigurationError(str(exc)) from exc
            transport: Transport = MockTransport(responder=simulator, timeout=timeout)
            rtt = RttClient(SimulatedRttBackend(simulator))
            server = None
            address = "simulated"
            # A simulator knows its own firmware, so it needs no ELF path
            # configured. Without this, every simulated run would have to be
            # told where a file that does not exist would have been.
            if elf is None:
                elf = simulator.firmware.path
        else:
            host, port = cls._parse_target(text)
            server = GdbServer(
                device=device,
                interface=interface,
                speed_khz=speed_khz,
                host=host,
                port=port,
                rtt_port=rtt_port,
                serial_number=serial_number,
                executable=server_executable,
                extra_arguments=None if attach else ["-nohalt"],
            )
            if start_server:
                server.start()
            transport, rtt = cls._start_gdb(server, gdb_executable, host, rtt_port, timeout)
            address = server.address

        try:
            probe = cls(
                session=GdbMiSession(transport, timeout=timeout),
                server=server,
                rtt=rtt,
                elf=elf,
                firmware=firmware,
                limits=limits,
                target_address=address,
                auto_check_errors=auto_check_errors,
            )
        except BaseException:
            if server is not None:
                server.stop()
            raise
        probe.attach_on_open = bool(attach)
        try:
            if initialise:
                probe.initialise()
        except Exception:
            probe.close()
            raise
        return probe

    @staticmethod
    def _start_gdb(server: GdbServer, gdb_executable: Optional[str], host: str,
                   rtt_port: int, timeout: float) -> Tuple[Transport, RttClient]:
        """Start GDB and the RTT client for a real probe.

        On failure the server is stopped before raising: no probe exists yet to
        close it, so a server started by this connect would outlive the run and
        hold the probe (#254). ``stop()`` leaves alone a server it did not spawn.
        """
        try:
            gdb = find_gdb(gdb_executable)
            if gdb is None:
                raise ConnectionFailedError(
                    "no ARM-capable GDB found. Install arm-none-eabi-gdb (it ships "
                    "with the GNU Arm Embedded toolchain) or pass "
                    "gdb_executable=... . The driver needs GDB for symbol lookup "
                    "and stack unwinding."
                )
            transport = ProcessTransport(
                [gdb, "--interpreter=mi2", "--quiet", "-nx"], timeout=timeout
            )
            return transport, RttClient(SocketRttBackend(host, rtt_port))
        except BaseException:
            server.stop()
            raise

    @staticmethod
    def _parse_target(resource: str) -> Tuple[str, int]:
        """Split ``jlink://host:port`` into its parts."""
        text = resource
        for prefix in ("jlink://", "gdb://", "tcp://"):
            if text.lower().startswith(prefix):
                text = text[len(prefix) :]
                break
        text = text.strip("/")
        if not text:
            return "127.0.0.1", DEFAULT_GDB_PORT
        if ":" in text:
            host, _, port = text.rpartition(":")
            try:
                return (host or "127.0.0.1"), int(port)
            except ValueError as exc:
                raise ConfigurationError(
                    "invalid port in probe resource %r" % resource
                ) from exc
        return text, DEFAULT_GDB_PORT

    # ------------------------------------------------------------------
    # Lifecycle
    # ------------------------------------------------------------------
    def _open(self) -> None:
        self._session.start()

    def _close(self) -> None:
        if self._rtt is not None:
            try:
                self._rtt.stop()
            # Closing must not raise, whatever RTT fails with.
            except Exception:  # noqa: BLE001  # pylint: disable=broad-exception-caught
                self._logger.debug("RTT did not stop cleanly", exc_info=True)
        try:
            if self._attached and not self.leave_halted:
                # Observed on nRF52840 with J-Link V9.42: after -target-detach
                # alone the core stays halted (DHCSR 0x00030003) and a sensor
                # stops advertising until it is reset.
                #
                # GDB is not told about this resume, and its register cache is
                # not flushed (rule J1, #396): the session detaches straight
                # after and GDB is never asked about this core again. The next
                # client to attach re-synchronises itself (attach(), #349).
                self._session.execute_console("monitor go", allow_error=True, timeout=5.0)
                self._halted = False
            if self._attached:
                self._session.execute("-target-detach", allow_error=True, timeout=5.0)
        # Closing must not raise: the session and server below must still close.
        except Exception:  # noqa: BLE001  # pylint: disable=broad-exception-caught
            self._logger.debug("resume or detach failed", exc_info=True)
        finally:
            self._attached = False
        try:
            self._session.close()
        finally:
            if self._server is not None:
                self._server.stop()

    @property
    def is_open(self) -> bool:
        """``True`` while the GDB session is alive."""
        return self._session.transport.is_open

    def _post_open(self) -> None:
        """Configure GDB, load symbols and attach to the target.

        ``confirm off`` and ``pagination off`` are not cosmetic: with either left
        on, GDB waits for a keypress at some point and an unattended run hangs.
        """
        for setting in (
            "-gdb-set confirm off",
            "-gdb-set pagination off",
            "-gdb-set print pretty off",
            "-gdb-set mi-async on",
            "-gdb-set mem inaccessible-by-default off",
        ):
            self._session.execute(setting, allow_error=True)

        if self._elf:
            self.load_symbols(self._elf)
        if not self.attach_on_open:
            self._logger.info("RTT only: not attaching, so the target is never halted")
            self._halted = False
        elif self._target_address:
            self.attach()

    # ------------------------------------------------------------------
    @property
    def session(self) -> GdbMiSession:
        """The underlying GDB/MI session, for commands the driver does not wrap."""
        return self._session

    @property
    def limits(self) -> ProbeLimits:
        """Capability envelope used for validation."""
        return self._limits

    @property
    def core_clock_hz(self) -> float:
        """Core clock used to convert cycles to seconds."""
        return self._limits.core_clock_hz

    @property
    def elf_path(self) -> Optional[str]:
        """Path of the ELF file currently providing symbols."""
        return self._elf

    @property
    def rtt(self) -> RttClient:
        """The RTT client.

        :raises BenchToolsError: if this link has no RTT.
        """
        if self._rtt is None:
            raise BenchToolsError("RTT is not available on this connection")
        return self._rtt

    def _read_identity(self) -> InstrumentIdentity:
        """Identify the probe using the J-Link ``monitor`` interface."""
        try:
            output = self._session.execute_console("monitor version", allow_error=True).text
        except GdbError:  # pragma: no cover - firmware without the command
            output = ""
        serial = ""
        match = re.search(r"S/?N:?\s*(\d+)", output)
        if match:
            serial = match.group(1)
        model = "J-Link"
        model_match = re.search(r"(J-Link[\w\s-]*?)(?:\s+compiled|\s*$|,)", output)
        if model_match:
            model = model_match.group(1).strip()
        firmware = ""
        firmware_match = re.search(r"(V\d+\.\d+\w*)", output)
        if firmware_match:
            firmware = firmware_match.group(1)
        if not output.strip() and self._server is not None:
            # J-Link GDB Server V9 rejects "monitor version" ('Unsupported remote
            # command'). The banner of a server this driver started still says
            # which probe it opened.
            banner = self._server.probe_identity()
            serial = banner.get("serial_number", "")
            firmware = banner.get("firmware", "")
            if banner:
                output = ", ".join(
                    "%s: %s" % (label, banner[key])
                    for key, label in (
                        ("firmware", "Firmware"),
                        ("hardware", "Hardware"),
                        ("serial_number", "S/N"),
                    )
                    if key in banner
                )
        return InstrumentIdentity(
            raw=output.strip() or "J-Link (no version reported)",
            manufacturer="SEGGER",
            model=model,
            serial_number=serial,
            firmware=firmware,
        )

    # ------------------------------------------------------------------
    # Symbols and attachment
    # ------------------------------------------------------------------
    @input_paths("elf")
    def load_symbols(self, elf: str) -> None:
        """Load debug symbols from an ELF file.

        Required for variables by name, source-line breakpoints and call stacks.
        """
        self._check_image(elf)
        self._session.execute('-file-exec-and-symbols "%s"' % elf.replace("\\", "/"))
        self._elf = elf

    def _check_image(self, path: str) -> None:
        """Refuse a missing file before GDB is asked to read it."""
        if not os.path.exists(path) and self._target_address != "simulated":
            raise ConfigurationError("no such ELF file: %s" % path)

    def attach(self) -> None:
        """Attach GDB to the target through the GDB Server, and halt the core.

        An attach has been seen to halt the core (#95), but not after an
        earlier client resumed it with ``monitor go``: GDB never saw that
        resume, and a client attaching to the same GDB Server afterwards found
        the core running while GDB took it for stopped. The driver's own
        ``close`` ends that way, so the second call against a GDB Server left
        running - every remote ``jlink://<host>:<port>`` and every run from
        the bench container - took a running core for a halted one: ``halt``
        did nothing, and the registers read ``0xDEADBEEF`` (issue #349, seen on
        5C1712 with GDB Server V9.42). ``monitor halt`` is harmless on a
        halted core, and GDB's register cache is flushed after it because GDB
        does not see what a ``monitor`` command does (#178).
        """
        address = self._target_address if self._target_address != "simulated" else "sim:0"
        record = self._session.execute(
            "-target-select extended-remote %s" % address, allow_error=True, timeout=30.0
        )
        if record.is_error:
            raise ConnectionFailedError(
                "could not attach to the target at %s: %s. Check the probe is "
                "connected, the target is powered, and the device name is right."
                % (address, record.error_message)
            )
        self._attached = True
        self.monitor("halt")

    @property
    def is_attached(self) -> bool:
        """``True`` once GDB is attached to the target."""
        return self._attached

    def monitor(self, command: str, timeout: Optional[float] = None) -> str:
        """Send a J-Link ``monitor`` command and return its output.

        The escape hatch for probe features the driver does not wrap -
        ``monitor reset``, ``monitor semihosting enable``, ``monitor flash
        breakpoints``.

        GDB does not see what a ``monitor`` command does to the core, so its
        register cache is flushed after every one (rule J1, #178, #396):
        ``reset``, ``halt``, ``flash erase`` or a caller's own command can all
        change the registers behind GDB's back, and a read afterwards would
        otherwise return what the core held before. ``monitor halt`` also
        marks the core halted.

        A ``*stopped`` record still buffered describes the core before the
        command, so it is discarded and :meth:`halt` does not report it (#428).

        ``monitor go`` (or ``g``) is refused (#428): the core would run while
        GDB still takes it for stopped, so :attr:`is_halted` would stay
        ``True``. Use :meth:`run` to resume the core.

        :raises ConfigurationError: for ``go`` or ``g``.
        """
        if command.strip().lower() in ("go", "g"):
            raise ConfigurationError(
                "monitor %r is refused: GDB does not see it, so the driver would "
                "still take the core for halted. Use run() to resume it." % command.strip()
            )
        text = self._session.execute_console("monitor %s" % command, timeout=timeout).text
        self._session.take_buffered_stop()
        self._flush_register_cache(timeout=timeout)
        if command.strip().lower() == "halt":
            self._halted = True
        return text

    # ------------------------------------------------------------------
    # Flash and verify
    # ------------------------------------------------------------------
    @input_paths("path")
    def flash(
        self,
        path: Optional[str] = None,
        verify: bool = True,
        reset: bool = True,
        timeout: float = 180.0,
        preserve: Sequence[Tuple[int, int]] = (),
    ) -> FlashResult:
        """Program an image onto the target.

        :param path: Image to program - an ELF or an Intel HEX file; the loaded
            ELF when omitted.
        :param verify: Compare the target against the file afterwards. On by
            default: programming that silently half-succeeded is the failure this
            catches, and it is cheap next to the write.
        :param reset: Reset and halt before programming. On by default, because
            programming a running target corrupts whatever it was doing.
        :param timeout: Seconds to allow; flashing a large image is slow.
        :param preserve: ``(address, size)`` ranges read before programming and
            written back afterwards. Flashing an nRF52840 image that holds a
            UICR record erased the whole UICR page, and with it a sensor ID at
            ``0x10001080`` that the image did not contain (issue #69).
        :raises BenchToolsError: if verification was requested and failed, or a
            preserved range does not read back as it was.
        """
        if path:
            self._check_image(path)
        elif not self._elf:
            raise ConfigurationError(
                "no image to flash: pass path=... or construct the probe with elf=..."
            )
        if reset:
            self.reset(halt=True)
        else:
            self._stop_if_running()
        kept = [(address, self.read_memory(address, size)) for address, size in preserve]

        # The file is named to "load" and read as the executable only afterwards.
        # GDB 15.2 on Windows, given an Intel HEX file on a mapped drive by
        # "file" and then "load", reported "has changed; re-reading symbols" and
        # exited with status 3 (issue #69). "load <file>" alone did not.
        command = 'load "%s"' % path.replace("\\", "/") if path else "load"
        if path:
            # Nothing held as the exec file when the image is loaded. After a
            # flash the image becomes the exec file, for verify; at the next
            # "load" GDB 15.2 re-checked it, said a combined HEX file "has
            # changed; re-reading symbols" and exited (#253).
            self._session.execute("-file-exec-and-symbols")
        started = time.monotonic()
        console = self._session.execute_console(command, timeout=timeout)

        sections: Dict[str, Tuple[int, int]] = {}
        for match in _LOAD_RE.finditer(console.text):
            sections[match.group("name")] = (
                int(match.group("lma"), 16),
                int(match.group("size"), 16),
            )
        if not sections:
            raise BenchToolsError(
                "flashing reported no sections loaded, so nothing was programmed.\n"
                "GDB said:\n%s" % (console.text or "(no output)")
            )
        # The J-Link GDB Server takes "load" into its flash cache and programs
        # the flash at the "-file-exec-and-symbols" that follows (#472): on
        # 5C1712 on 2026-12-10 "load" of 821 888 bytes returned in 0.23 s, a
        # read of the first bytes loaded was answered from the cache in
        # 0.01 s, and the symbol load took 27.96 s. The clock therefore stops
        # after the symbol load. A flash of the image already held (no path)
        # loads no symbols, so its time is the load's alone, and says so.
        if path:
            self.load_symbols(path)
        elapsed = time.monotonic() - started
        result = FlashResult(sections=sections, output=console.text, seconds=elapsed,
                             backend=self.backend)
        self._logger.info(
            "flashed %d bytes in %d section(s) in %.2f s (%s)",
            result.bytes_written, len(sections), elapsed,
            "load, programming and symbols" if path
            else "load only; the GDB Server may program the flash at a later command",
        )

        if verify:
            result.verify = self.verify(timeout=timeout)
            if not result.verify.matched:
                raise BenchToolsError(
                    "flash verification failed: section(s) %s do not match %s"
                    % (", ".join(result.verify.mismatched) or "none reported", self._elf)
                )
        result.preserved = self._restore(kept)
        self._cycle_counter_ready = False
        return result

    @input_paths("images", "backup")
    def restore(  # pylint: disable=too-many-arguments,too-many-positional-arguments,too-many-locals
        self,
        images: Sequence[str] = (),
        keep: Sequence[Tuple[int, int]] = (NRF52_UICR,),
        verify: bool = True,
        run: bool = True,
        timeout: float = 180.0,
        backup: Optional[str] = None,
        erase: Optional[bool] = None,
        backup_first: bool = True,
        pre_restore: Optional[str] = None,
    ) -> RestoreResult:
        """Put a known set of images back on the target, keeping UICR.

        For a specification's teardown, and for recovery after a failed
        bootloader or OTA update (#264): a SoftDevice, bootloader, application
        and settings, in the order given, or one combined image. *keep* is read
        once before anything is programmed, written back after each image that
        disturbs it, and read again at the end; a range that does not read as
        it did is an error, because a sensor that lost its ID is not restored.

        Or a backup :meth:`backup` took (#239), named by its manifest or
        directory. Its files are checked against the manifest before anything
        touches the part. Then, unless *backup_first* is ``False``, the part's
        present state is backed up (a "pre-restore" backup, see below); the
        part is chip-erased, each region's file is programmed - UICR's first -
        and verified, and every region is read back and compared with the
        SHA-256 the manifest holds. The erase is what the SoftDevice caveat
        needs - QS-01 and QS-01b chip-erase 5C1712 to go between s140 6.1.0
        (V10) and 7.2.0 (V11) - and what makes the erased bytes a backup's
        file leaves out read erased. It erases UICR too, so a *keep* range the
        backup holds is restored from the backup and checked against it, not
        written back; a *keep* range outside the backup is written back as
        before.

        The erase is the default only for a backup that holds the nRF52840's
        whole flash and its UICR (:data:`.backup.NRF52_WHOLE_PART`). From a
        backup of less, a chip erase would lose the rest for good, so an
        unstated *erase* is refused, naming what would be lost; pass
        ``erase=True`` to erase anyway or ``erase=False`` to programme over
        what is there.

        The pre-restore backup is taken with :meth:`backup` under
        *pre_restore* - by default the directory that holds the backup's own
        directory - labelled ``pre-restore``. When the part is to be erased it
        holds the whole part; otherwise the backup's regions. Every *keep*
        range the backup does not hold is in it too. With *backup_first*
        ``False``, an erase still saves those *keep* ranges there first, since
        after the erase they exist only in memory. If programming then fails,
        the error says the part is erased and partly programmed, how to
        re-run, and where the pre-restore backup is.

        :param images: Image files, programmed in this order.
        :param keep: ``(address, size)`` ranges that must come through
            unchanged; by default the nRF52's UICR page.
        :param verify: Verify each image after programming it.
        :param run: Leave the core running afterwards, else halted.
        :param backup: A backup's manifest, or the directory holding it,
            instead of *images*.
        :param erase: Chip-erase before programming. By default on for a
            backup of the whole part, refused for a backup of less, and off
            for *images*.
        :param backup_first: Back up the part's present state before
            restoring from a backup; ignored for *images*.
        :param pre_restore: Where the pre-restore backup's own directory is
            made; relative to the current directory, as other outputs are.
        :raises ConfigurationError: for no images, both images and a backup,
            an image that does not exist, a backup whose files are not what
            its manifest records, or an unstated *erase* with a backup that
            does not hold the whole part.
        :raises BenchToolsError: if an image does not verify, a kept range
            does not read back as it was, or a backed-up region does not read
            as it was backed up.

        Traces to: JLINK-FR-025, JLINK-FR-026.
        """
        if images and backup:
            raise ConfigurationError("restore takes images or a backup, not both")
        loaded = load_backup(backup) if backup else None
        erase = self._erase_for(loaded, erase)
        if loaded is not None:
            images = [region.file for region in _uicr_first(loaded.regions, erase)]
        if not images:
            raise ConfigurationError("restore needs at least one image")
        for path in images:
            self._check_image(path)
        ranges = [(int(address), int(size)) for address, size in keep]
        outside = covered(ranges, loaded.regions)[1] if loaded is not None else ranges
        started = time.monotonic()
        saved = self._save_before_restore(loaded, erase, outside, backup_first,
                                          pre_restore, timeout)
        self.reset(halt=True, timeout=timeout)
        before = [(address, self.read_memory(address, size)) for address, size in ranges]
        result = RestoreResult(
            images=list(images),
            kept={address: data.hex() for address, data in before},
            backend=self.backend,
            backup=loaded.manifest if loaded is not None else "",
            erased=erase,
            pre_restore=saved.manifest if saved is not None else "",
        )
        written_back = [(address, data) for address, data in before
                        if (address, len(data)) in outside]
        try:
            if erase:
                # The erase takes UICR with it, so nothing is preserved image
                # by image: what is kept is written back once, after the last.
                self.erase(timeout=timeout)
                for path in images:
                    result.flashes.append(self.flash(
                        path, verify=verify, reset=False, timeout=timeout))
                self._restore(written_back)
            else:
                for path in images:
                    result.flashes.append(self.flash(
                        path, verify=verify, reset=False, timeout=timeout, preserve=outside))
        except Exception as exc:  # noqa: BLE001  # pylint: disable=broad-exception-caught
            # Whatever failed - the probe, the host's files - the part is now
            # erased or partly programmed, and the message must say so.
            raise BenchToolsError(_restore_failed(result, saved, exc)) from exc
        changed = [
            address for address, data in written_back
            if self.read_memory(address, len(data)) != data
        ]
        mismatched = self._check_regions(loaded, result) if loaded is not None else []
        result.unchanged = not changed
        result.seconds = time.monotonic() - started
        if changed:
            raise BenchToolsError(
                "restore programmed %d image(s) but %s no longer read as before"
                % (len(images), ", ".join("0x%08x" % address for address in changed)))
        if mismatched:
            raise BenchToolsError(
                "restore programmed the backup %s but region(s) %s do not read as "
                "they were backed up" % (result.backup, ", ".join(mismatched)))
        self._logger.info("restored %d image(s), %d bytes, in %.1f s; kept %s unchanged",
                          len(images), result.bytes_written, result.seconds,
                          ", ".join("0x%08x" % address for address, _ in before) or "nothing")
        self.reset(halt=not run, timeout=timeout)
        return result

    @staticmethod
    def _erase_for(loaded: Optional[BackupResult], erase: Optional[bool]) -> bool:
        """Whether a restore erases: as asked, else only from a backup that
        holds the whole part (#239, review F1)."""
        if erase is not None:
            return bool(erase)
        if loaded is None:
            return False
        lost = not_held(NRF52_WHOLE_PART, loaded.regions)
        if lost:
            raise ConfigurationError(
                "the backup %s does not hold the whole part, so a chip erase would "
                "lose %s for good; pass erase=True (--erase) to erase anyway, or "
                "erase=False (--no-erase) to programme over what is there"
                % (loaded.manifest, ", ".join("0x%08x..0x%08x" % (address, address + size)
                                              for address, size in lost)))
        return True

    def _save_before_restore(  # pylint: disable=too-many-arguments,too-many-positional-arguments
        self,
        loaded: Optional[BackupResult],
        erase: bool,
        outside: Sequence[Tuple[int, int]],
        backup_first: bool,
        pre_restore: Optional[str],
        timeout: float,
    ) -> Optional[BackupResult]:
        """Back up what a restore is about to change (#239, review F2, F3):
        the part's present state before a restore from a backup, and in any
        case the *keep* ranges an erase would leave only in memory."""
        if loaded is not None and backup_first:
            if erase:
                regions = list(NRF52_BACKUP_REGIONS)
            else:
                regions = [(region.name, region.address, region.size)
                           for region in loaded.regions]
        elif erase and outside:
            regions = []
        else:
            return None
        held = [BackupRegion(name, address, size, "", "", "")
                for name, address, size in regions]
        for address, size in outside:
            for part, part_size in not_held([(address, size)], held):
                regions.append(("keep_%08x" % part, part, part_size))
        if not regions:
            return None
        if pre_restore is None:
            pre_restore = (os.path.dirname(loaded.directory) if loaded is not None
                           else os.path.join("results", "jlink_pre_restore"))
        return self.backup(pre_restore, regions=regions, run=False, timeout=timeout,
                           label="pre-restore")

    def _check_regions(self, loaded: BackupResult, result: RestoreResult) -> List[str]:
        """Read every backed-up region back and compare it with the manifest's
        SHA-256; record each in *result* and return the names that differ."""
        mismatched: List[str] = []
        for region in loaded.regions:
            digest = sha256_of(self.read_memory(region.address, region.size))
            matched = digest == region.sha256
            result.regions[region.name] = {
                "address": "0x%08x" % region.address, "size": region.size,
                "sha256": digest, "matched": matched,
            }
            if not matched:
                mismatched.append(region.name)
        return mismatched

    def backup(  # pylint: disable=too-many-locals  # each region's file and its checks
        self,
        directory: str,
        regions: Optional[Sequence[Any]] = None,
        run: bool = True,
        timeout: float = 180.0,
        label: str = "",
    ) -> BackupResult:
        """Read the target's memory into a backup that :meth:`restore` puts back.

        Each region is read twice with the core held halted from a reset, and
        written as an Intel HEX file; the two reads must agree and the file
        must read back as the bytes, or nothing is recorded. The halt is what
        keeps the firmware from writing its data pages during the read; the
        second read catches a fault in the transfer or the read, not a
        firmware write. The manifest,
        written last, holds each region's SHA-256 and its file's (see
        :mod:`.backup`). A new directory, named by the UTC time, is made under
        *directory* for every backup, so none is written over another.

        Halting a target that runs a SoftDevice stops its radio: a BLE link to
        it drops and it stops advertising (JLink_Integration_Notes §4.2). The
        step therefore ends with a reset that lets the core run, unless *run*
        is ``False``. It does so even when the backup fails.

        :param directory: Where the backup's own directory is made; relative
            to the current directory, as other outputs are.
        :param regions: What to read; by default the nRF52840's whole flash
            and its UICR (:data:`.backup.NRF52_BACKUP_REGIONS`). See
            :func:`.backup.backup_regions` for the forms an entry takes.
        :param run: Leave the core running afterwards, else halted.
        :param label: What the backup is for, recorded in its manifest.
        :raises ConfigurationError: for a region that is not valid.
        :raises BenchToolsError: if a region read differently twice, or its
            file does not read back as what was read.

        Traces to: JLINK-FR-026.
        """
        parsed = backup_regions(regions)
        started = time.monotonic()
        now = datetime.datetime.now(datetime.timezone.utc)
        try:
            self.reset(halt=True, timeout=timeout)
            reads = self._read_twice(parsed, timeout=timeout)
            result = BackupResult(
                directory=new_backup_directory(str(directory), now),
                backend=self.backend,
                taken=now.strftime("%Y-%m-%dT%H:%M:%SZ"),
                benchtools=__version__,
                label=label,
            )
            problems: List[str] = []
            for (name, address, size), (data, again) in zip(parsed, reads):
                path = os.path.join(result.directory, "%s_%08x.hex" % (name, address))
                with open(path, "w", encoding="ascii", newline="\n") as handle:
                    handle.write(write_intel_hex(address, data))
                if again != data:
                    problems.append("%s read differently the second time" % name)
                elif region_bytes(path, address, size) != data:
                    problems.append("%s does not read back from %s" % (name, path))
                result.regions.append(BackupRegion(
                    name, address, size, path, sha256_of(data), file_sha256(path)))
            if problems:
                result.checked = False
                raise BenchToolsError(
                    "the backup in %s is not usable, so no manifest was written: %s"
                    % (result.directory, "; ".join(problems)))
            result.write_manifest()
            result.seconds = time.monotonic() - started
            self._logger.info("backed up %d region(s), %d bytes, to %s in %.1f s",
                              len(result.regions), result.bytes_read, result.directory,
                              result.seconds)
        finally:
            self._leave_after_backup(run, timeout)
        return result

    def _leave_after_backup(self, run: bool, timeout: float) -> None:
        """End a backup with the reset that lets the core run, if asked; a
        failure to do so is logged, so it does not hide why the backup failed."""
        if not run:
            return
        try:
            self.reset(halt=False, timeout=timeout)
        except BenchToolsError:
            self._logger.warning("the reset that ends the backup failed", exc_info=True)

    def _read_twice(self, regions: Sequence[Tuple[str, int, int]],
                    timeout: float = 180.0) -> List[Tuple[bytes, bytes]]:
        """Each region read twice, with the core held halted between."""
        del timeout  # each read is a GDB transfer with its own limit
        return [(self.read_memory(address, size), self.read_memory(address, size))
                for _, address, size in regions]

    def _restore(self, kept: Sequence[Tuple[int, bytes]]) -> Dict[int, str]:
        """Write back ranges read before a flash, checking each one sticks."""
        restored: Dict[int, str] = {}
        for address, data in kept:
            if self.read_memory(address, len(data)) != data:
                self.write_memory(address, data)
                if self.read_memory(address, len(data)) != data:
                    raise BenchToolsError(
                        "could not restore %d preserved byte(s) at 0x%08x"
                        % (len(data), address)
                    )
            restored[address] = data.hex()
        return restored

    @input_paths("path")
    def image_build(self, path: Optional[str] = None) -> FirmwareBuild:
        """What the build system said about the image on the target.

        The probe knows which file it flashed; the build that produced that file
        writes a ``firmware_manifest.json`` beside it. Reading that is how a
        test can state the version it *put* on the part, rather than repeating a
        version string into a specification where it will go stale silently.

        This is a claim about the **file**, not about the part. It is worth
        saying because that is exactly what makes it useful: comparing it with
        what the running firmware reports over its own link is a real check on
        two independent things agreeing, and a version typed into a
        specification would make that comparison circular.

        :param path: Manifest, or a directory holding one. Defaults to the
            ``firmware`` the probe was configured with, then to beside the image
            currently loaded.
        :raises ConfigurationError: if there is no image and no path, or no
            manifest where it looked.

        Traces to: JLINK-FR-024.
        """
        target = path or self._firmware or self._elf
        if not target:
            raise ConfigurationError(
                "no image to describe: pass path=..., or give the probe "
                "firmware=<build directory> (or elf=..., and the manifest "
                "beside it is used)"
            )
        if os.path.isdir(target) or os.path.basename(target) == MANIFEST_NAME:
            where = target
        else:
            # An image rather than a manifest: the manifest is its neighbour.
            where = os.path.dirname(os.path.abspath(target)) or "."
        return FirmwareBuild.load(
            where,
            hint=(
                "The manifest is written by the build that produced the image; "
                "build the target firmware, or point image_build at the "
                "directory holding its manifest."
            ),
        )

    @input_paths("path")
    def verify(self, path: Optional[str] = None, timeout: float = 180.0) -> VerifyResult:
        """Compare the target's memory against an image file.

        Uses GDB's ``compare-sections``, which reads the target back and
        compares against the file's loadable sections.
        """
        if path:
            self.load_symbols(path)
        console = self._session.execute_console("compare-sections", timeout=timeout)
        sections = [
            SectionVerdict(
                name=match.group("name"),
                start=int(match.group("start"), 16),
                end=int(match.group("end"), 16),
                matched=match.group("verdict").lower() == "matched",
            )
            for match in _COMPARE_RE.finditer(console.text)
        ]
        return VerifyResult(sections=sections, output=console.text, backend=self.backend)

    def erase(self, timeout: float = 120.0, blank_check_address: Optional[int] = 0) -> str:
        """Erase the target's flash, and check that it did.

        The core is reset and halted first. On an nRF52840 running its
        firmware, "monitor flash erase" answered "Flash erase: O.K." and erased
        nothing; after a reset and halt it erased flash and UICR (issue #69).
        That is why the result is checked rather than taken from the server.

        :param blank_check_address: A flash word that must read erased
            (``0xFFFFFFFF``) afterwards; ``None`` skips the check, for a part
            whose flash is not at address 0.
        :raises BenchToolsError: if that word is not erased.
        """
        self.reset(halt=True, timeout=timeout)
        output = self.monitor("flash erase", timeout=timeout)
        if blank_check_address is not None:
            word = self.read_word(blank_check_address)
            if word != 0xFFFFFFFF:
                raise BenchToolsError(
                    "flash erase reported %r but 0x%08x still reads 0x%08x"
                    % (output.strip(), blank_check_address, word)
                )
        return output

    # ------------------------------------------------------------------
    # Run control
    # ------------------------------------------------------------------
    def reset(self, halt: bool = True, timeout: float = 30.0) -> None:
        """Reset the target.

        :param halt: Hold the core halted after reset. On by default: resetting
            into a running target and then halting it races the start-up code, so
            a test would sometimes catch ``main`` and sometimes the reset handler.
            ``False`` resets and then resumes the core.

        The J-Link GDB Server halts the core after ``monitor reset`` whatever
        the reset type, so a reset that is to leave the target running has to
        resume it. Seen on 5C1712 with GDB Server V9.42 (issue #177): after
        ``monitor reset 0`` alone DHCSR read 0x00030003 and the firmware stayed
        silent. It is resumed with ``-exec-continue``, as :meth:`run` does,
        rather than ``monitor go``, so that GDB knows the target is running.

        GDB does not see a ``monitor`` command change the core, so after one it
        still holds the registers it read before the reset. On 5C1712 (issue
        #178) ``program_counter()`` after ``reset()`` returned the PC from
        before the reset while ``monitor reg pc`` said 0x00000A80, the reset
        handler; after ``maintenance flush register-cache`` GDB read 0x00000A80
        too. :meth:`monitor` therefore flushes the cache after every command.

        A running core is halted first: GDB refuses every ``monitor`` command
        while the target runs, so after ``reset(halt=False)`` the next reset -
        and the one :meth:`flash` makes - failed with "Cannot execute this
        command while the target is running" (#259).
        """
        self._stop_if_running(timeout=timeout)
        self.monitor("reset" if halt else "reset 0", timeout=timeout)
        self._cycle_counter_ready = False
        if halt:
            self.monitor("halt", timeout=timeout)
        else:
            self.run(timeout=timeout)

    def _stop_if_running(self, timeout: float = 10.0, reason: str = "") -> None:
        """Halt the core if GDB has it running, so that it takes commands again.

        With *reason*, the halt is logged: a halt the caller did not ask for
        leaves the core halted, and the target stops doing its work until
        something resets or resumes it (#239).
        """
        self._sync_run_state()
        if self._attached and not self._halted:
            if reason:
                self._logger.info("halting the running core to %s; it stays halted "
                                  "until a reset or run", reason)
            self.halt(timeout=timeout)

    def _sync_run_state(self) -> None:
        """Take the run state from the ``*running`` and ``*stopped`` records.

        GDB sends a record for each run-state change it makes or sees, so
        :attr:`is_halted` follows those records rather than only the driver's
        own calls (#396). That was checked against the simulated GDB only, not
        on hardware (#427). GDB does not see ``monitor go``, so no record
        follows it. A probe with no GDB session (the SEGGER library driver) has
        no records to follow.
        """
        session = getattr(self, "_session", None)
        state = session.take_exec_state() if session is not None else None
        if state == "running":
            self._halted = False
        elif state == "stopped":
            self._halted = True

    def _flush_register_cache(self, timeout: Optional[float] = None) -> None:
        """Make GDB read the registers from the target again.

        Needed after anything that changes the core behind GDB's back, which a
        ``monitor`` command does. Raises if GDB refuses: a register read after
        that would return values the target no longer holds.
        """
        self._session.execute_console("maintenance flush register-cache", timeout=timeout)

    def run(self, timeout: Optional[float] = None) -> None:
        """Let the target run. Returns as soon as it is running."""
        self._session.clear_async()
        self._session.take_exec_state()
        self._session.execute("-exec-continue", timeout=timeout)
        self._halted = False
        self._sync_run_state()

    #: ``resume`` reads better in a sequence that has just halted.
    resume = run

    def halt(self, timeout: float = 10.0) -> HaltInfo:
        """Halt the target and report where it stopped.

        A core already halted - as every attach leaves it (#349) - is reported
        where it is, from its innermost frame, rather than at address 0.

        A core that stopped by itself since :meth:`run`, at a breakpoint for
        example, is reported with that stop's own reason and breakpoint number,
        taken from GDB's buffered ``*stopped`` record (#428). Each such stop is
        reported once.
        """
        self._sync_run_state()
        if self._halted:
            stop = self._session.take_buffered_stop()
            if stop is not None:
                return self._halt_info(stop)
            return self._halt_info({"reason": "signal-received", "frame": self._innermost_frame()})
        self._session.execute("-exec-interrupt", timeout=timeout, allow_error=True)
        info = self.wait_for_halt(timeout=timeout)
        return info

    #: ``stop`` is the name a test author reaches for.
    stop = halt

    def step(self, over: bool = True, instruction: bool = False, timeout: float = 10.0) -> HaltInfo:
        """Execute one step and report where the target stopped.

        :param over: Step over a call rather than into it.
        :param instruction: Step one machine instruction instead of one line.
        """
        command = (
            "-exec-step-instruction" if instruction else ("-exec-next" if over else "-exec-step")
        )
        self._session.clear_async()
        self._session.execute(command, timeout=timeout)
        return self.wait_for_halt(timeout=timeout)

    def wait_for_halt(self, timeout: float = 30.0) -> HaltInfo:
        """Wait for the target to stop and report why.

        :raises TransportTimeoutError: if it does not stop, which usually means
            the breakpoint was never reached.
        """
        results = self._session.wait_for_stop(timeout=timeout)
        self._session.take_exec_state()
        self._halted = True
        return self._halt_info(results)

    def _innermost_frame(self) -> Dict[str, Any]:
        """The halted core's innermost frame as GDB reports it; empty if none."""
        record = self._session.execute("-stack-list-frames 0 0", allow_error=True)
        frames = [] if record.is_error else (record.results.get("stack") or [])
        for entry in frames if isinstance(frames, list) else [frames]:
            if isinstance(entry, dict):
                return entry
        return {}

    def _halt_info(self, results: Dict[str, Any]) -> HaltInfo:
        frame = results.get("frame") or {}
        number = results.get("bkptno")
        return HaltInfo(
            reason=HaltReason.from_mi(str(results.get("reason", "unknown"))),
            function=str(frame.get("func", "")),
            file=str(frame.get("file", "")),
            line=int(frame.get("line", 0) or 0),
            address=int(str(frame.get("addr", "0x0")), 16) if frame.get("addr") else 0,
            breakpoint_number=int(number) if number and str(number).isdigit() else None,
            signal=str(results.get("signal-name", "")),
        )

    @property
    def is_halted(self) -> bool:
        """``True`` when the driver believes the target is halted.

        Follows GDB's ``*running`` and ``*stopped`` records as well as the
        driver's own calls. A ``monitor go`` is the exception: see
        :meth:`monitor`.
        """
        if self.is_open:
            self._sync_run_state()
        return self._halted

    def program_counter(self) -> int:
        """Read the program counter."""
        record = self._session.execute("-data-list-register-values x 15")
        values = record.results.get("register-values") or []
        for entry in values:
            if isinstance(entry, dict) and entry.get("number") == "15":
                return int(str(entry.get("value", "0")), 16)
        raise ProtocolError("GDB did not report the program counter")

    def registers(self) -> Dict[str, int]:
        """Read every core register, by name."""
        names = self._session.execute("-data-list-register-names").results.get(
            "register-names"
        ) or []
        values = self._session.execute("-data-list-register-values x").results.get(
            "register-values"
        ) or []
        out: Dict[str, int] = {}
        for entry in values:
            if not isinstance(entry, dict):
                continue
            index = int(entry.get("number", "-1"))
            if 0 <= index < len(names) and names[index]:
                try:
                    out[str(names[index])] = int(str(entry.get("value", "0")), 16)
                except ValueError:
                    continue
        return out

    # ------------------------------------------------------------------
    # Breakpoints
    # ------------------------------------------------------------------
    def set_breakpoint(
        self,
        location: str,
        temporary: bool = False,
        hardware: bool = False,
        condition: Optional[str] = None,
    ) -> Breakpoint:
        """Set a breakpoint.

        :param location: ``"file.c:123"``, a function name, or ``"*0x08001234"``.
        :param temporary: Delete the breakpoint when it is first hit.
        :param hardware: Use a hardware comparator. Needed in flash on most
            Cortex-M parts, and limited to a handful.
        :param condition: A C expression; the target stops only when it is true.
        :raises ConfigurationError: if no hardware comparator is free.
        """
        if hardware:
            used = sum(
                1 for entry in self.list_breakpoints()
                if entry.kind is BreakpointKind.HARDWARE
            )
            if used >= self._limits.max_hardware_breakpoints:
                raise ConfigurationError(
                    "all %d hardware breakpoints on the %s are in use; delete one "
                    "first, or use a software breakpoint if the location is in RAM"
                    % (self._limits.max_hardware_breakpoints, self._limits.model)
                )
        arguments = []
        if temporary:
            arguments.append("-t")
        if hardware:
            arguments.append("-h")
        if condition:
            arguments.append('-c "%s"' % condition)
        arguments.append(location)

        record = self._session.execute("-break-insert %s" % " ".join(arguments))
        return self._breakpoint_from_mi(
            record.results.get("bkpt") or {}, location, temporary, hardware
        )

    def _breakpoint_from_mi(
        self, entry: Dict[str, Any], location: str, temporary: bool, hardware: bool
    ) -> Breakpoint:
        kind = BreakpointKind.SOFTWARE
        if temporary:
            kind = BreakpointKind.TEMPORARY
        elif hardware or str(entry.get("type", "")).startswith("hw"):
            kind = BreakpointKind.HARDWARE
        return Breakpoint(
            number=int(entry.get("number", 0) or 0),
            location=location,
            address=int(str(entry.get("addr", "0x0")), 16) if entry.get("addr") else 0,
            function=str(entry.get("func", "")),
            file=str(entry.get("file", "")),
            line=int(entry.get("line", 0) or 0),
            kind=kind,
            condition=str(entry.get("cond", "")),
        )

    def set_watchpoint(
        self,
        expression: str,
        kind: Union[WatchpointKind, str] = WatchpointKind.WRITE,
    ) -> Watchpoint:
        """Stop the target when a variable is accessed.

        :param expression: Usually a variable name.
        :param kind: ``WRITE``, ``READ`` or ``ACCESS``.
        """
        chosen = WatchpointKind.coerce(kind)
        flag = {"WRITE": "", "READ": "-r", "ACCESS": "-a"}[chosen.value]
        record = self._session.execute(
            "-break-watch %s %s" % (flag, expression) if flag else "-break-watch %s" % expression
        )
        entry = (
            record.results.get("wpt")
            or record.results.get("hw-rwpt")
            or record.results.get("hw-awpt")
            or {}
        )
        return Watchpoint(
            number=int(entry.get("number", 0) or 0),
            expression=str(entry.get("exp", expression)),
            kind=chosen,
        )

    def list_breakpoints(self) -> List[Breakpoint]:
        """Return the breakpoints currently set."""
        record = self._session.execute("-break-list")
        table = record.results.get("BreakpointTable") or {}
        body = table.get("body") or []
        entries = body if isinstance(body, list) else [body]
        out: List[Breakpoint] = []
        for entry in entries:
            if not isinstance(entry, dict):
                continue
            if entry.get("file"):
                location = "%s:%s" % (entry.get("file", ""), entry.get("line", ""))
            else:
                location = str(entry.get("func", ""))
            out.append(
                self._breakpoint_from_mi(
                    entry, location, str(entry.get("disp")) == "del",
                    str(entry.get("type", "")).startswith("hw"),
                )
            )
        return out

    def delete_breakpoint(self, number: int) -> None:
        """Delete one breakpoint or watchpoint by number."""
        self._session.execute("-break-delete %d" % int(number))

    def clear_breakpoints(self) -> None:
        """Delete every breakpoint and watchpoint."""
        self._session.execute("-break-delete")

    def run_to(self, location: str, timeout: float = 30.0) -> HaltInfo:
        """Set a temporary breakpoint, run, and wait for it.

        The common shape of a bench step: get the target to a known place.
        """
        self.set_breakpoint(location, temporary=True)
        self.run()
        return self.wait_for_halt(timeout=timeout)

    # ------------------------------------------------------------------
    # Memory
    # ------------------------------------------------------------------
    def read_memory(self, address: int, size: int) -> bytes:
        """Read *size* bytes from *address*.

        Transfers larger than the probe's limit are split, so a caller can ask
        for a whole RAM region without knowing the chunk size.

        GDB reads no memory while it knows the core runs ("Cannot execute this
        command while the target is running"), so a running core is halted
        first and left halted, as :meth:`flash` does. GDB refused the read of
        the ID word on 5C168B after a backup had ended with
        ``reset(halt=False)`` (#239, 2026-12-10).
        """
        if size < 0:
            raise ConfigurationError("size must not be negative, got %r" % (size,))
        if size == 0:
            return b""
        self._stop_if_running(reason="read memory")
        chunk = self._limits.max_transfer_bytes
        out = bytearray()
        offset = 0
        while offset < size:
            count = min(chunk, size - offset)
            record = self._session.execute(
                "-data-read-memory-bytes 0x%x %d" % (address + offset, count)
            )
            blocks = record.results.get("memory") or []
            if not blocks:
                raise ProtocolError(
                    "GDB returned no data for %d bytes at 0x%08x" % (count, address + offset)
                )
            block = blocks[0] if isinstance(blocks, list) else blocks
            contents = str(block.get("contents", ""))
            try:
                data = bytes.fromhex(contents)
            except ValueError as exc:
                raise ProtocolError("unparsable memory contents %r" % contents[:40]) from exc
            if not data:
                raise ProtocolError("GDB returned an empty block at 0x%08x" % (address + offset))
            out += data
            offset += len(data)
        return bytes(out[:size])

    def write_memory(self, address: int, data: bytes) -> None:
        """Write *data* to *address*, splitting large transfers.

        A running core is halted first, as for :meth:`read_memory`.
        """
        self._stop_if_running(reason="write memory")
        payload = bytes(data)
        chunk = self._limits.max_transfer_bytes
        for offset in range(0, len(payload), chunk):
            piece = payload[offset : offset + chunk]
            self._session.execute(
                '-data-write-memory-bytes 0x%x "%s"' % (address + offset, piece.hex())
            )

    def read_word(self, address: int) -> int:
        """Read one little-endian 32-bit word."""
        return int.from_bytes(self.read_memory(address, 4), "little")

    def write_word(self, address: int, value: int) -> None:
        """Write one little-endian 32-bit word."""
        self.write_memory(address, int(value & 0xFFFFFFFF).to_bytes(4, "little"))

    def read_u8(self, address: int) -> int:
        """Read one byte."""
        return self.read_memory(address, 1)[0]

    def read_u16(self, address: int) -> int:
        """Read one little-endian 16-bit halfword."""
        return int.from_bytes(self.read_memory(address, 2), "little")

    def read_integer(
        self,
        address: int,
        size: int,
        byteorder: str = "little",
        signed: bool = False,
    ) -> int:
        """Read *size* bytes at *address* as one integer.

        The word accessors above are little-endian because that is how the core
        loads a word. A field a part was *programmed* with need not be: an
        identifier written into a device at manufacture is usually laid out in
        address order, most significant byte first, because that is the order it
        is printed and read back in. Nor need it be four bytes.

        Both of those are properties of the thing being read, not of the
        debugger, so they are arguments:

            probe.read_integer(0x10001081, 3, byteorder="big")

        :param address: First byte.
        :param size: How many bytes, 1 to 8.
        :param byteorder: ``"big"`` for address order, ``"little"`` otherwise.
        :param signed: Interpret as two's complement.
        :raises ConfigurationError: for a size outside 1 to 8, or a byte order
            that is neither - a misspelling here would otherwise read a
            plausible and entirely wrong number.

        Traces to: JLINK-FR-043.
        """
        count = int(size)
        if not 1 <= count <= 8:
            raise ConfigurationError(
                "read_integer takes 1 to 8 bytes, not %r. For a larger field "
                "use read_memory and decode it where its meaning is known."
                % (size,)
            )
        order = str(byteorder).lower()
        if order not in ("little", "big"):
            raise ConfigurationError(
                "byteorder must be 'little' or 'big', not %r" % (byteorder,)
            )
        return int.from_bytes(self.read_memory(address, count), order, signed=bool(signed))

    #: Reading RAM is reading memory; the alias is for readability in specs.
    read_ram = read_memory
    write_ram = write_memory

    # ------------------------------------------------------------------
    # Variables
    # ------------------------------------------------------------------
    def read_variable(self, name: str) -> Any:
        """Read a variable by name, converted to a Python value.

        Needs symbols. Integers, floats, strings, pointers and simple structures
        are converted; anything else is returned as GDB's own text, which is
        better than guessing.

        A variable GDB places at address 0 is refused rather than read
        (:meth:`_refuse_address_zero`, #352).
        """
        self._refuse_address_zero(name, "read")
        record = self._session.execute(
            '-data-evaluate-expression "%s"' % name, allow_error=True
        )
        if record.is_error:
            raise MeasurementError(
                "cannot read %r: %s%s"
                % (
                    name,
                    record.error_message,
                    "" if self._elf else " (no ELF file is loaded, so there are no symbols)",
                )
            )
        return self._parse_gdb_value(str(record.results.get("value", "")))

    def write_variable(self, name: str, value: Any) -> None:
        """Write a variable by name. One at address 0 is refused (#352)."""
        self._refuse_address_zero(name, "write")
        if isinstance(value, bool):
            text = "1" if value else "0"
        elif isinstance(value, (int, float)):
            text = repr(value)
        else:
            text = '"%s"' % value
        record = self._session.execute_console(
            "set var %s=%s" % (name, text), allow_error=True
        )
        if record.record.is_error:
            raise MeasurementError(
                "cannot write %r: %s" % (name, record.record.error_message)
            )
        self._after_configuration()

    def variable_address(self, name: str) -> int:
        """Address of a variable. Address 0 is refused (#352)."""
        address = self._address_of(name)
        if address == 0:
            raise MeasurementError(self._address_zero_message(name, "locate"))
        return address

    def _refuse_address_zero(self, name: str, action: str) -> None:
        """Refuse *name* if GDB places it at address 0.

        A variable the linker discarded can keep its debug entry with address
        0, and GDB then reports it as static storage there. Address 0 is the
        vector table on every Cortex-M, so a read returned the initial stack
        pointer as the variable's value: ``m_freq`` read ``0x20000400`` on
        5C1712 (#352). An expression that has no address, such as a register,
        is not checked. Nor is one that may have a side effect - an increment,
        an assignment or a call - because the check evaluates it once more;
        any parenthesis counts, so a cast such as ``(uint32_t)x`` is not
        checked either.
        """
        if _MAY_HAVE_SIDE_EFFECT.search(name):
            return
        try:
            address = self._address_of(name)
        except (MeasurementError, ProtocolError):
            return
        if address == 0:
            raise MeasurementError(self._address_zero_message(name, action))

    @staticmethod
    def _address_zero_message(name: str, action: str) -> str:
        return (
            "cannot %s %r: GDB places it at address 0, which on a Cortex-M is the "
            "vector table, not a variable. It is probably not in the image (the "
            "linker removed it), or a null pointer was followed; check that the "
            "ELF is the image's own" % (action, name)
        )

    def _address_of(self, name: str) -> int:
        """The address GDB gives ``&(name)``.

        Parenthesised so that ``a + 1`` is not taken as ``(&a) + 1``.
        """
        value = self._session.execute(
            '-data-evaluate-expression "&(%s)"' % name, allow_error=True
        )
        if value.is_error:
            raise MeasurementError(
                "cannot take the address of %r: %s" % (name, value.error_message)
            )
        match = re.search(r"0x[0-9a-fA-F]+", str(value.results.get("value", "")))
        if not match:
            raise ProtocolError(
                "GDB gave no address for %r: %r" % (name, value.results.get("value"))
            )
        return int(match.group(0), 16)

    def variable_size(self, name: str) -> int:
        """Size of a variable in bytes."""
        value = self._session.execute(
            '-data-evaluate-expression "sizeof(%s)"' % name, allow_error=True
        )
        if value.is_error:
            raise MeasurementError("cannot size %r: %s" % (name, value.error_message))
        return int(str(value.results.get("value", "0")).strip(), 0)

    def evaluate(self, expression: str) -> Any:
        """Evaluate an arbitrary C expression in the target's context."""
        record = self._session.execute(
            '-data-evaluate-expression "%s"' % expression.replace('"', '\\"'),
            allow_error=True,
        )
        if record.is_error:
            raise MeasurementError(
                "cannot evaluate %r: %s" % (expression, record.error_message)
            )
        return self._parse_gdb_value(str(record.results.get("value", "")))

    @staticmethod
    def _parse_gdb_value(text: str) -> Any:
        """Convert GDB's rendering of a value into a Python object."""
        value = text.strip()
        if not value:
            return None
        # A structure: "{a = 1, b = 2}". First, because a field may hold a quoted
        # string, and the string rule below would then return that string as the
        # whole structure (seen on hardware with a struct holding a char pointer).
        if value.startswith("{") and value.endswith("}"):
            return JLinkProbe._parse_gdb_struct(value)
        # A pointer or a cast: "(uint32_t *) 0x20000104".
        pointer = re.match(r"^\([^)]*\)\s*(0x[0-9a-fA-F]+)", value)
        if pointer:
            return int(pointer.group(1), 16)
        # A quoted string, possibly preceded by an address for a char array.
        quoted = re.search(r'"((?:[^"\\]|\\.)*)"', value)
        if quoted and (value.startswith('"') or "0x" in value.split('"')[0]):
            return quoted.group(1)
        return JLinkProbe._parse_gdb_scalar(value)

    @staticmethod
    def _parse_gdb_struct(value: str) -> Any:
        """Convert a structure, ``{a = 1, b = 2}``, into a dict of its fields;
        one with no ``name = value`` fields is returned as the text it was."""
        fields: Dict[str, Any] = {}
        for part in JLinkProbe._split_fields(value[1:-1]):
            key, equals, item = part.partition("=")
            if equals:
                fields[key.strip()] = JLinkProbe._parse_gdb_value(item)
        if fields:
            return fields
        return value

    @staticmethod
    def _parse_gdb_scalar(value: str) -> Any:
        """Convert a number or a boolean; anything else, such as an enum's name,
        is returned as the text it was."""
        # An enum rendered as "2" or as its name.
        try:
            return int(value, 0)
        except ValueError:
            pass
        try:
            return float(value)
        except ValueError:
            pass
        if value in ("true", "false"):
            return value == "true"
        return value

    @staticmethod
    def _split_fields(body: str) -> List[str]:
        """Split a structure's body at top-level commas, not inside a nested
        structure or a quoted string or character."""
        parts: List[str] = []
        depth, start, quote, escaped = 0, 0, "", False
        for index, char in enumerate(body):
            if quote:
                if escaped:
                    escaped = False
                elif char == "\\":
                    escaped = True
                elif char == quote:
                    quote = ""
            elif char in "\"'":
                quote = char
            elif char == "{":
                depth += 1
            elif char == "}":
                depth -= 1
            elif char == "," and depth == 0:
                parts.append(body[start:index])
                start = index + 1
        parts.append(body[start:])
        return parts

    # ------------------------------------------------------------------
    # Call stack
    # ------------------------------------------------------------------
    def call_stack(self, limit: Optional[int] = None) -> List[StackFrame]:
        """Return the target's call stack, innermost frame first.

        Needs symbols and the target halted. Unwinding is GDB's, so it is as good
        as the debug information in the ELF.
        """
        command = "-stack-list-frames"
        if limit is not None:
            if limit < 1:
                raise ConfigurationError("limit must be at least 1, got %r" % (limit,))
            command += " 0 %d" % (limit - 1)
        record = self._session.execute(command, allow_error=True)
        if record.is_error:
            raise MeasurementError(
                "cannot read the call stack: %s%s"
                % (
                    record.error_message,
                    "" if self._halted else " (the target must be halted)",
                )
            )
        frames = record.results.get("stack") or []
        out: List[StackFrame] = []
        for entry in frames if isinstance(frames, list) else [frames]:
            if not isinstance(entry, dict):
                continue
            out.append(
                StackFrame(
                    level=int(entry.get("level", len(out)) or 0),
                    function=str(entry.get("func", "")),
                    file=str(entry.get("file", "")),
                    line=int(entry.get("line", 0) or 0),
                    address=int(str(entry.get("addr", "0x0")), 16) if entry.get("addr") else 0,
                )
            )
        return out

    #: ``backtrace`` is what a GDB user will look for.
    backtrace = call_stack

    # ------------------------------------------------------------------
    # RTT
    # ------------------------------------------------------------------
    def rtt_start(self, log_path: Optional[str] = None, channel: int = 0) -> None:
        """Start RTT, optionally logging everything to a file."""
        if channel >= self._limits.max_rtt_channels:
            raise ConfigurationError(
                "channel %d is beyond the %d configured RTT channels"
                % (channel, self._limits.max_rtt_channels)
            )
        # J-Link GDB Server V9.42 answers "Target does not support this
        # command": it finds the RTT control block itself and serves channel 0
        # on its RTT port unasked (issue #69). Older servers want the command.
        # Without an attach there is no target to send it to, and V9.42 does
        # not need it (#95).
        if self._attached:
            self._session.execute_console("monitor rtt start", allow_error=True, timeout=10.0)
        self.rtt.start(log_path=log_path)

    def rtt_stop(self) -> None:
        """Stop RTT and close any log."""
        if self._rtt is not None:
            self._rtt.stop()

    def rtt_read_lines(self) -> List[str]:
        """Return and consume the RTT lines received so far."""
        return self.rtt.read_lines()

    def rtt_write(self, text: str) -> None:
        """Send a line to the target over RTT."""
        self.rtt.write(text)

    def rtt_expect(self, pattern: str, timeout: float = 5.0):
        """Wait for an RTT line matching *pattern* and return the match."""
        return self.rtt.expect(pattern, timeout=timeout)

    def rtt_samples(  # pylint: disable=too-many-arguments,too-many-positional-arguments
        self,
        pattern: str,
        count: int = 5,
        timeout: float = 30.0,
        scale: float = 1.0,
        unit: str = "",
        name: str = "",
    ) -> SampleSet:
        """Take a number from each of the next *count* RTT lines that match.

        Only lines that arrive after the call count: a line already waiting
        was logged before the test asked, and would be yesterday's reading.

        :param pattern: Regular expression whose first group is the number,
            e.g. ``MCU Temperature:\\s*(-?[0-9]+)mC``.
        :param timeout: Seconds to wait for all *count*. Fewer is returned
            rather than raised, with ``count`` saying how many came: a target
            that went quiet is a failed test, not a broken bench.
        :param scale: Multiplies each number, e.g. ``0.001`` for mC to degrees C.

        Traces to: JLINK-FR-102.
        """
        samples = SampleSet(name=name or pattern, unit=unit, requested=int(count))
        self.rtt.read_lines()
        started = time.monotonic()
        while samples.count < samples.requested and time.monotonic() - started < timeout:
            for line in self.rtt.read_lines():
                value = extract_number(line, pattern)
                if value is not None and samples.count < samples.requested:
                    samples.add(value * float(scale), source=line.strip(),
                                at=time.monotonic() - started)
            time.sleep(0.05)
        return samples

    def rtt_lines_within(self, timeout: float = 2.0) -> int:
        """Count the RTT lines the target emits within *timeout* seconds.

        "Is it running?" is a question about output arriving at all, and a
        silent target is a **failed test**, not a broken bench. Waiting for a
        pattern raises on timeout, which a runner records as an error - the
        wrong verdict for a sensor that started and said nothing. This returns a
        count instead, so a specification bounds it like any other measurement
        (``min: 1``) and a silence is a failure with a number beside it.

        Lines are consumed, as :meth:`rtt_read_lines` consumes them; they remain
        in :attr:`rtt_log`.

        Traces to: JLINK-FR-054.
        """
        deadline = time.monotonic() + max(0.0, float(timeout))
        seen = len(self.rtt_read_lines())
        while seen == 0 and time.monotonic() < deadline:
            time.sleep(min(0.05, max(0.0, deadline - time.monotonic())))
            seen += len(self.rtt_read_lines())
        self._logger.info("%d RTT line(s) within %.2f s", seen, timeout)
        return seen

    def rtt_command(self, text: str, pattern: str = ".+", timeout: float = 5.0):
        """Send an RTT command and wait for its reply."""
        return self.rtt.command(text, pattern=pattern, timeout=timeout)

    @property
    def rtt_log(self) -> List[str]:
        """Every RTT line received since RTT started."""
        return self.rtt.history

    # ------------------------------------------------------------------
    # Timing
    # ------------------------------------------------------------------
    def enable_cycle_counter(self) -> None:
        """Enable the Cortex-M DWT cycle counter.

        Sets ``TRCENA`` in DEMCR and ``CYCCNTENA`` in DWT_CTRL. Without both, the
        cycle counter reads zero and every cycle-based measurement silently
        returns nothing.
        """
        self.write_word(DEMCR, self.read_word(DEMCR) | DEMCR_TRCENA)
        self.write_word(DWT_CTRL, self.read_word(DWT_CTRL) | DWT_CTRL_CYCCNTENA)
        self._cycle_counter_ready = True

    def read_cycle_counter(self) -> int:
        """Read the DWT cycle counter."""
        if not self._cycle_counter_ready:
            self.enable_cycle_counter()
        return self.read_word(DWT_CYCCNT)

    def measure_time_between(  # pylint: disable=too-many-arguments,too-many-positional-arguments,too-many-locals
        # One keyword per timing method's parameters; callers pass them by name.
        self,
        start: str,
        end: str,
        method: Union[TimingMethod, str] = TimingMethod.CYCLE_COUNTER,
        repeat: int = 1,
        timeout: float = 30.0,
        timer_variable: Optional[str] = None,
        timer_hz: Optional[float] = None,
        start_variable: Optional[str] = None,
        end_variable: Optional[str] = None,
        itm_port: int = 1,
        itm_prescaler: int = 1,
    ) -> TimingResult:
        """Measure the interval between two code locations.

        :param start: Location where the interval starts, e.g. ``"sensor.c:40"``.
        :param end: Location where it ends.
        :param method: See :class:`~benchtools.instruments.jlink.constants.TimingMethod`.
            The default counts core cycles and is the most accurate of the
            halting methods.
        :param repeat: Measure this many times and return statistics. Worth more
            than one whenever the interval might vary.
        :param timer_variable: ``TARGET_TIMER``: variable holding the target's own
            timer, read at both points.
        :param timer_hz: ``TARGET_TIMER``: tick rate of that timer.
        :param start_variable: ``TARGET_TIMER``: variable the firmware has already
            filled in at the start point, instead of reading a timer.
        :param end_variable: ``TARGET_TIMER``: the same for the end point.
        :param itm_port: ``SWO_ITM``: stimulus port the firmware writes to.
        :param itm_prescaler: ``SWO_ITM``: trace clock prescaler.
        :raises MeasurementError: if no sample could be taken.
        """
        chosen = TimingMethod.coerce(method)
        if repeat < 1:
            raise ConfigurationError("repeat must be at least 1, got %r" % (repeat,))

        if chosen is TimingMethod.SWO_ITM:
            return self._measure_swo(start, end, repeat, itm_port, itm_prescaler, timeout)
        if chosen is TimingMethod.TARGET_TIMER:
            if start_variable and end_variable:
                return self._measure_target_variables(
                    start, end, repeat, start_variable, end_variable, timer_hz, timeout
                )
            if not timer_variable:
                raise ConfigurationError(
                    "TARGET_TIMER needs either timer_variable=... (read at both "
                    "points) or both start_variable=... and end_variable=... "
                    "(filled in by the firmware)"
                )

        samples: List[TimingSample] = []
        if chosen is TimingMethod.CYCLE_COUNTER:
            self.enable_cycle_counter()

        start_bp = self.set_breakpoint(start)
        end_bp = self.set_breakpoint(end)
        try:
            for _ in range(repeat):
                self._run_to_breakpoint(start_bp, timeout)
                begin = self._sample_clock(chosen, timer_variable)
                self._run_to_breakpoint(end_bp, timeout)
                finish = self._sample_clock(chosen, timer_variable)
                samples.append(self._to_sample(chosen, begin, finish, timer_hz))
        finally:
            for breakpoint_ in (start_bp, end_bp):
                try:
                    self.delete_breakpoint(breakpoint_.number)
                except BenchToolsError:  # pragma: no cover - best effort cleanup
                    self._logger.debug("could not delete breakpoint %d", breakpoint_.number)

        return TimingResult(
            method=chosen,
            samples=samples,
            start=start,
            end=end,
            core_clock_hz=self.core_clock_hz if chosen is TimingMethod.CYCLE_COUNTER else None,
            halts_target=True,
        )

    def _run_to_breakpoint(self, breakpoint_: Breakpoint, timeout: float) -> None:
        """Resume and wait until *breakpoint_* is the one that hit."""
        deadline = time.monotonic() + timeout
        while True:
            self.run()
            info = self.wait_for_halt(timeout=max(deadline - time.monotonic(), 0.1))
            if info.breakpoint_number in (None, breakpoint_.number):
                return
            if time.monotonic() >= deadline:
                raise MeasurementError(
                    "never reached %s: stopped at %s instead"
                    % (breakpoint_.location, info.location)
                )

    def _sample_clock(self, method: TimingMethod, timer_variable: Optional[str]):
        if method is TimingMethod.CYCLE_COUNTER:
            return self.read_cycle_counter()
        if method is TimingMethod.HOST_CLOCK:
            return time.perf_counter()
        if method is TimingMethod.TARGET_TIMER:
            return int(self.read_variable(timer_variable))
        raise ConfigurationError("unsupported timing method %r" % method)

    def _to_sample(self, method: TimingMethod, begin, finish, timer_hz) -> TimingSample:
        if method is TimingMethod.CYCLE_COUNTER:
            cycles = self._counter_delta(int(begin), int(finish))
            return TimingSample(
                seconds=cycles / self.core_clock_hz, cycles=cycles,
                start_raw=begin, end_raw=finish,
            )
        if method is TimingMethod.HOST_CLOCK:
            return TimingSample(
                seconds=float(finish) - float(begin), start_raw=begin, end_raw=finish
            )
        ticks = self._counter_delta(int(begin), int(finish))
        rate = float(timer_hz) if timer_hz else self.core_clock_hz
        return TimingSample(
            seconds=ticks / rate, cycles=ticks, start_raw=begin, end_raw=finish
        )

    @staticmethod
    def _counter_delta(begin: int, finish: int) -> int:
        """Difference between two 32-bit counter readings, allowing one wrap.

        The DWT counter wraps every 2**32 cycles - 67 s at 64 MHz - and without
        this a wrapped interval reads as a huge negative number.
        """
        delta = finish - begin
        if delta < 0:
            delta += 1 << 32
        return delta

    def _measure_target_variables(  # pylint: disable=too-many-arguments,too-many-positional-arguments
        # The TARGET_TIMER parameters of measure_time_between, passed through.
        self, start, end, repeat, start_variable, end_variable, timer_hz, timeout
    ) -> TimingResult:
        """Read two variables the firmware has already filled in."""
        samples: List[TimingSample] = []
        end_bp = self.set_breakpoint(end)
        try:
            for _ in range(repeat):
                self._run_to_breakpoint(end_bp, timeout)
                begin = int(self.read_variable(start_variable))
                finish = int(self.read_variable(end_variable))
                ticks = self._counter_delta(begin, finish)
                rate = float(timer_hz) if timer_hz else self.core_clock_hz
                samples.append(
                    TimingSample(
                        seconds=ticks / rate, cycles=ticks, start_raw=begin, end_raw=finish
                    )
                )
        finally:
            try:
                self.delete_breakpoint(end_bp.number)
            except BenchToolsError:  # pragma: no cover
                pass
        return TimingResult(
            method=TimingMethod.TARGET_TIMER, samples=samples, start=start, end=end,
            core_clock_hz=float(timer_hz) if timer_hz else self.core_clock_hz,
            halts_target=True,
        )

    # The SWO_ITM parameters of measure_time_between, passed through.
    def _measure_swo(  # pylint: disable=too-many-arguments,too-many-positional-arguments
        self, start, end, repeat, port, prescaler, timeout
    ) -> TimingResult:
        """Measure from ITM timestamps, without halting the target."""
        decoder = ItmDecoder(prescaler=prescaler)
        self._adopt(decoder)
        events = self._collect_itm(decoder, port, repeat, timeout)
        if len(events) < 2:
            raise MeasurementError(
                "SWO produced %d event(s) on port %d; two are needed for an "
                "interval. Check the SWO pin is wired, trace is enabled "
                "(monitor swo start), and the firmware writes to that port."
                % (len(events), port)
            )
        samples: List[TimingSample] = []
        for index in range(0, len(events) - 1, 2):
            begin, finish = events[index], events[index + 1]
            if begin.timestamp is None or finish.timestamp is None:
                continue
            ticks = finish.timestamp - begin.timestamp
            cycles = ticks * prescaler
            samples.append(
                TimingSample(
                    seconds=cycles / self.core_clock_hz, cycles=cycles,
                    start_raw=begin.timestamp, end_raw=finish.timestamp,
                )
            )
        return TimingResult(
            method=TimingMethod.SWO_ITM, samples=samples, start=start, end=end,
            core_clock_hz=self.core_clock_hz, halts_target=False,
        )

    def _collect_itm(self, decoder: ItmDecoder, port: int, repeat: int, timeout: float):
        """Gather ITM events, from the simulator or a real SWO stream.

        The simulator records ITM writes with their cycle counts as the target
        runs, so there is nothing to decode; a real probe streams raw ITM packets
        on the server's SWO port and those go through :class:`ItmDecoder`.
        """
        simulator = getattr(self._session.transport, "responder", None)
        if isinstance(simulator, SimulatedJLink):
            # The model records ITM writes with their cycle counts directly.
            self.run()
            for _ in range(max(repeat * 2, 2)):
                try:
                    self.wait_for_halt(timeout=1.0)
                    self.run()
                except BenchToolsError:
                    break
            return [
                type(
                    "SimEvent", (), {"timestamp": cycles, "port": channel, "value": value}
                )()
                for channel, value, cycles in simulator.itm_events
                if channel == port
            ][: repeat * 2]

        # A real probe: start trace, read the server's SWO port, decode.
        if self._server is None:
            raise MeasurementError(
                "SWO timing needs a GDB Server to read the trace stream from"
            )
        self.monitor("swo start", timeout=10.0)
        stream = SwoStream(
            host=self._server.host or "127.0.0.1",
            port=self._server.swo_port,
            prescaler=decoder.prescaler,
        )
        stream.open()
        try:
            self.run()
            return stream.collect(port=port, count=repeat * 2, timeout=timeout)
        finally:
            stream.close()


class JLinkRttReader(JLinkProbe):
    """A J-Link that reads RTT and never stops the target.

    :meth:`JLinkProbe.connect` with ``attach=False``, always. A specification
    that talks to the target over BLE while it reads the target's log declares
    its probe as ``jlink-rtt``; a bench that offers an ordinary ``jlink`` is
    then refused before anything connects, rather than trusted to have set
    the option - an attach halts a SoftDevice mid-link, and 5C1712 faulted
    after it (#95).

    Traces to: JLINK-FR-101.
    """

    @classmethod
    @input_paths("elf", "firmware")
    def connect(cls, *args, **kwargs) -> "JLinkProbe":
        kwargs["attach"] = False
        return super().connect(*args, **kwargs)


def _uicr_first(regions: Sequence[BackupRegion], erase: bool) -> List[BackupRegion]:
    """A backup's regions in the order a restore programmes them: after an
    erase, a region in UICR first (#239, review L2), then by address."""
    if not erase:
        return list(regions)
    low, size = NRF52_UICR_RANGE
    return sorted(regions, key=lambda region: (
        not (region.address < low + size and low < region.address + region.size),
        region.address))


def _restore_failed(result: RestoreResult, saved: Optional[BackupResult],
                    exc: BaseException) -> str:
    """What a restore that failed while programming says (#239, review F2)."""
    state = "erased and partly programmed" if result.erased else "partly programmed"
    again = ("restore --backup %s" % result.backup if result.backup
             else "restore with the same images")
    where = ("; its state before the restore, kept ranges included, is saved in %s"
             % saved.manifest if saved is not None else "")
    return ("restore failed: %s. The part is %s and the core is left halted: re-run %s%s. "
            "Once the part is recovered, reset it so that it runs (jlink reset --run); a "
            "restore that succeeds does so itself" % (exc, state, again, where))
