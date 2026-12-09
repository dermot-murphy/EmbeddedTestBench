# Bench test report: QS-07b kit-only subset (#463, hardware)

| Field | Value |
|---|---|
| Result | **PASS** |
| Bench | Bench PC (Windows) |
| Specification | docs/aspice/qualification/2026-12-09/463_kit_tx/qs07b_kit_only.yaml |
| Parameters | kit_firmware = etb-s2lp-kit V1.01.0000, receive_setup = plugin:kepler/s2lp_kepler_433_rx.regs |
| Plugin | kepler at 3d15c86903b9 (U:\GitHub\EmbeddedTestBench\.claude\worktrees\agent-a38e69cf71e3d0476\plugins\kepler) |
| Started | 2026-12-09T13:45:49+00:00 |
| Duration | 0.31 s |
| Tests | 5 passed, 0 failed, 0 errored, 0 skipped (of 5) |

## Instruments

| Alias | Event | Driver | Model | Firmware | Resource |
|---|---|---|---|---|---|
| s2lp | RF | S2lpDevkit | STEVAL-FKI433V2 | etb-s2lp-kit V1.01.0000 | COM4 |

## Requirements verified

| Requirement | Result |
|---|---|
| ETB-SYS2-046 | PASS |
| ETB-SYS2-047 | PASS |

## All tests

### The kit reports that it runs the project's kit firmware, and which version

Result: **PASS** | Requirement: ETB-SYS2-047 | Duration: 0.084 s

| Measurement | Value | Limit | Result |
|---|---|---|---|
| runs_kit_firmware | 1 | = 1 | PASS |
| firmware_reported | etb-s2lp-kit V1.01.0000 | = "etb-s2lp-kit V1.01.0000" | PASS |

### A register file is programmed and every register it names reads back

Result: **PASS** | Requirement: ETB-SYS2-046 | Duration: 0.142 s

| Measurement | Value | Limit | Result |
|---|---|---|---|
| registers_checked | 28 | >= 20 | PASS |
| registers_mismatched | 0 | = 0 | PASS |

### Every register can be read

Result: **PASS** | Requirement: ETB-SYS2-046 | Duration: 0.060 s

| Measurement | Value | Limit | Result |
|---|---|---|---|
| registers_read | 123 | >= 100 | PASS |

### A register is written and reads back, then is restored

Result: **PASS** | Requirement: ETB-SYS2-046 | Duration: 0.015 s

| Measurement | Value | Limit | Result |
|---|---|---|---|
| sync0_before | 0x4E | >= 0x00, <= 0xFF | PASS |
| sync0_written | 0x5A | = 0x5A | PASS |
| sync0_restored | 0x4E | = 0x4E | PASS |

### A packet is transmitted on the kit firmware and recorded

Result: **PASS** | Requirement: ETB-SYS2-047 | Duration: 0.011 s

| Measurement | Value | Limit | Result |
|---|---|---|---|
| kit_firmware_can_transmit | 1 | = 1 | PASS |
| bytes_sent | 19 | = 19 | PASS |
| firmware_error_code | 0 | = 0 | PASS |

