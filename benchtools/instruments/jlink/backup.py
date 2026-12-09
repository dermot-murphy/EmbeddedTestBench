"""A backup of a target's memory, as Intel HEX files and a manifest (#239).

:meth:`JLinkProbe.backup <benchtools.instruments.jlink.probe.JLinkProbe.backup>`
reads named regions of the target - by default the nRF52840's whole flash and
its UICR - and this module writes them out and reads them back in:

* one Intel HEX file per region, ``<name>_<address>.hex``, which either
  backend can programme, and which ``nrfjprog --program`` takes too;
* ``jlink_backup.json``, the manifest: each region's name, address, size and
  file, the SHA-256 of the region's bytes and of the file, the backend, the
  ``benchtools`` version and when it was taken.

A backup is never written over another. Each goes into a new directory, named
by the UTC time it was taken, under the directory asked for: the sensor this
was made for is the only one on the bench with a J-Link (#239 risk 1), so an
earlier backup is worth more than a tidy directory.

What the manifest's two hashes are for:

* the **file's** SHA-256 shows the file is the one written; a copy that was
  edited or truncated is refused before anything touches the target;
* the **region's** SHA-256 is of every byte of the region as read, the erased
  ones included, which the HEX file leaves out (:func:`.image.write_intel_hex`).
  A restore reads each region back and compares it with this, so "the part
  holds what was backed up" is checked on the part, not on the tool's report.

Traces to: JLINK-FR-026, JLINK-FR-025, JLINK-DD-BACKUP.
"""

from __future__ import annotations

import datetime
import hashlib
import json
import os
import re
from dataclasses import dataclass, field
from typing import Any, Iterable, List, Optional, Sequence, Tuple

from ...core.errors import BenchToolsError, ConfigurationError
from .image import ERASED, read_intel_hex

__all__ = [
    "BACKUP_FORMAT",
    "BACKUP_MANIFEST",
    "NRF52_FLASH",
    "NRF52_BACKUP_REGIONS",
    "NRF52_UICR_RANGE",
    "NRF52_WHOLE_PART",
    "BackupRegion",
    "BackupResult",
    "backup_regions",
    "covered",
    "file_sha256",
    "not_held",
    "new_backup_directory",
    "region_bytes",
    "sha256_of",
    "load_backup",
]

#: The manifest's file name, in the backup's directory.
BACKUP_MANIFEST = "jlink_backup.json"

#: What the manifest says it is, so another JSON file is not taken for one.
BACKUP_FORMAT = "benchtools-jlink-backup"

#: The nRF52840's flash, as ``(address, size)``: 1 MB from 0. It holds the
#: MBR, the SoftDevice, the application, the application's data pages, the
#: bootloader and its settings (JLink_Integration_Notes §4.10).
NRF52_FLASH = (0x00000000, 0x100000)

#: What :meth:`backup` reads when no regions are named, as
#: ``(name, address, size)``: the whole flash, not the application alone,
#: because a reference image may bring another SoftDevice and bootloader with
#: it (V10.01.2000 has s140 6.1.0, V11 has 7.2.0), and the sensor is restored
#: only when those come back too; and the UICR registers ``restore`` keeps by
#: default (``NRF52_UICR``), with the sensor ID and the bootloader address.
NRF52_BACKUP_REGIONS: Tuple[Tuple[str, int, int], ...] = (
    ("flash",) + NRF52_FLASH,
    ("uicr", 0x10001000, 0x310),
)

#: The nRF52840's UICR page, as ``(address, size)``. After an erase a restore
#: programmes a region in it first (#239, review L2).
NRF52_UICR_RANGE = (0x10001000, 0x1000)

#: What a chip erase takes on the nRF52840, as ``(address, size)``: the
#: flash and the UICR registers. A restore erases by default only from a
#: backup that holds all of it (#239, review F1).
NRF52_WHOLE_PART: Tuple[Tuple[int, int], ...] = tuple(
    (address, size) for _, address, size in NRF52_BACKUP_REGIONS)

_NAME = re.compile(r"^[A-Za-z0-9][A-Za-z0-9_.-]*$")


def sha256_of(data: bytes) -> str:
    """The SHA-256 of *data*, as lower-case hex."""
    return hashlib.sha256(bytes(data)).hexdigest()


def file_sha256(path: str) -> str:
    """The SHA-256 of a file's contents, as hexadecimal."""
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for block in iter(lambda: handle.read(1 << 16), b""):
            digest.update(block)
    return digest.hexdigest()


def _number(value: Any, what: str) -> int:
    if isinstance(value, bool):
        raise ConfigurationError("%s must be a number, not %r" % (what, value))
    if isinstance(value, int):
        return value
    try:
        return int(str(value).strip(), 0)
    except ValueError as exc:
        raise ConfigurationError("%s must be a number, not %r" % (what, value)) from exc


def _one_region(entry: Any) -> Tuple[str, int, int]:
    """``(name, address, size)`` from one entry of ``regions``."""
    name: Optional[str] = None
    if isinstance(entry, dict):
        unknown = set(entry) - {"name", "address", "size"}
        if unknown or "address" not in entry or "size" not in entry:
            raise ConfigurationError(
                "a backup region is {name, address, size}; got %r" % (entry,))
        name, address, size = entry.get("name"), entry["address"], entry["size"]
    elif isinstance(entry, str):
        text = entry.strip()
        if "=" in text:
            name, _, text = text.partition("=")
        address, separator, size = text.partition(":")
        if not separator:
            raise ConfigurationError(
                "a backup region is NAME=ADDRESS:SIZE or ADDRESS:SIZE, e.g. "
                "uicr=0x10001000:0x310; got %r" % entry)
    elif isinstance(entry, (list, tuple)) and len(entry) in (2, 3):
        if len(entry) == 3:
            name, address, size = entry
        else:
            address, size = entry
    else:
        raise ConfigurationError(
            "a backup region is (address, size), (name, address, size), "
            "{name, address, size} or NAME=ADDRESS:SIZE; got %r" % (entry,))
    start = _number(address, "a backup region's address")
    length = _number(size, "a backup region's size")
    if start < 0 or length <= 0 or start + length > 1 << 32:
        raise ConfigurationError(
            "a backup region must lie in the 32-bit address space and hold at "
            "least one byte; got 0x%x and %d byte(s)" % (start, length))
    label = str(name).strip() if name is not None else "region_%08x" % start
    if not _NAME.match(label):
        raise ConfigurationError(
            "a backup region's name is used in a file name, so it holds only "
            "letters, digits, '_', '.' and '-'; got %r" % label)
    return label, start, length


def backup_regions(regions: Optional[Iterable[Any]] = None) -> List[Tuple[str, int, int]]:
    """The regions to back up, as ``(name, address, size)``, checked.

    :param regions: ``None`` for :data:`NRF52_BACKUP_REGIONS`; otherwise each
        entry as ``(address, size)``, ``(name, address, size)``, a mapping
        with those keys, or a string ``NAME=ADDRESS:SIZE`` (the name may be
        left out). Numbers may be written as ``0x`` strings, as a
        specification's YAML often has them.
    :raises ConfigurationError: for an entry of none of those forms, a region
        outside the address space or empty, two with one name, or two that
        overlap.
    """
    if regions is None:
        return [tuple(region) for region in NRF52_BACKUP_REGIONS]  # type: ignore[misc]
    if isinstance(regions, (str, dict)):
        regions = [regions]
    parsed = [_one_region(entry) for entry in regions]
    if not parsed:
        raise ConfigurationError("a backup needs at least one region")
    names = [name for name, _, _ in parsed]
    repeated = sorted({name for name in names if names.count(name) > 1})
    if repeated:
        raise ConfigurationError("backup region name(s) used twice: %s" % ", ".join(repeated))
    ordered = sorted(parsed, key=lambda region: region[1])
    for (first, start, size), (second, after, _) in zip(ordered, ordered[1:]):
        if after < start + size:
            raise ConfigurationError(
                "backup regions %s and %s overlap at 0x%08x" % (first, second, after))
    return parsed


def new_backup_directory(parent: str, now: Optional[datetime.datetime] = None) -> str:
    """Create, and return, a new directory for a backup under *parent*.

    It is named by the UTC time, ``20261209T101500Z``; a second backup in the
    same second gets ``-2``, ``-3`` and so on. An existing directory is never
    reused, so no backup is written over another.
    """
    stamp = (now or datetime.datetime.now(datetime.timezone.utc)).strftime("%Y%m%dT%H%M%SZ")
    os.makedirs(parent, exist_ok=True)
    for attempt in range(1, 1000):
        candidate = os.path.join(parent, stamp if attempt == 1 else "%s-%d" % (stamp, attempt))
        try:
            os.mkdir(candidate)
        except FileExistsError:
            continue
        return os.path.abspath(candidate)
    raise BenchToolsError("could not find a new directory for a backup under %s" % parent)


def region_bytes(path: str, address: int, size: int) -> bytes:
    """The region a backup HEX file describes, with every byte it leaves out
    read as erased (:data:`.image.ERASED`).

    :raises ConfigurationError: if the file is not Intel HEX or writes outside
        the region.
    """
    with open(path, "r", encoding="ascii", errors="replace") as handle:
        ranges = read_intel_hex(handle.read(), path)
    data = bytearray([ERASED]) * size
    for item in ranges:
        if item.address < address or item.end > address + size:
            raise ConfigurationError(
                "%s writes 0x%08x..0x%08x, outside its region 0x%08x..0x%08x"
                % (path, item.address, item.end, address, address + size))
        data[item.address - address:item.end - address] = item.data
    return bytes(data)


@dataclass(frozen=True)
class BackupRegion:
    """One region of a backup, as the manifest records it."""

    name: str
    address: int
    size: int
    #: The HEX file's path: absolute once loaded or written.
    file: str
    #: SHA-256 of every byte of the region, erased ones included.
    sha256: str
    #: SHA-256 of the HEX file.
    file_sha256: str

    def as_dict(self) -> dict:
        """The region as the manifest and a report hold it."""
        return {
            "name": self.name,
            "address": "0x%08x" % self.address,
            "size": self.size,
            "file": os.path.basename(self.file),
            "sha256": self.sha256,
            "file_sha256": self.file_sha256,
        }


@dataclass
class BackupResult:  # pylint: disable=too-many-instance-attributes  # a record
    """Outcome of :meth:`JLinkProbe.backup`, and a backup read back from disk.

    Traces to: JLINK-FR-026.
    """

    #: The backup's directory, absolute.
    directory: str = ""
    regions: List[BackupRegion] = field(default_factory=list)
    #: The J-Link backend that read it (#71).
    backend: str = "gdb"
    #: When it was taken, ISO 8601 UTC.
    taken: str = ""
    #: The ``benchtools`` version that took it.
    benchtools: str = ""
    seconds: float = 0.0
    #: Whether each region read the same twice and its file reads back as
    #: the bytes read. False never returns from ``backup``: it raises.
    checked: bool = True
    #: What the backup is for, if anything was said: ``pre-restore`` for
    #: the one ``restore`` takes before it touches the part.
    label: str = ""

    @property
    def manifest(self) -> str:
        """The manifest's path: what ``restore(backup=...)`` takes."""
        return os.path.join(self.directory, BACKUP_MANIFEST)

    @property
    def files(self) -> List[str]:
        """The HEX files, in the manifest's order."""
        return [region.file for region in self.regions]

    @property
    def bytes_read(self) -> int:
        """Total size of the regions."""
        return sum(region.size for region in self.regions)

    def region(self, name: str) -> BackupRegion:
        """The region called *name*.

        :raises KeyError: if there is none.
        """
        for region in self.regions:
            if region.name == name:
                return region
        raise KeyError(name)

    def manifest_dict(self) -> dict:
        """What :data:`BACKUP_MANIFEST` holds."""
        return {
            "format": BACKUP_FORMAT,
            "version": 1,
            "taken": self.taken,
            "benchtools": self.benchtools,
            "backend": self.backend,
            "label": self.label,
            "regions": [region.as_dict() for region in self.regions],
        }

    def as_dict(self) -> dict:
        """The result as plain data, for a report."""
        summary = self.manifest_dict()
        summary.update({
            "directory": self.directory,
            "manifest": self.manifest,
            "bytes_read": self.bytes_read,
            "checked": self.checked,
            "seconds": self.seconds,
        })
        return summary

    def write_manifest(self) -> str:
        """Write :data:`BACKUP_MANIFEST` into :attr:`directory`; return its path."""
        with open(self.manifest, "w", encoding="utf-8", newline="\n") as handle:
            json.dump(self.manifest_dict(), handle, indent=2)
            handle.write("\n")
        return self.manifest


def _manifest_path(location: str) -> str:
    if os.path.isdir(location):
        return os.path.join(location, BACKUP_MANIFEST)
    return location


def load_backup(location: str) -> BackupResult:
    """Read a backup's manifest and check its files against it.

    Nothing here touches a target: a restore calls this first, so a backup
    that is not what was written is refused before the part is erased.

    :param location: The manifest, or the directory holding it.
    :raises ConfigurationError: for no manifest, one that is not a backup's,
        regions that repeat a name or overlap (as :func:`backup_regions`
        refuses them), a file that is missing, a file whose SHA-256 differs
        from the manifest's, or a region whose bytes do.
    """
    path = os.path.abspath(_manifest_path(str(location)))
    if not os.path.isfile(path):
        raise ConfigurationError("no J-Link backup manifest at %s" % path)
    try:
        with open(path, "r", encoding="utf-8") as handle:
            data = json.load(handle)
    except (OSError, ValueError) as exc:
        raise ConfigurationError(
            "%s cannot be read as a backup manifest: %s" % (path, exc)) from exc
    if not isinstance(data, dict) or data.get("format") != BACKUP_FORMAT:
        raise ConfigurationError("%s is not a J-Link backup manifest (format %r)"
                                 % (path, BACKUP_FORMAT))
    directory = os.path.dirname(path)
    result = BackupResult(directory=directory, backend=str(data.get("backend", "")),
                          taken=str(data.get("taken", "")),
                          benchtools=str(data.get("benchtools", "")),
                          label=str(data.get("label", "")))
    entries = data.get("regions")
    if not isinstance(entries, list) or not entries:
        raise ConfigurationError("%s names no regions" % path)
    for entry in entries:
        result.regions.append(_load_region(path, entry))
    try:
        backup_regions([(region.name, region.address, region.size)
                        for region in result.regions])
    except ConfigurationError as exc:
        raise ConfigurationError("%s: %s" % (path, exc)) from exc
    return result


def _load_region(path: str, entry: Any) -> BackupRegion:
    """One region of the manifest at *path*, its file checked against it."""
    try:
        name, address, size = _one_region(
            {key: entry[key] for key in ("name", "address", "size")})
        file_name, region_hash, file_hash = entry["file"], entry["sha256"], entry["file_sha256"]
    except (KeyError, TypeError) as exc:
        raise ConfigurationError("%s has a region without %s" % (path, exc)) from exc
    if os.path.basename(str(file_name)) != file_name:
        raise ConfigurationError(
            "%s names %r: a backup's files are in its own directory" % (path, file_name))
    file_path = os.path.join(os.path.dirname(path), file_name)
    if not os.path.isfile(file_path):
        raise ConfigurationError("backup file %s is missing" % file_path)
    if file_sha256(file_path) != file_hash:
        raise ConfigurationError(
            "backup file %s does not have the SHA-256 its manifest records: "
            "it is not the file that was written" % file_path)
    if sha256_of(region_bytes(file_path, address, size)) != region_hash:
        raise ConfigurationError(
            "backup file %s does not hold the bytes its manifest records "
            "for region %s" % (file_path, name))
    return BackupRegion(name, address, size, file_path, str(region_hash), str(file_hash))


def covered(ranges: Sequence[Tuple[int, int]], regions: Sequence[BackupRegion]
            ) -> Tuple[List[Tuple[int, int]], List[Tuple[int, int]]]:
    """Split *ranges* into those wholly inside a backed-up region and the rest.

    A range a backup holds is restored from the backup and checked against
    it; any other range ``restore`` keeps is read before and written back.
    """
    inside: List[Tuple[int, int]] = []
    outside: List[Tuple[int, int]] = []
    for address, size in ranges:
        if any(region.address <= address and address + size <= region.address + region.size
               for region in regions):
            inside.append((address, size))
        else:
            outside.append((address, size))
    return inside, outside


def not_held(ranges: Sequence[Tuple[int, int]], regions: Sequence[BackupRegion]
             ) -> List[Tuple[int, int]]:
    """The parts of *ranges* that no region of a backup holds, as
    ``(address, size)``, in address order.

    What a chip erase would lose for good if the part were restored from
    this backup alone (#239, review F1).
    """
    held = sorted((region.address, region.address + region.size) for region in regions)
    gaps: List[Tuple[int, int]] = []
    for address, size in sorted(ranges):
        start, end = address, address + size
        for low, high in held:
            if high <= start or low >= end:
                continue
            if low > start:
                gaps.append((start, low - start))
            start = max(start, high)
            if start >= end:
                break
        if start < end:
            gaps.append((start, end - start))
    return gaps
