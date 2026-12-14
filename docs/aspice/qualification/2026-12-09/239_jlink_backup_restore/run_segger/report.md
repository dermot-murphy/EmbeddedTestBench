# Bench test report: Kepler J-Link backup and restore

| Field | Value |
|---|---|
| Result | **PASS** |
| Bench | Bench PC (Windows) |
| Specification | specs/kepler_backup_restore_5c168b.local.yaml |
| benchtools | 0.04.0000 at 8567d352e321 |
| Parameters | backup_dir = results/kepler_backup, reply_timeout_s = 45.0, scan_s = 60.0, sensor_address = CE:CD:99:EE:91:C1, sensor_id = 5C168B |
| Plugin | kepler at 8567d352e321 (U:\GitHub\EmbeddedTestBench\.claude\worktrees\jlink-open-06\plugins\kepler) |
| Started | 2026-12-09T20:17:58+00:00 |
| Duration | 129.53 s |
| Tests | 4 passed, 0 failed, 0 errored, 0 skipped (of 4) |

## Instruments

| Alias | Event | Driver | Model | Firmware | Resource |
|---|---|---|---|---|---|
| dongle | BLE | NordicDongle | PCA10059 | 1.8.0 (built 2026-11-17T09:36:12Z) | COM10 |
| probe | JLINK | SeggerJLinkProbe | J-Link | J-Link ARM V8 compiled Nov 28 2014 13:44:46 | jlink:// |

## Requirements verified

| Requirement | Result |
|---|---|
| JLINK-FR-025 | PASS |
| JLINK-FR-026 | PASS |

## All tests

### The sensor's version, SHA, ID and configuration are read before the backup

Result: **PASS** | Requirement: JLINK-FR-026 | Duration: 2.494 s

### The sensor is backed up, and the backup is checked

Result: **PASS** | Requirement: JLINK-FR-026 | Duration: 9.996 s

| Measurement | Value | Limit | Result |
|---|---|---|---|
| backup_checked | 1 | = 1 | PASS |
| regions_backed_up | 2 | = 2 | PASS |

### The sensor is restored from the backup, region by region

Result: **PASS** | Requirement: JLINK-FR-026, JLINK-FR-025 | Duration: 47.932 s

| Measurement | Value | Limit | Result |
|---|---|---|---|
| images_verified | 1 | = 1 | PASS |
| flash_as_backed_up | 1 | = 1 | PASS |
| uicr_as_backed_up | 1 | = 1 | PASS |

### After the restore the sensor reports what it did before

Result: **PASS** | Requirement: JLINK-FR-026 | Duration: 63.807 s

| Measurement | Value | Limit | Result |
|---|---|---|---|
| sensor_found | 1 | = 1 | PASS |
| version_as_before | V11.04.0000-455-G343680195 | = "V11.04.0000-455-G343680195" | PASS |
| sha_as_before | 343680195 | = "343680195" | PASS |
| id_as_before | 0x5C168B | = "0x5C168B" | PASS |
| config_as_before | FACTORY | = "FACTORY" | PASS |

