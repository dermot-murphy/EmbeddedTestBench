# Bench test report: Kepler reference run - backup, reference image, version

| Field | Value |
|---|---|
| Result | **PASS** |
| Bench | Bench PC (Windows) |
| Specification | U:\GitHub\EmbeddedTestBench\.claude\worktrees\kepref-run\results\kepler_reference\20261210T114532Z\1_before\kepler_reference.yaml |
| benchtools | 0.04.0000 at ac68912f7652 |
| Requires benchtools | specification >=0.04.0000 |
| Parameters | backup_dir = backup, firmware = U:\PrivateWork\Sensoteq\Kepler\reference_images\V11.05.0000\KAPPAX_APP_SDK17_PCB_V4X_RELEASE-plus-bl-and-softdevice.hex, id_address = 268439680, rd_id = 0x5C168B, reference_version = V11.05.0000, reply_timeout_s = 45.0, scan_s = 60.0, sensor_address = CE:CD:99:EE:91:C1, sensor_id = 5C168B |
| Plugin | kepler at ac68912f7652 (U:\GitHub\EmbeddedTestBench\.claude\worktrees\kepref-run\plugins\kepler) |
| Started | 2026-12-10T11:45:38+00:00 |
| Duration | 100.31 s |
| Tests | 4 passed, 0 failed, 0 errored, 0 skipped (of 4) |

## Instruments

| Alias | Event | Driver | Model | Firmware | Resource |
|---|---|---|---|---|---|
| dongle | BLE | NordicDongle | PCA10059 | 1.8.0 (built 2026-11-17T09:36:12Z) | COM10 |
| probe | JLINK | JLinkProbe | J-Link | J-Link ARM V8 compiled Nov 28 2014 13:44:46 | jlink:// |

## Requirements verified

| Requirement | Result |
|---|---|
| JLINK-FR-020 | PASS |
| JLINK-FR-026 | PASS |

## All tests

### The sensor's version, SHA, ID and configuration are recorded

Result: **PASS** | Requirement: JLINK-FR-026 | Duration: 2.468 s

| Measurement | Value | Limit | Result |
|---|---|---|---|
| before_version | V11.04.0000-455-G343680195 | matches /\S.*/ (recorded for the restore check) | PASS |
| before_sha | 343680195 | matches /\S.*/ (recorded for the restore check) | PASS |
| before_id | 0x5C168B | = "0x5C168B" | PASS |
| before_config | FACTORY | matches /\S.*/ (recorded for the restore check) | PASS |

### The sensor is backed up, and the backup is checked

Result: **PASS** | Requirement: JLINK-FR-026 | Duration: 12.642 s

| Measurement | Value | Limit | Result |
|---|---|---|---|
| backup_checked | 1 | = 1 | PASS |
| regions_backed_up | 2 | = 2 | PASS |

### The reference image is programmed and verified, the sensor ID kept

Result: **PASS** | Requirement: JLINK-FR-020 | Duration: 15.171 s

| Measurement | Value | Limit | Result |
|---|---|---|---|
| bytes_backed_up | 1.04936e+06 | >= 1 | PASS |
| image_verified | 1 | = 1 | PASS |
| sensor_id_word_kept | 2.3335e+09 | = 2.3335e+09 | PASS |

### The sensor runs the reference version, with its own ID

Result: **PASS** | Requirement: JLINK-FR-020 | Duration: 62.282 s

| Measurement | Value | Limit | Result |
|---|---|---|---|
| sensor_found | 1 | = 1 | PASS |
| reference_version | V11.05.0000 | = "V11.05.0000" | PASS |
| id_unchanged | 0x5C168B | = "0x5C168B" | PASS |

