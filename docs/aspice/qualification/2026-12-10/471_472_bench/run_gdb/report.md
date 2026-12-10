# Bench test report: Kepler J-Link backup and restore

| Field | Value |
|---|---|
| Result | **PASS** |
| Bench | Bench PC (Windows) |
| Specification | specs/_kbr_5c1712.yaml |
| benchtools | 0.04.0000 at ad758b2218e5 |
| Parameters | backup_dir = results/bench_471_472/run_gdb/backup, reply_timeout_s = 45.0, scan_s = 60.0, sensor_address = D1:8D:3B:4C:19:96, sensor_id = 5C1712 |
| Plugin | kepler at ad758b2218e5 (U:\GitHub\EmbeddedTestBench\.claude\worktrees\bench-471-472\plugins\kepler) |
| Started | 2026-12-10T18:49:09+00:00 |
| Duration | 171.58 s |
| Tests | 4 passed, 0 failed, 0 errored, 0 skipped (of 4) |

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

### The sensor's version, SHA, ID and configuration are read before the backup

Result: **PASS** | Requirement: JLINK-FR-026 | Duration: 1.937 s

### The sensor is backed up, and the backup is checked

Result: **PASS** | Requirement: JLINK-FR-026 | Duration: 11.781 s

| Measurement | Value | Limit | Result |
|---|---|---|---|
| backup_checked | 1 | = 1 | PASS |
| regions_backed_up | 2 | = 2 | PASS |

### The sensor is restored from the backup, region by region

Result: **PASS** | Requirement: JLINK-FR-026, JLINK-FR-025 | Duration: 33.797 s

| Measurement | Value | Limit | Result |
|---|---|---|---|
| images_verified | 1 | = 1 | PASS |
| flash_as_backed_up | 1 | = 1 | PASS |
| uicr_as_backed_up | 1 | = 1 | PASS |

### After the restore the sensor reports what it did before

Result: **PASS** | Requirement: JLINK-FR-026 | Duration: 61.141 s

| Measurement | Value | Limit | Result |
|---|---|---|---|
| sensor_found | 1 | = 1 | PASS |
| version_as_before | V11.04.0000-455-G343680195 | = "V11.04.0000-455-G343680195" | PASS |
| sha_as_before | 343680195 | = "343680195" | PASS |
| id_as_before | 0x5C1712 | = "0x5C1712" | PASS |
| config_as_before | FACTORY | = "FACTORY" | PASS |

