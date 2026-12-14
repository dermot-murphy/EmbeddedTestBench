# Bench test report: Kepler reference run - backup, reference image, version

| Field | Value |
|---|---|
| Result | **ERROR** |
| Bench | Bench PC (Windows) |
| Specification | U:\GitHub\EmbeddedTestBench\.claude\worktrees\kepref-run\results\kepler_reference\20261210T070403Z\1_before\kepler_reference.yaml |
| benchtools | 0.04.0000 at aad4b8875a81 |
| Requires benchtools | specification >=0.04.0000 |
| Parameters | backup_dir = backup, firmware = U:\PrivateWork\Sensoteq\Kepler\reference_images\V11.05.0000\KAPPAX_APP_SDK17_PCB_V4X_RELEASE-plus-bl-and-softdevice.hex, id_address = 268439680, rd_id = 0x5C168B, reference_version = V11.05.0000, reply_timeout_s = 45.0, scan_s = 60.0, sensor_address = CE:CD:99:EE:91:C1, sensor_id = 5C168B |
| Plugin | kepler at aad4b8875a81 (U:\GitHub\EmbeddedTestBench\.claude\worktrees\kepref-run\plugins\kepler) |
| Started | 2026-12-10T07:04:10+00:00 |
| Duration | 22.89 s |
| Tests | 2 passed, 0 failed, 1 errored, 0 skipped (of 3) |

## Instruments

| Alias | Event | Driver | Model | Firmware | Resource |
|---|---|---|---|---|---|
| dongle | BLE | NordicDongle | PCA10059 | 1.8.0 (built 2026-11-17T09:36:12Z) | COM10 |
| probe | JLINK | JLinkProbe | J-Link | J-Link ARM V8 compiled Nov 28 2014 13:44:46 | jlink:// |

## Requirements verified

| Requirement | Result |
|---|---|
| JLINK-FR-020 | **ERROR** |
| JLINK-FR-026 | PASS |

## Problems

### The reference image is programmed and verified, the sensor ID kept - ERROR

Could not be executed: `GdbError: -data-read-memory-bytes 0x10001080 4 failed: Cannot execute this command while the target is running.
Use the "interrupt" command to stop the target
and then try again.`


## All tests

### The sensor's version, SHA, ID and configuration are recorded

Result: **PASS** | Requirement: JLINK-FR-026 | Duration: 3.512 s

| Measurement | Value | Limit | Result |
|---|---|---|---|
| before_version | V11.04.0000-455-G343680195 | matches /\S.*/ (recorded for the restore check) | PASS |
| before_sha | 343680195 | matches /\S.*/ (recorded for the restore check) | PASS |
| before_id | 0x5C168B | = "0x5C168B" | PASS |
| before_config | FACTORY | matches /\S.*/ (recorded for the restore check) | PASS |

### The sensor is backed up, and the backup is checked

Result: **PASS** | Requirement: JLINK-FR-026 | Duration: 13.045 s

| Measurement | Value | Limit | Result |
|---|---|---|---|
| backup_checked | 1 | = 1 | PASS |
| regions_backed_up | 2 | = 2 | PASS |

### The reference image is programmed and verified, the sensor ID kept

Result: **ERROR** | Requirement: JLINK-FR-020 | Duration: 0.015 s

| Measurement | Value | Limit | Result |
|---|---|---|---|
| bytes_backed_up | 1.04936e+06 | >= 1 | PASS |

