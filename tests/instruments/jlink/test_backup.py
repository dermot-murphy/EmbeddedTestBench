"""J-Link backup, and restoring from a backup (#239).

Traces to: JLINK-FR-026, JLINK-FR-025, SWE4-UT-JLINKBACKUP.
"""

from __future__ import annotations

import datetime
import json
import os

import pytest

from benchtools.core.errors import BenchToolsError, ConfigurationError
from benchtools.instruments.jlink import NRF52_UICR, JLinkProbe
from benchtools.instruments.jlink.backup import (
    BACKUP_MANIFEST,
    NRF52_BACKUP_REGIONS,
    BackupRegion,
    backup_regions,
    covered,
    load_backup,
    new_backup_directory,
    not_held,
    region_bytes,
)
from benchtools.instruments.jlink.image import read_intel_hex, write_intel_hex

UICR_ID = 0x10001080
SENSOR_ID = bytes.fromhex("005c1712")
#: Small regions, so a test reads kilobytes rather than the megabyte of flash.
APP = (0x00027000, 0x400)
REGIONS = [("app",) + APP, ("uicr",) + NRF52_UICR]
#: A restore from REGIONS, which do not hold the whole part, states its
#: erase (review F1); most tests leave out the pre-restore backup.
ERASE = {"erase": True, "backup_first": False}


def _simulator(probe):
    commander = getattr(probe, "commander", None)
    return commander.simulator if commander is not None else probe.session.transport.responder


@pytest.fixture(params=["gdb", "segger"])
def probe(request):
    """A probe of each backend over the simulator, holding a sensor ID and an
    application with a pattern and an erased tail."""
    instance = JLinkProbe.connect("sim://", backend=request.param)
    instance.write_memory(UICR_ID, SENSOR_ID)
    instance.write_memory(APP[0], bytes(range(256)) * 3 + b"\xff" * 0x100)
    yield instance
    instance.close()


class TestIntelHexWriting:
    def test_it_reads_back_as_the_bytes(self):
        data = bytes(range(256)) * 2
        ranges = read_intel_hex(write_intel_hex(0x27000, data))
        assert [(item.address, item.data) for item in ranges] == [(0x27000, data)]

    def test_erased_records_are_left_out(self):
        text = write_intel_hex(0, b"\x01" * 16 + b"\xff" * 64 + b"\x02" * 16)
        assert len([line for line in text.splitlines() if line[7:9] == "00"]) == 2
        assert region_bytes_from(text, 0, 96) == b"\x01" * 16 + b"\xff" * 64 + b"\x02" * 16

    def test_they_can_be_kept(self):
        text = write_intel_hex(0, b"\xff" * 32, skip_erased=False)
        assert len(read_intel_hex(text)[0].data) == 32

    def test_a_record_does_not_cross_a_64k_boundary(self):
        data = bytes(range(32))
        ranges = read_intel_hex(write_intel_hex(0xFFF8, data))
        assert b"".join(item.data for item in ranges) == data
        assert ranges[0].address == 0xFFF8

    def test_uicr_gets_its_extended_address(self):
        text = write_intel_hex(UICR_ID, SENSOR_ID)
        assert text.splitlines()[0] == ":020000041000EA"
        assert text.splitlines()[-1] == ":00000001FF"


def region_bytes_from(text, address, size):
    memory = bytearray(b"\xff" * size)
    for item in read_intel_hex(text):
        memory[item.address - address:item.end - address] = item.data
    return bytes(memory)


class TestRegions:
    def test_the_default_is_the_nrf52840_s_flash_and_uicr(self):
        assert backup_regions() == [("flash", 0, 0x100000), ("uicr", 0x10001000, 0x310)]
        assert NRF52_BACKUP_REGIONS[1][1:] == NRF52_UICR

    @pytest.mark.parametrize("entry, expected", [
        ((0x27000, 0x400), ("region_00027000", 0x27000, 0x400)),
        (("app", "0x27000", "0x400"), ("app", 0x27000, 0x400)),
        ({"name": "app", "address": 0x27000, "size": 1024}, ("app", 0x27000, 0x400)),
        ("app=0x27000:0x400", ("app", 0x27000, 0x400)),
        ("0x27000:1024", ("region_00027000", 0x27000, 0x400)),
    ])
    def test_each_form_of_an_entry(self, entry, expected):
        assert backup_regions([entry]) == [expected]

    @pytest.mark.parametrize("regions, message", [
        ([], "at least one region"),
        (["0x27000"], "NAME=ADDRESS:SIZE"),
        ([(0, 0)], "at least one byte"),
        ([("a/b", 0, 4)], "file name"),
        ([("a", 0, 8), ("a", 16, 4)], "used twice"),
        ([("a", 0, 8), ("b", 4, 8)], "overlap"),
        ([True], "a backup region is"),
        ([{"address": 0}], "a backup region is"),
    ])
    def test_a_bad_entry_is_refused(self, regions, message):
        with pytest.raises(ConfigurationError, match=message):
            backup_regions(regions)

    def test_what_a_backup_does_not_hold(self):
        regions = [BackupRegion("a", 0x100, 0x100, "", "", ""),
                   BackupRegion("b", 0x300, 0x100, "", "", "")]
        assert not_held([(0, 0x500)], regions) == [(0, 0x100), (0x200, 0x100), (0x400, 0x100)]
        assert not not_held([(0x100, 0x100)], regions)
        assert not_held([(0x180, 0x200)], regions) == [(0x200, 0x100)]

    def test_a_range_inside_a_region_is_covered(self):
        regions = [BackupRegion("uicr", 0x10001000, 0x310, "f", "", "")]
        assert covered([NRF52_UICR, (0x10001080, 4), (0x2000, 4)], regions) == (
            [NRF52_UICR, (0x10001080, 4)], [(0x2000, 4)])


def _read_json(path):
    with open(path, encoding="utf-8") as handle:
        return json.load(handle)


class TestDirectories:  # pylint: disable=too-few-public-methods
    def test_a_backup_is_never_written_over_another(self, tmp_path):
        moment = datetime.datetime(2026, 12, 9, 10, 15, tzinfo=datetime.timezone.utc)
        first = new_backup_directory(str(tmp_path), moment)
        second = new_backup_directory(str(tmp_path), moment)
        assert os.path.basename(first) == "20261209T101500Z"
        assert os.path.basename(second) == "20261209T101500Z-2"


class TestBackup:
    def test_it_writes_a_hex_file_per_region_and_a_manifest(self, probe, tmp_path):
        result = probe.backup(str(tmp_path), regions=REGIONS)
        assert result.checked and result.backend == probe.backend
        assert sorted(os.listdir(result.directory)) == [
            "app_00027000.hex", BACKUP_MANIFEST, "uicr_10001000.hex"]
        manifest = _read_json(result.manifest)
        assert manifest["format"] == "benchtools-jlink-backup"
        assert [region["name"] for region in manifest["regions"]] == ["app", "uicr"]
        assert manifest["benchtools"] and manifest["taken"].endswith("Z")
        uicr = result.region("uicr")
        assert region_bytes(uicr.file, uicr.address, uicr.size)[0x80:0x84] == SENSOR_ID

    def test_it_reads_back_as_written(self, probe, tmp_path):
        result = probe.backup(str(tmp_path), regions=REGIONS)
        loaded = load_backup(result.directory)
        assert [region.sha256 for region in loaded.regions] == [
            region.sha256 for region in result.regions]
        assert result.as_dict()["bytes_read"] == 0x400 + 0x310

    def test_the_default_regions_are_read(self, probe, tmp_path):
        result = probe.backup(str(tmp_path))
        assert [(r.name, r.address, r.size) for r in result.regions] == backup_regions()

    def test_it_ends_with_the_core_running_or_halted_as_asked(self, probe, tmp_path):
        probe.backup(str(tmp_path), regions=REGIONS)
        assert not probe.is_halted
        probe.backup(str(tmp_path), regions=REGIONS, run=False)
        assert probe.is_halted

    def test_two_reads_that_differ_leave_no_manifest(self, probe, tmp_path, monkeypatch):
        """A region that changes under the read is not a backup."""
        monkeypatch.setattr(type(probe), "_read_twice", lambda self, regions, timeout=0: [
            (b"\x00" * size, b"\x01" * size) for _, _, size in regions])
        with pytest.raises(BenchToolsError, match="read differently"):
            probe.backup(str(tmp_path), regions=REGIONS)
        (directory,) = os.listdir(str(tmp_path))
        assert BACKUP_MANIFEST not in os.listdir(os.path.join(str(tmp_path), directory))
        assert not probe.is_halted          # the sensor is let run even so

    def test_the_segger_backend_reads_both_passes_in_one_halted_run(self, tmp_path):
        with JLinkProbe.connect("sim://", backend="segger") as probe:
            probe.backup(str(tmp_path), regions=REGIONS)
            runs = [run for run in probe.commander.log if any("backup_a_" in l for l in run)]
            assert len(runs) == 1
            commands = runs[0][1:-1]
            assert commands[:2] == ["r", "h"] and len(commands) == 2 + 2 * len(REGIONS)


class TestRestoreFromABackup:
    def test_the_part_comes_back_as_backed_up(self, probe, tmp_path):
        taken = probe.backup(str(tmp_path), regions=REGIONS)
        probe.write_memory(UICR_ID, bytes.fromhex("11223344"))
        probe.write_memory(APP[0], b"\x55" * 0x400)
        result = probe.restore(backup=taken.manifest, **ERASE)
        assert probe.read_memory(UICR_ID, 4) == SENSOR_ID
        assert probe.read_memory(*APP) == bytes(range(256)) * 3 + b"\xff" * 0x100
        assert result.erased and result.backup == taken.manifest
        assert result.regions["app"]["matched"] and result.regions["uicr"]["matched"]
        assert result.verified is True and result.pre_restore == ""
        assert not probe.is_halted

    def test_the_directory_names_the_backup_too(self, probe, tmp_path):
        taken = probe.backup(str(tmp_path), regions=REGIONS)
        assert probe.restore(backup=taken.directory, **ERASE).regions["uicr"]["matched"]

    def test_a_tampered_file_is_refused_before_the_part_is_touched(self, probe, tmp_path):
        taken = probe.backup(str(tmp_path), regions=REGIONS)
        with open(taken.region("app").file, "a", encoding="ascii") as handle:
            handle.write(":0100000001FE\n")
        before = _activity(probe)
        with pytest.raises(ConfigurationError, match="SHA-256"):
            probe.restore(backup=taken.manifest, **ERASE)
        assert _activity(probe) == before

    def test_a_region_that_does_not_come_back_is_an_error(self, probe, tmp_path):
        """Without the erase, an erased byte the file leaves out keeps what
        the part holds; the read-back against the manifest catches it."""
        taken = probe.backup(str(tmp_path), regions=REGIONS)
        probe.write_memory(APP[0] + 0x300, b"\x00" * 16)
        with pytest.raises(BenchToolsError, match="region\\(s\\) app do not read"):
            probe.restore(backup=taken.manifest, erase=False, backup_first=False)

    def test_a_kept_range_outside_the_backup_is_written_back(self, probe, tmp_path):
        taken = probe.backup(str(tmp_path), regions=[("app",) + APP])
        result = probe.restore(backup=taken.manifest, **ERASE)
        assert probe.read_memory(UICR_ID, 4) == SENSOR_ID
        assert result.unchanged and result.kept[NRF52_UICR[0]]

    def test_images_and_a_backup_together_are_refused(self, probe, tmp_path):
        taken = probe.backup(str(tmp_path), regions=REGIONS)
        with pytest.raises(ConfigurationError, match="not both"):
            probe.restore(["firmware.elf"], backup=taken.manifest)

    def test_the_result_is_reportable(self, probe, tmp_path):
        taken = probe.backup(str(tmp_path), regions=REGIONS)
        summary = probe.restore(backup=taken.manifest, **ERASE).as_dict()
        assert summary["erased"] is True and summary["backup"] == taken.manifest
        assert set(summary["regions"]) == {"app", "uicr"} and "pre_restore" in summary

    def test_a_partial_backup_is_not_erased_unless_asked(self, probe, tmp_path):
        """Review F1: a chip erase would lose what the backup does not hold."""
        taken = probe.backup(str(tmp_path), regions=REGIONS)
        before = _activity(probe)
        with pytest.raises(ConfigurationError, match="0x00000000..0x00027000, "
                                                     "0x00027400..0x00100000 for good"):
            probe.restore(backup=taken.manifest)
        assert _activity(probe) == before

    def test_after_the_erase_uicr_is_programmed_first(self, probe, tmp_path, monkeypatch):
        """Review L2."""
        taken = probe.backup(str(tmp_path), regions=REGIONS)
        flashed = []
        original = type(probe).flash

        def spy(self, path, *args, **kwargs):
            flashed.append(os.path.basename(path))
            return original(self, path, *args, **kwargs)

        monkeypatch.setattr(type(probe), "flash", spy)
        result = probe.restore(backup=taken.manifest, **ERASE)
        assert flashed == ["uicr_10001000.hex", "app_00027000.hex"]
        assert result.images == [taken.region("uicr").file, taken.region("app").file]

    def test_without_the_erase_the_order_is_the_manifest_s(self, probe, tmp_path):
        taken = probe.backup(str(tmp_path), regions=REGIONS)
        result = probe.restore(backup=taken.manifest, erase=False, backup_first=False)
        assert result.images == taken.files

    def test_the_part_is_backed_up_first(self, probe, tmp_path):
        """Review F3: the pre-restore backup holds what the restore changes,
        beside the backup, labelled, and loads as a backup."""
        taken = probe.backup(str(tmp_path), regions=[("app",) + APP])
        probe.write_memory(APP[0], b"\x55" * 0x300)  # not the erased tail: no erase here
        result = probe.restore(backup=taken.manifest, erase=False)
        saved = load_backup(result.pre_restore)
        assert saved.label == "pre-restore" and saved.directory != taken.directory
        assert os.path.dirname(saved.directory) == os.path.dirname(taken.directory)
        assert [(region.name, region.address) for region in saved.regions] == [
            ("app", APP[0]), ("keep_10001000", NRF52_UICR[0])]
        assert region_bytes(saved.region("app").file, *APP) == b"\x55" * 0x300 + b"\xff" * 0x100

    def test_before_an_erase_the_whole_part_is_backed_up(self, tmp_path):
        """Review F3: the erase takes everything, so everything is saved."""
        with JLinkProbe.connect("sim://") as probe:
            probe.write_memory(UICR_ID, SENSOR_ID)
            taken = probe.backup(str(tmp_path), regions=REGIONS)
            result = probe.restore(backup=taken.manifest, erase=True,
                                   pre_restore=str(tmp_path / "saved"))
        saved = load_backup(result.pre_restore)
        assert [(region.name, region.address, region.size) for region in saved.regions] == [
            tuple(region) for region in NRF52_BACKUP_REGIONS]
        assert region_bytes(saved.region("uicr").file, *NRF52_UICR)[0x80:0x84] == SENSOR_ID

    def test_keep_ranges_are_saved_before_an_erase(self, probe, tmp_path):
        """Review F2: without the pre-restore backup, the kept ranges an
        erase leaves only in memory are still saved first."""
        taken = probe.backup(str(tmp_path), regions=[("app",) + APP])
        result = probe.restore(backup=taken.manifest, **ERASE)
        saved = load_backup(result.pre_restore)
        assert [region.name for region in saved.regions] == ["keep_10001000"]
        assert region_bytes(saved.regions[0].file, *NRF52_UICR)[0x80:0x84] == SENSOR_ID

    def test_a_failure_after_the_erase_says_how_to_recover(self, probe, tmp_path, monkeypatch):
        """Review F2."""
        taken = probe.backup(str(tmp_path), regions=[("app",) + APP])

        def fails(*_args, **_kwargs):
            raise BenchToolsError("the probe went away")

        monkeypatch.setattr(type(probe), "flash", fails)
        with pytest.raises(BenchToolsError) as raised:
            probe.restore(backup=taken.manifest, **ERASE)
        message = str(raised.value)
        assert "the probe went away" in message
        assert "erased and partly programmed" in message
        assert "re-run restore --backup %s" % taken.manifest in message
        assert "saved in " in message and BACKUP_MANIFEST in message
        assert "the core is left halted" in message and "jlink reset --run" in message

    def test_a_host_error_while_programming_is_reported_the_same_way(
            self, probe, tmp_path, monkeypatch):
        """Review round 2, N4: not only a BenchToolsError."""
        taken = probe.backup(str(tmp_path), regions=[("app",) + APP])

        def fails(*_args, **_kwargs):
            raise OSError("the image could not be read")

        monkeypatch.setattr(type(probe), "flash", fails)
        with pytest.raises(BenchToolsError, match="erased and partly programmed") as raised:
            probe.restore(backup=taken.manifest, **ERASE)
        assert isinstance(raised.value.__cause__, OSError)
        assert "re-run restore --backup %s" % taken.manifest in str(raised.value)


def _activity(probe):
    commander = getattr(probe, "commander", None)
    if commander is not None:
        return len(commander.log)
    return len(probe.session.transport.responder.command_log)


class TestLoadingABackup:
    @pytest.fixture
    def taken(self, tmp_path):
        with JLinkProbe.connect("sim://") as probe:
            probe.write_memory(UICR_ID, SENSOR_ID)
            return probe.backup(str(tmp_path), regions=REGIONS)

    def test_no_manifest(self, tmp_path):
        with pytest.raises(ConfigurationError, match="no J-Link backup manifest"):
            load_backup(str(tmp_path))

    def test_another_json_file(self, tmp_path):
        (tmp_path / BACKUP_MANIFEST).write_text("{}")
        with pytest.raises(ConfigurationError, match="is not a J-Link backup manifest"):
            load_backup(str(tmp_path))

    def test_a_missing_file(self, taken):
        os.remove(taken.region("app").file)
        with pytest.raises(ConfigurationError, match="is missing"):
            load_backup(taken.manifest)

    def test_a_file_outside_the_directory(self, taken):
        manifest = _read_json(taken.manifest)
        manifest["regions"][0]["file"] = "../elsewhere.hex"
        with open(taken.manifest, "w", encoding="utf-8") as handle:
            json.dump(manifest, handle)
        with pytest.raises(ConfigurationError, match="in its own directory"):
            load_backup(taken.manifest)

    def test_bytes_that_differ_from_the_manifest(self, taken):
        manifest = _read_json(taken.manifest)
        manifest["regions"][0]["sha256"] = "0" * 64
        with open(taken.manifest, "w", encoding="utf-8") as handle:
            json.dump(manifest, handle)
        with pytest.raises(ConfigurationError, match="does not hold the bytes"):
            load_backup(taken.manifest)

    def test_regions_that_overlap(self, taken):
        """Review N2: as backup_regions refuses them."""
        manifest = _read_json(taken.manifest)
        manifest["regions"][1]["address"] = manifest["regions"][0]["address"]
        with open(taken.manifest, "w", encoding="utf-8") as handle:
            json.dump(manifest, handle)
        with pytest.raises(ConfigurationError, match="overlap|used twice|outside its region"):
            load_backup(taken.manifest)

    def test_a_name_used_twice(self, taken):
        manifest = _read_json(taken.manifest)
        manifest["regions"][1]["name"] = manifest["regions"][0]["name"]
        with open(taken.manifest, "w", encoding="utf-8") as handle:
            json.dump(manifest, handle)
        with pytest.raises(ConfigurationError, match="used twice"):
            load_backup(taken.manifest)

    def test_a_file_writing_outside_its_region(self, tmp_path):
        path = tmp_path / "x.hex"
        path.write_text(write_intel_hex(0x100, b"\x01\x02"))
        with pytest.raises(ConfigurationError, match="outside its region"):
            region_bytes(str(path), 0, 0x100)
