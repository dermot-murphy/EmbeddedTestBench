# Bench test report: Kepler reference run - restore and restore check

| Field | Value |
|---|---|
| Result | **PASS** |
| Bench | Bench PC (Windows) |
| Specification | U:\GitHub\EmbeddedTestBench\.claude\worktrees\kepref-run\results\kepler_reference\20261210T114532Z\3_restore\kepler_reference_restore.yaml |
| benchtools | 0.04.0000 at ac68912f7652 |
| Requires benchtools | specification >=0.04.0000 |
| Parameters | backup = U:\GitHub\EmbeddedTestBench\.claude\worktrees\kepref-run\results\kepler_reference\20261210T114532Z\1_before\backup\20261210T114551Z, before_config = FACTORY, before_id = 0x5C168B, before_sha = 343680195, before_version = V11.04.0000-455-G343680195, reply_timeout_s = 45.0, scan_s = 60.0, sensor_address = CE:CD:99:EE:91:C1, sensor_id = 5C168B |
| Plugin | kepler at ac68912f7652 (U:\GitHub\EmbeddedTestBench\.claude\worktrees\kepref-run\plugins\kepler) |
| Started | 2026-12-10T12:15:20+00:00 |
| Duration | 110.59 s |
| Tests | 2 passed, 0 failed, 0 errored, 0 skipped (of 2) |

## Instruments

| Alias | Event | Driver | Model | Firmware | Resource |
|---|---|---|---|---|---|
| dongle | BLE | NordicDongle | PCA10059 | 1.8.0 (built 2026-11-17T09:36:12Z) | COM10 |
| probe | JLINK | JLinkProbe | J-Link | J-Link ARM V8 compiled Nov 28 2014 13:44:46 | jlink:// |

## Requirements verified

| Requirement | Result |
|---|---|
| JLINK-FR-025 | PASS |
| JLINK-FR-026 | PASS |

## All tests

### The sensor is restored from the backup, region by region

Result: **PASS** | Requirement: JLINK-FR-025, JLINK-FR-026 | Duration: 46.184 s

| Measurement | Value | Limit | Result |
|---|---|---|---|
| images_verified | 1 | = 1 | PASS |
| flash_as_backed_up | 1 | = 1 | PASS |
| uicr_as_backed_up | 1 | = 1 | PASS |

### After the restore the sensor reports what it did before

Result: **PASS** | Requirement: JLINK-FR-026 | Duration: 64.393 s

| Measurement | Value | Limit | Result |
|---|---|---|---|
| sensor_found | 1 | = 1 | PASS |
| version_as_before | V11.04.0000-455-G343680195 | = "V11.04.0000-455-G343680195" | PASS |
| sha_as_before | 343680195 | = "343680195" | PASS |
| id_as_before | 0x5C168B | = "0x5C168B" | PASS |
| config_as_before | FACTORY | = "FACTORY" | PASS |

