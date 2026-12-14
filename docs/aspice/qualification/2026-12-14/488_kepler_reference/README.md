# #488: the Kepler reference run of `v0.05.0000` (RR11, QS-20)

The release record RR11 of ETB-SUP8-001 §5.6 for `v0.05.0000`, made on the
bench PC on 2026-12-14 with the owner at the bench. Recorded in ETB-SYS5-002,
under ``Qualification Summary for `v0.05.0000` `` / `Kepler Reference Run`.

## The method, and why it is not `scripts/kepler_reference.py` alone

The J-Link was not on the bench. The owner's answers in the session, 2026-12-14:

- asked how the supply should be used: "Use the psu and dfu.  The jlink is not
  present";
- asked how RR11 should be done without the J-Link: "Automatic psu control plus
  dfu";
- asked which sensor, and what to restore afterwards: "5C168B, leave on
  V11.05.0000";
- asked about the specifications' warnings: "Yes, acknowledge both";
- asked for the firmware: V11.05.0000, as `specs/qualification/kepler_reference_run.yaml`
  names it (owner's decision of 2026-12-09 on #239), confirmed 2026-12-13.

`scripts/kepler_reference.py` backs up, flashes and restores through the J-Link
only. A release branch takes no new feature, so the script was not changed. A
one-off driver, `kepler_reference_dfu_run.py` (kept in the run's folder), reuses
the script's own functions for everything but the J-Link steps:

| Script step | This run |
|---|---|
| Refusal checks | The same: the run file's unit, the firmware HEX's SHA-256 against the run file, the clone at 533434bb2 with no change, every subset file. Added: the SHA-256 of the application package sent |
| Probe check, backup | None: no J-Link. No backup, by the owner's choice to leave the sensor on V11.05.0000 |
| 1. Reference image | `kepler_reference_dfu.yaml`: CH1 held at 0 V, CH2 set to 3.3 V in INDEPENDENT tracking and the output switched on; the sensor at its address checked to be 5C168B; its version, SHA, configuration and bootloader recorded; SESSION SWDL, then the V11.05.0000 RELEASE application package by BLE DFU; the sensor checked to report V11.05.0000, its own ID and bootloader V2.00.0000. The steps follow Kepler's `dfu_candidate_5c1805.yaml` at V11.05.0000 |
| 2. The subset | The same six items, by the same commands (`_item_command`) |
| 3. Restore | None. `supply_off.yaml` switches the supply output off and checks it, tracking still independent |

The package sent is `KAPPAX_APP_SDK17_PCB_V4X_RELEASE_OTA.zip`, SHA-256
`76771d1147b579e01617cd7d7508bf3f4fac3f7d37f16f4ff2ce6322e1b2cf4c`. It is the
file of that name inside the release's `KAPPAX_APP_SDK17_PCB_V4X_RELEASE.zip`
(SHA-256 `b30ebd93decc7084b2d97ecb1a795624ad0a5e8385c1b6fff26e7dcf93fbe39f`),
compared byte for byte. The combined HEX the run file names
(`75a14e8e...6a102`) is in the same zip, and the driver checks its SHA-256 too;
it was not programmed.

## The bench

- **Sensor:** Kepler 5C168B, BLE address `CE:CD:99:EE:91:C1`, on GPD-3303D CH2,
  with no J-Link. Before the run it reported V11.05.0000-258-G2E6B4622B
  (`RD SHA` 2E6B4622B, `RD CONFIG` FACTORY, bootloader V2.00.0000). After it:
  V11.05.0000, `RD SHA` 533434BB2, ID 0x5C168B, bootloader V2.00.0000. It was
  left on V11.05.0000, as the owner chose.
- **Supply:** GPD-3303D (COM11, V1.09), CH2 3.3 V set (3.2 V read back,
  0.01 A), CH1 0 V. CH2 also powers 5C1805, 5C1705 and the test gateway
  5C4EE7. Output off at the end of each attempt.
- **Dongle:** PCA10059 on COM10, firmware 1.8.0.
- **Kepler tests:** clone of `Sensoteq/innovateuk-sensor` at V11.05.0000,
  commit `533434bb2ccc8b9d043af479c97b66f8dd50276a`, clean, read only.
- **benchtools:** 0.05.0000 at d62a424 (the release branch).

## Run 1 - `run1_20261214T125956Z`: 7 of 8 steps PASS

2026-12-14, 12:59:58 to 13:30:41 UTC.

| Step | Result |
|---|---|
| Supply on, BLE DFU, version (`kepler_reference_dfu.yaml`) | PASS, 4 of 4. The DFU reported one loss of data on the link and sent the image again (retry 1 of 3), then `Success` |
| Kepler `session_a_c.md` | PASS: 337 steps passed, 0 failed, 18 skipped |
| Kepler `session_e.md` | PASS: 69 passed, 0 failed, 36 skipped |
| Kepler `session_v10.md` | PASS: 120 passed, 0 failed, 10 skipped |
| Kepler `session_f_h_k.md` | **FAIL**: 19 passed, 1 failed, 8 skipped. OT-F-04e `ROUTINE SYNC RESULTS` expected `ACK routine sync = FAILED` (no gateway on air) and got `ACK routine sync = WAIT_LORES` |
| Kepler TX-988 | PASS, 4 of 4 |
| Kepler TX-1289 | PASS, 3 of 3 |
| Supply off | PASS |

**The OT-F-04 failure.** OT-F-04 is the coordinated sample sync with no
gateway answering. The method switched CH2 on, which also powers the test
gateway 5C4EE7, then in TEST mode. The run file's reason for OT-F-04 assumed
the supply off ("with the supply off, the test gateway 5C4EE7 on GPD-3303D CH2
is off"). The reply `WAIT_LORES` is consistent with the gateway answering the
sync; that the gateway caused it is not shown by this run alone. Attempt 2 is
the check.

## Attempt 2 - `run1_attempt2_session_f_h_k_20261214T133731Z`: PASS

On the owner's instruction, 2026-12-14: "Change the mode on tge gateway to
normal using wr mode normal   on completion of the test restore using wr mode
test". 13:37:32 to 13:43:50 UTC.

| Step | Result |
|---|---|
| `gateway_normal.yaml`: supply on as in run 1; the gateway answered `RD ID` 0x5C4EE7 and `RD MODE` TEST; `WR MODE NORMAL`; after its reset, `RD MODE` NORMAL | PASS |
| Kepler `session_f_h_k.md` | PASS: 20 passed, 0 failed, 8 skipped. OT-F-04e answered `ACK routine sync = FAILED` |
| `gateway_test_restore.yaml`: `WR MODE TEST`; after its reset, `RD MODE` TEST; supply output off, tracking independent | PASS |

With the gateway out of TEST mode the item passes, so run 1's failure came from
the gateway answering, not from the sensor or the bench. Only `WR MODE TEST`
was sent to restore it, as the owner instructed; any other gateway setting the
TEST mode depends on (Kepler's `manual_ble_rf.yaml` also names `WR TEST
GATEWAY`) was not read or changed.

## Files

Each step's folder holds the `benchtools` report (`report.md`), the JSON
record (`result.json`), the event log (`events.log`) and, for the
specifications, the BLE session log. The specifications and drivers run are
kept beside them. Run 1's `summary.md` and `summary.json` were written by the
driver; their paths name `results/kepler_reference/`, where the run was made,
and this folder is its copy.
