# BLE command and response results

| | |
|---|---|
| Result | **FAIL** |
| Document | `U:\GitHub\EmbeddedTestBench_Kepler\innovateuk-sensor-V11.05.0000\software\test\bench\release_since_v10_00_0000\session_f_h_k.md` |
| Sensor | KAPPA_5C168B_V11.05.0000P CE:CD:99:EE:91:C1 |
| Variables | CONNECT_MS=30000, RD_TIMEOUT_MS=45000, REBOOT_MS=15000, ROUTINE_WAIT_MS=65000, RUNSPD_SHORT_MS=2000, RUNSPD_WAIT_MS=30000, SENSOR_ID=5C168B, SYNC_FAIL_MS=35000, WAKE_MS=45000, WR_TIMEOUT_MS=45000 |
| Timeouts by prefix | none |
| Steps | 19 passed, 1 failed, 0 errors, 8 skipped |

Times are from the end of the command to the start of the response, quoted to 10 ms. The timeout is the longest a step waited, and why: its Timeout cell, the longest command prefix it starts with, or the run's default. Results, first that applies: ERROR when the system returned a failure code, SKIP when nothing was expected, FAIL when the reply differs, PASS when it matches.

| Test | Step | Command | Expected | Actual | Response time (ms) | Timeout | Result | Note |
|---|---|---|---|---|---|---|---|---|
| Setup | S-1 | connect 5C168B |  | linked to KAPPA_5C168B_V11.05.0000P CE:CD:99:EE:91:C1 | 13960 | 30000 ms, Timeout cell | SKIP | linked to KAPPA_5C168B_V11.05.0000P CE:CD:99:EE:91:C1 |
| Setup | S-2 | delay 500 ms |  |  | 500 | - | SKIP | a delay makes no claim about the sensor |
| Setup | S-3 | RD VERSION | /^ACK rd version = (?P<value>V\S+)$/ | ACK rd version = V11.05.0000 | 50 | 45000 ms, Timeout cell | PASS | 1 reply frame(s) - saved VERSION = V11.05.0000 - Recorded for the sign-off |
| Setup | S-4 | RD SHA | /^ACK rd sha = (?P<value>[0-9A-F]+)$/ | ACK rd sha = 533434BB2 | 40 | 45000 ms, Timeout cell | PASS | 1 reply frame(s) - saved SHA = 533434BB2 - Recorded for the sign-off |
| Setup | S-5 | ROUTINE CONFIG START FACTORY | ACK routine config = FACTORY | ACK routine config = FACTORY | 250 | 45000 ms, Timeout cell | PASS | 1 reply frame(s) - Known start |
| F - Coordinated sample sync, no gateway | F-04a | WR LISTEN-ENABLE TRUE | ACK wr listen-enable ENABLE | ACK wr listen-enable ENABLE | 250 | 45000 ms, Timeout cell | PASS | 1 reply frame(s) - FACTORY leaves it FALSE |
| F - Coordinated sample sync, no gateway | F-04b | WR SYNC-ENABLE ON | ACK wr sync-enable ENABLE | ACK wr sync-enable ENABLE | 250 | 45000 ms, Timeout cell | PASS | 1 reply frame(s) |
| F - Coordinated sample sync, no gateway | F-04w | delay 45000 ms |  |  | 45000 | - | SKIP | a delay makes no claim about the sensor - The sensor can stall after a parameter write |
| F - Coordinated sample sync, no gateway | F-04c | ROUTINE SYNC START | ACK routine sync = STARTED | ACK routine sync = STARTED | 60 | 45000 ms, Timeout cell | PASS | 1 reply frame(s) - No gateway on air |
| F - Coordinated sample sync, no gateway | F-04d | delay 35000 ms |  |  | 35000 | - | SKIP | a delay makes no claim about the sensor - Let the handshake run out |
| F - Coordinated sample sync, no gateway | F-04e | ROUTINE SYNC RESULTS | ACK routine sync = FAILED | ACK routine sync = WAIT_LORES | 60 | 45000 ms, Timeout cell | FAIL | the reply does not match the expected response - Ended without a fire |
| F - Coordinated sample sync, no gateway | F-04f | WR SYNC-ENABLE OFF | ACK wr sync-enable DISABLE | ACK wr sync-enable DISABLE | 250 | 45000 ms, Timeout cell | PASS | Restore |
| F - Coordinated sample sync, no gateway | F-04g | WR LISTEN-ENABLE FALSE | ACK wr listen-enable DISABLE | ACK wr listen-enable DISABLE | 270 | 45000 ms, Timeout cell | PASS | Restore |
| H - Self-test on V4X | H-05a | ROUTINE SELFTEST START | NACK routine selftest NOT FITTED | NACK routine selftest NOT FITTED | 40 | 45000 ms, Timeout cell | PASS | 1 reply frame(s) - V4X has no IIS3DWB10IS |
| H - Self-test on V4X | H-05b | ROUTINE SELFTEST RESULTS | NACK routine selftest NOT FITTED | NACK routine selftest NOT FITTED | 30 | 45000 ms, Timeout cell | PASS | 1 reply frame(s) - Added: the results command is gated the same way |
| K - Bootloader version | K-04a | RD VERSION-DFU | /^ACK rd version-dfu = V(2\.00\.0000\|1\.01\.0000)$/ | ACK rd version-dfu = V2.00.0000 | 50 | 45000 ms, Timeout cell | PASS | 1 reply frame(s) - saved DFU = ACK rd version-dfu = V2.00.0000 - V2.00.0000 expected on 5C168B; never V0.00.0000 |
| K - Bootloader version | K-04b | WR ALIVE-PERIOD 610 | ACK wr alive-period 610 Sec | ACK wr alive-period 610 Sec | 250 | 45000 ms, Timeout cell | PASS | Changes the NVM page |
| K - Bootloader version | K-04w | delay 45000 ms |  |  | 45000 | - | SKIP | a delay makes no claim about the sensor |
| K - Bootloader version | K-04c | RD ALIVE-PERIOD | ACK rd alive-period = 610 Sec | ACK rd alive-period = 610 Sec | 50 | 45000 ms, Timeout cell | PASS | The write reached NVM |
| K - Bootloader version | K-04d | RD VERSION-DFU | ACK rd version-dfu = V2.00.0000 | ACK rd version-dfu = V2.00.0000 | 60 | 45000 ms, Timeout cell | PASS | 1 reply frame(s) - Unchanged by the write (TX-856) |
| K - Bootloader version | K-04e | ECURESET HARD | <disconnect> | <disconnect> | 130 | 15000 ms, Timeout cell | PASS | Added: read again after a reset |
| K - Bootloader version | K-04f | connect 5C168B |  | linked to KAPPA_5C168B_V11.05.0000P CE:CD:99:EE:91:C1 | 16860 | 30000 ms, Timeout cell | SKIP | linked to KAPPA_5C168B_V11.05.0000P CE:CD:99:EE:91:C1 |
| K - Bootloader version | K-04g | RD VERSION-DFU | ACK rd version-dfu = V2.00.0000 | ACK rd version-dfu = V2.00.0000 | 610 | 45000 ms, Timeout cell | PASS |  |
| K - Bootloader version | K-04h | WR ALIVE-PERIOD 600 | ACK wr alive-period 600 Sec | ACK wr alive-period 600 Sec | 240 | 45000 ms, Timeout cell | PASS | Restore |
| K - Bootloader version | K-04i | delay 45000 ms |  |  | 45000 | - | SKIP | a delay makes no claim about the sensor |
| Restore | Z-1 | ROUTINE CONFIG START FACTORY | ACK routine config = FACTORY | ACK routine config = FACTORY | 550 | 45000 ms, Timeout cell | PASS | Leave the unit in a known state |
| Restore | Z-2 | RD MODE | ACK rd mode = NORMAL | ACK rd mode = NORMAL | 40 | 45000 ms, Timeout cell | PASS |  |
| Restore | Z-3 | disconnect |  |  | - | - | SKIP | link closed |

## Errors and failures

- **F - Coordinated sample sync, no gateway step F-04e** FAIL `ROUTINE SYNC RESULTS`: expected `ACK routine sync = FAILED`, got `ACK routine sync = WAIT_LORES` - the reply does not match the expected response
