# #239 on hardware: J-Link backup, and restore from the backup (JLINK-OPEN-06)

Run on 2026-12-09 on the bench PC, unattended, on the owner's instruction
(quoted on #239, issuecomment 7567039450):

- **The instruction**, given in the session: "Go ahead with an unattended
  test.  The psu does not need to be switched on as the jlink powers the
  sensor." It did not name a sensor: it was given when this repository still
  named 5C1712 as the J-Link sensor.
- **The sensor:** before any erase, the probe's UICR read 5C168B. The owner
  was told, and answered: "The kepler bench was recently reorganised.  There
  is a kepler document describing it". That document (below) names 5C168B as
  the J-Link unit, and the run went ahead on it.
- 5C1712 is still the only sensor User Manual §4.3 approves for destructive
  tests; which sensor is approved now is the owner's decision in #471.

The run:

- **Probe:** J-Link OB-SAM3U128-V2-NordicSem, S/N 682395790, hardware V8
  (firmware "J-Link ARM V8 compiled Nov 28 2014"); J-Link software V9.42
  (GDB Server and Commander); Arm GNU 14.2 GDB for the `gdb` backend.
- **Sensor:** Kepler **5C168B**, nRF52840, BLE address `CE:CD:99:EE:91:C1`,
  UICR CUSTOMER[0] word `0x8B165C00`, running V11.04.0000-455-G343680195
  (`RD SHA` 343680195, `RD CONFIG` FACTORY) and advertising
  `KAPPA_5C168B_V11.04.0000X`. It is wired to GPD-3303D CH2, but the supply
  was off for the whole run: the J-Link powered the sensor.
- **Dongle:** PCA10059 on COM10, firmware 1.8.0.
- **Host:** `benchtools` 0.04.0000 at `develop` 8567d35, clean, Windows 10.

No other instrument was used.

## The J-Link is on 5C168B, not 5C1712

Since 2026-12-04 the bench J-Link has been on 5C168B. 5C1712
(`D1:8D:3B:4C:19:96`), the sensor this repository named as the only one with a
J-Link, moved to the PPK2 in source mode and has no J-Link. The move was made
under Kepler ticket TX-1255 and is recorded in the Kepler repository
(`innovateuk-sensor`, `software/test/bench/bench_units.yaml`, key
`jlink_unit`, and `bench_sensors.md`). This repository was not updated at the
time; #239 updates the documents of the backup and restore. The other places
that still name 5C1712 as the J-Link sensor are tracked by #471.

`specs/kepler_backup_restore.yaml` keeps the parameters of the simulated
sensor, 5C1712, which is what the simulated bench has. A hardware run reads
which sensor the probe is on (UICR CUSTOMER[0] at `0x10001080`; `005c168b`
for 5C168B) and runs a copy with that sensor's parameters. Nothing enforces
this yet; an enforced guard is #471.

The runs below used local copies, not committed:
`specs/kepler_backup_restore_5c168b.local.yaml` is
`specs/kepler_backup_restore.yaml` with `sensor_address` and `sensor_id` set to
5C168B, and `benches/bench_pc_segger.local.yaml` is `benches/bench_pc.yaml`
with `backend: segger` in the options of `probe` and `rtt`. The reports name
the local specification.

## 1. The command-line backup (`cli_backup/`)

```
python -m benchtools jlink -r jlink:// -d nRF52840_xxAA --gdb <arm-none-eabi-gdb> info
python -m benchtools jlink -r jlink:// -d nRF52840_xxAA --gdb <arm-none-eabi-gdb> backup <dir>
```

`info` reported J-Link V8, S/N 682395790. `backup` (`gdb` backend) read 2
regions, 1,049,360 bytes, in 10.9 s. `cli_backup/jlink_backup.json` is its
manifest:

| Region | Address | Size | SHA-256 of the bytes | File | File size | SHA-256 of the file |
|---|---|---|---|---|---|---|
| flash | `0x00000000` | 1,048,576 | `5db96e92d8f57368e8a9f2e1749d9e9c69dd0bf4eae2066969b5782ff9e2cd73` | `flash_00000000.hex` | 2,264,036 | `371bebf56a9857c7294e55761358f757fd3dff12d1a67d4b1131863560189530` |
| uicr | `0x10001000` | 784 | `37a18a370d827c516272dd9a0086d143a01c71087976e8aae85dcc6ce72a5430` | `uicr_10001000.hex` | 160 | `0fb3dca0001bfa79700b5db297850176518cd5b0824ae2086a105877fc4a8819` |

An `nrfjprog --readcode <file> --readuicr` taken straight after the backup
(`nrfjprog_readcode_uicr.hex`, 2,960,942 bytes, SHA-256
`cfd185090366820e338a79d23b83eb202e1c54c89330f44f8b304e3dc5b9ff0f`) agreed
with the backup byte for byte in both regions.

## 2. The specification, on each backend (`run_gdb/`, `run_segger/`)

```
python -m benchtools run specs/kepler_backup_restore_5c168b.local.yaml --bench benches/bench_pc.yaml
python -m benchtools run specs/kepler_backup_restore_5c168b.local.yaml --bench benches/bench_pc_segger.local.yaml
```

Each run reads `RD VERSION`, `RD SHA`, `RD ID` and `RD CONFIG` over BLE, takes
its own backup, restores the sensor from that backup without a pre-restore
backup (`backup_first: false`), finds the sensor again by a scan and reads the
four replies again. Each folder holds the run's `report.md`, `report.json`,
`events.log` and the manifest of the backup it took (`jlink_backup.json`).

| | `gdb` backend | `segger` backend |
|---|---|---|
| Result | **PASS**, 4 of 4 | **PASS**, 4 of 4 |
| Whole run | 122.08 s | 129.53 s |
| Backup (2 regions, 1,049,360 bytes) | 10.9 s | 9.2 s |
| Restore | 33.3 s | 46.8 s |
| Of which: chip erase | 0.5 s | 0.8 s |
| Of which: UICR, 48 bytes | 3 sections; GDB's `load` 0.30 s | 3 ranges in 0.69 s |
| Of which: flash, 823,200 bytes | 21 sections; about 28.1 s (see below) | 9 ranges in 28.44 s |
| Range kept by default (`0x10001000`, 784 bytes) | read unchanged | read unchanged |
| Restore check (scan, link, four replies) | 61.7 s | 63.8 s |
| Replies before and after | identical | identical |
| BLE | - | one connection attempt failed to establish (reason `0x3e`) and the retry succeeded |

The replies, before and after, on both runs: `RD VERSION`
V11.04.0000-455-G343680195, `RD SHA` 343680195, `RD ID` 0x5C168B, `RD CONFIG`
FACTORY.

The restore programs 823,200 of the 1,048,576 flash bytes and 48 of the 784
UICR bytes: the rest of each region reads `0xFF`, and the backup's HEX files
leave such 16-byte records out. After the chip erase they read erased, as the
backup holds them.

Times are from each run's `events.log`. **The `gdb` backend's figure for
writing the flash is not the programming time.** Its log says "flashed 823200
bytes in 21 section(s) in 0.20 s": that is GDB's `load`, which reported 22,330
KB/s. The J-Link GDB Server programmed the flash during the next command, which
returned 28.1 s later (344.96 s to 373.09 s in the log). The restore's total,
33.3 s, includes it. This is reported, not changed, by #239.

On the `segger` backend each Commander run that reset the core halted logged
"reset with the core halted, but it was running once J-Link Commander exited".
That is the backend as JLink_Integration_Notes §4.9 describes it: a halt does
not survive Commander's exit. The backup's two reads of each region are made in
one Commander run with the core halted, so they are not affected.

## 3. The comparison

Three checks, each independent of the one before:

1. **The driver's own.** A backup reads each region twice and checks each file
   back against the bytes; a restore checks each file against the manifest
   before it touches the part, verifies what it programmed, and reads every
   region back against the manifest's SHA-256. All passed (`backup_checked`,
   `images_verified`, `flash_as_backed_up`, `uicr_as_backed_up`).
2. **Across backups.** The three backups - the command line's and each run's -
   have the same SHA-256 for each region and for each file. The `gdb` and
   `segger` backends read the same bytes.
3. **With Nordic's tool.** After each restore an `nrfjprog --readcode <file>
   --readuicr` was taken (`after_restore.hex` after the `gdb` run,
   `after_segger.hex` after the `segger` run). Each matched the read taken
   before anything was restored byte for byte in flash and UICR; all three
   files are 2,960,942 bytes with SHA-256 `cfd18509…5b9ff0f`.

Afterwards the sensor ran its own image and advertised
`KAPPA_5C168B_V11.04.0000X`.

## Where the images are kept

The HEX files are the sensor's firmware image and are **not** in this
repository. They are kept on the bench PC in
`U:\GitHub\EmbeddedTestBench_Backups\5C168B\`:

| Path | What it is | Size | SHA-256 |
|---|---|---|---|
| `20261209T200927Z\flash_00000000.hex` | the command-line backup, flash | 2,264,036 | `371bebf5…60189530` |
| `20261209T200927Z\uicr_10001000.hex` | the command-line backup, UICR | 160 | `0fb3dca0…fc4a8819` |
| `20261209T200927Z\nrfjprog_readcode_uicr.hex` | `nrfjprog` read straight after it | 2,960,942 | `cfd18509…5b9ff0f` |
| `kepler_backup\20261209T201532Z\` | the `gdb` run's backup | as the command line's | as the command line's |
| `kepler_backup\20261209T201807Z\` | the `segger` run's backup | as the command line's | as the command line's |
| `after_restore.hex` | `nrfjprog` read after the `gdb` run's restore | 2,960,942 | `cfd18509…5b9ff0f` |
| `after_segger.hex` | `nrfjprog` read after the `segger` run's restore | 2,960,942 | `cfd18509…5b9ff0f` |

The full SHA-256 values are in the manifests here and in section 1.

## What this does not show

- **A restore after a reflash.** Nothing was flashed between the backup and the
  restore, so the restore put back what was already there. It erased the part
  and programmed it again, but a backup that differs from the part was not
  restored on hardware.
- **The pre-restore backup** (`backup_first`, the default) and a restore from a
  partial backup. Both runs passed `backup_first: false`. They are checked by
  the unit tests and the simulated probe only (SWE4-UT-JLINKBACKUP).
- **A failed restore and its recovery.** It did not occur.
- **Another sensor or part revision.** One nRF52840 with no APPROTECT
  (JLink_Integration_Notes §4.10).
