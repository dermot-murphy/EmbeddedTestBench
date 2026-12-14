# Bench test report: TX-1289 IOCNTRL LED override released on BLE disconnect

| Field | Value |
|---|---|
| Result | **PASS** |
| Bench | Bench PC (Windows) |
| Specification | U:\GitHub\EmbeddedTestBench_Kepler\innovateuk-sensor-V11.05.0000\software\test\bench\tx_1289_iocntrl_release_on_disconnect\tx_1289_iocntrl_release_on_disconnect.yaml |
| benchtools | 0.05.0000 at d62a424d0675 |
| Parameters | connect_s = 60.0, frame_window_s = 1.5, reconnect_gap_s = 5.0, reply_timeout_s = 45.0, scan_s = 20.0, sensor_address = CE:CD:99:EE:91:C1 |
| Started | 2026-12-14T13:29:49+00:00 |
| Duration | 49.20 s |
| Tests | 3 passed, 0 failed, 0 errored, 0 skipped (of 3) |

## Instruments

| Alias | Event | Driver | Model | Firmware | Resource |
|---|---|---|---|---|---|
| dongle | BLE | NordicDongle | PCA10059 | 1.8.0 (built 2026-11-17T09:36:12Z) | COM10 |

## Requirements verified

| Requirement | Result |
|---|---|
| SR-239 | PASS |

## All tests

### 1 Within one connection the override holds until RELEASE

Result: **PASS** | Requirement: SR-239 | Duration: 3.132 s

| Measurement | Value | Limit | Result |
|---|---|---|---|
| ack_on | ACK iocntrl INDICATION ON | = "ACK iocntrl INDICATION ON" | PASS |
| one_frame | 1 | = 1 | PASS |
| ack_release_while_held | ACK iocntrl INDICATION RELEASE | = "ACK iocntrl INDICATION RELEASE" | PASS |
| one_frame | 1 | = 1 | PASS |

### 2 A disconnection releases an IOCNTRL LED ON

Result: **PASS** | Requirement: SR-239 | Duration: 8.677 s

| Measurement | Value | Limit | Result |
|---|---|---|---|
| ack_on | ACK iocntrl INDICATION ON | = "ACK iocntrl INDICATION ON" | PASS |
| one_frame | 1 | = 1 | PASS |
| released_by_disconnect | NACK iocntrl INDICATION RELEASE LED was not under IOCNTRL | = "NACK iocntrl INDICATION RELEASE LED was not under IOCNTRL" | PASS |
| one_frame | 1 | = 1 | PASS |

### 3 A disconnection releases an IOCNTRL LED OFF

Result: **PASS** | Requirement: SR-239 | Duration: 8.689 s

| Measurement | Value | Limit | Result |
|---|---|---|---|
| ack_off | ACK iocntrl INDICATION OFF | = "ACK iocntrl INDICATION OFF" | PASS |
| one_frame | 1 | = 1 | PASS |
| released_by_disconnect | NACK iocntrl INDICATION RELEASE LED was not under IOCNTRL | = "NACK iocntrl INDICATION RELEASE LED was not under IOCNTRL" | PASS |
| one_frame | 1 | = 1 | PASS |

