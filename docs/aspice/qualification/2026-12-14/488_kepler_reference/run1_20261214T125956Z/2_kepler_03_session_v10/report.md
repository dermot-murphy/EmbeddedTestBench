# BLE command and response results

| | |
|---|---|
| Result | **PASS** |
| Document | `U:\GitHub\EmbeddedTestBench_Kepler\innovateuk-sensor-V11.05.0000\software\test\bench\release_since_v10_00_0000\session_v10.md` |
| Sensor | KAPPA_5C168B_V11.05.0000P CE:CD:99:EE:91:C1 |
| Variables | CONNECT_MS=30000, RD_TIMEOUT_MS=45000, REBOOT_MS=15000, ROUTINE_WAIT_MS=65000, RUNSPD_SHORT_MS=2000, RUNSPD_WAIT_MS=30000, SENSOR_ID=5C168B, SYNC_FAIL_MS=35000, WAKE_MS=45000, WR_TIMEOUT_MS=45000 |
| Timeouts by prefix | none |
| Steps | 120 passed, 0 failed, 0 errors, 10 skipped |

Times are from the end of the command to the start of the response, quoted to 10 ms. The timeout is the longest a step waited, and why: its Timeout cell, the longest command prefix it starts with, or the run's default. Results, first that applies: ERROR when the system returned a failure code, SKIP when nothing was expected, FAIL when the reply differs, PASS when it matches.

| Test | Step | Command | Expected | Actual | Response time (ms) | Timeout | Result | Note |
|---|---|---|---|---|---|---|---|---|
| Setup | S-1 | connect 5C168B |  | linked to KAPPA_5C168B_V11.05.0000P CE:CD:99:EE:91:C1 | 12660 | 30000 ms, Timeout cell | SKIP | linked to KAPPA_5C168B_V11.05.0000P CE:CD:99:EE:91:C1 |
| Setup | S-2 | delay 500 ms |  |  | 500 | - | SKIP | a delay makes no claim about the sensor |
| Setup | S-3 | RD VERSION | /^ACK rd version = (?P<value>V\S+)$/ | ACK rd version = V11.05.0000 | 60 | 45000 ms, Timeout cell | PASS | 1 reply frame(s) - saved VERSION = V11.05.0000 - Recorded for the sign-off |
| Setup | S-4 | RD SHA | /^ACK rd sha = (?P<value>[0-9A-F]+)$/ | ACK rd sha = 533434BB2 | 50 | 45000 ms, Timeout cell | PASS | 1 reply frame(s) - saved SHA = 533434BB2 - Recorded for the sign-off |
| Setup | S-5 | ROUTINE CONFIG START FACTORY | ACK routine config = FACTORY | ACK routine config = FACTORY | 250 | 45000 ms, Timeout cell | PASS | 1 reply frame(s) - Known start |
| V10-A - New BLE commands and ranges | V10-A-02a | RD DETECT-VELRSS | ACK rd detect-velrss = 20 0.1 mm/s | ACK rd detect-velrss = 20 0.1 mm/s | 40 | 45000 ms, Timeout cell | PASS | 1 reply frame(s) - FACTORY |
| V10-A - New BLE commands and ranges | V10-A-02b | RD RMS-ODR | ACK rd rms-odr = 6400 Hz | ACK rd rms-odr = 6400 Hz | 50 | 45000 ms, Timeout cell | PASS | 1 reply frame(s) |
| V10-A - New BLE commands and ranges | V10-A-02c | RD RMS-SAMPLES | ACK rd rms-samples = 1024 Samples | ACK rd rms-samples = 1024 Samples | 40 | 45000 ms, Timeout cell | PASS | 1 reply frame(s) |
| V10-A - New BLE commands and ranges | V10-A-02d | RD RMS-FMIN | ACK rd rms-fmin = 7 Hz | ACK rd rms-fmin = 7 Hz | 40 | 45000 ms, Timeout cell | PASS | 1 reply frame(s) |
| V10-A - New BLE commands and ranges | V10-A-02e | RD BATTERY-TIME | ACK rd battery-time = 50 mSec | ACK rd battery-time = 50 mSec | 40 | 45000 ms, Timeout cell | PASS | 1 reply frame(s) - Replaces RD BP-TIME (#1543) |
| V10-A - New BLE commands and ranges | V10-A-03a | WR DETECT-VELRSS 0 | NACK wr detect-velrss 0 OUT OF RANGE | NACK wr detect-velrss 0 OUT OF RANGE | 50 | 45000 ms, Timeout cell | PASS |  |
| V10-A - New BLE commands and ranges | V10-A-03b | RD DETECT-VELRSS | ACK rd detect-velrss = 20 0.1 mm/s | ACK rd detect-velrss = 20 0.1 mm/s | 60 | 45000 ms, Timeout cell | PASS | Unchanged |
| V10-A - New BLE commands and ranges | V10-A-03c | WR DETECT-VELRSS 1 | ACK wr detect-velrss 1 0.1 mm/s | ACK wr detect-velrss 1 0.1 mm/s | 250 | 45000 ms, Timeout cell | PASS | Lower bound |
| V10-A - New BLE commands and ranges | V10-A-03d | RD DETECT-VELRSS | ACK rd detect-velrss = 1 0.1 mm/s | ACK rd detect-velrss = 1 0.1 mm/s | 40 | 45000 ms, Timeout cell | PASS |  |
| V10-A - New BLE commands and ranges | V10-A-03e | WR DETECT-VELRSS 1000 | ACK wr detect-velrss 1000 0.1 mm/s | ACK wr detect-velrss 1000 0.1 mm/s | 250 | 45000 ms, Timeout cell | PASS | Upper bound |
| V10-A - New BLE commands and ranges | V10-A-03f | RD DETECT-VELRSS | ACK rd detect-velrss = 1000 0.1 mm/s | ACK rd detect-velrss = 1000 0.1 mm/s | 40 | 45000 ms, Timeout cell | PASS |  |
| V10-A - New BLE commands and ranges | V10-A-03g | WR DETECT-VELRSS 1001 | NACK wr detect-velrss 1001 OUT OF RANGE | NACK wr detect-velrss 1001 OUT OF RANGE | 40 | 45000 ms, Timeout cell | PASS |  |
| V10-A - New BLE commands and ranges | V10-A-03h | RD DETECT-VELRSS | ACK rd detect-velrss = 1000 0.1 mm/s | ACK rd detect-velrss = 1000 0.1 mm/s | 40 | 45000 ms, Timeout cell | PASS | Unchanged |
| V10-A - New BLE commands and ranges | V10-A-03i | WR DETECT-VELRSS abc | NACK wr detect-velrss ABC INVALID VALUE | NACK wr detect-velrss ABC INVALID VALUE | 40 | 45000 ms, Timeout cell | PASS |  |
| V10-A - New BLE commands and ranges | V10-A-03j | RD DETECT-VELRSS | ACK rd detect-velrss = 1000 0.1 mm/s | ACK rd detect-velrss = 1000 0.1 mm/s | 30 | 45000 ms, Timeout cell | PASS | Unchanged |
| V10-A - New BLE commands and ranges | V10-A-03k | WR DETECT-VELRSS 20 | ACK wr detect-velrss 20 0.1 mm/s | ACK wr detect-velrss 20 0.1 mm/s | 270 | 45000 ms, Timeout cell | PASS | Restore |
| V10-A - New BLE commands and ranges | V10-A-04a | WR RMS-ODR 399 | NACK wr rms-odr 399 OUT OF RANGE | NACK wr rms-odr 399 OUT OF RANGE | 40 | 45000 ms, Timeout cell | PASS |  |
| V10-A - New BLE commands and ranges | V10-A-04b | WR RMS-ODR 400 | ACK wr rms-odr 400 Hz | ACK wr rms-odr 400 Hz | 250 | 45000 ms, Timeout cell | PASS | Lower bound; Hz since TX-992 |
| V10-A - New BLE commands and ranges | V10-A-04c | WR RMS-ODR 6400 | ACK wr rms-odr 6400 Hz | ACK wr rms-odr 6400 Hz | 270 | 45000 ms, Timeout cell | PASS |  |
| V10-A - New BLE commands and ranges | V10-A-04d | WR RMS-ODR 6401 | NACK wr rms-odr 6401 INVALID VALUE | NACK wr rms-odr 6401 INVALID VALUE | 40 | 45000 ms, Timeout cell | PASS | In range, not a KX134 rate (TX-994) |
| V10-A - New BLE commands and ranges | V10-A-04e | WR RMS-ODR 80000 | NACK wr rms-odr 80000 OUT OF RANGE | NACK wr rms-odr 80000 OUT OF RANGE | 40 | 45000 ms, Timeout cell | PASS | Range ends at 25600 (TX-994) |
| V10-A - New BLE commands and ranges | V10-A-04f | RD RMS-ODR | ACK rd rms-odr = 6400 Hz | ACK rd rms-odr = 6400 Hz | 30 | 45000 ms, Timeout cell | PASS | The refused writes stored nothing |
| V10-A - New BLE commands and ranges | V10-A-04g | WR RMS-ODR 80001 | NACK wr rms-odr 80001 OUT OF RANGE | NACK wr rms-odr 80001 OUT OF RANGE | 60 | 45000 ms, Timeout cell | PASS |  |
| V10-A - New BLE commands and ranges | V10-A-04h | WR RMS-ODR 3000 | NACK wr rms-odr 3000 INVALID VALUE | NACK wr rms-odr 3000 INVALID VALUE | 60 | 45000 ms, Timeout cell | PASS | Not a KX134 rate (TX-994) |
| V10-A - New BLE commands and ranges | V10-A-04i | RD RMS-ODR | ACK rd rms-odr = 6400 Hz | ACK rd rms-odr = 6400 Hz | 40 | 45000 ms, Timeout cell | PASS | Unchanged |
| V10-A - New BLE commands and ranges | V10-A-04j | WR RMS-ODR 6400 | ACK wr rms-odr 6400 Hz | ACK wr rms-odr 6400 Hz | 250 | 45000 ms, Timeout cell | PASS | Restore |
| V10-A - New BLE commands and ranges | V10-A-05a | WR RMS-SAMPLES 1023 | NACK wr rms-samples 1023 OUT OF RANGE | NACK wr rms-samples 1023 OUT OF RANGE | 40 | 45000 ms, Timeout cell | PASS | Range first (TX-1024) |
| V10-A - New BLE commands and ranges | V10-A-05b | WR RMS-SAMPLES 1024 | ACK wr rms-samples 1024 Samples | ACK wr rms-samples 1024 Samples | 240 | 45000 ms, Timeout cell | PASS | Unit since TX-992 |
| V10-A - New BLE commands and ranges | V10-A-05c | WR RMS-SAMPLES 4096 | ACK wr rms-samples 4096 Samples | ACK wr rms-samples 4096 Samples | 250 | 45000 ms, Timeout cell | PASS |  |
| V10-A - New BLE commands and ranges | V10-A-05d | WR RMS-SAMPLES 4097 | NACK wr rms-samples 4097 OUT OF RANGE | NACK wr rms-samples 4097 OUT OF RANGE | 40 | 45000 ms, Timeout cell | PASS | Range first (TX-1024) |
| V10-A - New BLE commands and ranges | V10-A-05e | WR RMS-SAMPLES abc | NACK wr rms-samples ABC INVALID VALUE | NACK wr rms-samples ABC INVALID VALUE | 40 | 45000 ms, Timeout cell | PASS |  |
| V10-A - New BLE commands and ranges | V10-A-05f | WR RMS-SAMPLES 1024 | ACK wr rms-samples 1024 Samples | ACK wr rms-samples 1024 Samples | 250 | 45000 ms, Timeout cell | PASS | Restore |
| V10-A - New BLE commands and ranges | V10-A-06a | WR RMS-FMIN 1 | NACK wr rms-fmin 1 OUT OF RANGE | NACK wr rms-fmin 1 OUT OF RANGE | 30 | 45000 ms, Timeout cell | PASS |  |
| V10-A - New BLE commands and ranges | V10-A-06b | WR RMS-FMIN 2 | ACK wr rms-fmin 2 Hz | ACK wr rms-fmin 2 Hz | 270 | 45000 ms, Timeout cell | PASS |  |
| V10-A - New BLE commands and ranges | V10-A-06c | WR RMS-FMIN 16 | ACK wr rms-fmin 16 Hz | ACK wr rms-fmin 16 Hz | 250 | 45000 ms, Timeout cell | PASS |  |
| V10-A - New BLE commands and ranges | V10-A-06d | WR RMS-FMIN 17 | NACK wr rms-fmin 17 OUT OF RANGE | NACK wr rms-fmin 17 OUT OF RANGE | 60 | 45000 ms, Timeout cell | PASS |  |
| V10-A - New BLE commands and ranges | V10-A-06e | WR RMS-FMIN 7 | ACK wr rms-fmin 7 Hz | ACK wr rms-fmin 7 Hz | 250 | 45000 ms, Timeout cell | PASS | Restore |
| V10-A - New BLE commands and ranges | V10-A-08a | WR DETECT-METHOD VELRSS | ACK wr detect-method VELRSS | ACK wr detect-method VELRSS | 250 | 45000 ms, Timeout cell | PASS |  |
| V10-A - New BLE commands and ranges | V10-A-08b | RD DETECT-METHOD | ACK rd detect-method = VELRSS | ACK rd detect-method = VELRSS | 40 | 45000 ms, Timeout cell | PASS |  |
| V10-A - New BLE commands and ranges | V10-A-08c | WR DETECT-METHOD ACCWAVE | ACK wr detect-method ACCWAVE | ACK wr detect-method ACCWAVE | 240 | 45000 ms, Timeout cell | PASS | Restore |
| V10-A - New BLE commands and ranges | V10-A-08d | RD DETECT-METHOD | ACK rd detect-method = ACCWAVE | ACK rd detect-method = ACCWAVE | 40 | 45000 ms, Timeout cell | PASS |  |
| V10-A - New BLE commands and ranges | V10-A-09a | RD BATTERY | /^ACK rd battery = [0-9]+ mV$/ | ACK rd battery = 3262 mV | 70 | 45000 ms, Timeout cell | PASS | Record n |
| V10-A - New BLE commands and ranges | V10-A-09b | RD BATTERY-LOADED | /^ACK rd battery-loaded = [1-9][0-9]* mV$/ | ACK rd battery-loaded = 3046 mV | 100 | 45000 ms, Timeout cell | PASS | Record m; not 0 |
| V10-A - New BLE commands and ranges | V10-A-09c | WR BATTERY-TIME 0 | ACK wr battery-time 0 mSec | ACK wr battery-time 0 mSec | 240 | 45000 ms, Timeout cell | PASS |  |
| V10-A - New BLE commands and ranges | V10-A-09d | RD BATTERY-LOADED | ACK rd battery-loaded = 0 mV | ACK rd battery-loaded = 0 mV | 40 | 45000 ms, Timeout cell | PASS | No measurement at 0 ms |
| V10-A - New BLE commands and ranges | V10-A-09e | WR BATTERY-TIME 50 | ACK wr battery-time 50 mSec | ACK wr battery-time 50 mSec | 250 | 45000 ms, Timeout cell | PASS | Restore |
| V10-A - New BLE commands and ranges | V10-A-09f | RD BATTERY-LOADED | /^ACK rd battery-loaded = [1-9][0-9]* mV$/ | ACK rd battery-loaded = 3050 mV | 120 | 45000 ms, Timeout cell | PASS |  |
| V10-A - New BLE commands and ranges | V10-A-10a | ECURESET HARD | <disconnect> | <disconnect> | 130 | 15000 ms, Timeout cell | PASS | Clears the live-data state |
| V10-A - New BLE commands and ranges | V10-A-10b | connect 5C168B |  | linked to KAPPA_5C168B_V11.05.0000P CE:CD:99:EE:91:C1 | 15590 | 30000 ms, Timeout cell | SKIP | linked to KAPPA_5C168B_V11.05.0000P CE:CD:99:EE:91:C1 |
| V10-A - New BLE commands and ranges | V10-A-10c | RD LIVEDATA-SAMP-SCALE | ACK rd livedata-samp-scale = 0 | ACK rd livedata-samp-scale = 0 | 520 | 45000 ms, Timeout cell | PASS | 1 reply frame(s) - Before any live-data routine |
| V10-A - New BLE commands and ranges | V10-A-10d | ROUTINE LIVEDATA START 3200 4096 | ACK routine livedata = STARTED | ACK routine livedata = STARTED | 30 | 45000 ms, Timeout cell | PASS |  |
| V10-A - New BLE commands and ranges | V10-A-10e | delay 3000 ms |  |  | 3000 | - | SKIP | a delay makes no claim about the sensor - 4096 / 3200 = 1.28 s capture |
| V10-A - New BLE commands and ranges | V10-A-10f | ROUTINE LIVEDATA RESULTS | /\bCOMPLETE\b/ | ACK routine livedata = COMPLETE | 40 | 45000 ms, Timeout cell | PASS |  |
| V10-A - New BLE commands and ranges | V10-A-10g | RD LIVEDATA-SAMP-SCALE | /^ACK rd livedata-samp-scale = [0-3]$/ | ACK rd livedata-samp-scale = 0 | 40 | 45000 ms, Timeout cell | PASS | 1 reply frame(s) - Scale index of the capture; record |
| V10-A - New BLE commands and ranges | V10-A-10h | WR ABORT | ACK wr abort | ACK wr abort | 40 | 45000 ms, Timeout cell | PASS | Releases the live-data hold |
| V10-B - Configuration profiles and persistence | V10-B-02a | ROUTINE CONFIG START ROPING | ACK routine config = ROPING | ACK routine config = ROPING | 250 | 45000 ms, Timeout cell | PASS | 1 reply frame(s) - Profile only; mode unchanged |
| V10-B - Configuration profiles and persistence | V10-B-02b | RD DETECT-VELRSS | ACK rd detect-velrss = 20 0.1 mm/s | ACK rd detect-velrss = 20 0.1 mm/s | 40 | 45000 ms, Timeout cell | PASS |  |
| V10-B - Configuration profiles and persistence | V10-B-02c | RD RMS-ODR | ACK rd rms-odr = 6400 Hz | ACK rd rms-odr = 6400 Hz | 30 | 45000 ms, Timeout cell | PASS |  |
| V10-B - Configuration profiles and persistence | V10-B-02d | RD RMS-SAMPLES | ACK rd rms-samples = 1024 Samples | ACK rd rms-samples = 1024 Samples | 30 | 45000 ms, Timeout cell | PASS |  |
| V10-B - Configuration profiles and persistence | V10-B-02e | RD RMS-FMIN | ACK rd rms-fmin = 7 Hz | ACK rd rms-fmin = 7 Hz | 40 | 45000 ms, Timeout cell | PASS |  |
| V10-B - Configuration profiles and persistence | V10-B-02f | RD BATTERY-TIME | ACK rd battery-time = 50 mSec | ACK rd battery-time = 50 mSec | 40 | 45000 ms, Timeout cell | PASS |  |
| V10-B - Configuration profiles and persistence | V10-B-03a | ROUTINE CONFIG START DEFAULT | ACK routine config = DEFAULT | ACK routine config = DEFAULT | 270 | 45000 ms, Timeout cell | PASS | 1 reply frame(s) |
| V10-B - Configuration profiles and persistence | V10-B-03b | RD CONFIG | ACK rd config = DEFAULT | ACK rd config = DEFAULT | 40 | 45000 ms, Timeout cell | PASS |  |
| V10-B - Configuration profiles and persistence | V10-B-03c | RD DETECT-VELRSS | ACK rd detect-velrss = 20 0.1 mm/s | ACK rd detect-velrss = 20 0.1 mm/s | 40 | 45000 ms, Timeout cell | PASS |  |
| V10-B - Configuration profiles and persistence | V10-B-03d | RD RMS-ODR | ACK rd rms-odr = 6400 Hz | ACK rd rms-odr = 6400 Hz | 40 | 45000 ms, Timeout cell | PASS |  |
| V10-B - Configuration profiles and persistence | V10-B-03e | RD RMS-SAMPLES | ACK rd rms-samples = 1024 Samples | ACK rd rms-samples = 1024 Samples | 30 | 45000 ms, Timeout cell | PASS |  |
| V10-B - Configuration profiles and persistence | V10-B-03f | RD RMS-FMIN | ACK rd rms-fmin = 7 Hz | ACK rd rms-fmin = 7 Hz | 60 | 45000 ms, Timeout cell | PASS |  |
| V10-B - Configuration profiles and persistence | V10-B-03g | RD BATTERY-TIME | ACK rd battery-time = 50 mSec | ACK rd battery-time = 50 mSec | 60 | 45000 ms, Timeout cell | PASS |  |
| V10-B - Configuration profiles and persistence | V10-B-03h | ROUTINE CONFIG START BATTERY | ACK routine config = BATTERY | ACK routine config = BATTERY | 250 | 45000 ms, Timeout cell | PASS | 1 reply frame(s) |
| V10-B - Configuration profiles and persistence | V10-B-03i | RD CONFIG | ACK rd config = BATTERY | ACK rd config = BATTERY | 40 | 45000 ms, Timeout cell | PASS | Was Battery Saver (TX-908) |
| V10-B - Configuration profiles and persistence | V10-B-03j | RD DETECT-VELRSS | ACK rd detect-velrss = 20 0.1 mm/s | ACK rd detect-velrss = 20 0.1 mm/s | 40 | 45000 ms, Timeout cell | PASS |  |
| V10-B - Configuration profiles and persistence | V10-B-03k | RD RMS-ODR | ACK rd rms-odr = 6400 Hz | ACK rd rms-odr = 6400 Hz | 40 | 45000 ms, Timeout cell | PASS |  |
| V10-B - Configuration profiles and persistence | V10-B-03l | RD RMS-SAMPLES | ACK rd rms-samples = 1024 Samples | ACK rd rms-samples = 1024 Samples | 40 | 45000 ms, Timeout cell | PASS |  |
| V10-B - Configuration profiles and persistence | V10-B-03m | RD RMS-FMIN | ACK rd rms-fmin = 7 Hz | ACK rd rms-fmin = 7 Hz | 40 | 45000 ms, Timeout cell | PASS |  |
| V10-B - Configuration profiles and persistence | V10-B-03n | RD BATTERY-TIME | ACK rd battery-time = 50 mSec | ACK rd battery-time = 50 mSec | 30 | 45000 ms, Timeout cell | PASS |  |
| V10-B - Configuration profiles and persistence | V10-B-03o | ROUTINE CONFIG START PERFORMANCE | ACK routine config = PERFORMANCE | ACK routine config = PERFORMANCE | 270 | 45000 ms, Timeout cell | PASS | 1 reply frame(s) |
| V10-B - Configuration profiles and persistence | V10-B-03p | RD CONFIG | ACK rd config = PERFORMANCE | ACK rd config = PERFORMANCE | 50 | 45000 ms, Timeout cell | PASS |  |
| V10-B - Configuration profiles and persistence | V10-B-03q | RD DETECT-VELRSS | ACK rd detect-velrss = 20 0.1 mm/s | ACK rd detect-velrss = 20 0.1 mm/s | 40 | 45000 ms, Timeout cell | PASS |  |
| V10-B - Configuration profiles and persistence | V10-B-03r | RD RMS-ODR | ACK rd rms-odr = 6400 Hz | ACK rd rms-odr = 6400 Hz | 40 | 45000 ms, Timeout cell | PASS |  |
| V10-B - Configuration profiles and persistence | V10-B-03s | RD RMS-SAMPLES | ACK rd rms-samples = 1024 Samples | ACK rd rms-samples = 1024 Samples | 40 | 45000 ms, Timeout cell | PASS |  |
| V10-B - Configuration profiles and persistence | V10-B-03t | RD RMS-FMIN | ACK rd rms-fmin = 7 Hz | ACK rd rms-fmin = 7 Hz | 40 | 45000 ms, Timeout cell | PASS |  |
| V10-B - Configuration profiles and persistence | V10-B-03u | RD BATTERY-TIME | ACK rd battery-time = 50 mSec | ACK rd battery-time = 50 mSec | 30 | 45000 ms, Timeout cell | PASS |  |
| V10-B - Configuration profiles and persistence | V10-B-03v | ROUTINE CONFIG START ALIVE | ACK routine config = ALIVE | ACK routine config = ALIVE | 250 | 45000 ms, Timeout cell | PASS | 1 reply frame(s) |
| V10-B - Configuration profiles and persistence | V10-B-03w | RD CONFIG | ACK rd config = ALIVE | ACK rd config = ALIVE | 310 | 45000 ms, Timeout cell | PASS |  |
| V10-B - Configuration profiles and persistence | V10-B-03x | RD DETECT-VELRSS | ACK rd detect-velrss = 20 0.1 mm/s | ACK rd detect-velrss = 20 0.1 mm/s | 30 | 45000 ms, Timeout cell | PASS |  |
| V10-B - Configuration profiles and persistence | V10-B-03y | RD RMS-ODR | ACK rd rms-odr = 6400 Hz | ACK rd rms-odr = 6400 Hz | 30 | 45000 ms, Timeout cell | PASS |  |
| V10-B - Configuration profiles and persistence | V10-B-03z | RD RMS-SAMPLES | ACK rd rms-samples = 1024 Samples | ACK rd rms-samples = 1024 Samples | 30 | 45000 ms, Timeout cell | PASS |  |
| V10-B - Configuration profiles and persistence | V10-B-03za | RD RMS-FMIN | ACK rd rms-fmin = 7 Hz | ACK rd rms-fmin = 7 Hz | 30 | 45000 ms, Timeout cell | PASS |  |
| V10-B - Configuration profiles and persistence | V10-B-03zb | RD BATTERY-TIME | ACK rd battery-time = 50 mSec | ACK rd battery-time = 50 mSec | 60 | 45000 ms, Timeout cell | PASS |  |
| V10-B - Configuration profiles and persistence | V10-B-04a | WR RMS-FMIN 8 | ACK wr rms-fmin 8 Hz | ACK wr rms-fmin 8 Hz | 270 | 45000 ms, Timeout cell | PASS | One V10.01 item off the ALIVE profile |
| V10-B - Configuration profiles and persistence | V10-B-04w | delay 45000 ms |  |  | 45000 | - | SKIP | a delay makes no claim about the sensor - The sensor stalls after a parameter write |
| V10-B - Configuration profiles and persistence | V10-B-04b | RD CONFIG | ACK rd config = CUSTOM | ACK rd config = CUSTOM | 60 | 45000 ms, Timeout cell | PASS |  |
| V10-B - Configuration profiles and persistence | V10-B-05a | ROUTINE CONFIG START FACTORY | ACK routine config = FACTORY | ACK routine config = FACTORY | 270 | 45000 ms, Timeout cell | PASS | 1 reply frame(s) |
| V10-B - Configuration profiles and persistence | V10-B-05b | WR DETECT-VELRSS 55 | ACK wr detect-velrss 55 0.1 mm/s | ACK wr detect-velrss 55 0.1 mm/s | 250 | 45000 ms, Timeout cell | PASS | Slot 49 |
| V10-B - Configuration profiles and persistence | V10-B-05c | WR RMS-ODR 3200 | ACK wr rms-odr 3200 Hz | ACK wr rms-odr 3200 Hz | 250 | 45000 ms, Timeout cell | PASS | Slot 45 |
| V10-B - Configuration profiles and persistence | V10-B-05d | WR RMS-SAMPLES 2048 | ACK wr rms-samples 2048 Samples | ACK wr rms-samples 2048 Samples | 250 | 45000 ms, Timeout cell | PASS | Slot 46 |
| V10-B - Configuration profiles and persistence | V10-B-05e | WR RMS-FMIN 10 | ACK wr rms-fmin 10 Hz | ACK wr rms-fmin 10 Hz | 270 | 45000 ms, Timeout cell | PASS | Slot 47 |
| V10-B - Configuration profiles and persistence | V10-B-05f | WR BATTERY-TIME 200 | ACK wr battery-time 200 mSec | ACK wr battery-time 200 mSec | 250 | 45000 ms, Timeout cell | PASS | Slot 48 |
| V10-B - Configuration profiles and persistence | V10-B-05g | WR TWFA-SCALING LOW | ACK wr twfa-scaling LOW | ACK wr twfa-scaling LOW | 250 | 45000 ms, Timeout cell | PASS | Slot 25 |
| V10-B - Configuration profiles and persistence | V10-B-05h | WR TWFB-SCALING MEDIUM | ACK wr twfb-scaling MEDIUM | ACK wr twfb-scaling MEDIUM | 240 | 45000 ms, Timeout cell | PASS | Slot 35 |
| V10-B - Configuration profiles and persistence | V10-B-05i | WR INTERFRAME-CONST DISABLE | ACK wr interframe-const DISABLE | ACK wr interframe-const DISABLE | 1030 | 45000 ms, Timeout cell | PASS | Slot 44, neighbour below |
| V10-B - Configuration profiles and persistence | V10-B-05j | WR PERMUTE-METHOD POLY | ACK wr permute-method POLY | ACK wr permute-method POLY | 270 | 45000 ms, Timeout cell | PASS | Slot 50, neighbour above |
| V10-B - Configuration profiles and persistence | V10-B-05w | delay 45000 ms |  |  | 45000 | - | SKIP | a delay makes no claim about the sensor - Let the last write reach NVM |
| V10-B - Configuration profiles and persistence | V10-B-05k | ECURESET HARD | <disconnect> | <disconnect> | 140 | 15000 ms, Timeout cell | PASS | Stands in for the power cycle |
| V10-B - Configuration profiles and persistence | V10-B-05l | connect 5C168B |  | linked to KAPPA_5C168B_V11.05.0000P CE:CD:99:EE:91:C1 | 15580 | 30000 ms, Timeout cell | SKIP | linked to KAPPA_5C168B_V11.05.0000P CE:CD:99:EE:91:C1 |
| V10-B - Configuration profiles and persistence | V10-B-05m | RD DETECT-VELRSS | ACK rd detect-velrss = 55 0.1 mm/s | ACK rd detect-velrss = 55 0.1 mm/s | 1070 | 45000 ms, Timeout cell | PASS |  |
| V10-B - Configuration profiles and persistence | V10-B-05n | RD RMS-ODR | ACK rd rms-odr = 3200 Hz | ACK rd rms-odr = 3200 Hz | 220 | 45000 ms, Timeout cell | PASS |  |
| V10-B - Configuration profiles and persistence | V10-B-05o | RD RMS-SAMPLES | ACK rd rms-samples = 2048 Samples | ACK rd rms-samples = 2048 Samples | 60 | 45000 ms, Timeout cell | PASS |  |
| V10-B - Configuration profiles and persistence | V10-B-05p | RD RMS-FMIN | ACK rd rms-fmin = 10 Hz | ACK rd rms-fmin = 10 Hz | 40 | 45000 ms, Timeout cell | PASS |  |
| V10-B - Configuration profiles and persistence | V10-B-05q | RD BATTERY-TIME | ACK rd battery-time = 200 mSec | ACK rd battery-time = 200 mSec | 40 | 45000 ms, Timeout cell | PASS |  |
| V10-B - Configuration profiles and persistence | V10-B-05r | RD TWFA-SCALING | ACK rd twfa-scaling = LOW (16 g) | ACK rd twfa-scaling = LOW (16 g) | 40 | 45000 ms, Timeout cell | PASS |  |
| V10-B - Configuration profiles and persistence | V10-B-05s | RD TWFB-SCALING | ACK rd twfb-scaling = MEDIUM (32 g) | ACK rd twfb-scaling = MEDIUM (32 g) | 40 | 45000 ms, Timeout cell | PASS |  |
| V10-B - Configuration profiles and persistence | V10-B-05t | RD INTERFRAME-CONST | ACK rd interframe-const = DISABLED | ACK rd interframe-const = DISABLED | 40 | 45000 ms, Timeout cell | PASS |  |
| V10-B - Configuration profiles and persistence | V10-B-05u | RD PERMUTE-METHOD | ACK rd permute-method = POLY | ACK rd permute-method = POLY | 40 | 45000 ms, Timeout cell | PASS |  |
| V10-B - Configuration profiles and persistence | V10-B-05x | ROUTINE CONFIG START FACTORY | ACK routine config = FACTORY | ACK routine config = FACTORY | 250 | 45000 ms, Timeout cell | PASS | Restore |
| V10-B - Configuration profiles and persistence | V10-B-05y | WR INTERFRAME-CONST ENABLE | ACK wr interframe-const ENABLE | ACK wr interframe-const ENABLE | 240 | 45000 ms, Timeout cell | PASS | Not in any profile; restore by hand |
| V10-D-09 - RMS-SAMPLES not a power of two | V10-D-09a | WR RMS-SAMPLES 3000 | NACK wr rms-samples 3000 INVALID VALUE | NACK wr rms-samples 3000 INVALID VALUE | 60 | 45000 ms, Timeout cell | PASS | 1 reply frame(s) - TX-1069; the BLE refusal is done by TX-1140 |
| V10-D-09 - RMS-SAMPLES not a power of two | V10-D-09b | RD RMS-SAMPLES | ACK rd rms-samples = 1024 Samples | ACK rd rms-samples = 1024 Samples | 40 | 45000 ms, Timeout cell | PASS | Unchanged |
| V10-D-09 - RMS-SAMPLES not a power of two | V10-D-09c | ECURESET HARD | <disconnect> | <disconnect> | 130 | 15000 ms, Timeout cell | PASS |  |
| V10-D-09 - RMS-SAMPLES not a power of two | V10-D-09d | connect 5C168B |  | linked to KAPPA_5C168B_V11.05.0000P CE:CD:99:EE:91:C1 | 16870 | 30000 ms, Timeout cell | SKIP | linked to KAPPA_5C168B_V11.05.0000P CE:CD:99:EE:91:C1 |
| V10-D-09 - RMS-SAMPLES not a power of two | V10-D-09e | delay 60000 ms |  |  | 60000 | - | SKIP | a delay makes no claim about the sensor - Past the boot RMS capture and one 45 s FACTORY detect capture |
| V10-D-09 - RMS-SAMPLES not a power of two | V10-D-09f | RD RMS-SAMPLES | ACK rd rms-samples = 1024 Samples | ACK rd rms-samples = 1024 Samples | 50 | 45000 ms, Timeout cell | PASS | 1 reply frame(s) - Still answering, value kept |
| Restore | Z-1 | ROUTINE CONFIG START FACTORY | ACK routine config = FACTORY | ACK routine config = FACTORY | 250 | 45000 ms, Timeout cell | PASS | Leave the unit in a known state |
| Restore | Z-2 | RD MODE | ACK rd mode = NORMAL | ACK rd mode = NORMAL | 40 | 45000 ms, Timeout cell | PASS |  |
| Restore | Z-3 | disconnect |  |  | - | - | SKIP | link closed |
