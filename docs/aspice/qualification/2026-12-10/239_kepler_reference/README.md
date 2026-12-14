# #239 on hardware: the first Kepler reference run (QS-20)

Two runs of `scripts/kepler_reference.py` (QS-20 of ETB-SYS5-001) on the
bench PC on 2026-12-10. The first failed before anything was programmed and
was fixed by #475; the second passed. Both are kept here.

The owner's instructions, given in the session and quoted on #239
(issuecomment 7579455009):

- For the first run: "Merge then do the bench run so 239 can close", after
  #474. Asked about the two specifications' warnings, which need
  `--acknowledge`, the owner chose the option "Yes, acknowledge both", for
  that run only.
- For the second: "Merge, rerun acknowledged", after #475.

## The bench

- **Sensor:** Kepler **5C168B**, nRF52840, BLE address `CE:CD:99:EE:91:C1`,
  the bench's J-Link unit since 2026-12-04 (#471). Before each run, the
  probe's UICR ID word read `005c168b`. The sensor ran
  V11.04.0000-455-G343680195 (`RD SHA` 343680195, `RD CONFIG` FACTORY)
  before each run, and again after each restore.
- **Supply:** off for both runs; the J-Link powered the sensor.
- **Probe:** J-Link OB (firmware "J-Link ARM V8 compiled Nov 28 2014"),
  `gdb` backend.
- **Dongle:** PCA10059 on COM10, firmware 1.8.0.
- **Firmware programmed:** Kepler V11.05.0000, PCB V4X, RELEASE, with
  bootloader and SoftDevice, SHA-256
  `75a14e8ebfbcf264c449beeaca5145dd1710c75b4b8eaf581bdeb2e9dde6a102`
  (`specs/qualification/kepler_reference_run.yaml`).
- **Kepler tests:** a clone of `Sensoteq/innovateuk-sensor` at V11.05.0000,
  commit `533434bb2ccc8b9d043af479c97b66f8dd50276a`, clean, read only.

## Run 1 — `run1_fail_20261210T070403Z`: FAIL, nothing programmed

`benchtools` at `develop` aad4b88 (#474).

1. Step 1 recorded `RD VERSION`, `RD SHA`, `RD ID` and `RD CONFIG` and took
   the backup. The backup ends with `reset(halt=False)`, so the core ran
   again.
2. The read of the ID word to keep through the flash then failed:
   `-data-read-memory-bytes 0x10001080 4 failed: Cannot execute this command
   while the target is running.` The run stopped there (`--stop-on-error`).
   **Nothing was programmed**, and the Kepler subset did not run.
3. The restore ran from the backup and its check passed: images verified,
   flash and UICR as backed up, and the four replies as recorded before.

The simulator had accepted a memory read while the core ran, so CI did not
catch this. #475 makes the `gdb` backend halt a running core to read or
write memory, and makes the simulator refuse both while the core runs.

## Run 2 — `run2_pass_20261210T114532Z`: PASS

`benchtools` at `develop` ac68912 (#475).

| Step | Result |
|---|---|
| Backup, reference image, version (`kepler_reference.yaml`) | PASS, 4 of 4: 1 049 360 bytes backed up (flash and UICR); image verified; the ID word kept (`0x8B165C00`); the sensor answered `RD VERSION` V11.05.0000 and `RD ID` 0x5C168B |
| Kepler `session_a_c.md` | PASS: 337 steps passed, 0 failed, 18 skipped |
| Kepler `session_e.md` | PASS: 69 steps passed, 0 failed, 36 skipped |
| Kepler `session_v10.md` | PASS: 120 steps passed, 0 failed, 10 skipped |
| Kepler `session_f_h_k.md` | PASS: 20 steps passed, 0 failed, 8 skipped |
| Kepler TX-988, routine START refusals answer a NACK | PASS: 4 tests of 4 |
| Kepler TX-1289, an IOCNTRL LED override is released on disconnect | PASS: 3 tests of 3 |
| Restore and restore check (`kepler_reference_restore.yaml`) | PASS, 2 of 2: images verified; flash and UICR as backed up; sensor found; `RD VERSION`, `RD SHA`, `RD ID` and `RD CONFIG` as before |

Every skipped step makes no claim about the sensor: a delay, a connect, a
link closing, or a row whose document gives no expected response. The
runner records these steps and does not judge them. No step was skipped for
a missing instrument or capability.

## What is here, and what is not

Each run folder holds the run's `summary.md` and `summary.json`, the probe
check (`0_probe/`), and the reports, results, event logs and generated
specifications of step 1 (`1_before/`) and of the restore (`3_restore/`). It
also holds the manifests of the backup and of the pre-restore backup, with
their SHA-256 values.

Left out:

- **The HEX files** (the backups of flash and UICR). They hold Kepler
  firmware, which is never copied into this repository.
- **The Kepler subset's own reports** (`2_kepler_*`). They reproduce
  Kepler's private test documents. Their totals are in the table above.

Both are kept, with the console log, on the bench PC under
`U:\GitHub\EmbeddedTestBench_Backups\5C168B\`, in
`kepref_20261210T070403Z_failed`, `kepref_20261210T114532Z_pass`,
`kepref_console.log` and `kepref_rerun_console.log`.

The paths in the reports are the bench PC's.
