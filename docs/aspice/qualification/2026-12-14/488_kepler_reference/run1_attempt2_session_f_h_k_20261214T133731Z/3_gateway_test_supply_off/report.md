# Bench test report: RR11 attempt 2 - gateway 5C4EE7 back to TEST, supply off

| Field | Value |
|---|---|
| Result | **PASS** |
| Bench | Bench PC (Windows) |
| Specification | U:\GitHub\EmbeddedTestBench\.claude\worktrees\release-v0-05-0000-3d1be8\results\kepler_reference\20261214T125956Z\attempt2_20261214T133731Z\gateway_test_restore.yaml |
| benchtools | 0.05.0000 at d62a424d0675 |
| Parameters | connect_s = 60.0, gateway_address = C9:91:37:E4:C7:36, reply_timeout_s = 45.0, scan_s = 20.0 |
| Plugin | kepler at d62a424d0675 (U:\GitHub\EmbeddedTestBench\.claude\worktrees\release-v0-05-0000-3d1be8\plugins\kepler) |
| Started | 2026-12-14T13:42:36+00:00 |
| Duration | 74.00 s |
| Tests | 2 passed, 0 failed, 0 errored, 0 skipped (of 2) |

## Instruments

| Alias | Event | Driver | Model | Firmware | Resource |
|---|---|---|---|---|---|
| dongle | BLE | NordicDongle | PCA10059 | 1.8.0 (built 2026-11-17T09:36:12Z) | COM10 |
| psu | PSU | Gpd3303D | GPD-3303D | V1.09 | COM11 |

## All tests

### The gateway is put back into TEST mode

Result: **PASS** | Duration: 73.398 s

| Measurement | Value | Limit | Result |
|---|---|---|---|
| mode_test_written | ACK wr mode TEST | matches /^ACK wr mode TEST/ (the reply's exact text after TEST is not recorded in this repository; RD MODE is checked after the reset) | PASS |
| gateway_mode_test | ACK rd mode = TEST | = "ACK rd mode = TEST" | PASS |

### The supply's output is off, tracking independent

Result: **PASS** | Duration: 0.519 s

| Measurement | Value | Limit | Result |
|---|---|---|---|
| output_off | 0 | = 0 | PASS |
| still_independent | independent | = "independent" | PASS |

