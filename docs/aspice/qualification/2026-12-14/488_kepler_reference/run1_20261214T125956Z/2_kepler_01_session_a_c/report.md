# BLE command and response results

| | |
|---|---|
| Result | **PASS** |
| Document | `U:\GitHub\EmbeddedTestBench_Kepler\innovateuk-sensor-V11.05.0000\software\test\bench\release_since_v10_00_0000\session_a_c.md` |
| Sensor | KAPPA_5C168B_V11.05.0000P CE:CD:99:EE:91:C1 |
| Variables | CONNECT_MS=30000, RD_TIMEOUT_MS=45000, REBOOT_MS=15000, ROUTINE_WAIT_MS=65000, RUNSPD_SHORT_MS=2000, RUNSPD_WAIT_MS=30000, SENSOR_ID=5C168B, SYNC_FAIL_MS=35000, WAKE_MS=45000, WR_TIMEOUT_MS=45000 |
| Timeouts by prefix | none |
| Steps | 337 passed, 0 failed, 0 errors, 18 skipped |

Times are from the end of the command to the start of the response, quoted to 10 ms. The timeout is the longest a step waited, and why: its Timeout cell, the longest command prefix it starts with, or the run's default. Results, first that applies: ERROR when the system returned a failure code, SKIP when nothing was expected, FAIL when the reply differs, PASS when it matches.

| Test | Step | Command | Expected | Actual | Response time (ms) | Timeout | Result | Note |
|---|---|---|---|---|---|---|---|---|
| Setup | S-1 | connect 5C168B |  | linked to KAPPA_5C168B_V11.05.0000P CE:CD:99:EE:91:C1 | 14690 | 30000 ms, Timeout cell | SKIP | linked to KAPPA_5C168B_V11.05.0000P CE:CD:99:EE:91:C1 |
| Setup | S-2 | delay 500 ms |  |  | 500 | - | SKIP | a delay makes no claim about the sensor |
| Setup | S-3 | RD VERSION | /^ACK rd version = (?P<value>V\S+)$/ | ACK rd version = V11.05.0000 | 60 | 45000 ms, Timeout cell | PASS | 1 reply frame(s) - saved VERSION = V11.05.0000 - Recorded for the sign-off |
| Setup | S-4 | RD SHA | /^ACK rd sha = (?P<value>[0-9A-F]+)$/ | ACK rd sha = 533434BB2 | 50 | 45000 ms, Timeout cell | PASS | 1 reply frame(s) - saved SHA = 533434BB2 - Recorded for the sign-off |
| Setup | S-5 | ROUTINE CONFIG START FACTORY | ACK routine config = FACTORY | ACK routine config = FACTORY | 250 | 45000 ms, Timeout cell | PASS | 1 reply frame(s) - Known start |
| A - BLE response integrity and command formats | A-01 | ROUTINE CONFIG START FACTORY | ACK routine config = FACTORY | ACK routine config = FACTORY | 240 | 45000 ms, Timeout cell | PASS | 1 reply frame(s) - Exactly one frame (TX-762) |
| A - BLE response integrity and command formats | A-02 | RD BATTERY | /^ACK rd battery = [0-9]+ mV$/ | ACK rd battery = 3284 mV | 70 | 45000 ms, Timeout cell | PASS | 1 reply frame(s) - Its own reply, not a stale one |
| A - BLE response integrity and command formats | A-04a | RD CONFIG | ACK rd config = FACTORY | ACK rd config = FACTORY | 80 | 45000 ms, Timeout cell | PASS | saved CONFIG = ACK rd config = FACTORY - Before OT-A-03, saved |
| A - BLE response integrity and command formats | A-03 | ROUTINE CONFIG START NOTAPROFILE | NACK routine config UNKNOWN PROFILE | NACK routine config UNKNOWN PROFILE | 40 | 45000 ms, Timeout cell | PASS | 1 reply frame(s) - Exactly one frame (TX-762) |
| A - BLE response integrity and command formats | A-04b | RD CONFIG | ACK rd config = FACTORY | ACK rd config = FACTORY | 40 | 45000 ms, Timeout cell | PASS | Identical to A-04a |
| A - BLE response integrity and command formats | A-05 | RD BATTERY | /^ACK rd battery = [0-9]+ mV$/ | ACK rd battery = 3262 mV | 70 | 45000 ms, Timeout cell | PASS | 1 reply frame(s) - In step after the NACK |
| A - BLE response integrity and command formats | A-06a | ROUTINE CONFIG START FACTORY | ACK routine config = FACTORY | ACK routine config = FACTORY | 260 | 45000 ms, Timeout cell | PASS |  |
| A - BLE response integrity and command formats | A-06b | ROUTINE CONFIG START | NACK routine config UNKNOWN PROFILE | NACK routine config UNKNOWN PROFILE | 40 | 45000 ms, Timeout cell | PASS | Omitted word not carried over |
| A - BLE response integrity and command formats | A-06c | RD CONFIG | ACK rd config = FACTORY | ACK rd config = FACTORY | 40 | 45000 ms, Timeout cell | PASS | NVM unchanged |
| A - BLE response integrity and command formats | A-07a | ROUTINE LIVEDATA START 3200 4096 | ACK routine livedata = STARTED | ACK routine livedata = STARTED | 40 | 45000 ms, Timeout cell | PASS | Stimulus |
| A - BLE response integrity and command formats | A-07b | delay 3000 ms |  |  | 3000 | - | SKIP | a delay makes no claim about the sensor - Let the capture finish |
| A - BLE response integrity and command formats | A-07c | ROUTINE LIVEDATA START | NACK routine livedata BAD PARAM | NACK routine livedata BAD PARAM | 50 | 45000 ms, Timeout cell | PASS | Omitted word not carried over |
| A - BLE response integrity and command formats | A-45 | RD LIVEDATA-Z | ACK rd livedata-z = 4096 Samples | ACK rd livedata-z = 4096 Samples | 60 | 45000 ms, Timeout cell | PASS | OT-A-45 (#1553): the reply; the binary sample notifications that follow are counted by hand (plan OT-A-45) |
| A - BLE response integrity and command formats | A-45w | delay 15000 ms |  |  | 15000 | - | SKIP | a delay makes no claim about the sensor - Let the binary stream finish: on 2026-10-07 it ran past the 0.5 s frame window and was read as the replies to the next three commands |
| A - BLE response integrity and command formats | A-45x | RD VERSION |  | ACK rd version = V11.05.0000 | 50 | 45000 ms, Timeout cell | SKIP | the document gives no expected response - Absorbs any notification still queued; recorded, not judged |
| A - BLE response integrity and command formats | A-45y | RD VERSION | ACK rd version = V11.05.0000 | ACK rd version = V11.05.0000 | 40 | 45000 ms, Timeout cell | PASS | 1 reply frame(s) - The link is back in step: one reply to one command |
| A - BLE response integrity and command formats | A-07d | WR ABORT | ACK wr abort | ACK wr abort | 50 | 45000 ms, Timeout cell | PASS | Added: releases the TWFA-buffer hold A-07a set (app_normal.c:4539, 5212), so A-15k and A-28 do not depend on the A-09 crash |
| A - BLE response integrity and command formats | A-08a | ROUTINE ASSIST START 60 30 | ACK routine assist = STARTED | ACK routine assist = STARTED | 60 | 45000 ms, Timeout cell | PASS | Stimulus |
| A - BLE response integrity and command formats | A-08b | ROUTINE ASSIST START | NACK routine assist BAD PARAM | NACK routine assist BAD PARAM | 390 | 45000 ms, Timeout cell | PASS | Omitted word not carried over |
| A - BLE response integrity and command formats | A-08c | delay 65000 ms |  |  | 65000 | - | SKIP | a delay makes no claim about the sensor - Let Install Assist finish before EOL |
| A - BLE response integrity and command formats | A-10a | RD RMS-ODR | /^ACK rd rms-odr = [0-9]+ Hz$/ | ACK rd rms-odr = 6400 Hz | 60 | 45000 ms, Timeout cell | PASS | saved ODR = ACK rd rms-odr = 6400 Hz - The value before, saved |
| A - BLE response integrity and command formats | A-10b | WR RMS-ODR abc | NACK wr rms-odr ABC INVALID VALUE | NACK wr rms-odr ABC INVALID VALUE | 40 | 45000 ms, Timeout cell | PASS |  |
| A - BLE response integrity and command formats | A-10c | RD RMS-ODR | ACK rd rms-odr = 6400 Hz | ACK rd rms-odr = 6400 Hz | 40 | 45000 ms, Timeout cell | PASS | Unchanged by the rejected write |
| A - BLE response integrity and command formats | A-11 | WR FFT-FIRST-BIN 65535 | ACK wr fft-first-bin 65535 Bins | ACK wr fft-first-bin 65535 Bins | 270 | 45000 ms, Timeout cell | PASS | 65535 not special-cased (plan v1.02 stimulus) |
| A - BLE response integrity and command formats | A-12a | RD ALIVE-PERIOD | ACK rd alive-period = 600 Sec | ACK rd alive-period = 600 Sec | 30 | 45000 ms, Timeout cell | PASS | saved ALIVE = ACK rd alive-period = 600 Sec - Before |
| A - BLE response integrity and command formats | A-12 | WR ALIVE-PERIOD 65535 | NACK wr alive-period 65535 OUT OF RANGE | NACK wr alive-period 65535 OUT OF RANGE | 40 | 45000 ms, Timeout cell | PASS | Range 10..900 excludes 65535 |
| A - BLE response integrity and command formats | A-12c | RD ALIVE-PERIOD | ACK rd alive-period = 600 Sec | ACK rd alive-period = 600 Sec | 40 | 45000 ms, Timeout cell | PASS | Unchanged |
| A - BLE response integrity and command formats | A-13a | WR RMS-ODR aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa | NACK wr rms-odr AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA INVALID VALUE | NACK wr rms-odr AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA INVALID VALUE | 60 | 45000 ms, Timeout cell | PASS | 99-byte line, 88 non-numeric characters: bounded NACK |
| A - BLE response integrity and command formats | A-13b | RD BATTERY | /^ACK rd battery = [0-9]+ mV$/ | ACK rd battery = 3275 mV | 90 | 45000 ms, Timeout cell | PASS | Still responsive |
| A - BLE response integrity and command formats | A-14 | WR ALIVE-PERIOD 600 | ACK wr alive-period 600 Sec | ACK wr alive-period 600 Sec | 280 | 45000 ms, Timeout cell | PASS |  |
| A - BLE response integrity and command formats | A-15a | RD BATTERY | /^ACK rd battery = [0-9]+ mV$/ | ACK rd battery = 3275 mV | 60 | 45000 ms, Timeout cell | PASS | mV |
| A - BLE response integrity and command formats | A-15b | RD TEMPERATURE | /^ACK rd temperature = -?[0-9]+ mC$/ | ACK rd temperature = 21562 mC | 90 | 45000 ms, Timeout cell | PASS | milli-degrees Celsius |
| A - BLE response integrity and command formats | A-15c | RD RUNSPD-FREQ-X | /^ACK rd runspd-freq-x = -?[0-9]+\.[0-9]{2} Hz$/ | ACK rd runspd-freq-x = 0.00 Hz | 40 | 45000 ms, Timeout cell | PASS | %.2f Hz, no padding |
| A - BLE response integrity and command formats | A-15d | RD RUNSPD-FREQ-Y | /^ACK rd runspd-freq-y = -?[0-9]+\.[0-9]{2} Hz$/ | ACK rd runspd-freq-y = 0.00 Hz | 40 | 45000 ms, Timeout cell | PASS |  |
| A - BLE response integrity and command formats | A-15e | RD RUNSPD-FREQ-Z | /^ACK rd runspd-freq-z = -?[0-9]+\.[0-9]{2} Hz$/ | ACK rd runspd-freq-z = 0.00 Hz | 40 | 45000 ms, Timeout cell | PASS |  |
| A - BLE response integrity and command formats | A-15f | RD RUNSPD-FAST | /^ACK rd runspd-fast = (ENABLED\|DISABLED)$/ | ACK rd runspd-fast = DISABLED | 40 | 45000 ms, Timeout cell | PASS |  |
| A - BLE response integrity and command formats | A-15g | RD INTERFRAME-CONST | /^ACK rd interframe-const = (ENABLED\|DISABLED)$/ | ACK rd interframe-const = ENABLED | 40 | 45000 ms, Timeout cell | PASS | app_param.c:1260 |
| A - BLE response integrity and command formats | A-15h | RD DETECT-PARAM | ACK rd detect-param = 20 Waves | ACK rd detect-param = 20 Waves | 40 | 45000 ms, Timeout cell | PASS | FACTORY value |
| A - BLE response integrity and command formats | A-15i | RD DETECT-VELRSS | ACK rd detect-velrss = 20 0.1 mm/s | ACK rd detect-velrss = 20 0.1 mm/s | 30 | 45000 ms, Timeout cell | PASS | FACTORY value |
| A - BLE response integrity and command formats | A-15i2 | RD DETECT-METHOD | ACK rd detect-method = ACCWAVE | ACK rd detect-method = ACCWAVE | 60 | 45000 ms, Timeout cell | PASS | FACTORY (api_param_cfg.h:1011) |
| A - BLE response integrity and command formats | A-15j0 | WR DETECT-METHOD PK2PK | ACK wr detect-method PK2PK | ACK wr detect-method PK2PK | 270 | 45000 ms, Timeout cell | PASS |  |
| A - BLE response integrity and command formats | A-15j | RD DETECT-METHOD | ACK rd detect-method = PK2PK | ACK rd detect-method = PK2PK | 30 | 45000 ms, Timeout cell | PASS |  |
| A - BLE response integrity and command formats | A-15j1 | WR DETECT-METHOD ACCWAVE | ACK wr detect-method ACCWAVE | ACK wr detect-method ACCWAVE | 270 | 45000 ms, Timeout cell | PASS | Restore |
| A - BLE response integrity and command formats | A-15k | RD LIVEDATA-X | ACK rd livedata-x = 0 Samples | ACK rd livedata-x = 0 Samples | 40 | 45000 ms, Timeout cell | PASS | No trailing space. A-07d's WR ABORT released the A-07 capture, and since TX-906 only a held LiveData capture is counted (`APP_Normal_LiveDataReadStart`), so 0 samples and no binary notifications; `tx_906_livedata_read_fetch` reads a held capture (TX-1249) |
| A - BLE response integrity and command formats | A-15k2 | delay 15000 ms |  |  | 15000 | - | SKIP | a delay makes no claim about the sensor - Let the binary stream finish |
| A - BLE response integrity and command formats | A-15k3 | RD VERSION |  | ACK rd version = V11.05.0000 | 40 | 45000 ms, Timeout cell | SKIP | the document gives no expected response - Absorbs any notification still queued; recorded, not judged |
| A - BLE response integrity and command formats | A-15k4 | RD VERSION | ACK rd version = V11.05.0000 | ACK rd version = V11.05.0000 | 40 | 45000 ms, Timeout cell | PASS | 1 reply frame(s) - The link is back in step |
| A - BLE response integrity and command formats | A-16a | WR PREAMBLE-LENGTH 32 | ACK wr preamble-length 32 Pairs | ACK wr preamble-length 32 Pairs | 240 | 45000 ms, Timeout cell | PASS |  |
| A - BLE response integrity and command formats | A-16b | WR PREAMBLE-LENGTH 1023 | ACK wr preamble-length 1023 Pairs | ACK wr preamble-length 1023 Pairs | 250 | 45000 ms, Timeout cell | PASS |  |
| A - BLE response integrity and command formats | A-16c | WR PREAMBLE-LENGTH 31 | NACK wr preamble-length 31 OUT OF RANGE | NACK wr preamble-length 31 OUT OF RANGE | 30 | 45000 ms, Timeout cell | PASS |  |
| A - BLE response integrity and command formats | A-16d | WR PREAMBLE-LENGTH 1024 | NACK wr preamble-length 1024 OUT OF RANGE | NACK wr preamble-length 1024 OUT OF RANGE | 60 | 45000 ms, Timeout cell | PASS |  |
| A - BLE response integrity and command formats | A-16e | RD PREAMBLE-LENGTH | ACK rd preamble-length = 1023 Pairs | ACK rd preamble-length = 1023 Pairs | 90 | 45000 ms, Timeout cell | PASS | Stored value unchanged |
| A - BLE response integrity and command formats | A-16f | WR FRAMES-PER-PACKET 1 | ACK wr frames-per-packet 1 Frames | ACK wr frames-per-packet 1 Frames | 250 | 45000 ms, Timeout cell | PASS |  |
| A - BLE response integrity and command formats | A-16f2 | WR FRAMES-PER-PACKET 2 | ACK wr frames-per-packet 2 Frames | ACK wr frames-per-packet 2 Frames | 270 | 45000 ms, Timeout cell | PASS | Added: the plan writes 1..5 |
| A - BLE response integrity and command formats | A-16f3 | WR FRAMES-PER-PACKET 3 | ACK wr frames-per-packet 3 Frames | ACK wr frames-per-packet 3 Frames | 250 | 45000 ms, Timeout cell | PASS | Added |
| A - BLE response integrity and command formats | A-16f4 | WR FRAMES-PER-PACKET 4 | ACK wr frames-per-packet 4 Frames | ACK wr frames-per-packet 4 Frames | 240 | 45000 ms, Timeout cell | PASS | Added |
| A - BLE response integrity and command formats | A-16g | WR FRAMES-PER-PACKET 5 | ACK wr frames-per-packet 5 Frames | ACK wr frames-per-packet 5 Frames | 250 | 45000 ms, Timeout cell | PASS |  |
| A - BLE response integrity and command formats | A-16h | WR FRAMES-PER-PACKET 0 | NACK wr frames-per-packet 0 OUT OF RANGE | NACK wr frames-per-packet 0 OUT OF RANGE | 60 | 45000 ms, Timeout cell | PASS |  |
| A - BLE response integrity and command formats | A-16i | WR FRAMES-PER-PACKET 6 | NACK wr frames-per-packet 6 OUT OF RANGE | NACK wr frames-per-packet 6 OUT OF RANGE | 60 | 45000 ms, Timeout cell | PASS |  |
| A - BLE response integrity and command formats | A-16j | RD FRAMES-PER-PACKET | ACK rd frames-per-packet = 5 Frames | ACK rd frames-per-packet = 5 Frames | 60 | 45000 ms, Timeout cell | PASS | Stored value unchanged |
| A - BLE response integrity and command formats | A-16k | WR IGNORE-DURATION 1 | ACK wr ignore-duration 1 Sec | ACK wr ignore-duration 1 Sec | 270 | 45000 ms, Timeout cell | PASS |  |
| A - BLE response integrity and command formats | A-16l | WR IGNORE-DURATION 300 | ACK wr ignore-duration 300 Sec | ACK wr ignore-duration 300 Sec | 270 | 45000 ms, Timeout cell | PASS |  |
| A - BLE response integrity and command formats | A-16w | delay 45000 ms |  |  | 45000 | - | SKIP | a delay makes no claim about the sensor - The sensor stalled ~10 s after this write in two TX-1043 runs |
| A - BLE response integrity and command formats | A-16m | WR IGNORE-DURATION 0 | NACK wr ignore-duration 0 OUT OF RANGE | NACK wr ignore-duration 0 OUT OF RANGE | 40 | 45000 ms, Timeout cell | PASS |  |
| A - BLE response integrity and command formats | A-16n | WR IGNORE-DURATION 301 | NACK wr ignore-duration 301 OUT OF RANGE | NACK wr ignore-duration 301 OUT OF RANGE | 30 | 45000 ms, Timeout cell | PASS |  |
| A - BLE response integrity and command formats | A-16o | RD IGNORE-DURATION | ACK rd ignore-duration = 300 Sec | ACK rd ignore-duration = 300 Sec | 60 | 45000 ms, Timeout cell | PASS | Stored value unchanged |
| A - BLE response integrity and command formats | A-43a | Routine Config Start Factory | ACK routine config = FACTORY | ACK routine config = FACTORY | 270 | 45000 ms, Timeout cell | PASS | 1 reply frame(s) - Mixed case matched (strcasecmp); words from the table, lower case |
| A - BLE response integrity and command formats | A-43b | wR aLIVE-pERIOD 600 | ACK wr alive-period 600 Sec | ACK wr alive-period 600 Sec | 260 | 45000 ms, Timeout cell | PASS | 1 reply frame(s) - FACTORY value, so RD CONFIG stays FACTORY |
| A - BLE response integrity and command formats | A-43w | delay 45000 ms |  |  | 45000 | - | SKIP | a delay makes no claim about the sensor - The sensor can stall after a parameter write |
| A - BLE response integrity and command formats | A-43c | rD aLIVE-pERIOD | ACK rd alive-period = 600 Sec | ACK rd alive-period = 600 Sec | 40 | 45000 ms, Timeout cell | PASS | 1 reply frame(s) - Unit as written, one space |
| A - BLE response integrity and command formats | A-43d | Wr Preamble-Length 31 | NACK wr preamble-length 31 OUT OF RANGE | NACK wr preamble-length 31 OUT OF RANGE | 40 | 45000 ms, Timeout cell | PASS | 1 reply frame(s) - TX-991: names the parameter |
| A - BLE response integrity and command formats | A-43e | Wr Rms-Odr Abc | NACK wr rms-odr ABC INVALID VALUE | NACK wr rms-odr ABC INVALID VALUE | 30 | 45000 ms, Timeout cell | PASS | 1 reply frame(s) - Value upper case |
| A - BLE response integrity and command formats | A-43f | Rd Bogus | NACK INVALID COMMAND | NACK INVALID COMMAND | 40 | 45000 ms, Timeout cell | PASS | 1 reply frame(s) - Unknown command |
| A - BLE response integrity and command formats | A-43g | rOUTINE sTOP aLL | /^(NACK routine stop NO ROUTINE STARTED\|ACK routine stop = ALL STOPPED)$/ | NACK routine stop NO ROUTINE STARTED | 30 | 45000 ms, Timeout cell | PASS | 1 reply frame(s) - Either reply is in the case rule; which one depends on whether a routine is still running |
| A - BLE response integrity and command formats | A-43h | RD CONFIG | ACK rd config = FACTORY | ACK rd config = FACTORY | 50 | 45000 ms, Timeout cell | PASS | The refused writes changed nothing |
| A - BLE response integrity and command formats | A-17a | WR PERMUTE-METHOD POLY | ACK wr permute-method POLY | ACK wr permute-method POLY | 250 | 45000 ms, Timeout cell | PASS | 1 reply frame(s) |
| A - BLE response integrity and command formats | A-17b | RD PERMUTE-METHOD | ACK rd permute-method = POLY | ACK rd permute-method = POLY | 40 | 45000 ms, Timeout cell | PASS | 1 reply frame(s) |
| A - BLE response integrity and command formats | A-17c | WR PERMUTE-METHOD DISTANCE | ACK wr permute-method DISTANCE | ACK wr permute-method DISTANCE | 250 | 45000 ms, Timeout cell | PASS | 1 reply frame(s) |
| A - BLE response integrity and command formats | A-17d | RD PERMUTE-METHOD | ACK rd permute-method = DISTANCE | ACK rd permute-method = DISTANCE | 50 | 45000 ms, Timeout cell | PASS | 1 reply frame(s) |
| A - BLE response integrity and command formats | A-17e | WR PERMUTE-METHOD NONE | ACK wr permute-method NONE | ACK wr permute-method NONE | 250 | 45000 ms, Timeout cell | PASS | 1 reply frame(s) |
| A - BLE response integrity and command formats | A-17f | RD PERMUTE-METHOD | ACK rd permute-method = NONE | ACK rd permute-method = NONE | 40 | 45000 ms, Timeout cell | PASS | 1 reply frame(s) |
| A - BLE response integrity and command formats | A-18a | WR SYNC-ENABLE ON | ACK wr sync-enable ENABLE | ACK wr sync-enable ENABLE | 250 | 45000 ms, Timeout cell | PASS | State word, not the alias typed |
| A - BLE response integrity and command formats | A-18b | WR SYNC-ENABLE OFF | ACK wr sync-enable DISABLE | ACK wr sync-enable DISABLE | 240 | 45000 ms, Timeout cell | PASS |  |
| A - BLE response integrity and command formats | A-19a | RD ALIVE-PERIOD | ACK rd alive-period = 600 Sec | ACK rd alive-period = 600 Sec | 60 | 45000 ms, Timeout cell | PASS | saved ALIVE19 = ACK rd alive-period = 600 Sec |
| A - BLE response integrity and command formats | A-19b | WR ALIVE-PERIOD | NACK wr alive-period INVALID VALUE | NACK wr alive-period INVALID VALUE | 40 | 45000 ms, Timeout cell | PASS | One space: the empty value is left out |
| A - BLE response integrity and command formats | A-19c | RD ALIVE-PERIOD | ACK rd alive-period = 600 Sec | ACK rd alive-period = 600 Sec | 40 | 45000 ms, Timeout cell | PASS | Unchanged |
| A - BLE response integrity and command formats | A-20a | WR TWFA-SAMPLES 1024 | ACK wr twfa-samples 1024 Samples | ACK wr twfa-samples 1024 Samples | 240 | 45000 ms, Timeout cell | PASS | Unit since TX-992 |
| A - BLE response integrity and command formats | A-20b | WR TWFA-SAMPLES 1000 | NACK wr twfa-samples 1000 INVALID VALUE | NACK wr twfa-samples 1000 INVALID VALUE | 40 | 45000 ms, Timeout cell | PASS | Not a power of two |
| A - BLE response integrity and command formats | A-20c | WR TWFA-SAMPLES 32768 | NACK wr twfa-samples 32768 OUT OF RANGE | NACK wr twfa-samples 32768 OUT OF RANGE | 70 | 45000 ms, Timeout cell | PASS | Above the range (TX-1024) |
| A - BLE response integrity and command formats | A-20d | WR TWFB-SAMPLES 512 | NACK wr twfb-samples 512 OUT OF RANGE | NACK wr twfb-samples 512 OUT OF RANGE | 60 | 45000 ms, Timeout cell | PASS | TWFB 1024..8192 |
| A - BLE response integrity and command formats | A-21a | WR TWFA-SCALING 0 | ACK wr twfa-scaling AUTO | ACK wr twfa-scaling AUTO | 270 | 45000 ms, Timeout cell | PASS |  |
| A - BLE response integrity and command formats | A-21b | WR TWFA-SCALING 1 | ACK wr twfa-scaling LOWEST | ACK wr twfa-scaling LOWEST | 240 | 45000 ms, Timeout cell | PASS |  |
| A - BLE response integrity and command formats | A-21c | WR TWFA-SCALING 2 | ACK wr twfa-scaling LOW | ACK wr twfa-scaling LOW | 250 | 45000 ms, Timeout cell | PASS |  |
| A - BLE response integrity and command formats | A-21d | RD TWFA-SCALING | ACK rd twfa-scaling = LOW (16 g) | ACK rd twfa-scaling = LOW (16 g) | 60 | 45000 ms, Timeout cell | PASS |  |
| A - BLE response integrity and command formats | A-21e | WR TWFA-SCALING 3 | ACK wr twfa-scaling MEDIUM | ACK wr twfa-scaling MEDIUM | 250 | 45000 ms, Timeout cell | PASS |  |
| A - BLE response integrity and command formats | A-21f | WR TWFA-SCALING 4 | ACK wr twfa-scaling HIGHEST | ACK wr twfa-scaling HIGHEST | 270 | 45000 ms, Timeout cell | PASS |  |
| A - BLE response integrity and command formats | A-21g | WR TWFA-SCALING AUTO | ACK wr twfa-scaling AUTO | ACK wr twfa-scaling AUTO | 240 | 45000 ms, Timeout cell | PASS |  |
| A - BLE response integrity and command formats | A-21h | WR TWFA-SCALING 5 | NACK wr twfa-scaling 5 OUT OF RANGE | NACK wr twfa-scaling 5 OUT OF RANGE | 40 | 45000 ms, Timeout cell | PASS |  |
| A - BLE response integrity and command formats | A-21i | WR TWFA-SCALING FOO | NACK wr twfa-scaling FOO INVALID VALUE | NACK wr twfa-scaling FOO INVALID VALUE | 30 | 45000 ms, Timeout cell | PASS |  |
| A - BLE response integrity and command formats | A-21j | WR TWFB-SCALING 0 | ACK wr twfb-scaling AUTO | ACK wr twfb-scaling AUTO | 270 | 45000 ms, Timeout cell | PASS |  |
| A - BLE response integrity and command formats | A-21k | WR TWFB-SCALING 1 | ACK wr twfb-scaling LOWEST | ACK wr twfb-scaling LOWEST | 250 | 45000 ms, Timeout cell | PASS |  |
| A - BLE response integrity and command formats | A-21l | WR TWFB-SCALING 2 | ACK wr twfb-scaling LOW | ACK wr twfb-scaling LOW | 270 | 45000 ms, Timeout cell | PASS |  |
| A - BLE response integrity and command formats | A-21m | RD TWFB-SCALING | ACK rd twfb-scaling = LOW (16 g) | ACK rd twfb-scaling = LOW (16 g) | 40 | 45000 ms, Timeout cell | PASS |  |
| A - BLE response integrity and command formats | A-21n | WR TWFB-SCALING 3 | ACK wr twfb-scaling MEDIUM | ACK wr twfb-scaling MEDIUM | 240 | 45000 ms, Timeout cell | PASS |  |
| A - BLE response integrity and command formats | A-21o | WR TWFB-SCALING 4 | ACK wr twfb-scaling HIGHEST | ACK wr twfb-scaling HIGHEST | 250 | 45000 ms, Timeout cell | PASS |  |
| A - BLE response integrity and command formats | A-21p | WR TWFB-SCALING AUTO | ACK wr twfb-scaling AUTO | ACK wr twfb-scaling AUTO | 270 | 45000 ms, Timeout cell | PASS |  |
| A - BLE response integrity and command formats | A-21q | WR TWFB-SCALING 5 | NACK wr twfb-scaling 5 OUT OF RANGE | NACK wr twfb-scaling 5 OUT OF RANGE | 60 | 45000 ms, Timeout cell | PASS |  |
| A - BLE response integrity and command formats | A-21r | WR TWFB-SCALING FOO | NACK wr twfb-scaling FOO INVALID VALUE | NACK wr twfb-scaling FOO INVALID VALUE | 60 | 45000 ms, Timeout cell | PASS |  |
| A - BLE response integrity and command formats | A-22a | WR SHORT-CAPTURE 1 | ACK wr short-capture 1 | ACK wr short-capture 1 | 250 | 45000 ms, Timeout cell | PASS |  |
| A - BLE response integrity and command formats | A-22b | WR SHORT-CAPTURE 2 | NACK wr short-capture 2 OUT OF RANGE | NACK wr short-capture 2 OUT OF RANGE | 60 | 45000 ms, Timeout cell | PASS |  |
| A - BLE response integrity and command formats | A-22c | WR FFT-MACHINE-OFF-COUNT 255 | ACK wr fft-machine-off-count 255 | ACK wr fft-machine-off-count 255 | 270 | 45000 ms, Timeout cell | PASS |  |
| A - BLE response integrity and command formats | A-22d | WR FFT-MACHINE-OFF-COUNT 256 | NACK wr fft-machine-off-count 256 OUT OF RANGE | NACK wr fft-machine-off-count 256 OUT OF RANGE | 60 | 45000 ms, Timeout cell | PASS |  |
| A - BLE response integrity and command formats | A-23a | ROUTINE RUNSPD START | ACK routine runspd = STARTED | ACK routine runspd = STARTED | 60 | 45000 ms, Timeout cell | PASS |  |
| A - BLE response integrity and command formats | A-23b | delay 2000 ms |  |  | 2000 | - | SKIP | a delay makes no claim about the sensor - About 2 s (TX-940: 1 s connected wakeup) |
| A - BLE response integrity and command formats | A-23c | ROUTINE RUNSPD RESULTS | ACK routine runspd = COMPLETE | ACK routine runspd = COMPLETE | 2760 | 45000 ms, Timeout cell | PASS |  |
| A - BLE response integrity and command formats | A-24a | WR FRAMES-PER-PACKET 4 | ACK wr frames-per-packet 4 Frames | ACK wr frames-per-packet 4 Frames | 270 | 45000 ms, Timeout cell | PASS |  |
| A - BLE response integrity and command formats | A-24b | RD FRAMES-PER-PACKET | ACK rd frames-per-packet = 4 Frames | ACK rd frames-per-packet = 4 Frames | 40 | 45000 ms, Timeout cell | PASS |  |
| A - BLE response integrity and command formats | A-24c | WR PREAMBLE-LENGTH 64 | ACK wr preamble-length 64 Pairs | ACK wr preamble-length 64 Pairs | 250 | 45000 ms, Timeout cell | PASS |  |
| A - BLE response integrity and command formats | A-24d | RD PREAMBLE-LENGTH | ACK rd preamble-length = 64 Pairs | ACK rd preamble-length = 64 Pairs | 60 | 45000 ms, Timeout cell | PASS |  |
| A - BLE response integrity and command formats | A-24e | WR IGNORE-DURATION 30 | ACK wr ignore-duration 30 Sec | ACK wr ignore-duration 30 Sec | 250 | 45000 ms, Timeout cell | PASS |  |
| A - BLE response integrity and command formats | A-24w | delay 45000 ms |  |  | 45000 | - | SKIP | a delay makes no claim about the sensor - As A-16w: the stall followed an IGNORE-DURATION write |
| A - BLE response integrity and command formats | A-24f | RD IGNORE-DURATION | ACK rd ignore-duration = 30 Sec | ACK rd ignore-duration = 30 Sec | 50 | 45000 ms, Timeout cell | PASS |  |
| A - BLE response integrity and command formats | A-25 | RD PN-VIB2 | ACK rd pn-vib2 = VIB2 NOT AVAILABLE | ACK rd pn-vib2 = VIB2 NOT AVAILABLE | 60 | 45000 ms, Timeout cell | PASS | V4X |
| A - BLE response integrity and command formats | A-27a | RD LISTEN-ENABLE | ACK rd listen-enable = DISABLED | ACK rd listen-enable = DISABLED | 40 | 45000 ms, Timeout cell | PASS | 1 reply frame(s) |
| A - BLE response integrity and command formats | A-27b | WR LISTEN-ENABLE TRUE | ACK wr listen-enable ENABLE | ACK wr listen-enable ENABLE | 250 | 45000 ms, Timeout cell | PASS | 1 reply frame(s) |
| A - BLE response integrity and command formats | A-27c | RD LISTEN-ENABLE | ACK rd listen-enable = ENABLED | ACK rd listen-enable = ENABLED | 30 | 45000 ms, Timeout cell | PASS | 1 reply frame(s) |
| A - BLE response integrity and command formats | A-27d | WR LISTEN-ENABLE FALSE | ACK wr listen-enable DISABLE | ACK wr listen-enable DISABLE | 250 | 45000 ms, Timeout cell | PASS | 1 reply frame(s) |
| A - BLE response integrity and command formats | A-27e | RD LISTEN-ENABLE | ACK rd listen-enable = DISABLED | ACK rd listen-enable = DISABLED | 50 | 45000 ms, Timeout cell | PASS | 1 reply frame(s) |
| A - BLE response integrity and command formats | A-28a | WR SYNC-ENABLE TRUE | ACK wr sync-enable ENABLE | ACK wr sync-enable ENABLE | 250 | 45000 ms, Timeout cell | PASS |  |
| A - BLE response integrity and command formats | A-28b | RD SYNC-ENABLE | ACK rd sync-enable = ENABLED (LISTEN-ENABLE IS DISABLED) | ACK rd sync-enable = ENABLED (LISTEN-ENABLE IS DISABLED) | 60 | 45000 ms, Timeout cell | PASS |  |
| A - BLE response integrity and command formats | A-28c | ROUTINE SYNC START | NACK routine sync LISTEN-ENABLE IS FALSE | NACK routine sync LISTEN-ENABLE IS FALSE | 90 | 45000 ms, Timeout cell | PASS | LIVEDATA ACTIVE instead means the A-07 hold was not released |
| A - BLE response integrity and command formats | A-28d | WR SYNC-ENABLE FALSE | ACK wr sync-enable DISABLE | ACK wr sync-enable DISABLE | 250 | 45000 ms, Timeout cell | PASS |  |
| A - BLE response integrity and command formats | A-29a | WR FFT-AXIS 1 | ACK wr fft-axis 1 | ACK wr fft-axis 1 | 250 | 45000 ms, Timeout cell | PASS | TX-761 |
| A - BLE response integrity and command formats | A-29b | RD FFT-AXIS | ACK rd fft-axis = Y-AXIS | ACK rd fft-axis = Y-AXIS | 30 | 45000 ms, Timeout cell | PASS |  |
| A - BLE response integrity and command formats | A-29c | WR FFT-AXIS 2 | ACK wr fft-axis 2 | ACK wr fft-axis 2 | 270 | 45000 ms, Timeout cell | PASS |  |
| A - BLE response integrity and command formats | A-29d | RD FFT-AXIS | ACK rd fft-axis = Z-AXIS | ACK rd fft-axis = Z-AXIS | 30 | 45000 ms, Timeout cell | PASS |  |
| A - BLE response integrity and command formats | A-29e | WR FFT-AXIS 0 | ACK wr fft-axis 0 | ACK wr fft-axis 0 | 250 | 45000 ms, Timeout cell | PASS |  |
| A - BLE response integrity and command formats | A-29f | RD FFT-AXIS | ACK rd fft-axis = X-AXIS | ACK rd fft-axis = X-AXIS | 40 | 45000 ms, Timeout cell | PASS |  |
| A - BLE response integrity and command formats | A-29g | WR FFT-AXIS 3 | NACK wr fft-axis 3 OUT OF RANGE | NACK wr fft-axis 3 OUT OF RANGE | 40 | 45000 ms, Timeout cell | PASS |  |
| A - BLE response integrity and command formats | A-29h | RD FFT-AXIS | ACK rd fft-axis = X-AXIS | ACK rd fft-axis = X-AXIS | 40 | 45000 ms, Timeout cell | PASS |  |
| A - BLE response integrity and command formats | A-29i | WR FFT_AXIS 2 | NACK INVALID COMMAND | NACK INVALID COMMAND | 40 | 45000 ms, Timeout cell | PASS | Underscore row removed |
| A - BLE response integrity and command formats | A-29j | RD FFT-AXIS | ACK rd fft-axis = X-AXIS | ACK rd fft-axis = X-AXIS | 40 | 45000 ms, Timeout cell | PASS |  |
| A - BLE response integrity and command formats | A-30a | RD BATTERY-PERCENTAGE | NACK INVALID COMMAND | NACK INVALID COMMAND | 30 | 45000 ms, Timeout cell | PASS | 1 reply frame(s) - Retired |
| A - BLE response integrity and command formats | A-30b | RD BP-TIME | NACK INVALID COMMAND | NACK INVALID COMMAND | 50 | 45000 ms, Timeout cell | PASS | 1 reply frame(s) - Retired |
| A - BLE response integrity and command formats | A-30c | WR BP-TIME 50 | NACK INVALID COMMAND | NACK INVALID COMMAND | 50 | 45000 ms, Timeout cell | PASS | 1 reply frame(s) - Retired |
| A - BLE response integrity and command formats | A-30d | WR SYNC | NACK INVALID COMMAND | NACK INVALID COMMAND | 40 | 45000 ms, Timeout cell | PASS | 1 reply frame(s) - Now ROUTINE SYNC START |
| A - BLE response integrity and command formats | A-30e | RD SYNC | NACK INVALID COMMAND | NACK INVALID COMMAND | 40 | 45000 ms, Timeout cell | PASS | 1 reply frame(s) - Now ROUTINE SYNC RESULTS |
| A - BLE response integrity and command formats | A-30f | WR TEST-RUN | NACK INVALID COMMAND | NACK INVALID COMMAND | 50 | 45000 ms, Timeout cell | PASS | 1 reply frame(s) - Now ROUTINE SELFTEST START |
| A - BLE response integrity and command formats | A-30g | RD TEST-RESULT | NACK INVALID COMMAND | NACK INVALID COMMAND | 60 | 45000 ms, Timeout cell | PASS | 1 reply frame(s) - Now ROUTINE SELFTEST RESULTS |
| A - BLE response integrity and command formats | A-30h | WR MODE TEMPUS | NACK INVALID COMMAND | NACK INVALID COMMAND | 40 | 45000 ms, Timeout cell | PASS | 1 reply frame(s) - Removed before V11 |
| A - BLE response integrity and command formats | A-30i | RD BATTERY-LOADED | /^ACK rd battery-loaded = [0-9]+ mV$/ | ACK rd battery-loaded = 3050 mV | 110 | 45000 ms, Timeout cell | PASS |  |
| A - BLE response integrity and command formats | A-30j | RD BATTERY-TIME | ACK rd battery-time = 50 mSec | ACK rd battery-time = 50 mSec | 60 | 45000 ms, Timeout cell | PASS | FACTORY 50 |
| A - BLE response integrity and command formats | A-31a | RD BATTERY | /^ACK rd battery = (?P<value>[0-9]+) mV$/ | ACK rd battery = 3262 mV | 70 | 45000 ms, Timeout cell | PASS | saved BATT = 3262 - Record; m <= n is checked in YAML |
| A - BLE response integrity and command formats | A-31b | RD BATTERY-LOADED | /^ACK rd battery-loaded = (?P<value>[0-9]+) mV$/ | ACK rd battery-loaded = 3046 mV | 100 | 45000 ms, Timeout cell | PASS | saved BATT_LOADED = 3046 - Record |
| A - BLE response integrity and command formats | A-31c | WR BATTERY-TIME 0 | ACK wr battery-time 0 mSec | ACK wr battery-time 0 mSec | 240 | 45000 ms, Timeout cell | PASS |  |
| A - BLE response integrity and command formats | A-31d | WR BATTERY-TIME 1000 | ACK wr battery-time 1000 mSec | ACK wr battery-time 1000 mSec | 250 | 45000 ms, Timeout cell | PASS |  |
| A - BLE response integrity and command formats | A-31e | WR BATTERY-TIME 1001 | NACK wr battery-time 1001 OUT OF RANGE | NACK wr battery-time 1001 OUT OF RANGE | 60 | 45000 ms, Timeout cell | PASS |  |
| A - BLE response integrity and command formats | A-31e2 | WR BATTERY-TIME abc | NACK wr battery-time ABC INVALID VALUE | NACK wr battery-time ABC INVALID VALUE | 40 | 45000 ms, Timeout cell | PASS | V10-A-07, merged into OT-A-31 |
| A - BLE response integrity and command formats | A-31f | RD BATTERY-TIME | ACK rd battery-time = 1000 mSec | ACK rd battery-time = 1000 mSec | 40 | 45000 ms, Timeout cell | PASS |  |
| A - BLE response integrity and command formats | A-31g | WR BATTERY-TIME 50 | ACK wr battery-time 50 mSec | ACK wr battery-time 50 mSec | 250 | 45000 ms, Timeout cell | PASS | Restore |
| A - BLE response integrity and command formats | A-32a | ROUTINE CONFIG START FACTORY | ACK routine config = FACTORY | ACK routine config = FACTORY | 250 | 45000 ms, Timeout cell | PASS | Earlier rows changed PERMUTE-METHOD, SHORT-CAPTURE, FFT-MACHINE-OFF-COUNT |
| A - BLE response integrity and command formats | A-32b | RD ALIVE-PERIOD | ACK rd alive-period = 600 Sec | ACK rd alive-period = 600 Sec | 40 | 45000 ms, Timeout cell | PASS | 1 reply frame(s) |
| A - BLE response integrity and command formats | A-32c | RD FFT-ENABLE | ACK rd fft-enable = DISABLED | ACK rd fft-enable = DISABLED | 40 | 45000 ms, Timeout cell | PASS | 1 reply frame(s) |
| A - BLE response integrity and command formats | A-32d | RD FFT-AXIS | ACK rd fft-axis = X-AXIS | ACK rd fft-axis = X-AXIS | 40 | 45000 ms, Timeout cell | PASS | 1 reply frame(s) |
| A - BLE response integrity and command formats | A-32e | RD FFT-FIRST-BIN | ACK rd fft-first-bin = 0 Bins | ACK rd fft-first-bin = 0 Bins | 30 | 45000 ms, Timeout cell | PASS | 1 reply frame(s) |
| A - BLE response integrity and command formats | A-32f | RD FFT-LAST-BIN | NACK INVALID COMMAND | NACK INVALID COMMAND | 30 | 45000 ms, Timeout cell | PASS | 1 reply frame(s) - Removed by TX-1140 |
| A - BLE response integrity and command formats | A-32g | RD FFT-TX-PERIOD | ACK rd fft-tx-period = 20 Sec | ACK rd fft-tx-period = 20 Sec | 50 | 45000 ms, Timeout cell | PASS | 1 reply frame(s) |
| A - BLE response integrity and command formats | A-32h | RD FFT-ODR | ACK rd fft-odr = 512 Hz | ACK rd fft-odr = 512 Hz | 50 | 45000 ms, Timeout cell | PASS | 1 reply frame(s) |
| A - BLE response integrity and command formats | A-32i | RD FFT-COMPRESS | NACK INVALID COMMAND | NACK INVALID COMMAND | 40 | 45000 ms, Timeout cell | PASS | 1 reply frame(s) - Removed by TX-1049 |
| A - BLE response integrity and command formats | A-32j | RD FFT-SAMPLES | ACK rd fft-samples = 512 Samples | ACK rd fft-samples = 512 Samples | 40 | 45000 ms, Timeout cell | PASS | 1 reply frame(s) |
| A - BLE response integrity and command formats | A-32k | RD FFT-SCALING | ACK rd fft-scaling = AUTO | ACK rd fft-scaling = AUTO | 40 | 45000 ms, Timeout cell | PASS | 1 reply frame(s) |
| A - BLE response integrity and command formats | A-32l | RD CONFIG-FRAME-ENABLE | ACK rd config-frame-enable = ENABLED | ACK rd config-frame-enable = ENABLED | 40 | 45000 ms, Timeout cell | PASS | 1 reply frame(s) |
| A - BLE response integrity and command formats | A-32m | RD SYNC-ENABLE | ACK rd sync-enable = DISABLED | ACK rd sync-enable = DISABLED | 40 | 45000 ms, Timeout cell | PASS | 1 reply frame(s) |
| A - BLE response integrity and command formats | A-32n | RD SYNC-RETRY | ACK rd sync-retry = 3 Times | ACK rd sync-retry = 3 Times | 40 | 45000 ms, Timeout cell | PASS | 1 reply frame(s) |
| A - BLE response integrity and command formats | A-32o | RD SYNC-WAIT | ACK rd sync-wait = 100 mSec | ACK rd sync-wait = 100 mSec | 40 | 45000 ms, Timeout cell | PASS | 1 reply frame(s) - mSec since TX-965 (was 10 in 10 mSec units) |
| A - BLE response integrity and command formats | A-32p | RD DC-OFFSET-ENABLE | ACK rd dc-offset-enable = ENABLED | ACK rd dc-offset-enable = ENABLED | 40 | 45000 ms, Timeout cell | PASS | 1 reply frame(s) |
| A - BLE response integrity and command formats | A-32q | RD SHORT-CAPTURE | ACK rd short-capture = 0 | ACK rd short-capture = 0 | 40 | 45000 ms, Timeout cell | PASS | 1 reply frame(s) |
| A - BLE response integrity and command formats | A-32r | RD FFT-MACHINE-OFF-COUNT | ACK rd fft-machine-off-count = 0 | ACK rd fft-machine-off-count = 0 | 40 | 45000 ms, Timeout cell | PASS | 1 reply frame(s) |
| A - BLE response integrity and command formats | A-32s | RD PERMUTE-METHOD | ACK rd permute-method = DISTANCE | ACK rd permute-method = DISTANCE | 40 | 45000 ms, Timeout cell | PASS | 1 reply frame(s) |
| A - BLE response integrity and command formats | A-32t | RD ACC | ACK rd acc = KX134 | ACK rd acc = KX134 | 40 | 45000 ms, Timeout cell | PASS | 1 reply frame(s) |
| A - BLE response integrity and command formats | A-32u | RD PCB | ACK rd pcb = V4X | ACK rd pcb = V4X | 40 | 45000 ms, Timeout cell | PASS | 1 reply frame(s) |
| A - BLE response integrity and command formats | A-32v | RD ASSEMBLY | ACK rd assembly = VE00-PP01-PCB4X | ACK rd assembly = VE00-PP01-PCB4X | 30 | 45000 ms, Timeout cell | PASS | 1 reply frame(s) |
| A - BLE response integrity and command formats | A-33a | RD VERSION-BLE | ACK rd version-ble = V7.02.0000 | ACK rd version-ble = V7.02.0000 | 30 | 45000 ms, Timeout cell | PASS | SoftDevice s140 7.2.0 |
| A - BLE response integrity and command formats | A-33b | RD VERSION-DFU | /^ACK rd version-dfu = V(1\.01\|2\.00)\.0000$/ | ACK rd version-dfu = V2.00.0000 | 60 | 45000 ms, Timeout cell | PASS | saved DFU = ACK rd version-dfu = V2.00.0000 - Record which; V0.00.0000 is a FAIL since TX-381 |
| A - BLE response integrity and command formats | A-33c | WR ACC KX134 | ACK wr acc KX134 | ACK wr acc KX134 | 250 | 45000 ms, Timeout cell | PASS |  |
| A - BLE response integrity and command formats | A-33d | WR ACC IIS3DWB10IS | NACK wr acc IIS3DWB10IS NOT FITTED | NACK wr acc IIS3DWB10IS NOT FITTED | 40 | 45000 ms, Timeout cell | PASS | V4X |
| A - BLE response integrity and command formats | A-33e | RD ACC | ACK rd acc = KX134 | ACK rd acc = KX134 | 30 | 45000 ms, Timeout cell | PASS |  |
| A - BLE response integrity and command formats | A-33f | WR TEST GATEWAY | ACK wr test GATEWAY | ACK wr test GATEWAY | 270 | 45000 ms, Timeout cell | PASS | Stored only; the mode stays NORMAL |
| A - BLE response integrity and command formats | A-33g | RD TEST | ACK rd test = 3 GATEWAY | ACK rd test = 3 GATEWAY | 40 | 45000 ms, Timeout cell | PASS |  |
| A - BLE response integrity and command formats | A-33h | WR TEST IIS3DWB10IS | NACK wr test IIS3DWB10IS NOT FITTED | NACK wr test IIS3DWB10IS NOT FITTED | 40 | 45000 ms, Timeout cell | PASS |  |
| A - BLE response integrity and command formats | A-33i | WR TEST CW | ACK wr test CW | ACK wr test CW | 240 | 45000 ms, Timeout cell | PASS |  |
| A - BLE response integrity and command formats | A-33j | RD TEST | ACK rd test = 0 CW | ACK rd test = 0 CW | 40 | 45000 ms, Timeout cell | PASS |  |
| A - BLE response integrity and command formats | A-33k | IOCNTRL LED ON | ACK iocntrl INDICATION ON | ACK iocntrl INDICATION ON | 40 | 45000 ms, Timeout cell | PASS | Text sent as written |
| A - BLE response integrity and command formats | A-33l | IOCNTRL LED RELEASE | ACK iocntrl INDICATION RELEASE | ACK iocntrl INDICATION RELEASE | 40 | 45000 ms, Timeout cell | PASS | TX-1021 |
| A - BLE response integrity and command formats | A-33m | IOCNTRL LED RELEASE | NACK iocntrl INDICATION RELEASE LED was not under IOCNTRL | NACK iocntrl INDICATION RELEASE LED was not under IOCNTRL | 40 | 45000 ms, Timeout cell | PASS | Second release |
| A - BLE response integrity and command formats | A-34a | WR FFT_AXIS 1 | NACK INVALID COMMAND | NACK INVALID COMMAND | 40 | 45000 ms, Timeout cell | PASS | V11 spelling gone |
| A - BLE response integrity and command formats | A-34b | RD FFT-AXIS | ACK rd fft-axis = X-AXIS | ACK rd fft-axis = X-AXIS | 40 | 45000 ms, Timeout cell | PASS | FACTORY from A-32a; the refused write changed nothing |
| A - BLE response integrity and command formats | A-34c | WR FFT_AXIS 3 | NACK INVALID COMMAND | NACK INVALID COMMAND | 30 | 45000 ms, Timeout cell | PASS |  |
| A - BLE response integrity and command formats | A-34d | WR FFT-AXIS 1 | ACK wr fft-axis 1 | ACK wr fft-axis 1 | 270 | 45000 ms, Timeout cell | PASS |  |
| A - BLE response integrity and command formats | A-34e | WR FFT_AXIS 0 | NACK INVALID COMMAND | NACK INVALID COMMAND | 40 | 45000 ms, Timeout cell | PASS |  |
| A - BLE response integrity and command formats | A-34f | RD FFT-AXIS | ACK rd fft-axis = Y-AXIS | ACK rd fft-axis = Y-AXIS | 40 | 45000 ms, Timeout cell | PASS | Added: still 1 |
| A - BLE response integrity and command formats | A-35a | WR ALIVE-PERIOD 9 | NACK wr alive-period 9 OUT OF RANGE | NACK wr alive-period 9 OUT OF RANGE | 40 | 45000 ms, Timeout cell | PASS |  |
| A - BLE response integrity and command formats | A-35b | WR ALIVE-PERIOD 10 | ACK wr alive-period 10 Sec | ACK wr alive-period 10 Sec | 250 | 45000 ms, Timeout cell | PASS |  |
| A - BLE response integrity and command formats | A-35c | WR FFT-ODR 99 | NACK wr fft-odr 99 OUT OF RANGE | NACK wr fft-odr 99 OUT OF RANGE | 60 | 45000 ms, Timeout cell | PASS |  |
| A - BLE response integrity and command formats | A-35d | WR FFT-ODR 800 | ACK wr fft-odr 800 Hz | ACK wr fft-odr 800 Hz | 250 | 45000 ms, Timeout cell | PASS |  |
| A - BLE response integrity and command formats | A-35e | WR FFT-ODR 6401 | NACK wr fft-odr 6401 OUT OF RANGE | NACK wr fft-odr 6401 OUT OF RANGE | 40 | 45000 ms, Timeout cell | PASS |  |
| A - BLE response integrity and command formats | A-35f | WR FFT-TX-PERIOD 0 | NACK wr fft-tx-period 0 OUT OF RANGE | NACK wr fft-tx-period 0 OUT OF RANGE | 40 | 45000 ms, Timeout cell | PASS |  |
| A - BLE response integrity and command formats | A-35g | WR FFT-TX-PERIOD 20 | ACK wr fft-tx-period 20 Sec | ACK wr fft-tx-period 20 Sec | 240 | 45000 ms, Timeout cell | PASS |  |
| A - BLE response integrity and command formats | A-35h | WR FFT-TX-PERIOD 3601 | NACK wr fft-tx-period 3601 OUT OF RANGE | NACK wr fft-tx-period 3601 OUT OF RANGE | 610 | 45000 ms, Timeout cell | PASS |  |
| A - BLE response integrity and command formats | A-35i | WR SYNC-RETRY 0 | NACK wr sync-retry 0 OUT OF RANGE | NACK wr sync-retry 0 OUT OF RANGE | 60 | 45000 ms, Timeout cell | PASS |  |
| A - BLE response integrity and command formats | A-35j | WR SYNC-RETRY 3 | ACK wr sync-retry 3 Times | ACK wr sync-retry 3 Times | 270 | 45000 ms, Timeout cell | PASS |  |
| A - BLE response integrity and command formats | A-35k | WR SYNC-RETRY 4 | NACK wr sync-retry 4 OUT OF RANGE | NACK wr sync-retry 4 OUT OF RANGE | 30 | 45000 ms, Timeout cell | PASS |  |
| A - BLE response integrity and command formats | A-35l | WR SYNC-WAIT 9 | NACK wr sync-wait 9 OUT OF RANGE | NACK wr sync-wait 9 OUT OF RANGE | 60 | 45000 ms, Timeout cell | PASS | Range 10..500 mSec (TX-965) |
| A - BLE response integrity and command formats | A-35m | WR SYNC-WAIT 100 | ACK wr sync-wait 100 mSec | ACK wr sync-wait 100 mSec | 270 | 45000 ms, Timeout cell | PASS | mSec on the write ACK since TX-965 |
| A - BLE response integrity and command formats | A-35n | WR SYNC-WAIT 501 | NACK wr sync-wait 501 OUT OF RANGE | NACK wr sync-wait 501 OUT OF RANGE | 30 | 45000 ms, Timeout cell | PASS |  |
| A - BLE response integrity and command formats | A-35o | WR FFT-LAST-BIN 100 | NACK INVALID COMMAND | NACK INVALID COMMAND | 60 | 45000 ms, Timeout cell | PASS | Removed by TX-1140 |
| A - BLE response integrity and command formats | A-35p | WR TWFA-ODR 25600 | ACK wr twfa-odr 25600 Hz | ACK wr twfa-odr 25600 Hz | 270 | 45000 ms, Timeout cell | PASS | Hz since TX-992; range 50..25600 since TX-994 (was 80000) |
| A - BLE response integrity and command formats | A-35q | WR TWFA-ODR 25601 | NACK wr twfa-odr 25601 OUT OF RANGE | NACK wr twfa-odr 25601 OUT OF RANGE | 60 | 45000 ms, Timeout cell | PASS | TX-994 |
| A - BLE response integrity and command formats | A-35q2 | WR TWFA-ODR 20000 | NACK wr twfa-odr 20000 INVALID VALUE | NACK wr twfa-odr 20000 INVALID VALUE | 60 | 45000 ms, Timeout cell | PASS | Not a KX134 rate; refused since TX-994 |
| A - BLE response integrity and command formats | A-35r | WR TWFA-X-TX 2 | ACK wr twfa-x-tx 2 | ACK wr twfa-x-tx 2 | 270 | 45000 ms, Timeout cell | PASS |  |
| A - BLE response integrity and command formats | A-35s | WR DETECT-COUNT 20 | ACK wr detect-count 20 Ticks | ACK wr detect-count 20 Ticks | 240 | 45000 ms, Timeout cell | PASS |  |
| A - BLE response integrity and command formats | A-35t | WR DETECT-FORCE 400 | ACK wr detect-force 400 mg | ACK wr detect-force 400 mg | 250 | 45000 ms, Timeout cell | PASS |  |
| A - BLE response integrity and command formats | A-35u | WR DETECT-PARAM 20 | ACK wr detect-param 20 Waves | ACK wr detect-param 20 Waves | 240 | 45000 ms, Timeout cell | PASS |  |
| A - BLE response integrity and command formats | A-35v | WR DETECT-VELRSS 20 | ACK wr detect-velrss 20 0.1 mm/s | ACK wr detect-velrss 20 0.1 mm/s | 250 | 45000 ms, Timeout cell | PASS |  |
| A - BLE response integrity and command formats | A-35w | WR RMS-FMIN 7 | ACK wr rms-fmin 7 Hz | ACK wr rms-fmin 7 Hz | 250 | 45000 ms, Timeout cell | PASS |  |
| A - BLE response integrity and command formats | A-35x | WR DETECT-METHOD ACCWAVE | ACK wr detect-method ACCWAVE | ACK wr detect-method ACCWAVE | 270 | 45000 ms, Timeout cell | PASS |  |
| A - BLE response integrity and command formats | A-35y | WR TWFA-ENABLE on | ACK wr twfa-enable ENABLE | ACK wr twfa-enable ENABLE | 250 | 45000 ms, Timeout cell | PASS |  |
| A - BLE response integrity and command formats | A-35z | WR TWFA-ENABLE maybe | NACK wr twfa-enable MAYBE INVALID VALUE | NACK wr twfa-enable MAYBE INVALID VALUE | 40 | 45000 ms, Timeout cell | PASS |  |
| A - BLE response integrity and command formats | A-35r0 | ROUTINE CONFIG START FACTORY | ACK routine config = FACTORY | ACK routine config = FACTORY | 250 | 45000 ms, Timeout cell | PASS | Restore |
| A - BLE response integrity and command formats | A-36a | WR ALIVE-PERIOD 0x3C | NACK wr alive-period 0x3C INVALID VALUE | NACK wr alive-period 0x3C INVALID VALUE | 40 | 45000 ms, Timeout cell | PASS | x of 0x kept lower case |
| A - BLE response integrity and command formats | A-36b | WR ALIVE-PERIOD -5 | NACK wr alive-period -5 INVALID VALUE | NACK wr alive-period -5 INVALID VALUE | 40 | 45000 ms, Timeout cell | PASS |  |
| A - BLE response integrity and command formats | A-36c | WR ALIVE-PERIOD 12abc | NACK wr alive-period 12ABC INVALID VALUE | NACK wr alive-period 12ABC INVALID VALUE | 40 | 45000 ms, Timeout cell | PASS |  |
| A - BLE response integrity and command formats | A-36d | WR ALIVE-PERIOD +60 | NACK wr alive-period +60 INVALID VALUE | NACK wr alive-period +60 INVALID VALUE | 40 | 45000 ms, Timeout cell | PASS |  |
| A - BLE response integrity and command formats | A-36e | WR ALIVE-PERIOD 010 | ACK wr alive-period 10 Sec | ACK wr alive-period 10 Sec | 250 | 45000 ms, Timeout cell | PASS | Decimal, not octal |
| A - BLE response integrity and command formats | A-36f | WR ALIVE-PERIOD 4294967295 | NACK wr alive-period 4294967295 OUT OF RANGE | NACK wr alive-period 4294967295 OUT OF RANGE | 40 | 45000 ms, Timeout cell | PASS |  |
| A - BLE response integrity and command formats | A-36g | WR ALIVE-PERIOD 4294967296 | NACK wr alive-period 4294967296 INVALID VALUE | NACK wr alive-period 4294967296 INVALID VALUE | 40 | 45000 ms, Timeout cell | PASS | Overflows uint32 |
| A - BLE response integrity and command formats | A-36h | ROUTINE LIVEDATA START 0x0C80 4096 | NACK routine livedata BAD PARAM | NACK routine livedata BAD PARAM | 40 | 45000 ms, Timeout cell | PASS | No capture |
| A - BLE response integrity and command formats | A-36i | WR ALIVE-PERIOD 600 | ACK wr alive-period 600 Sec | ACK wr alive-period 600 Sec | 250 | 45000 ms, Timeout cell | PASS | Restore |
| A - BLE response integrity and command formats | A-37a | WR TWFA-SAMPLES 512 | ACK wr twfa-samples 512 Samples | ACK wr twfa-samples 512 Samples | 240 | 45000 ms, Timeout cell | PASS |  |
| A - BLE response integrity and command formats | A-37b | WR TWFA-SAMPLES 256 | NACK wr twfa-samples 256 OUT OF RANGE | NACK wr twfa-samples 256 OUT OF RANGE | 60 | 45000 ms, Timeout cell | PASS |  |
| A - BLE response integrity and command formats | A-37c | WR TWFB-SAMPLES 3000 | NACK wr twfb-samples 3000 INVALID VALUE | NACK wr twfb-samples 3000 INVALID VALUE | 40 | 45000 ms, Timeout cell | PASS |  |
| A - BLE response integrity and command formats | A-37d | WR FFT-SAMPLES 32 | ACK wr fft-samples 32 Samples | ACK wr fft-samples 32 Samples | 250 | 45000 ms, Timeout cell | PASS |  |
| A - BLE response integrity and command formats | A-37e | WR FFT-SAMPLES 100 | NACK wr fft-samples 100 INVALID VALUE | NACK wr fft-samples 100 INVALID VALUE | 60 | 45000 ms, Timeout cell | PASS |  |
| A - BLE response integrity and command formats | A-37f | WR FFT-SAMPLES 1024 | NACK wr fft-samples 1024 OUT OF RANGE | NACK wr fft-samples 1024 OUT OF RANGE | 60 | 45000 ms, Timeout cell | PASS |  |
| A - BLE response integrity and command formats | A-37g | WR TWFA-SCALING 16 | NACK wr twfa-scaling 16 OUT OF RANGE | NACK wr twfa-scaling 16 OUT OF RANGE | 40 | 45000 ms, Timeout cell | PASS |  |
| A - BLE response integrity and command formats | A-37h | WR TWFA-SCALING ENABLE | ACK wr twfa-scaling AUTO | ACK wr twfa-scaling AUTO | 250 | 45000 ms, Timeout cell | PASS | Legacy word |
| A - BLE response integrity and command formats | A-37i | WR TWFA-SCALING DISABLE | ACK wr twfa-scaling HIGHEST | ACK wr twfa-scaling HIGHEST | 270 | 45000 ms, Timeout cell | PASS | Legacy word |
| A - BLE response integrity and command formats | A-37j | WR FFT-SCALING LOWEST | ACK wr fft-scaling LOWEST | ACK wr fft-scaling LOWEST | 240 | 45000 ms, Timeout cell | PASS |  |
| A - BLE response integrity and command formats | A-37k | RD FFT-SCALING | ACK rd fft-scaling = LOWEST (8 g) | ACK rd fft-scaling = LOWEST (8 g) | 40 | 45000 ms, Timeout cell | PASS |  |
| A - BLE response integrity and command formats | A-37l | ROUTINE CONFIG START FACTORY | ACK routine config = FACTORY | ACK routine config = FACTORY | 250 | 45000 ms, Timeout cell | PASS | Restore |
| A - BLE response integrity and command formats | A-26a | ROUTINE CONFIG START FACTORY | ACK routine config = FACTORY | ACK routine config = FACTORY | 250 | 45000 ms, Timeout cell | PASS | Last in Session A |
| A - BLE response integrity and command formats | A-26b | RD FRAMES-PER-PACKET | ACK rd frames-per-packet = 3 Frames | ACK rd frames-per-packet = 3 Frames | 30 | 45000 ms, Timeout cell | PASS |  |
| A - BLE response integrity and command formats | A-26c | RD PREAMBLE-LENGTH | ACK rd preamble-length = 32 Pairs | ACK rd preamble-length = 32 Pairs | 60 | 45000 ms, Timeout cell | PASS |  |
| A - BLE response integrity and command formats | A-26d | RD IGNORE-DURATION | ACK rd ignore-duration = 10 Sec | ACK rd ignore-duration = 10 Sec | 60 | 45000 ms, Timeout cell | PASS |  |
| B - Configuration profiles | B-01a | ROUTINE CONFIG START PERFORMANCE | ACK routine config = PERFORMANCE | ACK routine config = PERFORMANCE | 250 | 45000 ms, Timeout cell | PASS |  |
| B - Configuration profiles | B-01b | RD FFT-ENABLE | ACK rd fft-enable = DISABLED | ACK rd fft-enable = DISABLED | 30 | 45000 ms, Timeout cell | PASS | Was ENABLED before TX-762 |
| B - Configuration profiles | B-01c | RD FFT-SCALE-FIXED | NACK INVALID COMMAND | NACK INVALID COMMAND | 30 | 45000 ms, Timeout cell | PASS | Removed by TX-928 |
| B - Configuration profiles | B-01e | RD LISTEN-ENABLE | ACK rd listen-enable = DISABLED | ACK rd listen-enable = DISABLED | 60 | 45000 ms, Timeout cell | PASS | Added: the plan's replacement for B-01c |
| B - Configuration profiles | B-01d | RD SYNC-ENABLE | ACK rd sync-enable = DISABLED | ACK rd sync-enable = DISABLED | 60 | 45000 ms, Timeout cell | PASS |  |
| B - Configuration profiles | B-02 | RD CONFIG | ACK rd config = PERFORMANCE | ACK rd config = PERFORMANCE | 40 | 45000 ms, Timeout cell | PASS | Not CUSTOM |
| B - Configuration profiles | B-03a | ROUTINE CONFIG START DEFAULT | ACK routine config = DEFAULT | ACK routine config = DEFAULT | 240 | 45000 ms, Timeout cell | PASS |  |
| B - Configuration profiles | B-03b | RD CONFIG | ACK rd config = DEFAULT | ACK rd config = DEFAULT | 60 | 45000 ms, Timeout cell | PASS |  |
| B - Configuration profiles | B-04a | ROUTINE CONFIG START FACTORY | ACK routine config = FACTORY | ACK routine config = FACTORY | 250 | 45000 ms, Timeout cell | PASS |  |
| B - Configuration profiles | B-04b | RD CONFIG | ACK rd config = FACTORY | ACK rd config = FACTORY | 30 | 45000 ms, Timeout cell | PASS |  |
| B - Configuration profiles | B-05a | ROUTINE CONFIG START BATTERY | ACK routine config = BATTERY | ACK routine config = BATTERY | 270 | 45000 ms, Timeout cell | PASS |  |
| B - Configuration profiles | B-05b | RD CONFIG | ACK rd config = BATTERY | ACK rd config = BATTERY | 40 | 45000 ms, Timeout cell | PASS | TX-908 (was Battery Saver) |
| B - Configuration profiles | B-06a | ROUTINE CONFIG START ROPING | ACK routine config = ROPING | ACK routine config = ROPING | 240 | 45000 ms, Timeout cell | PASS |  |
| B - Configuration profiles | B-06b | RD CONFIG | ACK rd config = ROPING | ACK rd config = ROPING | 40 | 45000 ms, Timeout cell | PASS |  |
| B - Configuration profiles | B-07a | ROUTINE CONFIG START ALIVE | ACK routine config = ALIVE | ACK routine config = ALIVE | 250 | 45000 ms, Timeout cell | PASS |  |
| B - Configuration profiles | B-07b | RD CONFIG | ACK rd config = ALIVE | ACK rd config = ALIVE | 40 | 45000 ms, Timeout cell | PASS |  |
| B - Configuration profiles | B-08a | WR IGNORE-DURATION 31 | ACK wr ignore-duration 31 Sec | ACK wr ignore-duration 31 Sec | 240 | 45000 ms, Timeout cell | PASS | One parameter off the profile |
| B - Configuration profiles | B-08w | delay 45000 ms |  |  | 45000 | - | SKIP | a delay makes no claim about the sensor - The sensor stalls after this write (seen 2026-09-26) |
| B - Configuration profiles | B-08b | RD CONFIG | ACK rd config = CUSTOM | ACK rd config = CUSTOM | 50 | 45000 ms, Timeout cell | PASS |  |
| B - Configuration profiles | B-09a | ROUTINE CONFIG START FACTORY | ACK routine config = FACTORY | ACK routine config = FACTORY | 270 | 45000 ms, Timeout cell | PASS |  |
| B - Configuration profiles | B-09b | RD FRAMES-PER-PACKET | ACK rd frames-per-packet = 3 Frames | ACK rd frames-per-packet = 3 Frames | 40 | 45000 ms, Timeout cell | PASS | FACTORY default |
| B - Configuration profiles | B-09c | ROUTINE CONFIG START ROPING | ACK routine config = ROPING | ACK routine config = ROPING | 240 | 45000 ms, Timeout cell | PASS |  |
| B - Configuration profiles | B-09d | RD FRAMES-PER-PACKET | ACK rd frames-per-packet = 2 Frames | ACK rd frames-per-packet = 2 Frames | 40 | 45000 ms, Timeout cell | PASS | ROPING default |
| B - Configuration profiles | B-10a | RD TWFA-SAMPLES | ACK rd twfa-samples = 512 Samples | ACK rd twfa-samples = 512 Samples | 40 | 45000 ms, Timeout cell | PASS | Still on ROPING |
| B - Configuration profiles | B-10b | RD TWFA-SCALING | ACK rd twfa-scaling = LOWEST (8 g) | ACK rd twfa-scaling = LOWEST (8 g) | 40 | 45000 ms, Timeout cell | PASS |  |
| B - Configuration profiles | B-10c | RD TWFB-SCALING | ACK rd twfb-scaling = LOWEST (8 g) | ACK rd twfb-scaling = LOWEST (8 g) | 30 | 45000 ms, Timeout cell | PASS |  |
| B - Configuration profiles | B-10d | RD FFT-SCALING | ACK rd fft-scaling = LOWEST (8 g) | ACK rd fft-scaling = LOWEST (8 g) | 30 | 45000 ms, Timeout cell | PASS |  |
| B - Configuration profiles | B-10e | RD FFT-ODR | ACK rd fft-odr = 512 Hz | ACK rd fft-odr = 512 Hz | 30 | 45000 ms, Timeout cell | PASS | 512 Hz since TX-960 (was 800) |
| B - Configuration profiles | B-10f | RD FFT-SAMPLES | ACK rd fft-samples = 256 Samples | ACK rd fft-samples = 256 Samples | 60 | 45000 ms, Timeout cell | PASS | 256 since TX-960 (was 512) |
| B - Configuration profiles | B-10g | RD SHORT-CAPTURE | ACK rd short-capture = 1 | ACK rd short-capture = 1 | 60 | 45000 ms, Timeout cell | PASS |  |
| B - Configuration profiles | B-10h | RD FFT-MACHINE-OFF-COUNT | ACK rd fft-machine-off-count = 6 | ACK rd fft-machine-off-count = 6 | 60 | 45000 ms, Timeout cell | PASS |  |
| B - Configuration profiles | B-10i | RD CONFIG-FRAME-ENABLE | ACK rd config-frame-enable = ENABLED | ACK rd config-frame-enable = ENABLED | 60 | 45000 ms, Timeout cell | PASS | On since TX-960 (was off) |
| B - Configuration profiles | B-10j | RD LISTEN-ENABLE | ACK rd listen-enable = DISABLED | ACK rd listen-enable = DISABLED | 40 | 45000 ms, Timeout cell | PASS |  |
| B - Configuration profiles | B-11a | ROUTINE CONFIG START ALIVE | ACK routine config = ALIVE | ACK routine config = ALIVE | 250 | 45000 ms, Timeout cell | PASS |  |
| B - Configuration profiles | B-11b | RD ALIVE-PERIOD | ACK rd alive-period = 11 Sec | ACK rd alive-period = 11 Sec | 60 | 45000 ms, Timeout cell | PASS |  |
| B - Configuration profiles | B-11c | RD DETECT-PERIOD | ACK rd detect-period = 11 Sec/Tick | ACK rd detect-period = 11 Sec/Tick | 40 | 45000 ms, Timeout cell | PASS |  |
| B - Configuration profiles | B-11d | RD DETECT-FORCE | ACK rd detect-force = 8000 mg | ACK rd detect-force = 8000 mg | 40 | 45000 ms, Timeout cell | PASS |  |
| B - Configuration profiles | B-11e | RD DETECT-PARAM | ACK rd detect-param = 1000 Waves | ACK rd detect-param = 1000 Waves | 40 | 45000 ms, Timeout cell | PASS |  |
| B - Configuration profiles | B-11f | RD TWFA-ENABLE | ACK rd twfa-enable = DISABLED | ACK rd twfa-enable = DISABLED | 40 | 45000 ms, Timeout cell | PASS |  |
| B - Configuration profiles | B-11g | RD TWFB-ENABLE | ACK rd twfb-enable = DISABLED | ACK rd twfb-enable = DISABLED | 40 | 45000 ms, Timeout cell | PASS |  |
| B - Configuration profiles | B-11h | ROUTINE CONFIG START BATTERY | ACK routine config = BATTERY | ACK routine config = BATTERY | 240 | 45000 ms, Timeout cell | PASS |  |
| B - Configuration profiles | B-11i | RD CONFIRM-COUNT | ACK rd confirm-count = 0 Ticks | ACK rd confirm-count = 0 Ticks | 40 | 45000 ms, Timeout cell | PASS |  |
| B - Configuration profiles | B-11j | RD DELAY-COUNT | ACK rd delay-count = 5 Ticks | ACK rd delay-count = 5 Ticks | 40 | 45000 ms, Timeout cell | PASS |  |
| B - Configuration profiles | B-11k | RD TWFB-ENABLE | ACK rd twfb-enable = DISABLED | ACK rd twfb-enable = DISABLED | 40 | 45000 ms, Timeout cell | PASS |  |
| B - Configuration profiles | B-11l | RD CONFIG | ACK rd config = BATTERY | ACK rd config = BATTERY | 40 | 45000 ms, Timeout cell | PASS | TX-908 |
| B - Configuration profiles | B-11m | ROUTINE CONFIG START ROPING | ACK routine config = ROPING | ACK routine config = ROPING | 250 | 45000 ms, Timeout cell | PASS |  |
| B - Configuration profiles | B-11n | RD TWFA-ENABLE | ACK rd twfa-enable = DISABLED | ACK rd twfa-enable = DISABLED | 40 | 45000 ms, Timeout cell | PASS |  |
| B - Configuration profiles | B-11o | RD FFT-ENABLE | ACK rd fft-enable = ENABLED | ACK rd fft-enable = ENABLED | 30 | 45000 ms, Timeout cell | PASS |  |
| B - Configuration profiles | B-11p | RD FFT-AXIS | ACK rd fft-axis = Z-AXIS | ACK rd fft-axis = Z-AXIS | 30 | 45000 ms, Timeout cell | PASS |  |
| B - Configuration profiles | B-11q | RD FFT-FIRST-BIN | ACK rd fft-first-bin = 5 Bins | ACK rd fft-first-bin = 5 Bins | 60 | 45000 ms, Timeout cell | PASS |  |
| B - Configuration profiles | B-11r | RD FFT-LAST-BIN | NACK INVALID COMMAND | NACK INVALID COMMAND | 60 | 45000 ms, Timeout cell | PASS | Removed by TX-1140 |
| B - Configuration profiles | B-11s | RD DETECT-PERIOD | ACK rd detect-period = 20 Sec/Tick | ACK rd detect-period = 20 Sec/Tick | 40 | 45000 ms, Timeout cell | PASS |  |
| B - Configuration profiles | B-close-a | ROUTINE CONFIG START FACTORY | ACK routine config = FACTORY | ACK routine config = FACTORY | 250 | 45000 ms, Timeout cell | PASS | Required: Sessions C and D start from FACTORY (was B-09e) |
| B - Configuration profiles | B-close-b | RD CONFIG | ACK rd config = FACTORY | ACK rd config = FACTORY | 40 | 45000 ms, Timeout cell | PASS |  |
| C - Routine state and results | C-01a | ROUTINE ASSIST START 60 30 | ACK routine assist = STARTED | ACK routine assist = STARTED | 90 | 45000 ms, Timeout cell | PASS | Stimulus |
| C - Routine state and results | C-01b | ROUTINE ASSIST RESULTS | ACK routine assist = RUNNING | ACK routine assist = RUNNING | 210 | 45000 ms, Timeout cell | PASS |  |
| C - Routine state and results | C-06 | RD EOL RESULTS | NACK rd eol NOT STARTED | NACK rd eol NOT STARTED | 40 | 45000 ms, Timeout cell | PASS | Cross-talk: not RUNNING; this document never starts EOL (`session_eol.yaml` runs the EOL cases) |
| C - Routine state and results | C-09a | RD EOL START 60 30 | NACK rd eol INSTALL ASSIST ACTIVE | NACK rd eol INSTALL ASSIST ACTIVE | 40 | 45000 ms, Timeout cell | PASS | Mutual exclusion |
| C - Routine state and results | C-10 | ROUTINE ASSIST START 60 30 | NACK routine assist ALREADY RUNNING | NACK routine assist ALREADY RUNNING | 40 | 45000 ms, Timeout cell | PASS |  |
| C - Routine state and results | C-17 | WR ABORT | NACK wr abort INSTALL ASSIST ACTIVE | NACK wr abort INSTALL ASSIST ACTIVE | 40 | 45000 ms, Timeout cell | PASS |  |
| C - Routine state and results | C-02a | delay 65000 ms |  |  | 65000 | - | SKIP | a delay makes no claim about the sensor - Let Install Assist finish |
| C - Routine state and results | C-02b | ROUTINE ASSIST RESULTS | ACK routine assist = COMPLETE | ACK routine assist = COMPLETE | 60 | 45000 ms, Timeout cell | PASS |  |
| C - Routine state and results | C-08a | ROUTINE ASSIST RESULTS | ACK routine assist = COMPLETE | ACK routine assist = COMPLETE | 40 | 45000 ms, Timeout cell | PASS | Retained |
| C - Routine state and results | C-08b | ROUTINE ASSIST RESULTS | ACK routine assist = COMPLETE | ACK routine assist = COMPLETE | 40 | 45000 ms, Timeout cell | PASS | Not cleared by reading |
| C - Routine state and results | C-11 | ROUTINE ASSIST START 60 30 | ACK routine assist = STARTED | ACK routine assist = STARTED | 30 | 45000 ms, Timeout cell | PASS | Starts the routine C-13 stops; OT-C-11's on-air check is the S2-LP spec |
| C - Routine state and results | C-13a | ROUTINE STOP ALL | ACK routine stop = ALL STOPPED | ACK routine stop = ALL STOPPED | 390 | 45000 ms, Timeout cell | PASS |  |
| C - Routine state and results | C-13b | ROUTINE ASSIST RESULTS | ACK routine assist = STOPPED | ACK routine assist = STOPPED | 30 | 45000 ms, Timeout cell | PASS |  |
| C - Routine state and results | C-14a | ROUTINE LIVEDATA START 3200 4096 | ACK routine livedata = STARTED | ACK routine livedata = STARTED | 60 | 45000 ms, Timeout cell | PASS | 4096 / 3200 = 1.28 s capture |
| C - Routine state and results | C-14b | WR ABORT | ACK wr abort | ACK wr abort | 2670 | 45000 ms, Timeout cell | PASS | Answered after the capture; also releases the buffer hold |
| C - Routine state and results | C-14c | ROUTINE LIVEDATA RESULTS | ACK routine livedata = COMPLETE | ACK routine livedata = COMPLETE | 40 | 45000 ms, Timeout cell | PASS | Record NA: FAILED is unreachable over BLE |
| C - Routine state and results | C-15a | ROUTINE CONFIG START FACTORY | ACK routine config = FACTORY | ACK routine config = FACTORY | 250 | 45000 ms, Timeout cell | PASS |  |
| C - Routine state and results | C-15b | ROUTINE CONFIG RESULTS | ACK routine config = COMPLETE | ACK routine config = COMPLETE | 60 | 45000 ms, Timeout cell | PASS |  |
| C - Routine state and results | C-16a | ROUTINE RUNSPD START | ACK routine runspd = STARTED | ACK routine runspd = STARTED | 60 | 45000 ms, Timeout cell | PASS |  |
| C - Routine state and results | C-16b | delay 30000 ms |  |  | 30000 | - | SKIP | a delay makes no claim about the sensor |
| C - Routine state and results | C-16c | ROUTINE RUNSPD RESULTS | ACK routine runspd = COMPLETE | ACK routine runspd = COMPLETE | 40 | 45000 ms, Timeout cell | PASS |  |
| C - Routine state and results | C-16d | ROUTINE RUNSPD RESULTS | ACK routine runspd = COMPLETE | ACK routine runspd = COMPLETE | 30 | 45000 ms, Timeout cell | PASS | Not cleared by reading |
| C - Routine state and results | C-21a | WR LISTEN-ENABLE TRUE | ACK wr listen-enable ENABLE | ACK wr listen-enable ENABLE | 240 | 45000 ms, Timeout cell | PASS |  |
| C - Routine state and results | C-21b | WR SYNC-ENABLE ON | ACK wr sync-enable ENABLE | ACK wr sync-enable ENABLE | 250 | 45000 ms, Timeout cell | PASS |  |
| C - Routine state and results | C-21c | ROUTINE ASSIST START 60 30 | ACK routine assist = STARTED | ACK routine assist = STARTED | 60 | 45000 ms, Timeout cell | PASS |  |
| C - Routine state and results | C-21d | ROUTINE SYNC START | NACK routine sync INSTALL ASSIST ACTIVE | NACK routine sync INSTALL ASSIST ACTIVE | 250 | 45000 ms, Timeout cell | PASS |  |
| C - Routine state and results | C-21e | ROUTINE STOP ALL | ACK routine stop = ALL STOPPED | ACK routine stop = ALL STOPPED | 40 | 45000 ms, Timeout cell | PASS |  |
| C - Routine state and results | C-21f | ROUTINE LIVEDATA START 3200 4096 | ACK routine livedata = STARTED | ACK routine livedata = STARTED | 30 | 45000 ms, Timeout cell | PASS |  |
| C - Routine state and results | C-21g | delay 3000 ms |  |  | 3000 | - | SKIP | a delay makes no claim about the sensor - Let the capture finish |
| C - Routine state and results | C-21h | ROUTINE LIVEDATA RESULTS | ACK routine livedata = COMPLETE | ACK routine livedata = COMPLETE | 50 | 45000 ms, Timeout cell | PASS |  |
| C - Routine state and results | C-21i | ROUTINE SYNC START | NACK routine sync LIVEDATA ACTIVE | NACK routine sync LIVEDATA ACTIVE | 60 | 45000 ms, Timeout cell | PASS | Held until disconnect or WR ABORT |
| C - Routine state and results | C-21j | WR ABORT | ACK wr abort | ACK wr abort | 60 | 45000 ms, Timeout cell | PASS | Releases the hold |
| C - Routine state and results | C-21k | WR SYNC-ENABLE OFF | ACK wr sync-enable DISABLE | ACK wr sync-enable DISABLE | 250 | 45000 ms, Timeout cell | PASS |  |
| C - Routine state and results | C-21l | WR LISTEN-ENABLE FALSE | ACK wr listen-enable DISABLE | ACK wr listen-enable DISABLE | 240 | 45000 ms, Timeout cell | PASS |  |
| C - After a reset (stands in for a power cycle) | R-1 | ECURESET HARD | <disconnect> | <disconnect> | 130 | 15000 ms, Timeout cell | PASS | MCU reset, standing in for a power cycle |
| C - After a reset (stands in for a power cycle) | R-2 | connect 5C168B |  | linked to KAPPA_5C168B_V11.05.0000P CE:CD:99:EE:91:C1 | 16880 | 30000 ms, Timeout cell | SKIP | linked to KAPPA_5C168B_V11.05.0000P CE:CD:99:EE:91:C1 |
| C - After a reset (stands in for a power cycle) | C-05 | ROUTINE ASSIST RESULTS | NACK routine assist NOT STARTED | NACK routine assist NOT STARTED | 620 | 45000 ms, Timeout cell | PASS | Never started since reset |
| C - After a reset (stands in for a power cycle) | C-12 | ROUTINE STOP ALL | NACK routine stop NO ROUTINE STARTED | NACK routine stop NO ROUTINE STARTED | 60 | 45000 ms, Timeout cell | PASS |  |
| C - After a reset (stands in for a power cycle) | C-15c | ROUTINE CONFIG RESULTS | NACK routine config NOT STARTED | NACK routine config NOT STARTED | 60 | 45000 ms, Timeout cell | PASS | Before any config write since reset |
| Restore | Z-1 | ROUTINE CONFIG START FACTORY | ACK routine config = FACTORY | ACK routine config = FACTORY | 250 | 45000 ms, Timeout cell | PASS | Leave the unit in a known state |
| Restore | Z-2 | RD MODE | ACK rd mode = NORMAL | ACK rd mode = NORMAL | 210 | 45000 ms, Timeout cell | PASS |  |
| Restore | Z-3 | disconnect |  |  | - | - | SKIP | link closed |
