# Bench test report: Kepler reference run (DFU) - reference application, version

| Field | Value |
|---|---|
| Result | **PASS** |
| Bench | Bench PC (Windows) |
| Specification | U:\GitHub\EmbeddedTestBench\.claude\worktrees\release-v0-05-0000-3d1be8\results\kepler_reference\20261214T125956Z\kepler_reference_dfu.yaml |
| benchtools | 0.05.0000 at d62a424d0675 |
| Requires benchtools | specification >=0.05.0000 |
| Parameters | boot_s = 15.0, connect_s = 60.0, dfu_scan_s = 10.0, dfu_target = KAPPA_5C168B, dfu_timeout_s = 240.0, off_channel = 1, package = U:/PrivateWork/Sensoteq/Kepler/reference_images/V11.05.0000/KAPPAX_APP_SDK17_PCB_V4X_RELEASE_OTA.zip, rd_id = 0x5C168B, reference_version = V11.05.0000, reply_timeout_s = 45.0, scan_s = 20.0, sensor_address = CE:CD:99:EE:91:C1, supply_channel = 2, supply_v = 3.3 |
| Plugin | kepler at d62a424d0675 (U:\GitHub\EmbeddedTestBench\.claude\worktrees\release-v0-05-0000-3d1be8\plugins\kepler) |
| Started | 2026-12-14T12:59:58+00:00 |
| Duration | 182.20 s |
| Tests | 4 passed, 0 failed, 0 errored, 0 skipped (of 4) |

## Instruments

| Alias | Event | Driver | Model | Firmware | Resource |
|---|---|---|---|---|---|
| dongle | BLE | NordicDongle | PCA10059 | 1.8.0 (built 2026-11-17T09:36:12Z) | COM10 |
| psu | PSU | Gpd3303D | GPD-3303D | V1.09 | COM11 |

## All tests

### The supply is on, CH2 at 3.3 V, independent tracking

Result: **PASS** | Duration: 0.426 s

| Measurement | Value | Limit | Result |
|---|---|---|---|
| ch2_output_voltage | 3.2 V | = 3.3 +/- 0.1 | PASS |
| ch2_output_current | 0.01 A | >= 0 | PASS |

### The sensor's version, SHA, ID, configuration and bootloader before

Result: **PASS** | Duration: 1.505 s

| Measurement | Value | Limit | Result |
|---|---|---|---|
| before_version | V11.05.0000-258-G2E6B4622B | matches /\S.*/ (recorded) | PASS |
| before_sha | 2E6B4622B | matches /\S.*/ (recorded) | PASS |
| before_config | FACTORY | matches /\S.*/ (recorded) | PASS |
| before_bootloader_v2 | ACK rd version-dfu = V2.00.0000 | = "ACK rd version-dfu = V2.00.0000" | PASS |

### The reference application is sent by BLE DFU

Result: **PASS** | Duration: 114.970 s

| Measurement | Value | Limit | Result |
|---|---|---|---|
| application | Success | = "Success" | PASS |
| done | done | = "done" | PASS |

### The sensor runs the reference version, with its own ID

Result: **PASS** | Duration: 28.084 s

| Measurement | Value | Limit | Result |
|---|---|---|---|
| id_unchanged | 0x5C168B | = "0x5C168B" | PASS |
| reference_version | V11.05.0000 | = "V11.05.0000" | PASS |
| after_sha | 533434BB2 | matches /\S.*/ (recorded) | PASS |
| bootloader_v2 | ACK rd version-dfu = V2.00.0000 | = "ACK rd version-dfu = V2.00.0000" | PASS |

