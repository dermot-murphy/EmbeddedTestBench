# Bench test report: TX-988 routine START refusals are NACKs

| Field | Value |
|---|---|
| Result | **PASS** |
| Bench | Bench PC (Windows) |
| Specification | U:\GitHub\EmbeddedTestBench_Kepler\innovateuk-sensor-V11.05.0000\software\test\bench\tx_988_routine_start_refusals_nack\tx_988_routine_start_refusals_nack.yaml |
| benchtools | 0.05.0000 at d62a424d0675 |
| Parameters | boot_s = 10.0, capture_end_s = 3.0, connect_s = 60.0, frame_window_s = 1.5, reply_timeout_s = 45.0, reset_drop_s = 6.0, runspd_end_s = 10.0, scan_s = 20.0, sensor_address = CE:CD:99:EE:91:C1 |
| Started | 2026-12-14T13:28:42+00:00 |
| Duration | 65.22 s |
| Tests | 4 passed, 0 failed, 0 errored, 0 skipped (of 4) |

## Instruments

| Alias | Event | Driver | Model | Firmware | Resource |
|---|---|---|---|---|---|
| dongle | BLE | NordicDongle | PCA10059 | 1.8.0 (built 2026-11-17T09:36:12Z) | COM10 |

## Requirements verified

| Requirement | Result |
|---|---|
| SR-222 | PASS |
| SR-223 | PASS |

## All tests

### 1 Bad parameters answer NACK BAD PARAM and start nothing

Result: **PASS** | Requirement: SR-222 | Duration: 2.160 s

| Measurement | Value | Limit | Result |
|---|---|---|---|
| assist_missing_nack | NACK routine assist BAD PARAM | = "NACK routine assist BAD PARAM" | PASS |
| assist_missing_one_frame | 1 | = 1 | PASS |
| assist_interval_low_nack | NACK routine assist BAD PARAM | = "NACK routine assist BAD PARAM" | PASS |
| eol_missing_nack | NACK rd eol BAD PARAM | = "NACK rd eol BAD PARAM" | PASS |
| eol_period_high_nack | NACK rd eol BAD PARAM | = "NACK rd eol BAD PARAM" | PASS |
| livedata_missing_nack | NACK routine livedata BAD PARAM | = "NACK routine livedata BAD PARAM" | PASS |
| livedata_odr_low_nack | NACK routine livedata BAD PARAM | = "NACK routine livedata BAD PARAM" | PASS |
| screen_rate_nack | NACK routine screen BAD PARAM | = "NACK routine screen BAD PARAM" | PASS |
| assist_not_started | NACK routine assist NOT STARTED | = "NACK routine assist NOT STARTED" | PASS |
| eol_not_started | NACK rd eol NOT STARTED | = "NACK rd eol NOT STARTED" | PASS |
| livedata_not_started | NACK routine livedata NOT STARTED | = "NACK routine livedata NOT STARTED" | PASS |
| screen_not_started | NACK routine screen NOT STARTED | = "NACK routine screen NOT STARTED" | PASS |

### 2 While Install Assist runs the other starts answer NACK with the reason

Result: **PASS** | Requirement: SR-223 | Duration: 2.339 s

| Measurement | Value | Limit | Result |
|---|---|---|---|
| assist_started | ACK routine assist = STARTED | = "ACK routine assist = STARTED" | PASS |
| assist_again_nack | NACK routine assist ALREADY RUNNING | = "NACK routine assist ALREADY RUNNING" | PASS |
| assist_again_one_frame | 1 | = 1 | PASS |
| eol_during_assist_nack | NACK rd eol INSTALL ASSIST ACTIVE | = "NACK rd eol INSTALL ASSIST ACTIVE" | PASS |
| screen_during_assist_nack | NACK routine screen INSTALL ASSIST ACTIVE | = "NACK routine screen INSTALL ASSIST ACTIVE" | PASS |
| assist_still_running | ACK routine assist = RUNNING | = "ACK routine assist = RUNNING" | PASS |
| assist_stopped_reply | ACK routine stop = ALL STOPPED | = "ACK routine stop = ALL STOPPED" | PASS |
| assist_stopped | ACK routine assist = STOPPED | = "ACK routine assist = STOPPED" | PASS |
| eol_refusal_started_nothing | NACK rd eol NOT STARTED | = "NACK rd eol NOT STARTED" | PASS |

### 3 While the EOL RF test runs the other starts answer NACK with the reason

Result: **PASS** | Requirement: SR-223 | Duration: 1.921 s

| Measurement | Value | Limit | Result |
|---|---|---|---|
| eol_started | ACK rd eol = RF TESTING STARTED | = "ACK rd eol = RF TESTING STARTED" | PASS |
| assist_during_eol_nack | NACK routine assist EOL ACTIVE | = "NACK routine assist EOL ACTIVE" | PASS |
| eol_again_nack | NACK rd eol ALREADY RUNNING | = "NACK rd eol ALREADY RUNNING" | PASS |
| screen_during_eol_nack | NACK routine screen EOL ACTIVE | = "NACK routine screen EOL ACTIVE" | PASS |
| screen_during_eol_one_frame | 1 | = 1 | PASS |
| eol_stopped_reply | ACK routine stop = ALL STOPPED | = "ACK routine stop = ALL STOPPED" | PASS |
| eol_stopped | ACK rd eol = RF TEST STOPPED | = "ACK rd eol = RF TEST STOPPED" | PASS |
| screen_refusals_started_nothing | NACK routine screen NOT STARTED | = "NACK routine screen NOT STARTED" | PASS |

### 4 Accepted LiveData and Running Speed starts still answer ACK STARTED

Result: **PASS** | Requirement: SR-223 | Duration: 13.290 s

| Measurement | Value | Limit | Result |
|---|---|---|---|
| livedata_started | ACK routine livedata = STARTED | = "ACK routine livedata = STARTED" | PASS |
| livedata_complete | ACK routine livedata = COMPLETE | = "ACK routine livedata = COMPLETE" | PASS |
| hold_released | ACK wr abort | = "ACK wr abort" | PASS |
| runspd_started | ACK routine runspd = STARTED | = "ACK routine runspd = STARTED" | PASS |
| runspd_complete | ACK routine runspd = COMPLETE | = "ACK routine runspd = COMPLETE" | PASS |

