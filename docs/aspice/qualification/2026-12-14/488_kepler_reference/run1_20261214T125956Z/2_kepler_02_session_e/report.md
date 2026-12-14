# BLE command and response results

| | |
|---|---|
| Result | **PASS** |
| Document | `U:\GitHub\EmbeddedTestBench_Kepler\innovateuk-sensor-V11.05.0000\software\test\bench\release_since_v10_00_0000\session_e.md` |
| Sensor | KAPPA_5C168B_V11.05.0000P CE:CD:99:EE:91:C1 |
| Variables | CONNECT_MS=30000, RD_TIMEOUT_MS=45000, REBOOT_MS=15000, ROUTINE_WAIT_MS=65000, RUNSPD_SHORT_MS=2000, RUNSPD_WAIT_MS=30000, SENSOR_ID=5C168B, SYNC_FAIL_MS=35000, WAKE_MS=45000, WR_TIMEOUT_MS=45000 |
| Timeouts by prefix | none |
| Steps | 69 passed, 0 failed, 0 errors, 36 skipped |

Times are from the end of the command to the start of the response, quoted to 10 ms. The timeout is the longest a step waited, and why: its Timeout cell, the longest command prefix it starts with, or the run's default. Results, first that applies: ERROR when the system returned a failure code, SKIP when nothing was expected, FAIL when the reply differs, PASS when it matches.

| Test | Step | Command | Expected | Actual | Response time (ms) | Timeout | Result | Note |
|---|---|---|---|---|---|---|---|---|
| Setup | S-1 | connect 5C168B |  | linked to KAPPA_5C168B_V11.05.0000P CE:CD:99:EE:91:C1 | 13930 | 30000 ms, Timeout cell | SKIP | linked to KAPPA_5C168B_V11.05.0000P CE:CD:99:EE:91:C1 |
| Setup | S-2 | delay 500 ms |  |  | 500 | - | SKIP | a delay makes no claim about the sensor |
| Setup | S-3 | RD VERSION | /^ACK rd version = (?P<value>V\S+)$/ | ACK rd version = V11.05.0000 | 30 | 45000 ms, Timeout cell | PASS | 1 reply frame(s) - saved VERSION = V11.05.0000 - Recorded for the sign-off |
| Setup | S-4 | RD SHA | /^ACK rd sha = (?P<value>[0-9A-F]+)$/ | ACK rd sha = 533434BB2 | 40 | 45000 ms, Timeout cell | PASS | 1 reply frame(s) - saved SHA = 533434BB2 - Recorded for the sign-off |
| Setup | S-5 | ROUTINE CONFIG START FACTORY | ACK routine config = FACTORY | ACK routine config = FACTORY | 240 | 45000 ms, Timeout cell | PASS | 1 reply frame(s) - Known start |
| E - Persistence (OT-E-01, OT-E-02) | E-01a | WR FRAMES-PER-PACKET 4 | ACK wr frames-per-packet 4 Frames | ACK wr frames-per-packet 4 Frames | 250 | 45000 ms, Timeout cell | PASS | 1 reply frame(s) |
| E - Persistence (OT-E-01, OT-E-02) | E-01b | ECURESET HARD | <disconnect> | <disconnect> | 130 | 15000 ms, Timeout cell | PASS | Stands in for the power cycle |
| E - Persistence (OT-E-01, OT-E-02) | E-01c | delay 2000 ms |  |  | 2000 | - | SKIP | a delay makes no claim about the sensor |
| E - Persistence (OT-E-01, OT-E-02) | E-01d | connect 5C168B |  | linked to KAPPA_5C168B_V11.05.0000P CE:CD:99:EE:91:C1 | 13570 | 30000 ms, Timeout cell | SKIP | linked to KAPPA_5C168B_V11.05.0000P CE:CD:99:EE:91:C1 |
| E - Persistence (OT-E-01, OT-E-02) | E-01e | RD FRAMES-PER-PACKET | ACK rd frames-per-packet = 4 Frames | ACK rd frames-per-packet = 4 Frames | 700 | 45000 ms, Timeout cell | PASS | 1 reply frame(s) - Survived the reset |
| E - Persistence (OT-E-01, OT-E-02) | E-02a | ROUTINE CONFIG START FACTORY | ACK routine config = FACTORY | ACK routine config = FACTORY | 250 | 45000 ms, Timeout cell | PASS | Factory reset |
| E - Persistence (OT-E-01, OT-E-02) | E-02b | ECURESET HARD | <disconnect> | <disconnect> | 180 | 15000 ms, Timeout cell | PASS |  |
| E - Persistence (OT-E-01, OT-E-02) | E-02c | delay 2000 ms |  |  | 2000 | - | SKIP | a delay makes no claim about the sensor |
| E - Persistence (OT-E-01, OT-E-02) | E-02d | connect 5C168B |  | linked to KAPPA_5C168B_V11.05.0000P CE:CD:99:EE:91:C1 | 13590 | 30000 ms, Timeout cell | SKIP | linked to KAPPA_5C168B_V11.05.0000P CE:CD:99:EE:91:C1 |
| E - Persistence (OT-E-01, OT-E-02) | E-02e | RD FRAMES-PER-PACKET | ACK rd frames-per-packet = 3 Frames | ACK rd frames-per-packet = 3 Frames | 520 | 45000 ms, Timeout cell | PASS | 1 reply frame(s) - FACTORY default persisted |
| E - IGNORE duration (OT-E-03, OT-E-09, OT-E-10) | E-03a | WR IGNORE-DURATION 30 | ACK wr ignore-duration 30 Sec | ACK wr ignore-duration 30 Sec | 250 | 45000 ms, Timeout cell | PASS |  |
| E - IGNORE duration (OT-E-03, OT-E-09, OT-E-10) | E-03w | delay 45000 ms |  |  | 45000 | - | SKIP | a delay makes no claim about the sensor - Post-write stall (A-16w) |
| E - IGNORE duration (OT-E-03, OT-E-09, OT-E-10) | E-03b | RD PHASE | ACK rd phase = DETECT | ACK rd phase = DETECT | 60 | 45000 ms, Timeout cell | PASS | Abort is made from DETECT |
| E - IGNORE duration (OT-E-03, OT-E-09, OT-E-10) | E-03c | WR ABORT | ACK wr abort | ACK wr abort | 40 | 45000 ms, Timeout cell | PASS | t = 0 at this reply |
| E - IGNORE duration (OT-E-03, OT-E-09, OT-E-10) | E-03d | delay 28500 ms |  |  | 28500 | - | SKIP | a delay makes no claim about the sensor |
| E - IGNORE duration (OT-E-03, OT-E-09, OT-E-10) | E-03e | RD PHASE | ACK rd phase = IGNORE | ACK rd phase = IGNORE | 50 | 45000 ms, Timeout cell | PASS | Still IGNORE before 30 s |
| E - IGNORE duration (OT-E-03, OT-E-09, OT-E-10) | E-03f | delay 3000 ms |  |  | 3000 | - | SKIP | a delay makes no claim about the sensor |
| E - IGNORE duration (OT-E-03, OT-E-09, OT-E-10) | E-03g | RD PHASE | ACK rd phase = DETECT | ACK rd phase = DETECT | 50 | 45000 ms, Timeout cell | PASS | DETECT by about 32 s (plan 30 to 31 s) |
| E - IGNORE duration (OT-E-03, OT-E-09, OT-E-10) | E-09a | delay 100 ms |  |  | 100 | - | SKIP | a delay makes no claim about the sensor - Offset about 0 s into DETECT (E-03g read DETECT) |
| E - IGNORE duration (OT-E-03, OT-E-09, OT-E-10) | E-09b | WR ABORT | ACK wr abort | ACK wr abort | 60 | 45000 ms, Timeout cell | PASS | Abort 1 |
| E - IGNORE duration (OT-E-03, OT-E-09, OT-E-10) | E-09c | delay 28500 ms |  |  | 28500 | - | SKIP | a delay makes no claim about the sensor |
| E - IGNORE duration (OT-E-03, OT-E-09, OT-E-10) | E-09d | RD PHASE | ACK rd phase = IGNORE | ACK rd phase = IGNORE | 50 | 45000 ms, Timeout cell | PASS |  |
| E - IGNORE duration (OT-E-03, OT-E-09, OT-E-10) | E-09e | delay 3000 ms |  |  | 3000 | - | SKIP | a delay makes no claim about the sensor |
| E - IGNORE duration (OT-E-03, OT-E-09, OT-E-10) | E-09f | RD PHASE | ACK rd phase = DETECT | ACK rd phase = DETECT | 40 | 45000 ms, Timeout cell | PASS |  |
| E - IGNORE duration (OT-E-03, OT-E-09, OT-E-10) | E-09g | delay 4000 ms |  |  | 4000 | - | SKIP | a delay makes no claim about the sensor - Offset 4 s into DETECT |
| E - IGNORE duration (OT-E-03, OT-E-09, OT-E-10) | E-09h | WR ABORT | ACK wr abort | ACK wr abort | 40 | 45000 ms, Timeout cell | PASS | Abort 2 |
| E - IGNORE duration (OT-E-03, OT-E-09, OT-E-10) | E-09i | delay 28500 ms |  |  | 28500 | - | SKIP | a delay makes no claim about the sensor |
| E - IGNORE duration (OT-E-03, OT-E-09, OT-E-10) | E-09j | RD PHASE | ACK rd phase = IGNORE | ACK rd phase = IGNORE | 40 | 45000 ms, Timeout cell | PASS |  |
| E - IGNORE duration (OT-E-03, OT-E-09, OT-E-10) | E-09k | delay 3000 ms |  |  | 3000 | - | SKIP | a delay makes no claim about the sensor |
| E - IGNORE duration (OT-E-03, OT-E-09, OT-E-10) | E-09l | RD PHASE | ACK rd phase = DETECT | ACK rd phase = DETECT | 50 | 45000 ms, Timeout cell | PASS |  |
| E - IGNORE duration (OT-E-03, OT-E-09, OT-E-10) | E-09m | delay 7000 ms |  |  | 7000 | - | SKIP | a delay makes no claim about the sensor - Offset 7 s into DETECT |
| E - IGNORE duration (OT-E-03, OT-E-09, OT-E-10) | E-09n | WR ABORT | ACK wr abort | ACK wr abort | 30 | 45000 ms, Timeout cell | PASS | Abort 3 |
| E - IGNORE duration (OT-E-03, OT-E-09, OT-E-10) | E-09o | delay 28500 ms |  |  | 28500 | - | SKIP | a delay makes no claim about the sensor |
| E - IGNORE duration (OT-E-03, OT-E-09, OT-E-10) | E-09p | RD PHASE | ACK rd phase = IGNORE | ACK rd phase = IGNORE | 50 | 45000 ms, Timeout cell | PASS |  |
| E - IGNORE duration (OT-E-03, OT-E-09, OT-E-10) | E-09q | delay 3000 ms |  |  | 3000 | - | SKIP | a delay makes no claim about the sensor |
| E - IGNORE duration (OT-E-03, OT-E-09, OT-E-10) | E-09r | RD PHASE | ACK rd phase = DETECT | ACK rd phase = DETECT | 50 | 45000 ms, Timeout cell | PASS |  |
| E - IGNORE duration (OT-E-03, OT-E-09, OT-E-10) | E-10a | WR IGNORE-DURATION 10 | ACK wr ignore-duration 10 Sec | ACK wr ignore-duration 10 Sec | 240 | 45000 ms, Timeout cell | PASS |  |
| E - IGNORE duration (OT-E-03, OT-E-09, OT-E-10) | E-10b | delay 45000 ms |  |  | 45000 | - | SKIP | a delay makes no claim about the sensor |
| E - IGNORE duration (OT-E-03, OT-E-09, OT-E-10) | E-10c | RD PHASE | ACK rd phase = DETECT | ACK rd phase = DETECT | 40 | 45000 ms, Timeout cell | PASS |  |
| E - IGNORE duration (OT-E-03, OT-E-09, OT-E-10) | E-10d | WR ABORT | ACK wr abort | ACK wr abort | 40 | 45000 ms, Timeout cell | PASS |  |
| E - IGNORE duration (OT-E-03, OT-E-09, OT-E-10) | E-10e | delay 8500 ms |  |  | 8500 | - | SKIP | a delay makes no claim about the sensor |
| E - IGNORE duration (OT-E-03, OT-E-09, OT-E-10) | E-10f | RD PHASE | ACK rd phase = IGNORE | ACK rd phase = IGNORE | 40 | 45000 ms, Timeout cell | PASS |  |
| E - IGNORE duration (OT-E-03, OT-E-09, OT-E-10) | E-10g | delay 3000 ms |  |  | 3000 | - | SKIP | a delay makes no claim about the sensor |
| E - IGNORE duration (OT-E-03, OT-E-09, OT-E-10) | E-10h | RD PHASE | ACK rd phase = DETECT | ACK rd phase = DETECT | 60 | 45000 ms, Timeout cell | PASS | 10 to 11 s |
| E - IGNORE duration (OT-E-03, OT-E-09, OT-E-10) | E-10i | WR IGNORE-DURATION 60 | ACK wr ignore-duration 60 Sec | ACK wr ignore-duration 60 Sec | 250 | 45000 ms, Timeout cell | PASS |  |
| E - IGNORE duration (OT-E-03, OT-E-09, OT-E-10) | E-10j | delay 45000 ms |  |  | 45000 | - | SKIP | a delay makes no claim about the sensor |
| E - IGNORE duration (OT-E-03, OT-E-09, OT-E-10) | E-10k | RD PHASE | ACK rd phase = DETECT | ACK rd phase = DETECT | 50 | 45000 ms, Timeout cell | PASS |  |
| E - IGNORE duration (OT-E-03, OT-E-09, OT-E-10) | E-10l | WR ABORT | ACK wr abort | ACK wr abort | 40 | 45000 ms, Timeout cell | PASS |  |
| E - IGNORE duration (OT-E-03, OT-E-09, OT-E-10) | E-10m | delay 58500 ms |  |  | 58500 | - | SKIP | a delay makes no claim about the sensor |
| E - IGNORE duration (OT-E-03, OT-E-09, OT-E-10) | E-10n | RD PHASE | ACK rd phase = IGNORE | ACK rd phase = IGNORE | 60 | 45000 ms, Timeout cell | PASS |  |
| E - IGNORE duration (OT-E-03, OT-E-09, OT-E-10) | E-10o | delay 3000 ms |  |  | 3000 | - | SKIP | a delay makes no claim about the sensor |
| E - IGNORE duration (OT-E-03, OT-E-09, OT-E-10) | E-10p | RD PHASE | ACK rd phase = DETECT | ACK rd phase = DETECT | 50 | 45000 ms, Timeout cell | PASS | 60 to 61 s |
| E - IGNORE duration (OT-E-03, OT-E-09, OT-E-10) | E-10q | WR IGNORE-DURATION 10 | ACK wr ignore-duration 10 Sec | ACK wr ignore-duration 10 Sec | 250 | 45000 ms, Timeout cell | PASS | Restore the FACTORY value |
| E - NORMAL-mode gate and hard reset (OT-E-23) | E-23a | WR MODE TEST | <disconnect> | <disconnect> | 340 | 15000 ms, Timeout cell | PASS | The sensor answers `ACK wr mode TEST` (in the event log) and resets; the drop is the check, so it is not logged as an error |
| E - NORMAL-mode gate and hard reset (OT-E-23) | E-23b | delay 15000 ms |  |  | 15000 | - | SKIP | a delay makes no claim about the sensor |
| E - NORMAL-mode gate and hard reset (OT-E-23) | E-23c | connect 5C168B |  | linked to KAPPA_5C168B_V11.05.0000P CE:CD:99:EE:91:C1 | 10720 | 30000 ms, Timeout cell | SKIP | linked to KAPPA_5C168B_V11.05.0000P CE:CD:99:EE:91:C1 |
| E - NORMAL-mode gate and hard reset (OT-E-23) | E-23d | RD MODE | ACK rd mode = TEST | ACK rd mode = TEST | 40 | 45000 ms, Timeout cell | PASS | Added: proves the reset into TEST |
| E - NORMAL-mode gate and hard reset (OT-E-23) | E-23e | WR ABORT | NACK wr abort NOT IN NORMAL MODE | NACK wr abort NOT IN NORMAL MODE | 40 | 45000 ms, Timeout cell | PASS | 1 reply frame(s) |
| E - NORMAL-mode gate and hard reset (OT-E-23) | E-23f | WR TRIGGER | NACK wr trigger NOT IN NORMAL MODE | NACK wr trigger NOT IN NORMAL MODE | 60 | 45000 ms, Timeout cell | PASS | 1 reply frame(s) |
| E - NORMAL-mode gate and hard reset (OT-E-23) | E-23g | ROUTINE SYNC START | NACK routine sync NOT IN NORMAL MODE | NACK routine sync NOT IN NORMAL MODE | 30 | 45000 ms, Timeout cell | PASS | 1 reply frame(s) |
| E - NORMAL-mode gate and hard reset (OT-E-23) | E-23h | WR MODE NORMAL | <disconnect> | <disconnect> | 340 | 15000 ms, Timeout cell | PASS | The sensor answers `ACK wr mode NORMAL` (in the event log) and resets; the drop is the check, so it is not logged as an error |
| E - NORMAL-mode gate and hard reset (OT-E-23) | E-23i | delay 15000 ms |  |  | 15000 | - | SKIP | a delay makes no claim about the sensor |
| E - NORMAL-mode gate and hard reset (OT-E-23) | E-23j | connect 5C168B |  | linked to KAPPA_5C168B_V11.05.0000P CE:CD:99:EE:91:C1 | 14760 | 30000 ms, Timeout cell | SKIP | linked to KAPPA_5C168B_V11.05.0000P CE:CD:99:EE:91:C1 |
| E - NORMAL-mode gate and hard reset (OT-E-23) | E-23k | RD MODE | ACK rd mode = NORMAL | ACK rd mode = NORMAL | 580 | 45000 ms, Timeout cell | PASS |  |
| E - NORMAL-mode gate and hard reset (OT-E-23) | E-23l | ECURESET HARD | <disconnect> | <disconnect> | 130 | 15000 ms, Timeout cell | PASS | Reply `ACK ecureset hard` is in the session log; the drop is the check |
| E - NORMAL-mode gate and hard reset (OT-E-23) | E-23m | delay 2000 ms |  |  | 2000 | - | SKIP | a delay makes no claim about the sensor |
| E - NORMAL-mode gate and hard reset (OT-E-23) | E-23n | connect 5C168B |  | linked to KAPPA_5C168B_V11.05.0000P CE:CD:99:EE:91:C1 | 13580 | 30000 ms, Timeout cell | SKIP | linked to KAPPA_5C168B_V11.05.0000P CE:CD:99:EE:91:C1 |
| E - ROPING mode reports itself (OT-E-06) | E-06a | WR MODE ROPING | <disconnect> | <disconnect> | 1030 | 15000 ms, Timeout cell | PASS | The sensor answers `ACK wr mode ROPING` (in the event log) and resets; the drop is the check, so it is not logged as an error |
| E - ROPING mode reports itself (OT-E-06) | E-06b | delay 15000 ms |  |  | 15000 | - | SKIP | a delay makes no claim about the sensor |
| E - ROPING mode reports itself (OT-E-06) | E-06c | connect 5C168B |  | linked to KAPPA_5C168B_V11.05.0000P CE:CD:99:EE:91:C1 | 14760 | 30000 ms, Timeout cell | SKIP | linked to KAPPA_5C168B_V11.05.0000P CE:CD:99:EE:91:C1 |
| E - ROPING mode reports itself (OT-E-06) | E-06d | RD MODE | ACK rd mode = ROPING | ACK rd mode = ROPING | 30 | 45000 ms, Timeout cell | PASS | 1 reply frame(s) |
| E - ROPING mode reports itself (OT-E-06) | E-06e | RD CONFIG | ACK rd config = ROPING | ACK rd config = ROPING | 40 | 45000 ms, Timeout cell | PASS | Added: the profile was loaded |
| E - ROPING mode reports itself (OT-E-06) | E-06f | WR MODE NORMAL | <disconnect> | <disconnect> | 340 | 15000 ms, Timeout cell | PASS | The sensor answers `ACK wr mode NORMAL` (in the event log) and resets; the drop is the check, so it is not logged as an error |
| E - ROPING mode reports itself (OT-E-06) | E-06g | delay 15000 ms |  |  | 15000 | - | SKIP | a delay makes no claim about the sensor |
| E - ROPING mode reports itself (OT-E-06) | E-06h | connect 5C168B |  | linked to KAPPA_5C168B_V11.05.0000P CE:CD:99:EE:91:C1 | 14770 | 30000 ms, Timeout cell | SKIP | linked to KAPPA_5C168B_V11.05.0000P CE:CD:99:EE:91:C1 |
| E - ROPING mode reports itself (OT-E-06) | E-06i | ROUTINE CONFIG START FACTORY | ACK routine config = FACTORY | ACK routine config = FACTORY | 240 | 45000 ms, Timeout cell | PASS | Restore |
| E - Roping parameter set from BATTERY (OT-E-29) | E-29a | ROUTINE CONFIG START BATTERY | ACK routine config = BATTERY | ACK routine config = BATTERY | 240 | 45000 ms, Timeout cell | PASS |  |
| E - Roping parameter set from BATTERY (OT-E-29) | E-29b | WR FFT-ENABLE ON | ACK wr fft-enable ENABLE | ACK wr fft-enable ENABLE | 250 | 45000 ms, Timeout cell | PASS |  |
| E - Roping parameter set from BATTERY (OT-E-29) | E-29c | WR FFT-TX-PERIOD 20 | ACK wr fft-tx-period 20 Sec | ACK wr fft-tx-period 20 Sec | 240 | 45000 ms, Timeout cell | PASS | Unit `Sec`, app_cmd.c:2075-2079 |
| E - Roping parameter set from BATTERY (OT-E-29) | E-29d | WR FFT-ODR 800 | ACK wr fft-odr 800 Hz | ACK wr fft-odr 800 Hz | 6910 | 45000 ms, Timeout cell | PASS |  |
| E - Roping parameter set from BATTERY (OT-E-29) | E-29e | WR FFT-SAMPLES 512 | ACK wr fft-samples 512 Samples | ACK wr fft-samples 512 Samples | 250 | 45000 ms, Timeout cell | PASS | Unit since TX-992 |
| E - Roping parameter set from BATTERY (OT-E-29) | E-29f | WR FFT-SCALING LOWEST | ACK wr fft-scaling LOWEST | ACK wr fft-scaling LOWEST | 250 | 45000 ms, Timeout cell | PASS |  |
| E - Roping parameter set from BATTERY (OT-E-29) | E-29g | WR FFT-FIRST-BIN 5 | ACK wr fft-first-bin 5 Bins | ACK wr fft-first-bin 5 Bins | 240 | 45000 ms, Timeout cell | PASS |  |
| E - Roping parameter set from BATTERY (OT-E-29) | E-29h | WR FFT-LAST-BIN 100 | NACK INVALID COMMAND | NACK INVALID COMMAND | 40 | 45000 ms, Timeout cell | PASS | Removed by TX-1140 |
| E - Roping parameter set from BATTERY (OT-E-29) | E-29i | WR FFT-AXIS 2 | ACK wr fft-axis 2 | ACK wr fft-axis 2 | 250 | 45000 ms, Timeout cell | PASS | 1 reply frame(s) - TX-761 spelling |
| E - Roping parameter set from BATTERY (OT-E-29) | E-29j | WR SHORT-CAPTURE 1 | ACK wr short-capture 1 | ACK wr short-capture 1 | 260 | 45000 ms, Timeout cell | PASS |  |
| E - Roping parameter set from BATTERY (OT-E-29) | E-29k | WR FFT-MACHINE-OFF-COUNT 6 | ACK wr fft-machine-off-count 6 | ACK wr fft-machine-off-count 6 | 250 | 45000 ms, Timeout cell | PASS |  |
| E - Roping parameter set from BATTERY (OT-E-29) | E-29l | WR CONFIG-FRAME-ENABLE DISABLE | ACK wr config-frame-enable DISABLE | ACK wr config-frame-enable DISABLE | 270 | 45000 ms, Timeout cell | PASS |  |
| E - Roping parameter set from BATTERY (OT-E-29) | E-29m | WR LISTEN-ENABLE FALSE | ACK wr listen-enable DISABLE | ACK wr listen-enable DISABLE | 250 | 45000 ms, Timeout cell | PASS |  |
| E - Roping parameter set from BATTERY (OT-E-29) | E-29n | WR TWFA-ENABLE OFF | ACK wr twfa-enable DISABLE | ACK wr twfa-enable DISABLE | 240 | 45000 ms, Timeout cell | PASS |  |
| E - Roping parameter set from BATTERY (OT-E-29) | E-29o | WR TWFB-ENABLE OFF | ACK wr twfb-enable DISABLE | ACK wr twfb-enable DISABLE | 250 | 45000 ms, Timeout cell | PASS |  |
| E - Roping parameter set from BATTERY (OT-E-29) | E-29p | WR DETECT-COUNT 1 | ACK wr detect-count 1 Ticks | ACK wr detect-count 1 Ticks | 250 | 45000 ms, Timeout cell | PASS |  |
| E - Roping parameter set from BATTERY (OT-E-29) | E-29q | WR DETECT-PERIOD 20 | ACK wr detect-period 20 Sec/Tick | ACK wr detect-period 20 Sec/Tick | 250 | 45000 ms, Timeout cell | PASS |  |
| E - Roping parameter set from BATTERY (OT-E-29) | E-29w | delay 45000 ms |  |  | 45000 | - | SKIP | a delay makes no claim about the sensor |
| E - Roping parameter set from BATTERY (OT-E-29) | E-29r | RD CONFIG | ACK rd config = CUSTOM | ACK rd config = CUSTOM | 40 | 45000 ms, Timeout cell | PASS | BATTERY's other values stay |
| E - Roping parameter set from BATTERY (OT-E-29) | E-29s | RD FFT-AXIS | ACK rd fft-axis = Z-AXIS | ACK rd fft-axis = Z-AXIS | 40 | 45000 ms, Timeout cell | PASS |  |
| E - Roping parameter set from BATTERY (OT-E-29) | E-29t | ROUTINE CONFIG START FACTORY | ACK routine config = FACTORY | ACK routine config = FACTORY | 250 | 45000 ms, Timeout cell | PASS | Restore |
| Restore | Z-1 | ROUTINE CONFIG START FACTORY | ACK routine config = FACTORY | ACK routine config = FACTORY | 270 | 45000 ms, Timeout cell | PASS | Leave the unit in a known state |
| Restore | Z-2 | RD MODE | ACK rd mode = NORMAL | ACK rd mode = NORMAL | 40 | 45000 ms, Timeout cell | PASS |  |
| Restore | Z-3 | disconnect |  |  | - | - | SKIP | link closed |
