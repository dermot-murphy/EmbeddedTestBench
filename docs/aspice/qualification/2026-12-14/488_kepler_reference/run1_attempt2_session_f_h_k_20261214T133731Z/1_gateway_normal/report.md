# Bench test report: RR11 attempt 2 - supply on, gateway 5C4EE7 to NORMAL

| Field | Value |
|---|---|
| Result | **PASS** |
| Bench | Bench PC (Windows) |
| Specification | U:\GitHub\EmbeddedTestBench\.claude\worktrees\release-v0-05-0000-3d1be8\results\kepler_reference\20261214T125956Z\attempt2_20261214T133731Z\gateway_normal.yaml |
| benchtools | 0.05.0000 at d62a424d0675 |
| Parameters | boot_s = 15.0, connect_s = 60.0, gateway_address = C9:91:37:E4:C7:36, reply_timeout_s = 45.0, scan_s = 20.0 |
| Plugin | kepler at d62a424d0675 (U:\GitHub\EmbeddedTestBench\.claude\worktrees\release-v0-05-0000-3d1be8\plugins\kepler) |
| Started | 2026-12-14T13:37:32+00:00 |
| Duration | 92.11 s |
| Tests | 1 passed, 0 failed, 0 errored, 0 skipped (of 1) |

## Instruments

| Alias | Event | Driver | Model | Firmware | Resource |
|---|---|---|---|---|---|
| dongle | BLE | NordicDongle | PCA10059 | 1.8.0 (built 2026-11-17T09:36:12Z) | COM10 |
| psu | PSU | Gpd3303D | GPD-3303D | V1.09 | COM11 |

## All tests

### The gateway is put into NORMAL mode

Result: **PASS** | Duration: 76.047 s

| Measurement | Value | Limit | Result |
|---|---|---|---|
| gateway_id | 0x5C4EE7 | = "0x5C4EE7" | PASS |
| gateway_mode_before | ACK rd mode = TEST | matches /\S.*/ (recorded) | PASS |
| mode_normal_written | ACK wr mode NORMAL | = "ACK wr mode NORMAL" | PASS |
| gateway_mode_normal | ACK rd mode = NORMAL | = "ACK rd mode = NORMAL" | PASS |

