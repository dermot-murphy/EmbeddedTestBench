<img src="../../assets/brand/svg/logos/embeddedtestbench-logo-compact.svg" alt="Embedded Test Bench" width="240">

# Software Detailed Design

*Automotive SPICE® PAM v4.0 | SWE.3 Software Detailed Design and Unit Construction*

---

## 1. Document Identification & Control

| Field | Value | Field | Value |
|---|---|---|---|
| **Document ID** | ETB-SWE3-001 | **Version** | [latest, §2](#2-revision-history) |
| **Project** | Embedded Test Bench | **Date** | [latest, §2](#2-revision-history) |
| **Status** | [by location, ETB-SUP1-001 §6.3](EmbeddedTestBench_SUP1_Quality_Assurance_Plan.md#63-document-status) | **Classification** | Internal |
| **Author** | Claude | **Reviewer** | Dermot Murphy |
| **Approver** | Dermot Murphy | **Related Process** | SWE.3 |

> **Note — Reviewer independence (ETB-DEV-002):** The Reviewer and Approver are the same person (Dermot Murphy). This is accepted under deviation record **ETB-DEV-002** (`docs/aspice/EmbeddedTestBench_DEV002_Independent_Review_Deviation.md`) on the basis that Embedded Test Bench has a single human team member.

---

## 2. Revision History

| Version | Date | Author | Description of Change |
|---|---|---|---|
| 0.1 | 2026-09-19 | Claude | Initial |
| 0.2 | 2026-09-23 | Claude | Design units added for the TTi 1604: DMM-DD-CONST, DMM-DD-PROTO, DMM-DD-DMM, DMM-DD-SIM, DMM-DD-CLI. |
| 0.3 | 2026-09-25 | Claude | BLE-DD-SCRIPT narrowed to reading, with variables, connect, timeouts and `<disconnect>`; BLE-DD-SCRIPTRUN added for running, results in priority order and the event log; BLE-DD-CMD gains the connect and reply timeouts, and BLE-DD-CMDARGS is added (#46, #48). |
| 0.4 | 2026-09-26 | Claude | CORE-DD-TRANSPORT gains the separate read terminator and CORE-DD-SERIAL the timeout guard (#61). PSU-DD-CONST, -PSU and -SIM describe the protocol as captured from a real supply, and the rejection of out-of-range settings (#61, #64). References TB-IF-001 and TB-SWE3-002 (#63). Header version brought into line with this history. |
| 0.5 | 2026-09-30 | Claude | Section 5.8 added: 14 PICO design units for the Pico 2 + SHT30-D thermometer and its firmware; RUN renumbered 5.9. Identifiers follow TB-STY-001 as checked by CStyleCheck (#104). |
| 0.6 | 2026-10-02 | Claude | #115: CORE-DD-TRANSPORT gains `read_available` and `discard_input`; CORE-DD-SERIAL and CORE-DD-MOCK extend `discard_input`, and the mock transport gives a virtual-clock simulator its timeout. DMM-DD-CONST, -PROTO, -DMM and -SIM revised for the stream read, frame validation, the derived resistance multiplier, confirmation from the readings, ranges, fresh measurement, the frequency gate and the simulator's reading rate. |
| 0.7 | 2026-10-02 | Claude | #116: CORE-DD-PATHS added - drivers declare which arguments are input files, and a relative one is found beside the file that names it, then in the working directory, then in the checkout. RUN-DD-BENCH resolves declared bench options; RUN-DD-RUNNER resolves declared step arguments. CORE count 16 → 17. |
| 0.8 | 2026-10-02 | Claude | #124: BLE-DD-CLI - `--select` resolves an address, a name or part of one through `select_by_name`, with an unfiltered rescan when the case-sensitive firmware filter hears nothing; `cmd --addr` selects; `--addr` and `--select` are mutually exclusive. |
| 0.9 | 2026-10-02 | Claude | #126: CORE-DD-EVENTS - event names per instrument (`EventSource`, `SourceLogger`, `connecting_as`, `validate_source_name`), upper-case defaults with `TEMP`; CORE-DD-INSTRUMENT - `EVENT_SOURCE`, `event_source`, `_adopt`; RUN-DD-SPEC, RUN-DD-BENCH and RUN-DD-REPORT - names from the specification and the bench. |
| 1.0 | 2026-10-03 | Claude | #127: PICO-DD-FLASH added - `Uf2Image`, the operating-system seams (drive discovery per system, the 1200-baud touch, the copy), `PicoFlasher` and the simulated board `SimulatedRp2350`. PICO-DD-CLI gains the `flash` sub-command, run without connecting first; PICO-DD-SIM gains the `on_bootloader` hook. PICO count 14 → 15. PICO-DD-FLASH: `touch_1200()` returns an error from the port as a note instead of raising, found on a real Pico 2 on Windows, and the 1200-baud reset is recorded as confirmed on hardware (PICO-OPEN-05). |
| 1.1 | 2026-10-03 | Claude | #131: the Pico thermometer's `rd` command set. PICO-DD-PROTOCOL (`rd` replies, `ecureset`, `PROTO_VERSION` 2.0), PICO-DD-VERSION (name, copyright, `V1.00.0000`, the injected commit SHA), PICO-DD-TEXT (`text_centi`), PICO-DD-PARSER (`cmd_rd`, handlers write the whole reply), PICO-DD-MAIN, PICO-DD-BUILD (SHA injection and re-configure on a new commit), PICO-DD-TEST, PICO-DD-CONST, PICO-DD-DRIVER (`rd`, `NoReadingError`, `RdRefusedError`; the raw-word cross-check removed), PICO-DD-SIM and PICO-DD-CLI (`info`, `rd`, `ecureset`) revised. With #127 merged, PICO-DD-FLASH revised to confirm the new build by `rd`: `Uf2Image` reads the firmware name, the version and the commit SHA from the image in place of the title and the build date, the checks are `name`, `version` and `sha`, `--expect-version` takes `VX.YY.ZZZZ`, and `SimulatedRp2350` takes the image's version and SHA. |
| 1.2 | 2026-10-03 | Claude | #134: RUN-DD-RUNNER - `run(spec, selection)`, `NOT_SELECTED` and `check_selection`; RUN-DD-RESULTS `RunRecord.selection`; RUN-DD-CLI `--test`. |
| 1.3 | 2026-10-03 | Claude | #135: CORE-DD-EVENTS - `log_event`, `jsonable`, `MAX_ITEMS`, and the `kind` and `data` fields; RUN-DD-RUNNER - the structured run, test case and step records. |
| 1.4 | 2026-10-03 | Claude | #136: RUN-DD-CONTROL added - `RunControl`, `Command`, `ControlServer`; RUN-DD-RUNNER obeys it between steps (`_run_tests`, `_restart`, `_restart_refusal`, `_Interrupted`); RUN-DD-CLI `--control`. |
| 1.5 | 2026-10-03 | Claude | #137: §5.10 VIEW added - VIEW-DD-STATE, VIEW-DD-SERVER and VIEW-DD-PAGE, the test run viewer. |
| 1.6 | 2026-10-03 | Claude | #138: VIEW-DD-TRAFFIC added - `classify`, `Traffic`, `PsuPanel`, `JlinkPanel`, `panel_for`, `Hub.instruments`, `/api/instruments`; VIEW-DD-PAGE gains the Instruments tab and a step's traffic. |
| 1.7 | 2026-10-03 | Claude | #139: S2LP-DD-S2LP `_record` logs `rf_packet`; VIEW-DD-RADIO added (`RfFrames`, `BleAir`, `parse_fields`, `/api/radio`, `/api/ble`); VIEW-DD-PAGE gains the RF and BLE tabs. |
| 1.8 | 2026-10-03 | Claude | #140: CORE-DD-EVENTS `log_reading`; PSU-DD-PSU, PICO-DD-DRIVER and DMM-DD-DMM log readings; VIEW-DD-GRAPHS added (`Readings`, `advertising`, `step_markers`, `/api/graphs`, `graphs.js`); the GET API is a table of handlers (`_GET_API`). |
| 1.9 | 2026-10-03 | Claude | #148: VIEW-DD-TAGS added (`Tagger`, `sensor_of`); VIEW-DD-PAGE's Event log tab gains pause and resume and its filters. |
| 1.10 | 2026-10-03 | Claude | #149: VIEW-DD-STATUS added (`InstrumentStatus`, `progress`, `_expected`, `/api/status`, `status.js`). |
| 1.11 | 2026-10-03 | Claude | #141: VIEW-DD-SERVER - access token, sign-in cookie, read-only, HTTPS, `_POST_API`. |
| 1.12 | 2026-10-03 | Claude | #151: S2LP-DD-KEPLER - the decoder checked against the sensor firmware point by point; RESPONSE corrected; `kepler_tables.py` added. |
| 1.13 | 2026-10-03 | Claude | #152: VIEW-DD-KEPLER added (`KeplerView`, `byte_roles`, `header_rows`, `payload_rows`, `CONFIG_GROUPS`, `/api/kepler`, `kepler.js`). |
| 1.14 | 2026-10-03 | Claude | #153: VIEW-DD-SENSOR added (`SensorSeries`, `to_mg`, `to_mm_s`, `/api/sensor`); `lineChart` takes its container and shows raw counts; RF sub-tabs Environment, Short Interval and Ticks. |
| 1.15 | 2026-10-03 | Claude | #154: VIEW-DD-TWF added (`TwfAssembler`, `spectrum`, `fill_gaps`, `/api/twf`); `lineChart` breaks at nulls, clips to its span, and labels ms or Hz. |
| 1.16 | 2026-10-03 | Claude | #155: VIEW-DD-DIAG added (`Diagnostics`, `SyncTracker`, `/api/diagnostics`, `/api/diagnostics/reset`). |
| 1.17 | 2026-10-03 | Claude | #156: VIEW-DD-REPORT added (`NotesStore`, `build_report`, `svg_chart`, `/api/notes`, `/api/report`, `notes.js`); VIEW-DD-SENSOR sorts its points by time. |
| 1.18 | 2026-10-03 | Claude | #157: S2LP-DD-S2LP `read_setup`; RUN-DD-CONTROL `READ_SETUP`; VIEW-DD-STGUI added (`StGui`, `rf_setup_rows`, `register_rows`, `regs_text`, `st_row`). |
| 1.19 | 2026-10-04 | Claude | #183: product renamed to Embedded Test Bench - document file name prefix `EmbeddedTestBench_`, identifier prefix `ETB-` (was `TB-`), product name in prose. Earlier revision rows keep the names in use when they were written. |
| 1.20 | 2026-10-05 | Claude | #204: Review & Approval table points to the merge of the pull request that last changed the document, which is the review and approval (ETB-SUP8-001 §5.7); no per-change signatures or dates. |
| 1.21 | 2026-10-05 | Claude | #177: JLINK-DD-PROBE - `reset(halt=False)` resumes the core with `run()` after `monitor reset 0`, which halts it on a real probe. JLINK-DD-SIM - every `monitor reset` leaves the simulated core halted, replacing D-39's reset-and-run model. |
| 1.22 | 2026-10-05 | Claude | #178: JLINK-DD-PROBE - `reset` flushes GDB's register cache (`_flush_register_cache`, `maintenance flush register-cache`), since GDB kept the pre-reset registers after `monitor reset`. JLINK-DD-SIM - GDB's register cache is modelled (`register_cache`, `core_registers`). |
| 1.23 | 2026-10-05 | Claude | #194: the compact brand logo added above the title, the same line in every controlled document (ETB-SUP8-001 §6.3). |
| 1.24 | 2026-10-05 | Claude | #180: BLE-DD-DONGLE - `open_link` tries a link that fails to establish (0x3E) again, up to `CONNECT_ATTEMPTS`, logging each failed attempt (`LinkLostError`, `_open_link_once`); BLE-DD-SCRIPTRUN - a `connect` step asks `open_link` for one attempt per try and logs each failed one; BLE-DD-CONST gains `CONNECT_ATTEMPTS` and `REASON_NOT_ESTABLISHED`; BLE-DD-SIM gains `not_established`. |
| 1.25 | 2026-10-06 | Claude | #60: BLE-DD-SCRIPT - timeouts by command prefix (`PrefixTimeout`, `longest_prefix`), resolved when the variables bind and applied as each row is read; BLE-DD-SCRIPTRUN - each result carries the timeout that applied and why (`StepResult.timeout_s`, `timeout_from`), shown in the report and the event log; BLE-DD-CLI - `script --timeout PREFIX=MS`. |
| 1.26 | 2026-10-22 | Claude | #251: BLE-DD-NUS - `disconnect` stops a connection still being made (`sd_ble_gap_connect_cancel`, `+disc reason=cancelled`), and drops a link completed before the cancel; BLE-DD-CMD - `connect` during one answers `err 7`, and a stack refusal carries `nrf=`; protocol 1.5, firmware 1.5.0. BLE-DD-DONGLE - `open_link` ignores link events from before its `connect` and recovers a refused `connect` (`disconnect`, then `reset` and reselect); `reset` reopens the port. BLE-DD-CONST - `DISCONNECT_EVENT_TIMEOUT` 6 s, `CONNECT_RECOVERABLE`, `DONGLE_RESET_SETTLE`; BLE-DD-SIM - `connect_outcome="pending"`. |
| 1.27 | 2026-10-22 | Claude | #256: BLE-DD-TIMESTAMP - `timestamp_format_us` writes a 64-bit count as decimal text, and every timestamp is printed through it with `%s`, because newlib-nano has no long long conversion; firmware 1.5.1. |
| 1.28 | 2026-10-22 | Claude | #241: BLE-DD-SCANNER - names up to 31 bytes (`PROTO_MAX_NAME` 32), and each sensor keeps the latest scan response and the company ID from either payload; BLE-DD-CMD - `+sensor` reports `mfr=` and `sr=`; protocol 1.6, firmware 1.6.0. BLE-DD-DONGLE - `Sensor.manufacturer_id`, `Sensor.scan_response`; BLE-DD-SIM - `SimulatedSensor.scan_response`. |
| 1.29 | 2026-10-22 | Claude | #121: BLE-DD-SIMWORLD and BLE-DD-KEPLERSIM added - a simulated Kepler sensor 5C1712 shared by the simulated dongle (`KeplerResponder`, `SimulatedSensor.responder`), supply (`terminal_volts`) and probe (`periodic_rtt`, `simulated_target`). |
| 1.30 | 2026-10-23 | Claude | #259: JLINK-DD-PROBE - `reset` and `flash` halt a running core first (`_stop_if_running`), since GDB refuses `monitor` commands while it runs. JLINK-DD-SIM - the simulated GDB refuses a `monitor` command while the core runs. |
| 1.31 | 2026-10-23 | Claude | #264: JLINK-DD-PROBE - `restore` programmes an image set in order keeping UICR (`RestoreResult`, `NRF52_UICR`); CORE-DD-PATHS - `resolve_arguments` resolves a list of files item by item. |
| 1.32 | 2026-10-23 | Claude | #244: BLE-DD-DFU (firmware `dfu_client.c`, `cmd_dfu.c`: `dfucp`, `dfupkt`, `+dfu`; protocol 1.7, firmware 1.7.0), BLE-DD-DFUHOST (`dfu.py`, `NordicDongle.send_package`) and BLE-DD-DFUSIM (`dfu_target.py`, the simulated 5C1712 bootloader) added; BLE-DD-CMDARGS gains the hex helpers. |
| 1.33 | 2026-10-23 | Claude | #271: BLE-DD-DFUHOST - each Packet Receipt Notification is checked against what was sent, and an image whose receipt or object CRC does not match is sent again from its init packet up to `retries` times, waiting `create_pause` after each data object's create (0.15 s on the first retry, doubled after; `DfuResult.retries`); `send_package` takes `retries`, `prn` and `create_pause`. BLE-DD-DFUSIM - the simulated bootloader sends receipts, can lose chosen packets (`lose`) and refuse a data object created again (`refuse_recreate`). |
| 1.34 | 2026-10-23 | Claude | #275: BLE-DD-DFUHOST - each bootloader link that fails to establish (0x3E) is tried again up to `connect_attempts` (`CONNECT_ATTEMPTS`), through `_retry_not_established`, the retry `open_link` uses (BLE-DD-DONGLE). |
| 1.35 | 2026-10-24 | Claude | #179: S2LP-DD-TRAFFIC - `restore_defaults` and `power_cycle` forget the interrupt routing, the receive setup and the payload length (`_forget_traffic_setup`), since the register defaults undo all three; the next send or receive sets them up again. |
| 1.36 | 2026-10-24 | Claude | #255: S2LP-DD-KEPLER - FFT2 type version 2 (Kepler TX-1140): FFT ODR, sample count and first bin at 21-26, bins from 27, 111 bytes; chosen by type version, version 1 unchanged. |
| 1.37 | 2026-10-24 | Claude | #287: S2LP-DD-KEPLER - the layout of every frame type is chosen from `LAYOUTS` by its type version; an unknown version is decoded with the nearest known version below it, or the lowest known one, with a warning. |
| 1.38 | 2026-10-24 | Claude | #252: S2LP-DD-TRAFFIC - `kepler_samples`: the copies of one ALIVE differ in the SI-updated bit on V11.00.0000 and V11.01.0000 only; Kepler TX-1049 (V11.02.0000) sends the same bit in every copy; the V10.00.0000 and V10.99.0000 loaders clear it as V11.00 does. |
| 1.39 | 2026-10-24 | Claude | #294: VIEW-DD-SERVER - `ViewerServer.handle_error` logs a client that went away, over HTTP or TLS, as one warning line. |
| 1.40 | 2026-10-25 | Claude | #293: S2LP-DD-SESSION - `commands_sent`; S2LP-DD-TRAFFIC - `_set_aside`, `_put_aside`, `_take_set_aside` (valid while the session's `commands_sent` is unchanged since the stop) and `kepler_frame(since_last=...)`, with the gap between two calls measured on the bench kit (26 to 27 ms); CORE-DD-MOCK - a `keep_buffer` write keeps the simulator's undelivered output. |
| 1.41 | 2026-10-25 | Claude | #210: Version and Date in the identification table are links to the last revision history row, which holds them (ETB-SUP8-001 §6.2). |
| 1.42 | 2026-10-25 | Claude | #238: CORE-DD-PLUGINS added (CORE count 17 → 18, total 76 → 77). S2LP-DD-KEPLER and VIEW-DD-KEPLER moved to `plugins/kepler`; S2LP-DD-TRAFFIC's `dut_samples` and `dut_frame`; VIEW-DD-SERVER's plugin panels, `/api/plugins`, `/api/panel` and `/plugin/`. |
| 1.43 | 2026-10-26 | Claude | #242: RUN-DD-LIMITS: `TextLimit` takes `one_of`, `matches` with a reason, and `ignore_case`; RUN-DD-SPEC: saved values in `min`, `max` and `one_of` (`Expectation.deferred`); RUN-DD-RUNNER: the `compute` step; BLE-DD-DONGLE: `poll_states`. |
| 1.44 | 2026-10-27 | Claude | #299: S2LP-DD-TRAFFIC - `_turn_report_all_on`, `_own_stop_at`, `CLEAN_STOP_IRQS` and the shorter re-arm in `_ready_for_receive`, with the bench evidence, the gap re-measured (11 to 12 ms) and the limits; S2LP-DD-SESSION - `last_stop_acknowledged`. |
| 1.45 | 2026-10-27 | Claude | #308: S2LP-DD-TRAFFIC - the clean-stop count is 2 294 of 2 300, not 1 994. |
| 1.46 | 2026-10-27 | Claude | #122: BLE-DD-SIMWORLD - the air and its clock; BLE-DD-KEPLERSIM - the sensor's radio, its frames, its transmitter settings and the open items; S2LP-DD-SIM - receiving the simulated sensor only when set up for it. |
| 1.47 | 2026-10-28 | Claude | #243: ANA-DD-FRAMES and S2LP-DD-MEASURES added (ANA count 4 → 5, S2LP 13 → 14, total 77 → 79); ANA-DD-SAMPLES - `instants`; S2LP-DD-PACKETS - `monotonic_s`; S2LP-DD-TRAFFIC - `where` and the frame's `monotonic_s`; S2LP-DD-S2LP - `FrameMeasuresMixin`; BLE-DD-SESSION - event `monotonic_s` and `last_disconnect_s`; BLE-DD-DONGLE - `link_times`; S2LP-DD-KEPLER - the `frame_positions` hook. |
| 1.48 | 2026-10-28 | Claude | #274: BLE-DD-DFU - `dfupkt` answers with `piece=`, `pieces=` and `att_mtu=`, every `+dfu` carries `att_mtu=` (`dfu_client_att_mtu`); protocol 1.8, firmware 1.8.0. BLE-DD-DFUHOST - `DfuResult.att_mtu`, `piece_size` and `links`, in the `ble_dfu` record and a session note per image; None from a 1.7 dongle. BLE-DD-DFUSIM - `SimulatedBootloader.att_mtu`, each `dfupkt` split into pieces of it less 3; 5C1712's at 23. |
| 1.49 | 2026-10-28 | Claude | #181: DMM-DD-DMM - blank frames while ranging (`Reading.blank`, `RANGING_TIME`, `measure`), frequency with no signal (`_silent_in_hertz`, `_stalled_in_hertz`), and `_await` reports no reading as none; DMM-DD-SIM - `stalled`, `press_front_panel`, `ranging_frames`. |
| 1.50 | 2026-10-28 | Claude | #247: section 5.9, SER - SER-DD-CONST, SER-DD-DRIVER, SER-DD-CONSOLE, SER-DD-SIM and SER-DD-CLI, the serial capture instrument (total 79 → 84); RUN and VIEW renumbered 5.10 and 5.11; CORE-DD-EVENTS - the default name `SERIAL`. |
| 1.51 | 2026-10-29 | Claude | #247, review of #318: SER-DD-DRIVER - `split_lines` and `_LineState` (CR, LF and CRLF, escaped bytes, `_MAX_LINE_BYTES`), `read_available` in place of `read_message`, a stop event per run and the reader joined (`_join_reader`), a line after the window left out, a port error ending the capture with `error`, `output_lock` and `_show`, the start result taken before the reader starts; SER-DD-CONSOLE - the pattern as sent; SER-DD-SIM - `ending`; SER-DD-CLI - the driver's `output_lock`. |
| 1.52 | 2026-10-29 | Claude | #247, review of #318 round 2: SER-DD-DRIVER - LFCR pairs and the ending after a cut line in `split_lines`, lines timed and windowed by arrival (`_read_lines` returns the time), `_record` keeps nothing once the run has ended, `CaptureBusyError` moved to `errors.py` so the command set can catch it without an import cycle; SER-DD-CONSOLE - `BUSY` from `CaptureBusyError`, a trailing space kept in the pattern. |
| 1.53 | 2026-10-29 | Claude | #247, review of #318 round 3: SER-DD-DRIVER - live lines through a queue to a thread of their own (`_show_until_done`), joined by `wait_capture` and `_join_reader`, so a slow `on_line` does not hold up the reader; SER-DD-CONSOLE - `WR PATTERN OFF` with white space. |
| 1.54 | 2026-10-29 | Claude | #247, review of #318 round 4: SER-DD-DRIVER - `stop` set only on a running run, so close() shows an ended capture's live lines; `read_done` in place of the `None` sentinel; the show queue bounded to `MAX_LINES` with `unshown`; `start_capture` stops or refuses a show thread that outlives the last capture; `wait_capture` warns of one. |
| 1.55 | 2026-10-29 | Claude | #247, review of #318 round 5: SER-DD-DRIVER - the show thread drains after `read_done`, dropped live lines counted in `unshown` and in `summary()`, `_finish_live_output` (bounded, not under `output_lock`) for `close()` and `start_capture`, an abort of an ended capture leaving its lines, `stop_live_output`, `OutputLock`; SER-DD-CLI - Ctrl-C while closing. |
| 1.56 | 2026-10-29 | Claude | #247, review of #318 round 6: SER-DD-DRIVER - `start_capture` leaves the show thread to `_finish_live_output`, `_show` returns whether it showed the line and an overtaken line is counted, `join_thread` joins in `READ_POLL` steps. |
| 1.57 | 2026-11-12 | Claude | #328: the Pico thermometer's indicator LEDs. PICO-DD-PROTOCOL - `wr`, the LED options of `rd`, `PROTO_VERSION` 2.1; PICO-DD-VERSION - `V1.01.0000`; PICO-DD-BOARD - `BOARD_LED_*_PIN`; PICO-DD-HAL - `hal_led_set`, `hal_led_get`, the LEDs off in `hal_init`; PICO-DD-PARSER - `cmd_wr`, `cmd_leds`, `cmd_led_lookup`, `cmd_led_state`, `cmd_value_begin`; PICO-DD-TEST - the fake HAL's LEDs; PICO-DD-CONST, -DRIVER, -SIM and -CLI - the LED constants, `wr`, `WrRefusedError`, `led`, `set_led`, the simulated LEDs and `benchtools thermo wr`. |
| 1.58 | 2026-11-08 | Claude | #202: PICO-DD-FGEN added: the frequency generator, the `wr` and `routine` commands, and the HAL's DAC and PWM functions. |
| 1.59 | 2026-11-12 | Claude | #202: merged with #328 (LEDs). PICO-DD-PROTOCOL - `PROTO_VERSION` 2.2, one `wr` for the LEDs and the generator, the argument counts, `help` in nine lines; PICO-DD-VERSION - `V1.02.0000`; PICO-DD-BOARD - the generator's pins, DIN on GP9, VIN on VBUS and `MUTE` not connected on the bench, `BOARD_DAC_MUTE_PIN` undefined; PICO-DD-HAL and -FGEN - `hal_dac_mute` a no-op without a `MUTE` pin; PICO-DD-PARSER - `cmd_rd` and `cmd_wr` dispatch to the generator; PICO-DD-TEST - `fgen.c` and `cmd_fgen.c` in the host build; PICO-DD-CONST, -DRIVER, -SIM and -CLI - `WR_OPTIONS`, the combined `wr`, `_acknowledged`, `WrRefusedError` a `CommandRefusedError`, the simulator's `V1.02.0000` and `err 2` for an LED with a channel. |
| 1.60 | 2026-11-13 | Claude | #202: PICO-DD-BOARD - `BOARD_DAC_PIO_DIVIDER` 24, `BOARD_DAC_DATA_PIN` 6 and `BOARD_DAC_BCK_PIN` 7 (WSEL GP8), as the owner rewired the bench on 2026-11-13; the DAC board is an Adafruit UDA1334A, with `PLL`, `SF0`, `SF1` and `SCLK` low on the board. PICO-DD-FGEN - the sample rate is 48 828.125 Hz, inside the 16 to 50 kHz range that `SCLK` low selects; the DDS step about 11 µHz. |
| 1.61 | 2026-11-13 | Claude | #330: the Pico 2 SHT30 Temperature Sensor renamed the PICO2 Test Board. §5.8 notes the rename and the user manual (ETB-PICO-002); PICO-DD-PROTOCOL and -VERSION - the name and `V1.00.0000`; PICO-DD-DRIVER - `Pico2TestBoard`, the aliases kept, the bench driver names, `set_led(colour, lit)`; PICO-DD-SIM - default version `V1.00.0000`; PICO-DD-CLI - `benchtools pico2` and the names it still accepts. |
| 1.62 | 2026-11-13 | Claude | #200: section 5.10, PSCOPE - PSCOPE-DD-CONST, PSCOPE-DD-SDK, PSCOPE-DD-SIM, PSCOPE-DD-SCOPE and PSCOPE-DD-CLI, the PicoScope 3000D MSO driver through the `ps3000a` library (total 84 → 89); RUN and VIEW renumbered 5.11 and 5.12; CORE-DD-EVENTS - the default name `PSCOPE`. |
| 1.63 | 2026-11-13 | Claude | #319: CORE-DD-SERIAL - only a bare port name gives up a trailing `:<digits>` as its line rate; a `socket://` or other pyserial URL keeps its port whatever the host. |
| 1.64 | 2026-11-13 | Claude | #313: S2LP-DD-KEPLER - TWF type version 0, the V10.00 firmware's 96-byte layout (no Permute Control byte, counter at 8, 24-bit time taken, no sync attribute, distance order implied), read from the reference project's V10.00.0000 tag; version 1 unchanged. VIEW-DD-KEPLER - `byte_roles` and `header_rows` for a frame whose permute method is implied. |
| 1.65 | 2026-11-14 | Claude | #313: S2LP-DD-KEPLER - the V10.00 TWF's time taken is documented as microseconds in the V10 source (`app_normal.c:1501`, `API_Radio_Field_WaveSampleTimePut`); the timer behind it is not traced (PR #333 review). |
| 1.66 | 2026-11-13 | Claude | #201: VIEW-DD-STEPEVENTS added (`StepEvents`, `category`, `step_view`, `step_query`, `Hub.step`, `/api/step`; `Hub.follow` rebuilds the views named in `_PER_LOG`); VIEW-DD-PAGE - a step's text opens its measurements and events (`toggleStep`, `stepPanel`), in place of its instrument traffic alone. |
| 1.67 | 2026-11-14 | Claude | #201, review of #334: VIEW-DD-STEPEVENTS - a run-wide bound, `KEEP_RUN_RECORDS` (50 000), the oldest steps' records dropped first and counted (`total`, `_start`, `_add`). |
| 1.68 | 2026-11-13 | Claude | #71: JLINK-DD-SEGGER, JLINK-DD-COMMANDER, JLINK-DD-SIMCOMMANDER and JLINK-DD-IMAGE added - the `segger` backend (J-Link Commander command files, RTT Logger), its simulation and the host-side image reader. JLINK-DD-SERVER - `find_jlink_commander`, `find_rtt_logger`. JLINK-DD-CLI - `--backend`, `--commander`, `--rtt-logger`. |
| 1.69 | 2026-11-14 | Claude | #71 review round 1: JLINK-DD-SEGGER - `run` always resumes, `core_is_halted` reads DHCSR after run control, register writes not read back by default (`is_register_address`), the RTT logger stopped on a failed start and finished before the client stops; JLINK-DD-COMMANDER - one RTT file per session, `finish`, a logger stopped if its start is interrupted; JLINK-DD-SIMCOMMANDER - simulated DHCSR. |
| 1.70 | 2026-11-14 | Claude | #71 review round 3: JLINK-DD-SEGGER - the register-region test covers the whole written range, and the DHCSR read's connect is stated unverified; JLINK-DD-COMMANDER - an RTT file that cannot be removed raises a clear error; JLINK-DD-CLI - `write --no-read-back` refused on `gdb`. |
| 1.71 | 2026-11-14 | Claude | #71 bench check JLINK-OPEN-05: JLINK-DD-SEGGER - the connect notices are not errors; `identify` runs `f`; the DHCSR read does not halt the core and a halt does not survive Commander's exit, both seen on 5C1712. |
| 1.72 | 2026-11-14 | Claude | #71 bench check review round 1: JLINK-DD-SEGGER - `JTAGConf>` is a failure marker; the RTT Logger is stopped with CTRL_BREAK on Windows; `halt`'s result narrowed to the probe, target and Commander version it was seen with. |
| 1.73 | 2026-11-14 | Claude | #303: the viewer's device analyses move into the Kepler plugin. VIEW-DD-SERVER - panel tabs, `registerRfView`, `/api/panel` options (`panel_call`) and `POST /api/panel` actions, `Hub.panel_reports`; `/api/sensor`, `/api/twf`, `/api/diagnostics` removed. VIEW-DD-RADIO - `frame_summary` and `sensor_fields` hooks, `plain_summary`. VIEW-DD-KEPLER - `KeplerPanel`, its tabs, actions and report, `kepler.css`. VIEW-DD-SENSOR, -TWF and -DIAG now in `plugins/kepler`; `spectrum` and `fill_gaps` in `benchtools.analysis.spectrum`. VIEW-DD-REPORT draws each panel's sections. |
| 1.74 | 2026-11-14 | Claude | #303 review round 1: VIEW-DD-RADIO - the summary hooks are the plugin's whose decoder reads the frame (`decode_with_plugin`), not the first loaded; CORE-DD-PLUGINS - `decode_with_plugin`; VIEW-DD-KEPLER - an unknown tab is refused; VIEW-DD-REPORT - every panel reports on the sensor the header names. |
| 1.75 | 2026-11-14 | Claude | #342: §5.11, PPK - PPK-DD-CONST, -PROTOCOL, -MEASUREMENT, -DRIVER, -SIM and -CLI, the Nordic Power Profiler Kit II driver; §4 catalogue (95 units) and package structure. RUN and VIEW renumbered 5.12 and 5.13. |
| 1.76 | 2026-11-14 | Claude | #342 review round 1: PPK-DD-PROTOCOL - `_number`; PPK-DD-DRIVER - `power` refuses an unknown mode or source voltage; PPK-DD-CLI - `--voltage-limit` required by `voltage` and `power on`. |
| 1.77 | 2026-11-14 | Claude | #340: S2LP-DD-PACKETS - `Packet.decoder`; CORE-DD-PLUGINS - `decoder_name`, `plugin_of_decoder`; VIEW-DD-RADIO - a record naming its decoder is not decoded again. |
| 1.78 | 2026-11-14 | Claude | #340 review round 1: CORE-DD-PLUGINS - `load` refuses a second plugin providing a decoder name already loaded; S2LP-DD-PACKETS line wrapped. |
| 1.79 | 2026-11-14 | Claude | #335: S2LP-DD-KEPLER - V10.01.x's 99-byte TWF (RF_CAP 5, type version 1), `RF_CAP_LAYOUTS` and `_twf_v1001`. |
| 1.80 | 2026-11-14 | Claude | #335 (2): S2LP-DD-KEPLER - V10's 20-byte CONFIG (`_config_v10`, version 0 and RF_CAP 5); the first V10.00 TWF frames received. |
| 1.81 | 2026-11-14 | Claude | #335 (3): S2LP-DD-KEPLER - V10.01's 99-byte TWF confirmed on frames received from 5C1712 on V10.01.2000. |
| 1.82 | 2026-11-14 | Claude | #84: S2LP-DD-KITFW: the ETB S2-LP kit firmware. |
| 1.83 | 2026-11-14 | Claude | #84 review round 1: S2LP-DD-KITFW - interrupt priorities, the FIFO count read whole, `rx stop` sending what is queued, long lines refused, the board clock. |
| 1.84 | 2026-11-14 | Claude | #84 (driver): S2LP-DD-KITHOST: the host side of the kit firmware (`probe`, `KitSession`, `KitFirmwareMixin`, `SimulatedKitFirmware`); S2LP-DD-SESSION gains `write_line`, `read_line`, `drain`, `adopt_log` and `hand_over_log`. |
| 1.85 | 2026-11-14 | Claude | #84 review round 3: S2LP-DD-KITHOST - `rx start` inside the stream's `try`; a stop the board does not answer raised, with QI left on and noted and `receiving` kept for a retry; records lost after the last one sent noted. |
| 1.86 | 2026-11-15 | Claude | #349: JLINK-DD-PROBE - `attach` halts the core and flushes GDB's register cache. JLINK-DD-SIM - GDB's knowledge that the core runs is modelled apart from the core (`gdb_knows_running`), and a running core's registers read `0xDEADBEEF`; the firmware model moves to `simfirmware.py`. |
| 1.87 | 2026-11-15 | Claude | #349 review round 1: JLINK-DD-PROBE - the reason for halting on attach narrowed to an attach after an earlier client's `monitor go`. |
| 1.88 | 2026-11-15 | Claude | #352: JLINK-DD-PROBE - `read_variable`, `write_variable` and `variable_address` refuse a variable at address 0 (`_refuse_address_zero`, `_address_of`). |
| 1.89 | 2026-11-15 | Claude | #352 review round 1: JLINK-DD-PROBE - the address-0 check takes `&(name)` and skips an expression that may have a side effect. |
| 1.90 | 2026-11-15 | Claude | #352 review round 2: JLINK-DD-PROBE - the side-effect skip covers `>>=` and `<<=`, and says a cast is skipped too. |
| 1.91 | 2026-11-17 | Claude | #371: the Status cell links to the status rule, ETB-SUP1-001 §6.3. A document's status follows from where it is in the repository (Released, Agreed, In review, In work) and is not written in by hand. Blank lines that split this table removed. |
| 1.92 | 2026-11-17 | Claude | #377: Referenced Documents cite each controlled document at the version of its last numbered revision row, kept by `scripts/doc_versions.py` (ETB-SUP8-001 §6.2). |
| 1.93 | 2026-11-17 | Claude | #379: BLE-DD-PROTOCOL, BLE-DD-SCANNER, BLE-DD-CMD, BLE-DD-CMDARGS, BLE-DD-BUILD and BLE-DD-TEST follow the dongle firmware's conformance to ETB-STD-002: `PROTOCOL_*` names and parameterised tables, the `ble_scanner_*` interface, one exit per handler, numbers read with `errno` tested, no `<stdio.h>` outside the formatter, `-std=gnu11` and `-Wextra`, and the stand-ins the MISRA check reads `main.c` against. PICO-DD-HAL and PICO-DD-TEXT no longer list the board unique ID and the token, milli-unit and 8-bit hex formats, removed because nothing used them. |
| 1.94 | 2026-11-17 | Claude | #367: §4 catalogue counted from the §5 headings: 150 units in 15 elements, with DMM and VIEW rows and each element's unit IDs; §4.1 package tree regenerated from the tracked files. §5.14 added: dynamic design for the units with state or timing (J-Link probe, dongle session and DFU, S2-LP on both firmwares, GPD-3303D, TTi 1604, PICO2 generator, serial capture, PicoScope, PPK2, runner control channel, viewer hub), including the J-Link rule that GDB's view is resynchronised after an attach or a reset. |
| 1.95 | 2026-11-17 | Claude | #396: §5.14.1 - `monitor()` flushes the register cache after every command; `_halted` follows `*running`/`*stopped` (`take_exec_state`, `_sync_run_state`); `close()` and a caller's `monitor go` documented. BLE-DD-CDC - `cdc_acm_report_drops` sends `+drop`. |
| 1.96 | 2026-11-23 | Claude | #415: BLE-DD-PROTOCOL - a token with no `=` after `name=` is joined back onto the name, spacing kept; `name_has_space`. BLE-DD-DONGLE - `refresh_sensors` reports a sensor whose name holds a space (`_report_spaced_name`). |
| 1.97 | 2026-11-23 | Claude | #415, review round 1 (PR #416): BLE-DD-PROTOCOL - a `+sensor` name takes the rest of the line, so a part holding `=` is kept; trailing spaces lost and not reported; `name_has_space` tests any whitespace. BLE-DD-DONGLE - why the report is still needed. |
| 1.98 | 2026-11-23 | Claude | #415, review round 2 (PR #416): BLE-DD-DONGLE - `select()` takes the name from the sensor table entry when it has one. |
| 1.99 | 2026-12-03 | Claude | #430: BLE-DD-PROTOCOL - a name before the last field of `+adv`, `select` or `selected` is sliced up to that field, so a part holding `=` overwrites no field; a repeated key is listed in `repeated`; only the line terminator comes off a line, so trailing spaces are kept; `TestFirmwareFieldOrder` pins the order; the `connect` reply carries no name; how the firmware behaviour was established. BLE-DD-SESSION - a `ble_repeated_field` warning. BLE-DD-DONGLE - why a spaced name is still reported. |
| 1.100 | 2026-12-03 | Claude | #431: RUN-DD-REPORT - `summary_line` says `(simulated)` after the verdict of a simulated run. |
| 1.101 | 2026-12-04 | Claude | #427: BLE-DD-PROTOCOL - the host-only decision of #415 recorded with the alternatives it rules out, firmware escaping with a protocol version change and `name=` last in every line, and why neither was taken (#416 review F7). |
| 1.102 | 2026-12-04 | Claude | #429: BLE-DD-SIM - the simulated dongle reports a run of lost lines in one `+drop` once there is room, as `cdc_acm_report_drops` does, and `drop_burst` loses lines in runs (#405 review F5). |
| 1.103 | 2026-12-04 | Claude | #429, review round 1 (PR #441): BLE-DD-SIM - the report before the next line is the usual order on the firmware, not a guarantee, and the simulator always puts it first with that line's time; the range `drop_burst` is taken in. |
| 1.104 | 2026-12-04 | Claude | #428: §5.14.1 JLINK-DD-PROBE - `halt()` reports a buffered `*stopped` record with its breakpoint number (`take_buffered_stop`), and `monitor()` discards buffered stops and refuses `go` and `g` (#405 review F3, F4). |
| 1.105 | 2026-12-04 | Claude | #425: PICO-DD-PROTOCOL and the command handlers - the error codes are `PROTO_ERROR_*`, the prefix `proto_error_t` implies. The dongle's error type is `protocol_error_t`, with `PROTOCOL_ERROR_*` from `PROTOCOL_ERROR_TABLE`. |
| 1.106 | 2026-12-09 | Claude | #239: RUN-DD-SPEC - `requires:` (`required_benchtools`, `VersionRequirement`, `parse_version`, `TestSpec.requires`), refused with `ConfigurationError` naming both versions; RUN-DD-BENCH - the same for a bench file (`BenchConfig.requires`); RUN-DD-RESULTS - `RunRecord.benchtools`; RUN-DD-RUNNER - `run_start` names the version; RUN-DD-REPORT - the `benchtools` row and JUnit property; VIEW-DD-STATE and VIEW-DD-REPORT - the run's version in the HTML report's Run table. |
| 1.107 | 2026-12-09 | Claude | #239, review round 1 (pre-push): RUN-DD-SPEC - `requires` checked first and read as written, `<=`, `>`, `!=` refused; RUN-DD-RESULTS, -RUNNER, -REPORT - the commit and changes of a `benchtools` checkout (`benchtools_source`, `benchtools_text`) and the stated `requires` (`requires_text`); CORE-DD-PLUGINS - `source_ref`; VIEW-DD-STATE and VIEW-DD-REPORT - both in the Run table. |
| 1.108 | 2026-12-09 | Claude | #239, review round 2 (pre-push): RUN-DD-REPORT - the changes `benchtools_text` reports are the package folder's; RUN-DD-SPEC - an unnamed specification is "(unnamed)" in the refusal. |
| 1.109 | 2026-12-09 | Claude | #239: JLINK-DD-BACKUP added - a backup's regions, its new directory, its manifest of SHA-256 values and the check of a backup read back from disk. JLINK-DD-PROBE - `backup` reads each region twice, halted from a reset, and ends with a reset that lets the core run; `restore(backup=...)` checks the backup, chip-erases, programmes and reads every region back against its SHA-256. JLINK-DD-SEGGER - both reads of a backup in one Commander run. JLINK-DD-IMAGE - `write_intel_hex`. JLINK-DD-SIM - `load` of an image on disk programmes its bytes, and a flash erase erases UICR too. JLINK-DD-CLI - `backup` and `restore`. |
| 1.110 | 2026-12-09 | Claude | #239, review round 1 (pre-push): JLINK-DD-PROBE - `restore(backup=...)` erases by default only from a backup of the whole part (`_erase_for`), backs up the part first (`_save_before_restore`, `backup_first`, `pre_restore`), programmes UICR first after an erase (`_uicr_first`) and reports a failure while programming with how to recover (`_restore_failed`); the halt, not the second read, keeps the firmware from writing during a backup. JLINK-DD-SEGGER - the same. JLINK-DD-BACKUP - `NRF52_WHOLE_PART`, `NRF52_UICR_RANGE`, `not_held`, the manifest's `label`, and `load_backup` refuses overlapping regions and a repeated name. JLINK-DD-SIM - the erase is bounded to flash and the UICR page. JLINK-DD-CLI - `restore --no-backup-first` and `--pre-restore`. |
| 1.111 | 2026-12-09 | Claude | #239, review round 2 (pre-push): JLINK-DD-PROBE - any exception while erasing or programming is reported by `_restore_failed`, chained, and the message says the core is left halted and to reset it once the part is recovered. |
| 1.112 | 2026-12-09 | Claude | #463: S2LP-DD-KITFW - `src/tx.c` (`tx_send`, polled from IRQ_STATUS, 3 s limit, the TX FIFO flushed after) and `tx` in `src/cmd.c`, why the send is polled, and the fake board's TX FIFO. S2LP-DD-KITHOST - line protocols 1 and 2, `KitSession.transmit`, `can_transmit` and `_transmit_kit`; `SimulatedKitFirmware` answers `tx`; only `transmit_batch`, `receive` and `capture` stay refused. |
| 1.113 | 2026-12-09 | Claude | #463, review round 1 (pre-push): S2LP-DD-KITFW - `tx_send` sends only from READY and restores PCKTLEN1/0 on every path, `tx` answers `err shutdown` at once (`hal_radio_in_shutdown`) and `cmd_tx_answer` switches over the result. S2LP-DD-KITHOST - the 4 s floor, the resynchronisation on `id`, `KitRefusal` and `TX_REFUSALS`, the configured length left as it was, and the simulator's `late`, shutdown and not-ready answers. |
| 1.114 | 2026-12-09 | Claude | #246: §5.11A, SHAKER - SHAKER-DD-CONST, -REFERENCE, -VIBRATION, -CALIBRATION, -SIMULATOR, -DRIVER, -CLI and -KEPLERREF, the shaker regulated on a reference accelerometer; `Registry.hook_of` in CORE-DD-PLUGINS; §4 catalogue (158 units) and §4.1 package structure. Revised the same day for the owner's two-mode design (the shaker holds one sensor): §5.11A restated: the two modes, the calibration's fit, uncertainty and validity (SHAKER-DD-CALIBRATION), `set_velocity` and `calibration_status` (SHAKER-DD-DRIVER), the CLI's `status` and `set`. Review round 1 (pre-push): SHAKER-DD-CONST - Student's t table, `max_uncertainty_pct`, mains, the interface version; SHAKER-DD-REFERENCE - the `ReferenceAccelerometer` protocol and `check_reference`; SHAKER-DD-CALIBRATION - the uncertainty by Welch-Satterthwaite and Student's t, the largest interpolation error, `unusable`, mains, traceability, notes, the exciter and a future date refused, `warnings`; SHAKER-DD-DRIVER - `closed_loop.py` (the closed loop as a mixin), the reference checked on opening, the channel stopped on opening without `initialise`, mains, `verify` refused before sending, `hold` refused in use; SHAKER-DD-CLI - `--max-uncertainty`, `--mains`. Owner's approval with changes (2026-12-09): SHAKER-DD-CALIBRATION covers `expectation.py` (every frequency, log-log interpolation, the across-frequency and velocity-extrapolation terms - conservative Type B terms at infinite dof beside Welch-Satterthwaite - and the tone frequency deviation), `mounting` and `tone_frequency_hz`; SHAKER-DD-DRIVER covers `open_loop.py`, warnings in place of refusals, `expect`; SHAKER-DD-CLI `expect` and `--mounting`; `setting_for` and `unusable` removed. Review round 3 (pre-push): `expectation.py` - `predictors` passes over a fit whose U is above `max_uncertainty_pct`; `_table` and `forward_term` give each row beyond the measured settings its extrapolation term; `REPRODUCIBILITY_NOTE`; the over-ceiling warning gives the scatter. Review round 4 (pre-push): `brackets` - a fit whose U is above `max_uncertainty_pct` is not a bracket more than 2 Hz (`MAINS_BAND_HZ`) from the frequency asked. |
| 1.115 | 2026-12-10 | Claude | #239, the first Kepler reference run on 5C168B: JLINK-DD-PROBE - `read_memory` and `write_memory` halt a running core first, logged, and leave it halted. JLINK-DD-SIM - the simulated GDB refuses a memory read or write while the core runs. |
| 1.116 | 2026-12-10 | Claude | #239, the owner's instruction that addresses are always shown in hex: RUN-DD-REPORT - `parameter_text` writes an address parameter as `0x%08X`; VIEW-DD-STGUI - `rf_setup` register keys logged in hex, decimal keys still read. |
| 1.117 | 2026-12-10 | Claude | #239, review round 1 (PR #477): CORE-DD-EVENTS - `HEX_KEYED_FIELDS` and `_hex_keyed`: `FlashResult.preserved` and `RestoreResult.kept` logged with hex keys. |
| 1.118 | 2026-12-10 | Claude | #472: JLINK-DD-PROBE - `flash` stops its clock after the symbol load, where the GDB Server programs (27.96 s of 28.22 s on 5C1712, 2026-12-10); a flash with no path says its time is the load's alone. |
| 1.119 | 2026-12-10 | Claude | #471: JLINK-DD-SIM - `set_device_id`; a probe with a `simulated_target` holds that sensor's ID in its UICR. BLE-DD-SIMWORLD - `target_sensor_id`. |
| 1.120 | 2026-12-10 | Claude | #481: CORE-DD-EVENTS - `TEXT_FIELDS` and `as_text`: `ResponseSample.response` logged as text, with `response_hex` beside it. |
| 1.121 | 2026-12-10 | Claude | #481, review round 1 (PR #482): CORE-DD-EVENTS - the revision row moved out of the unit catalogue; how a reader tells text from the hex fallback; `<name>_hex` reserved; C1 controls are not text. |
| 1.122 | 2026-12-10 | Claude | #465: S2LP-DD-KITHOST - `probe` discards what the board sent before `id` and finds the `id` answer anywhere in a line, so the end of ST's banner left in the buffer after flashing does not hide the kit firmware. |
| 1.123 | 2026-12-10 | Claude | #465, local review (pre-push): S2LP-DD-KITHOST - ST's `no such command` recognised anywhere in a line, so a joined banner does not make `probe` wait out its timeout. |
| 1.124 | 2026-12-11 | Claude | #483: S2LP-DD-KITHOST - `probe` ends any partial command line before `id`, and when `id` goes unanswered sends ST's stop character for a board left inside ST's receive or transmit loop (`_stop_a_loop_left_running`); S2LP-DD-SESSION - `execute` matches an interpreter error to its command by ST's echo, and `drain` reads past a blank line. |
| 1.125 | 2026-12-11 | Claude | #483, local review (pre-push): S2LP-DD-SESSION - only the echo of a line the session sent earlier (`LINES_SENT_KEPT`) marks a late answer; a corrupted echo leaves the error the command's, named with the echo. |
| 1.126 | 2026-12-11 | Claude | #483, local review round 2 (pre-push): S2LP-DD-SESSION - an echo of prompts only never matches the empty lines the probe sends. |
| 1.127 | 2026-12-12 | Claude | #480: PPK-DD-CLI - `power on` adds `note` (`POWER_ON_NOTE`) to its output, and its help says the same: the DUT power lasts only while the command holds the kit's port, and is cut when it exits; to power and measure together, hold one `Ppk2` open in one script or run a specification. |

---

## 3. Purpose & Scope

### 3.1 Purpose

This document describes the detailed design of every software unit of
**Embedded Test Bench**: what each unit is, what it holds, and - where the reason is not
obvious from the code - why it is built the way it is. It refines ETB-SWE2-001
and is the basis for unit verification (ETB-SWE4-001).

This document satisfies **Automotive SPICE® PAM v4.0, SWE.3 — Software Detailed
Design and Unit Construction**.

### 3.2 Referenced Documents

| Document ID | Title | Version |
|---|---|---|
| ETB-SWE1-001 | Embedded Test Bench Software Requirements Specification | 1.96 |
| ETB-SWE2-001 | Embedded Test Bench Software Architecture Description | 0.49 |
| ETB-SWE4-001 | Embedded Test Bench Software Unit Verification Specification | 1.149 |
| ETB-RTM-001 | Embedded Test Bench Requirements Traceability Matrix | 1.118 |
| ETB-IF-001 | GPD-3303D Remote Control Interface Specification | 0.6 |
| ETB-SWE3-002 | GPD-3303D Driver Design and Lessons Learned | 0.6 |

### 3.3 Unit Identification

Each unit is named `<ELEMENT>-DD-<NAME>` and is cited from the module docstring
of the source file that implements it. The citation is checked mechanically:
`tests/test_traceability.py` fails if a module cites a unit this document does
not declare.

---

## 4. Unit Catalogue

One row per element, in the order of §5. The count is the number of
`#### <ELEMENT>-DD-<NAME>` headings in that section of §5; every unit is
declared once.

| # | Element | Package | Design units | Unit IDs |
|---|---|---|---|---|
| 5.1 | CORE | `benchtools.core`, `benchtools.core.transport` | 18 | CORE-DD-ERR, -ENUMS, -VALIDATE, -TRANSPORT, -VXI11, -SOCKET, -VISA, -FIRMWARE, -PATHS, -PLUGINS, -PROCESS, -SERIAL, -MOCK, -FACTORY, -INSTRUMENT, -SCPI, -SIM, -EVENTS |
| 5.2 | ANA | `benchtools.analysis` | 5 | ANA-DD-WAVEFORM, -MEASURE, -PLOT, -SAMPLES, -FRAMES |
| 5.3 | INST | `benchtools.instruments` (`generic.py`) | 1 | INST-DD-GENERIC |
| 5.3 | SCOPE | `benchtools.instruments.tek3014b` | 4 | SCOPE-DD-CONST, -SCOPE, -SIM, -CLI |
| 5.4 | JLINK | `benchtools.instruments.jlink` | 15 | JLINK-DD-GDBMI, -SESSION, -SERVER, -RTT, -SWO, -TIMING, -CONST, -SIM, -PROBE, -SEGGER, -COMMANDER, -SIMCOMMANDER, -IMAGE, -BACKUP, -CLI |
| 5.5 | BLE | `benchtools.instruments.nordic_dongle`, `benchtools.simulated`, `firmware/nordic_dongle` | 27 | BLE-DD-PROTOCOL, -SESSION, -PROFILE, -SCRIPT, -SCRIPTRUN, -LATENCY, -CONST, -DONGLE, -FIRMWARE, -VERSION, -BOOTLOADER, -SIM, -SIMWORLD, -KEPLERSIM, -DFUHOST, -DFUSIM, -CLI, -TEST, -CDC, -TIMESTAMP, -SCANNER, -NUS, -CMD, -DFU, -CMDARGS, -MAIN, -BUILD |
| 5.6 | S2LP | `benchtools.instruments.s2lp`, `firmware/s2lp_kit`, `plugins/kepler` (`decoder.py`, `tables.py`) | 16 | S2LP-DD-CONST, -REGS, -CONFIG, -PROTOCOL, -SESSION, -PACKETS, -S2LP, -TRAFFIC, -MEASURES, -EEPROM, -PREAMBLE, -KEPLER, -SIM, -CLI, -KITFW, -KITHOST |
| 5.7 | PSU | `benchtools.instruments.gpd3303d` | 4 | PSU-DD-CONST, -PSU, -SIM, -CLI |
| 5.7 | DMM | `benchtools.instruments.tti1604` | 5 | DMM-DD-CONST, -PROTO, -DMM, -SIM, -CLI |
| 5.8 | PICO | `benchtools.instruments.pico2_test_board`, `firmware/pico2_test_board` | 16 | PICO-DD-PROTOCOL, -VERSION, -BOARD, -HAL, -SHT30, -TEXT, -PARSER, -FGEN, -MAIN, -BUILD, -TEST, -CONST, -DRIVER, -SIM, -CLI, -FLASH |
| 5.9 | SER | `benchtools.instruments.serial_capture` | 5 | SER-DD-CONST, -DRIVER, -CONSOLE, -SIM, -CLI |
| 5.10 | PSCOPE | `benchtools.instruments.picoscope3000` | 5 | PSCOPE-DD-CONST, -SDK, -SIM, -SCOPE, -CLI |
| 5.11 | PPK | `benchtools.instruments.ppk2` | 6 | PPK-DD-CONST, -PROTOCOL, -MEASUREMENT, -DRIVER, -SIM, -CLI |
| 5.11A | SHAKER | `benchtools.instruments.shaker`, `plugins/kepler` (`reference.py`) | 8 | SHAKER-DD-CONST, -REFERENCE, -VIBRATION, -CALIBRATION, -SIMULATOR, -DRIVER, -CLI, -KEPLERREF |
| 5.12 | RUN | `benchtools.runner`, `benchtools/cli.py` | 9 | RUN-DD-SPEC, -LIMITS, -RESOLVE, -BENCH, -RESULTS, -RUNNER, -CONTROL, -REPORT, -CLI |
| 5.13 | VIEW | `benchtools.viewer`, `plugins/kepler` (panels, series, TWF, diagnostics), `benchtools/analysis/spectrum.py` | 15 | VIEW-DD-STATE, -SERVER, -TRAFFIC, -RADIO, -GRAPHS, -TAGS, -STEPEVENTS, -STATUS, -KEPLER, -SENSOR, -TWF, -DIAG, -REPORT, -STGUI, -PAGE |
| | **Total** | | **158** | |

Two sections hold two elements each:

- **§5.3** holds INST (the generic driver) and SCOPE (the Tektronix
  TDS3014B).
- **§5.7**, the PSU section, also holds the five DMM units of the TTi 1604
  multimeter. Their headings name `constants.py`, `protocol.py`, `dmm.py`,
  `simulator.py` and `cli.py`, which are the files in
  `benchtools/instruments/tti1604/`, not in `gpd3303d/`.

`tests/test_traceability.py` checks the units against the code in both
directions: every source file names a unit declared here, and every unit here is
named by some file of the code (#368). The element prefixes it uses are read
from ETB-SWE1-001 §5, so VIEW and DMM are checked too.

### 4.1 Package Structure

Directories and modules as tracked in the repository. Tests, test fakes and
static assets are summarised, not listed.

```
benchtools/
├── __init__.py, __main__.py, cli.py   package, `python -m benchtools`, top-level CLI
├── core/                instrument lifecycle, SCPI base, validation, build manifests
│   ├── enums.py, errors.py, events.py, firmware.py, instrument.py,
│   │   paths.py, plugins.py, scpi.py, simulator.py, validation.py
│   └── transport/       base, constants, factory, mock, process, serial_port,
│                        socket_raw, visa_backend, vxi11
├── analysis/            frames, measure, plotting, samples, spectrum, waveform
├── instruments/
│   ├── generic.py           any instrument that answers *IDN?
│   ├── tek3014b/            Tektronix TDS3014B oscilloscope:
│   │                        cli, constants, scope, simulator
│   ├── picoscope3000/       PicoScope 3000D MSO:
│   │                        cli, constants, scope, sdk, simulator
│   ├── ppk2/                Nordic Power Profiler Kit II:
│   │                        cli, constants, measurement, ppk2, protocol, simulator
│   ├── shaker/              the shaker on a PICO2 Test Board generator channel:
│   │                        calibration, cli, constants, reference, shaker,
│   │                        simulator, vibration
│   ├── jlink/               SEGGER J-Link debug probe: cli, commander, constants,
│   │                        gdbmi, image, probe, rtt, segger, server, session,
│   │                        simcommander, simfirmware, simulator, swo, timing
│   ├── nordic_dongle/       nRF52840 BLE dongle, host half: cli, constants, dfu,
│   │                        dfu_target, dongle, firmware, latency, profile,
│   │                        protocol, script, script_run, session, simulator
│   ├── gpd3303d/            GW Instek GPD-3303D supply: cli, constants, psu, simulator
│   ├── tti1604/             TTi 1604 multimeter: cli, constants, dmm, protocol, simulator
│   ├── s2lp/                S2-LP sub-1 GHz kit, host half: cli, configuration,
│   │                        constants, eeprom, kit_driver, kit_firmware, measures,
│   │                        packets, preamble, protocol, registers, s2lp, session,
│   │                        simulator, traffic
│   ├── pico2_test_board/    PICO2 Test Board, host half:
│   │                        cli, constants, flash, simulator, thermometer
│   └── serial_capture/      a device's serial output, recorded:
│                            capture, cli, console, constants, errors, simulator
├── simulated/           devices shared by the simulators: kepler, world
├── runner/              bench, cli, control, limits, report, resolve, results,
│                        runner, spec
└── viewer/              test run viewer: graphs, plugin_panels, radio, report,
    │                    server, st_gui, state, status, step_events, tags, traffic
    └── static/          the page: index.html, app.js, app.css, and one script
                         per view (graphs, notes, plugins, status, stgui)

firmware/
├── nordic_dongle/       the dongle's half of BLE, in C (nRF5 SDK)
│   ├── src/             ble_scanner, bootloader, cdc_acm, cmd_args, cmd_dfu,
│   │                    cmd_parser, dfu_client, firmware_version, main,
│   │                    nus_client, timestamp
│   ├── include/         app_ble_config.h, firmware_version.h, protocol.h
│   ├── config/          sdk_config.h
│   ├── gcc/, ses/       linker script; SEGGER Embedded Studio project
│   ├── scripts/         compile check, DFU packaging
│   ├── Makefile
│   └── test/            host unit tests, with SDK fakes in support/
├── pico2_test_board/    the PICO2 Test Board's half of PICO, in C (Pico SDK)
│   ├── src/             cmd_fgen, cmd_parser, fgen, firmware_version, hal_pico,
│   │                    main, sht30, text
│   ├── include/         board_config.h, firmware_version.h, hal.h, protocol.h
│   ├── CMakeLists.txt, pico_sdk_import.cmake, README.md
│   └── test/            host unit tests
└── s2lp_kit/            the ETB S2-LP kit firmware, part of S2LP, in C (STM32L053)
    ├── src/             cmd, hal_l053, main, ring, rx, s2lp, startup
    ├── include/         firmware_version.h, hal.h, protocol.h
    ├── stm32l053r8.ld, Makefile, README.md
    └── test/            host unit tests

plugins/kepler/          the Kepler device plugin (#238): decoder, tables (S2LP);
                         reference (SHAKER);
                         panel, view, series, twf, diagnostics, static/ (VIEW);
                         configs/ (an S2-LP register file)
```

---

## 5. Detailed Unit Design

### 5.1 CORE — `benchtools.core`

#### CORE-DD-ERR — `errors.py`

Single exception hierarchy, rooted at `BenchToolsError`, so a caller can guard a
whole measurement sequence across any number of instruments and the runner with
one `except`.

```
BenchToolsError
├── TransportError
│   ├── ConnectionFailedError
│   ├── TransportTimeoutError
│   ├── ProtocolError
│   ├── UnsupportedTransportError
│   └── Vxi11Error            (carries the VXI-11 error code)
├── InstrumentError           (carries the parsed event queue)
├── ConfigurationError        (also a ValueError)
├── MeasurementError
├── AcquisitionTimeoutError
├── OptionalDependencyError
└── BenchError
    ├── SpecError             (malformed test specification)
    ├── BenchConfigError      (malformed bench configuration)
    └── StepError
```

`ConfigurationError` also derives from `ValueError`, because it is raised for
argument validation and should read naturally to callers already handling it.

#### CORE-DD-ENUMS — `enums.py`

`ScpiEnum` is a `str` enum whose value is the literal SCPI argument. `coerce()`
accepts a member, a member name or a mnemonic, case-insensitively, and otherwise
raises with the valid values listed. Only cross-instrument enumerations live here
(`EdgeDirection`, `Slope`); model-specific ones belong in that instrument's
`constants` module.

#### CORE-DD-VALIDATE — `validation.py`

`validate_range`, `validate_channel`, `validate_channels`, `validate_choice`.
Messages name the setting, the offending value, the permitted range and the unit.
`validate_channels` rejects duplicates rather than collapsing them: a duplicate
almost always means the caller built the list wrongly, and quietly returning
fewer channels than asked for would hide that.

#### CORE-DD-TRANSPORT — `transport/base.py`

Abstract link providing buffered framing. Subclasses implement `_open_link`,
`_close_link`, `_send(data)` and `_recv_chunk(max_bytes) -> (data, end)`.

| Method | Framing rule | Used for |
|---|---|---|
| `read_message()` | To the read terminator, or to end-of-message | Ordinary SCPI query responses |
| `read_exactly(n)` | Exactly *n* bytes, terminator-transparent | IEEE 488.2 block payloads |
| `read_raw()` | Everything to end-of-message | Images and other unframed transfers |
| `read_available()` | Whatever has arrived; waits only if nothing has | Instruments that stream without being asked (CORE-FR-061) |
| `discard_input()` | Drops everything received and unread, and counts it | A fresh reading from a streaming instrument (CORE-FR-061) |

Design points:

- `write()` discards unread buffered bytes first. Without this, a stale response
  would be returned as the answer to the next query — a failure mode producing
  plausible wrong data rather than an error.
- `read_message()` breaks out of the fill loop as soon as a terminator is visible,
  so an already-buffered response costs no extra round trip.
- `MAX_RESPONSE_BYTES` (64 MiB) bounds a runaway read if an instrument never
  asserts end-of-message.
- The terminator appended to commands and the one that ends a response are
  separate (`read_terminator`, defaulting to the same bytes). The GPD-3303D
  takes LF and replies with CR alone (ETB-IF-001 §5), and an instrument driver
  that knows its instrument sets the read terminator itself.
- Context-manager support guarantees the link is released on an exception path.
- `read_raw()` reads until end-of-message, which a serial port never signals: on
  one it can only time out, leaving what did arrive in the buffer. That is
  #115. `read_available()` is the stream primitive instead; it clears a previous
  end-of-message before asking the link again, because for a stream that says
  nothing about whether another byte is coming.
- `discard_input()` is the base of a chain: the base empties its buffer, the
  serial transport also empties the operating system's, the mock transport
  also drops its pending reply. Each returns how many bytes it dropped.

#### CORE-DD-VXI11 — `transport/vxi11.py`

Pure-standard-library VXI-11 client, in three layers: an XDR codec
(`_Packer`/`_Unpacker`, RFC 4506), ONC-RPC with record marking (RFC 5531), and
the VXI-11 core channel procedures. Notable behaviour:

- `query_portmapper` tries TCP first, then UDP, and raises naming both failures.
- `_open_link` probes each configured device name and, if all are refused, lists
  every name with the error each returned — so the user is told what to override.
- `_send` chunks writes to the negotiated `maxRecvSize`, setting END only on the
  final chunk; the size is clamped to `[512, 1 MiB]` and defaulted if zero.
- `_check` maps VXI-11 error 15 to `TransportTimeoutError` and error 4 to
  `ConnectionFailedError`, rather than surfacing raw numbers.
- `read_stb` uses `device_readstb`, which works while the instrument is busy.

Protocol detail and the VISA analysis are in the VISA determination report.

#### CORE-DD-SOCKET — `transport/socket_raw.py`

Raw TCP transport, for instruments that expose a SCPI socket. `_recv_chunk`
reports `end=True` only on a closed stream, so framing falls to the terminator.
`read_raw` uses an inter-byte idle gap, the only way to bound an unframed transfer
on a stream socket; this is documented as heuristic and is the main technical
argument for preferring VXI-11 where both exist.

#### CORE-DD-VISA — `transport/visa_backend.py`

Optional PyVISA transport. `pyvisa` is imported inside `_open_link`, so importing
the package never requires it. `_recv_chunk` derives the END flag from the VISA
status code, which is what lets the base class's framing work unchanged.

#### CORE-DD-FIRMWARE — `firmware.py`

`FirmwareBuild`: what a build system recorded about an image, read from the
`firmware_manifest.json` written beside it. `MANIFEST_NAME`, `parse_build_date`.

Design points:

- **It is in the core because two elements need it and neither may import the
  other** (CORE-NFR-008, CORE-NFR-009). The dongle reads a manifest to decide
  whether to refresh itself (BLE-DD-FIRMWARE); the debug probe reads one to say
  what version it has just flashed onto a target (JLINK-DD-PROBE). Duplicating
  the reader is how the two would drift apart on what a manifest is.
- **Two facts identify a build, and both are needed**: the version, which
  changes when someone deliberately changes behaviour, and the build date, which
  distinguishes two builds of the *same* version - the usual case during
  development, and precisely when a stale image is most misleading.
- **The "how to produce one" sentence comes from the caller**, as a `hint`. The
  core cannot know it: `make dfu` is the dongle's answer and means nothing to a
  sensor build. What the core does know is every path it searched, and it says
  so with or without a hint.
- **A build date the build did not inject is not a date.** A `local:` prefix
  marks the compiler's own macros - local time, no zone - and `built_at` returns
  `None` for it rather than a wrong instant. Two dongles built in different
  timezones would otherwise compare wrongly.

#### CORE-DD-PATHS — `paths.py`

`input_paths`, `input_path_names`, `resolve_input_path`, `resolve_arguments`,
`search_locations`, `TESTTOOLS_ROOT`. How an input file named by a relative path
is found wherever the tools are started from (RUN-FR-007, RUN-FR-017, #116).

Design points:

- **The driver declares; the runner resolves.** `@input_paths("source")` marks
  the arguments of a driver method that name a file the driver will read. Only
  the driver knows that `source` on the S2-LP is a register file while `source`
  on the oscilloscope is a channel, so guessing from an argument's name or value
  would be wrong somewhere. Only the runner knows which file named the path, so
  the search is the runner's. The mark is a function attribute, applied beneath
  `@classmethod`/`@staticmethod`, and is read through bound and class access
  alike.
- **Search order: the declaring file's directory, the working directory, the
  checkout.** The declaring file comes first so a specification or bench file
  means the same thing wherever it is run from. The working directory comes
  before the checkout so a bench file naming the firmware repository's own
  `build/` (`benches/lab1.yaml`) keeps finding it there; the checkout comes last
  so the shipped `configs/` and `benches/simulated/` are found from anywhere.
  This differs from the order first proposed in #116 (checkout before working
  directory) for that reason. Duplicate locations are searched once.
- **An absolute path, and anything not a string, is passed through.** An
  absolute path already means one thing, and whether it exists is the driver's
  to report. A `RegisterConfiguration`, `CommandScript` or `FirmwareBuild` handed
  over from Python is not a path at all.
- **Not found: an error naming every location, or the driver's call.** With
  `required=True` (step arguments) a `ConfigurationError` lists each location
  searched. With `required=False` (bench options) the value is passed on
  unchanged, because a simulator may never read it - the simulated probe skips
  its ELF check - and the driver that does read it reports what is missing.
- **Output paths are not declared.** A log, a report or a screenshot is written
  relative to the working directory, as before.
- **`TESTTOOLS_ROOT` is the directory above the package.** Installed as a package
  rather than run from a checkout, nothing is found there and the search simply
  ends with the working directory.

Drivers that declare input files: `JLinkProbe.connect` (`elf`, `firmware`),
`load_symbols`, `flash`, `image_build`, `verify`; `JLinkRttReader.connect`;
`NordicDongle.connect`, `expect_firmware`, `check_firmware`, `update_firmware`,
`ensure_firmware` (`firmware`), `run_script` (`source`); `S2lpDevkit.load_configuration`,
`apply_configuration`, `verify_configuration` (`source`). The GPD-3303D, the
TTi 1604, the TDS3014B and the Pico SHT30 read no input file.

#### CORE-DD-PLUGINS — `plugins.py`

`Plugin`, `Panel`, `Registry`, `REGISTRY`, `load_plugin`, `loaded_plugins`,
`decoder`, `decode`, `hook`, `Registry.hook_of`, `resolve_plugin_path`,
`plugin_folders`. Device code loaded at run time from a folder outside the
package (CORE-FR-066 .. CORE-FR-070, AD-29, #238). `hook_of(plugin, name)`
returns one named plugin's hook, refusing a plugin not loaded or without the
hook and naming what is there; the shaker finds its reference with it
(SHAKER-FR-012, AD-35).

Design points:

- **A plugin is a package loaded by path.** `Registry.load` imports the
  folder's `__init__.py` as `etb_plugins.<folder>_<hash of the path>`
  (`Plugin.module`), so two folders of one name are two plugins. The folder
  is the package's search path, so the plugin imports its own modules
  relatively. It then calls `register(plugin)`; a failed load removes the
  plugin's modules again. A folder is matched case-insensitively on Windows. The name is the module's `NAME`, or the folder's. Loading
  a folder twice returns the plugin already loaded; two plugins with one name,
  a folder with no `__init__.py`, no `register`, or one that raises are refused
  with a `ConfigurationError` naming the folder.
- **What a plugin provides is registered, not discovered.** `add_decoder`,
  `add_register_file`, `add_panel`, `add_field`, `add_hook` fill the `Plugin`.
  A decoder takes the payload and returns a dictionary, raising `ValueError`
  for a payload it cannot read; `type`, `sensor_id` and `frame["repeat"]` are
  the keys the bench reads.
- **A panel is the device's part of the viewer** (#303). `add_panel(name,
  factory, static, scripts, tabs)` records a `Panel`: the factory makes an
  object with `feed(frame)` and `view(sensor, **options)`, and optionally
  `action(name, sensor)` and `report(sensor)`, the last giving the report's
  sections as data (titles, and blocks of tables, charts, headings, text or
  notes); `tabs` are its `(id, label)` pairs on the RF page (VIEW-DD-SERVER).
  The hooks the viewer calls are `frame_summary` and `sensor_fields`
  (VIEW-DD-RADIO); the runner's measures call `frame_positions`.
- **Lookups.** `decoder(name)` takes a decoder by name, or the only one loaded,
  and otherwise names those loaded. `decode(payload)` tries each in load order,
  and `decode_with_plugin` also gives the plugin whose decoder read it (#303),
  for a frame logged without a decode (a decoder that raises anything has
  not read it). `decoder_name(function)` gives the name a plugin provides a
  decoder function under, and `plugin_of_decoder(name)` the plugin that
  provides it (#340). A decoder name belongs to one plugin: `load` refuses a
  plugin that provides a name another loaded plugin already does, so the name
  a packet record carries names one plugin, whatever order a reader loads
  them in. `field` maps a sample action's field
  name; `hook` returns a named function or a default.
- **Paths.** `resolve_plugin_path("plugin:<name>/<file>")` finds a register file
  by name or a path inside the folder, refusing one that leaves it, links
  followed and another drive included.
  `resolve_input_path` hands such paths to it (CORE-DD-PATHS).
- **Provenance.** Each plugin records `git rev-parse HEAD` of its folder and
  whether `git status --porcelain` shows changes; `describe` gives name, path,
  ref and dirty for reports. A folder outside git has ref `None`.
  `source_ref(path, tracked)` gives the same pair for any folder, and is how
  the runner records the commit of the `benchtools` package itself
  (RUN-FR-072, #239); with `tracked`, a file git must track there, a folder
  that only sits inside another repository's tree gets `None`.
- **Deprecated Kepler names.** `ensure_legacy_kepler` loads the checkout's
  `plugins/kepler` (`LEGACY_KEPLER`) with a warning when no `kepler` plugin
  is loaded, for `kepler_samples`, `kepler_frame` and the old register file
  path (`MOVED`, resolved through the `kepler` plugin loaded), for one
  release; #240 removes it. `BenchRunner.run` looks for those names in the
  specification (`uses_legacy_kepler`; a moved path that still names a file
  is not one) and loads the plugin before `run_start`, so the run records it.
- **One registry per process.** `REGISTRY` is module state, as the driver
  registry is; tests replace it with their own.

#### CORE-DD-PROCESS — `transport/process.py`

`ProcessTransport`: a `Transport` over a child process's standard input and output,
registered as the `process` and `stdio` backends. Written for GDB (JLINK-DD-SESSION)
and usable by any tool with a line protocol.

Design points:

- **Reader threads, not `select`.** `select` does not accept pipe handles on
  Windows, and the first deployment is a Windows PC (STK-11). One thread drains
  stdout into a `queue.Queue`, another drains stderr into a bounded `deque` of 200
  lines. Bounded, because a tool that prints a warning per command must not become
  a memory leak over a long bench run.
- `bufsize=0` and `stream.read(65536)`: the read returns as soon as any bytes are
  available, so the transport blocks per *block* rather than per byte, without
  waiting for a buffer to fill.
- `ready_timeout` (0.5 s) catches the common failure: the executable exists but
  exits immediately — a missing shared library, a bad argument. The diagnostic is
  the child's own stderr, which is the only text that says what was actually wrong.
- `returncode` is retained after `close()`, so a post-mortem can say how the tool
  died after the transport has gone.

#### CORE-DD-SERIAL — `transport/serial_port.py`

`SerialTransport`, registered as the `serial`, `com` and `rs232` backends. Opens
through pyserial's URL handler rather than a device node, so one class covers a
local port (`COM5`, `/dev/ttyACM0`), a port published over TCP
(`socket://bench-pc:4001`, which is how a container reaches a dongle attached to
another machine), and pyserial's own `loop://`, which is what the tests drive.

Design points:

- **No reader thread**, unlike `CORE-DD-PROCESS`. A serial port supports a read
  timeout on Windows as well as POSIX; a pipe does not. A thread here would add
  a hand-off and buy nothing.
- pyserial is imported inside `_open_link`, so the package installs and runs
  without it and its absence is a diagnostic naming the extra (CORE-NFR-003).
- A trailing `:<digits>` in a bare port name is a line rate: `COM5:9600` is
  9600 baud. A pyserial URL (anything with `://`) keeps its whole text, so
  `socket://192.168.1.5:4001` is TCP port 4001 whatever the host (#319).
- A write the far end will not take is reported as a **timeout**, not a
  connection failure. The port is fine; flow control is asserted or the device
  stopped reading, and saying "connection failed" sends the reader to look at
  the cable.
- **pyserial's timeout is assigned only when it has changed.** pyserial
  reconfigures the port on every assignment, and on Windows that loses bytes
  in flight: assigning it before every read lost about one GPD-3303D reply in
  five (ETB-IF-001 §10.2, ETB-SWE3-002 LL-07).
- `discard_input()` extends the base with `reset_input_buffer()`, because the
  bytes a streaming instrument sent while nobody was reading are in the
  operating system, not in the transport.

#### CORE-DD-MOCK — `transport/mock.py`

Loopback transport accepting any `Responder` — anything with
`respond(bytes) -> bytes | None`. It has no knowledge of which instrument is
simulated. Responses are returned in small chunks so that framing and
reassembly are exercised rather than bypassed. The description is derived from
the responder's `*IDN?` model field, so it is meaningful for any instrument.

A responder that implements `poll_within(timeout)` is called with this
transport's timeout instead of `poll()` (CORE-FR-062): output due later than the
read would wait is a `TransportTimeoutError`, and the simulator's clock moves on
by the timeout, as time does on a real port. Without it a simulator on a
virtual clock delivers data a driver would have given up on, and a wait that is
too short passes every test. `discard_input()` also drops the pending reply.

A write with `keep_buffer=True` keeps the simulator's undelivered output, and
the answer to the write follows it, as on a line where the instrument's earlier
output is still on its way. Replacing it lost the end of an S2-LP receive
report that a stop interrupted (#293). Any other write drops it, as before.

#### CORE-DD-FACTORY — `transport/factory.py`

`parse_resource()` is separated from `open_transport()` so parsing is testable
without opening a connection. Backends and URL schemes live in registries
(`register_backend`), so a new link type is added from its own module. The
significant rule: a bare host or a `TCPIP::…::INSTR` string resolves to the
**built-in VXI-11** transport; VISA is opt-in.

`open_transport` accepts a `responder_factory`, called when the resource selects
the simulator. This is how an instrument driver supplies *its own* simulator
without this module knowing about any instrument.

#### CORE-DD-INSTRUMENT — `instrument.py`

`Instrument`, the lifecycle every driver shares, with no command language in it
(AD-11). `ScpiInstrument` and `JLinkProbe` both derive from it, and the runner's
driver registry is typed on it.

| Group | Members |
|---|---|
| Lifecycle | `connect` (classmethod), `initialise`, `close`, `__enter__`, `__exit__` |
| Subclass hooks | `_open`, `_close`, `is_open`, `_post_open`, `_read_identity` |
| Identity | `identify`, `identity`, `manufacturer`, `model`, `serial_number`, `firmware` |
| Simulation | `SIMULATOR_CLASS`, `MODEL_NAME` |
| Errors | `read_event_queue`, `check_errors`, `_after_configuration` |

Design points:

- The hooks are separated from the template methods so a subclass overrides *what*
  opening means, never *when* initialisation happens. `_post_open` is a chain: the
  SCPI layer sends `*CLS` there, the probe loads symbols and attaches, and neither
  has to remember to call the other's setup.
- `close()` never raises (CORE-FR-016). A transport that is already dead must not
  turn a measurement failure into a confusing secondary error from the `finally`
  block that was trying to tidy up.
- `InstrumentIdentity` lives here because the runner reports identity for any
  instrument, but `from_idn()` — the IEEE 488.2 four-field split — is a *SCPI*
  parse, so it is a named constructor rather than the constructor. A probe fills
  the fields from what the GDB server reports about the emulator.
- `read_event_queue` defaults to returning nothing, because an instrument with no
  error queue is the normal case outside SCPI. `check_errors` is therefore a no-op
  by default rather than a forced override.

`EVENT_SOURCE` is each driver's default event-log name, and `event_source` the
instrument's current one, held in an `EventSource` created at construction -
from `connecting_as` if the bench is connecting it, else from `EVENT_SOURCE`.
`_logger` is the instrument's `SourceLogger`, under its own module's logger;
`_adopt(*owned)` binds what it owns - transport, session, RTT client, GDB
Server, ITM decoder - to the same name (CORE-FR-063). `Transport` gives every
link a `_logger` under its own module, and `ScpiInstrument` adopts its transport
and logs its I/O through `_io_log`, which is now that logger.


#### CORE-DD-SCPI — `scpi.py`

`ScpiInstrument`, the base every driver subclasses.

| Group | Members |
|---|---|
| 488.2 blocks | `parse_ieee_block`, `format_ieee_block` |
| Identity | `InstrumentIdentity`, `identify`, `identity`, `manufacturer`, `model`, `firmware` |
| Lifecycle | `connect`, `initialise`, `close`, context manager |
| Primitives | `_write`, `_query`, `_query_float`, `_query_int`, `_query_bool`, `_query_fields` |
| Status | `reset`, `clear_status`, `operation_complete`, `event_status`, `self_test_passed` |
| Errors | `read_event_queue`, `check_errors`, `_after_configuration` |
| Escape hatch | `write_raw`, `query_raw` |

Two extension points, because instrument families genuinely differ:

- **`read_event_queue`** defaults to polling `SYSTem:ERRor?` until it reports 0
  (SCPI-1999), bounded at 64 iterations so a stuck queue cannot hang the caller.
  Tektronix instruments override it with `ALLEv?`.
- **`initialise`** clears status; a subclass extends it for whatever response
  formatting its queries need. It deliberately does not `*RST`: silently
  discarding an operator's front-panel setup would be a surprising side effect of
  connecting.

`SIMULATOR_CLASS` is the class attribute a driver sets to declare its own
simulator, which is what inverts the transport-to-instrument dependency.
`connect()` takes `transport_kwargs` for link options and forwards any remaining
keywords to the driver's constructor, so a driver with extra parameters (such as
a capability envelope) needs no override.

#### CORE-DD-SIM — `simulator.py`

`SimulatedInstrument` holds the shared harness: compound message splitting on `;`
with a leading `:` reset, handler dispatch by name (`scpi_slug` maps `CH1:SCALE?`
to `_cmd_CH1_SCALE_Q`), the 488.2 mandated queries, an event queue, and binary
replies via `set_binary_reply`. `Responder` is the runtime-checkable protocol the
mock transport accepts.

Adding a command to a simulator is adding a method. `_unknown_command` is the hook
for pattern-matched families (such as `CH<n>:<setting>`), falling through to the
base, which records the header in the event queue exactly as an instrument does —
so a driver that misspells a command fails a test rather than passing silently.
The base class is concrete and usable on its own, which is what makes a bare
`sim://` resource meaningful.

#### CORE-DD-EVENTS — `events.py`

One event log for a run, followed live by the Embedded Test Bench monitor (#82). Every
driver already reports its I/O and the runner its steps through `logging`;
`EventLogHandler` writes each `benchtools` record as one JSON object per line -
host time, source, level, logger, text - flushed per record. `start_event_log`
attaches it, and first pins any console handler to the root level, so lowering
the package's level for the log does not flood the console. `EventTail` follows
a growing log, leaving a partial last line for the next read. `benchtools run
--event-log PATH` writes the log for a run.

The **source** is the short upper-case name of the instrument a record came
from (CORE-FR-060, CORE-FR-063, AD-28, #126):

- `EventSource` holds one instrument's name; `validate_source_name` enforces
  1-8 characters, `[A-Z][A-Z0-9_]*`. It is mutable, so a rename reaches every
  logger already bound to it.
- `SourceLogger`, a `LoggerAdapter`, adds the bound name to each record as
  `event_source`. An instrument and everything it owns log through one.
- `connecting_as(name)` sets a per-thread pending name while the bench builds an
  instrument. An `Instrument` or `SourceLogger` created inside it takes the name
  from the start, and the handler gives it to records logged meanwhile by
  module-level code (the transport factory), so connecting is named too.
- The handler's order: the record's `event_source`, else the pending name, else
  `source_of` the logger name - the driver defaults `PSU`, `BLE`, `JLINK`, `RF`,
  `SCOPE`, `DMM`, `TEMP` (`pico2_test_board`), `SERIAL` (`serial_capture`), `PSCOPE` (`picoscope3000`), `TEST` (the runner), and `BENCH` for
  anything else.

`log_event(logger, kind, text, data)` logs *text* as usual and attaches `kind`
and `data` to the record; the handler writes them as two more fields, after
`jsonable` has made `data` standard JSON: dataclasses, mappings and sequences
converted item by item, bytes as hex, an enum as its value, a non-finite float
as text (a browser's `JSON.parse` refuses `NaN`), a sequence longer than
`MAX_ITEMS` (256) cut short with a note, anything else as its `repr`
(CORE-FR-064, #135). A dataclass that names a field in `HEX_KEYED_FIELDS`
has that mapping's integer keys written `0x%08x` (`_hex_keyed`), so that
addresses show in hex: `FlashResult.preserved` and `RestoreResult.kept`
(#239). Other integer keys are written as before. A dataclass that names a
bytes field in `TEXT_FIELDS` has it written as text when `as_text` decodes it
(strict UTF-8, no C0 or C1 control character and no DEL, except tab, CR and
LF) and as hex when it does not, with `<name>_hex` beside it always holding
the hex, so that a sensor's reply reads as what the sensor said:
`ResponseSample.response` (#481). A reader tells the two apart by comparing
them: `<name>` equals `<name>_hex` only when the bytes were not text, because
the hex of text is never the text itself (an empty value is both).
`<name>_hex` is reserved: a dataclass that also has a field of that name gets
no text conversion, and both fields are written as they would be without
`TEXT_FIELDS`. A console handler sees only the text.

---

`log_reading(logger, quantity, value, unit, **detail)` logs a `reading` record through `log_event` at DEBUG, with the detail - channel, AC, display text - beside quantity, value and unit (CORE-FR-065, #140).

### 5.2 ANA — `benchtools.analysis`

#### ANA-DD-WAVEFORM — `waveform.py`

- `decode_curve(payload, width, signed)` decodes big-endian 1- or 2-byte codes
  using `array`, byte-swapping only on a little-endian host.
- `WaveformPreamble` is frozen; `time_at(i)` and `volts_at(raw)` implement the
  manual's scaling relations. `start_index` makes a partial transfer report
  absolute record times.
- `Waveform` carries the record plus statistics and `clipped_sample_count`.
- **Four constructors, and why:**

  | Constructor | Input | Notes |
  |---|---|---|
  | `from_codes` | decoded codes | the common core |
  | `from_payload` | de-framed binary payload | used by drivers; does **not** parse a block header |
  | `from_block` | complete block with header | parses, then delegates |
  | `from_ascii` | comma-separated text | for ASCII encodings |

  The `from_payload`/`from_block` split is safety-critical: binary sample data can
  contain `0x23` (`#`), which a second pass of the block parser would misread as a
  header. `parse_ieee_block` is re-exported from `core.scpi`, where it is shared
  with the drivers that send and receive blocks.
- `waveforms_to_csv` exports several channels with one shared time column, and
  rejects records of differing length.

#### ANA-DD-MEASURE — `measure.py`

- `estimate_levels` builds a histogram and takes the most populated bin in each
  half as the base and top level — the same idea as an instrument's own high/low
  algorithm, and far more robust than min/max on a signal with overshoot. Falls
  back to min/max when the histogram is not credibly bimodal, and warns when the
  record is clipped, because every threshold derived from it is then wrong.
- `find_crossings` is a single forward pass with an arm/disarm state machine
  implementing the hysteresis band. Each accepted crossing is interpolated:
  `t = t[i-1] + (threshold - v[i-1]) / (v[i] - v[i-1]) * (t[i] - t[i-1])`.
- `measure_period` differences consecutive same-polarity crossings and returns a
  `PeriodResult` exposing mean, min, max, standard deviation, peak-to-peak jitter
  and frequency.
- `measure_channel_spread` is the headline unit: per channel resolve the threshold
  (from that channel's own amplitude by default), find the requested edge, record
  the crossing; then report per-channel times, skews relative to a reference
  (default: the earliest channel), the earliest and latest channel, the spread and
  the standard deviation. `require_all` decides whether a channel with no such
  edge is an error or is excluded.

`SpreadResult` stores the crossings and derives everything else as properties, so
there is one source of truth and the summary cannot disagree with the data.

#### ANA-DD-PLOT — `plotting.py`

`matplotlib` is imported inside `plot_waveforms` and the `Agg` backend selected,
so no display is needed on a test rig. Channel colours mirror the oscilloscope
front panel; the time axis auto-scales to an engineering prefix. Given a
`SpreadResult`, each channel's crossing is marked and the spread annotated — which
is what turns a skew number into reviewable evidence.

#### ANA-DD-SAMPLES — `samples.py`

`SampleSet` holds repeated readings of one quantity - the values, what each
was read from (a reply, a log line, a frame) and when - with `count`,
`complete`, `minimum`, `maximum`, `mean` and `spread` as properties, so a
specification can bound the spread and compare one source's mean with
another's. A set that got fewer readings than it asked for is returned, not
raised: a sensor that went quiet is a result, and `count` is the limit that
fails. Statistics are `None` only for an empty set. `extract_number` takes the
number from a pattern's first group and refuses a pattern with no group. The
dongle, the probe and the S2-LP each fill one (#95). `instants` keeps each
reading's host-monotonic time where the source gives one, beside `times`,
which stay relative to the first reading (#243).

#### ANA-DD-FRAMES — `frames.py`

Measures over decoded radio frames (#243), knowing no device. A `Frame` is a
payload, its decode, the host time it was read (`time_s`), the receiver's
error and any decode error; `Frame.from_packet` makes one from an S2-LP
packet. Three facts are read from the decode: `type`, `sensor_id` and
`frame.repeat`.

- `field_value` walks a dotted path through dictionaries and, for a whole
  number, lists; a path not there is `MISSING`, not `None`, since `None` can
  be a value. `matches` applies a `where`: each path to a value or a list of
  values any of which will do; equal values match, and so does text equal
  ignoring case, except that `True` and `False` match only themselves.
  `select` keeps the frames received intact and decoded that match type,
  source and `where`.
- `frames_from_log` reads an S2-LP packet log's received records back,
  skipping a truncated line, decoding again with a given decoder or else
  using the log's decode. The times are `monotonic_s` when every record has
  one, else `host_time`: one clock for the whole log, so an old log is still
  timed.
- `transmissions` groups copies per source and type: a copy joins the last
  group of its source and type when its repeat number is higher than that
  group's last copy's and it came within `COPY_GAP_S` (2 s) of it. Per source
  and type, so that frames of two sensors or two types interleaved do not
  split each other's copies; the time bound, so that a lost first copy on a
  lossy link does not join two transmissions a period apart.
- `intervals` times each transmission by its first copy, on the host clock
  (`time_s`, shared with the dongle's events) or the board's (`board_s`, from
  `board_time_us`, without the USB link's jitter but restarting with the
  board). A transmission closer than `burst_gap` to the one before joins its
  burst, so a chain is one burst. It returns the intervals between burst
  starts with their statistics and the counts above and below the bounds
  asked for. A frame with no time on the clock, or a time earlier than the
  one before in the same run (a `host_time` log across a clock step), is a
  `MeasurementError`. No interval is taken across a run boundary. On the
  board clock a board restart within a connection is unwrapped by
  `BoardClock` as a wrap, so it shows as an interval 4294.97 s long, not as
  time going backwards. Every measure takes `copy_gap`, checked by
  `check_copy_gap`: a finite time above 0 s, or `None` for no bound.
- `frames_from_log` numbers each frame's `run`, a new one wherever the
  records' `run` changes; `PacketLog` writes a fresh `run` id on every
  record of each log opened, so a file appended to by two runs keeps them
  apart. A log from before #243 is one run.
- `census` counts by type, with transmissions, lengths and, under `fields`
  so that no field name meets them, the distinct values of named fields;
  with `expected`, other types and undecodable frames are `unexpected`.
- `compare_copies` compares the copies of each transmission: bytes outside
  `ignore_offsets`, `same_fields`, an `ascending` field across transmissions
  (a value that cannot be compared does not ascend; `restart_at` starts the
  order afresh). `sequence` paths split the frames into sequences - one
  waveform's axis and buffer - each with its own order and positions; a
  transmission lacking one is `unsequenced` and left out of both.
  Given `positions` - a plugin's `frame_positions` hook, which returns the
  length of the whole sequence and the copy's values by position - it also
  counts transmissions whose copies carry distinct or repeated blocks, the
  positions shared within one transmission, and, summed over the
  sequences, the positions nobody carried and those given two values.
- `distinct_per_group` groups consecutive transmissions by a field and, per
  group, compares another field between its items: each transmission, or each
  combination of `item` fields (one waveform of a capture), taken once by its
  first transmission; an item whose transmissions disagree is
  `inconsistent`. It also counts groups that repeat the set before and groups
  that do not step by one, with an optional wrap.

Limits: copies are grouped by repeat number, with the ambiguity S2LP-DD-TRAFFIC
records for `dut_samples` (only an early copy of one transmission heard, then
only later copies of the next, reads as one). A packet log is read whole into
memory; a day's log at one frame a second is about 86 000 frames.

---

### 5.3 INST — `benchtools.instruments`

#### INST-DD-GENERIC — `generic.py`

`GenericScpiInstrument` adds nothing to `ScpiInstrument` beyond a model name. It
covers the part of every instrument that is always the same — prove it is
reachable, find out what it is, read its errors, send raw SCPI — and is what the
runner uses for a bench entry with no dedicated driver. Because it adds nothing,
it also demonstrates that the core is genuinely instrument-agnostic.

#### SCOPE-DD-CONST — `tek3014b/constants.py`

TDS3000-family enumerations and `ModelLimits`, the capability envelope
(channel count, volts/div range, position range, time/div range, record lengths,
average counts, bandwidth options). `TDS3014B_LIMITS` is the default instance;
supporting another family member is constructing a different one and passing it to
`Tek3014B(limits=...)` or `connect(..., limits=...)`.

#### SCOPE-DD-SCOPE — `tek3014b/scope.py`

The oscilloscope's SCPI vocabulary. Everything not specific to the instrument
comes from `ScpiInstrument`; this module contributes:

| Group | Members |
|---|---|
| Overrides | `initialise` (adds `HEADER OFF;:VERBOSE OFF`), `read_event_queue` (`ALLEv?`) |
| Vertical | `enable_channel`, `configure_channel`, `apply_setup`, `get_channel_setup`, `set/get_volts_per_div`, `set/get_position` |
| Horizontal | `set_time_per_div`, `set_horizontal_delay`, `set_record_length` |
| Trigger | `configure_edge_trigger`, `set/get_trigger_level`, `trigger_state`, `force_trigger` |
| Acquisition | `run`, `stop`, `single`, `is_busy`, `wait_for_acquisition` |
| Capture | `_read_preamble`, `_read_curve_payload`, `capture`, `capture_single` |
| Instrument measurement | `measure`, `measure_period`, `measure_delay`, `measure_summary` |
| Host analysis | `measure_channel_spread`, `measure_period_host` |
| Screen | `screenshot` |

Implementation notes:

- `_read_preamble` fetches all seven preamble fields in one compound query,
  turning seven round trips into one.
- `_read_curve_payload` consumes the block header via `read_exactly` and then
  exactly the declared byte count, returning the payload **already de-framed**.
- `capture` validates first, sends one `DATA:*` setup message, then loops the
  channels, warning for any whose record is clipped.
- `wait_for_acquisition` polls `BUSY?` to a deadline and, on timeout, includes the
  trigger state in the exception message.
- `screenshot` forces the hardcopy port to the command interface, optionally
  verifies the format and falls back to `BMPCOLOR`, raises the transport timeout
  for the transfer and restores it in a `finally`.
- `measure` raises when the instrument returns its 9.9E37 sentinel, rather than
  handing the caller a number that is not a measurement.

#### SCOPE-DD-SIM — `tek3014b/simulator.py`

`SimulatedTDS3014B` subclasses `SimulatedInstrument`, adding the TDS3000 command
set, instrument state and `ChannelSignal` — an analytic description of each input
(frequency, amplitude, baseline, duty, rise and fall time, delay). `curve_codes`
digitises it through the same preamble the driver uses to undo the scaling,
including clipping at the digitiser rail. Measurements are computed from the model
parameters, **not** from the sampled record, so host-side analysis is validated
against an independent reference. `make_png` produces a genuinely valid PNG.

#### SCOPE-DD-CLI — `tek3014b/cli.py`

Sub-commands `idn`, `capture`, `spread`, `period`, `measure`, `screenshot`,
emitting JSON so the tool composes into a harness. `--resource` defaults to
`sim://`. Per-channel options accept one value for all channels or one per
channel. A negative value must be passed with `=` (`--position=-4,-3`), standard
`argparse` behaviour, documented in the README.

---

### 5.4 JLINK — `benchtools.instruments.jlink`

Seven collaborators and a façade (JLINK-ARC-001). The split is by *reason to
change*: the MI grammar changes with GDB, RTT with SEGGER's protocol, ITM with the
ARM architecture, the envelope with the probe model.

#### JLINK-DD-GDBMI — `jlink/gdbmi.py`

The GDB/MI grammar, and nothing else: no I/O, no state. `parse_line` returns a
`ResultRecord`, `AsyncRecord`, `StreamRecord`, `PromptRecord`, or `None` for a line
that is not MI at all (GDB emits those on start-up).

Parsing points that matter:

- `parse_value` is a recursive-descent parser over a `_Cursor`, because MI values
  nest arbitrarily: `frame={args=[{name="x",value="1"}]}`.
- A list whose elements all carry the **same** name — `[frame={…},frame={…}]`, which
  is how a backtrace arrives — becomes a plain list of three frames, not a
  one-element dict that silently loses two. This is the defect this module exists to
  prevent; `test_gdbmi.py` pins it.
- Repeated result names at the top level accumulate into a list for the same reason.
- An unnamed tuple among the results is accepted and its fields merged in. GDB's
  own `load` emits one - `+download,{section=".sec1",...}` - and rejecting it
  abandoned a flash half-way (issue #69).
- `unescape_cstring` is separate and separately tested: MI strings carry `\n`,
  `\"`, `\\` and octal escapes, and a mis-unescaped path is a wrong file name.

#### JLINK-DD-SESSION — `jlink/session.py`

`GdbMiSession`: one command, one reply, over any `Transport`.

- Every command is prefixed with a monotonic token and the reply is matched on it,
  so a late reply cannot be read as the answer to the next question.
- **Drain before write.** MI async records (`*stopped`, `=thread-exited`) arrive
  unbidden, and the base transport discards buffered data before a write to avoid
  reading a stale reply. That is right for SCPI and wrong here, so the session
  drains asynchronous records into a queue first, using
  `Transport.has_buffered_data` to know there is something to drain.
- `wait_for_async` returns a record already buffered before waiting, re-raises
  `ConnectionFailedError` — a dead GDB is not a timeout — and treats any other
  transport error as "nothing yet" until the deadline.
- `execute_console` wraps `-interpreter-exec console "…"` with `\` and `"` escaped,
  for the commands that have no MI form (`monitor`, `compare-sections`, `load`).
- `GdbError` names the command and GDB's own reason, because "error" alone from a
  debugger is worthless.

#### JLINK-DD-SERVER — `jlink/server.py`

Discovery and lifetime of the J-Link GDB Server and GDB.

- `find_gdb_server` searches the Windows executable names first
  (`JLinkGDBServerCL.exe`, `JLinkGDBServer.exe`) then the Unix ones, on `PATH`
  and then in the SEGGER install directories (`SEGGER/JLink*`), newest release
  first; the diagnostic names the tool and where SEGGER installs it.
- `find_gdb` accepts `arm-none-eabi-gdb` or `gdb-multiarch` on `PATH`, then one in
  the Arm GNU Toolchain install directories, and a plain `gdb` only if
  `gdb_debugs_arm` says it can: MinGW's `gdb` is i386-only, and picking it failed
  later at attach with an error that did not name the cause (issue #69).
- `port_is_open` is checked **before** spawning: a server already listening is used,
  never duplicated — a second server on the same probe fails in a way that reads
  like a hardware fault.
- The server is spawned only for a local target (AD-13); for a remote one the driver
  attaches and says so.
- `was_spawned` gates `stop()`: a server the driver did not start is a server it must
  not kill (JLINK-FR-005).
- Flags: `-nogui -strict`. `-strict` so a bad device name fails at start rather
  than producing a half-working link. `-singlerun` was used, and removed: it makes
  the server exit when its first client disconnects, and the first client is
  `start()`'s own readiness check, so GDB found nothing listening (issue #69).
  `stop()` ends the server instead. `-silent` was removed too, so the start-up
  banner is printed.
- The server's output is drained by a reader thread, keeping the last lines for a
  start-up diagnostic and the banner for `probe_identity()`, which returns the
  probe's serial number, firmware and hardware. An undrained pipe fills and blocks
  the server on its next write.
- `find_jlink_commander` and `find_rtt_logger` find the `segger` backend's
  tools (`JLink.exe`, `JLinkRTTLogger.exe`; `JLinkExe`, `JLinkRTTLoggerExe`
  elsewhere, unverified) in the same order and the same SEGGER install
  directories as `find_gdb_server` (#71).

#### JLINK-DD-RTT — `jlink/rtt.py`

RTT over the server's RTT port, behind an `RttSource` protocol so the socket and the
simulator are interchangeable.

- `_pending` and `_history` are separate deques: reads consume `_pending`, while
  `_history` keeps every line for the report. They were one deque, and `history`
  then returned only what had not been read — a log with the interesting lines
  missing.
- `_pump()` is called synchronously at the start of every read, so a test's result
  does not depend on when a background thread happened to run.
- A partial line is retained until its terminator arrives; firmware writes half a
  line all the time.
- `RttTimeout` names the pattern sought **and** the text that did arrive. The text
  is usually the answer — a firmware assertion, a different prompt.
- `log_to` flushes per line, so the log of a target that then hung is complete.

#### JLINK-DD-SWO — `jlink/swo.py`

ITM/SWO packet decoding (ARMv7-M ARM Appendix D) and the SWO socket reader.

- `ItmDecoder.feed()` is incremental: SWO arrives in arbitrary TCP fragments.
- A source packet is identified by `header & 0x03 != 0` — the two-bit *size* field.
  Testing bit 0 alone, which reads plausibly, classifies every 16-bit ITM write as a
  protocol packet and silently drops it. `test_swo.py` pins the 1-, 2- and 4-byte
  cases.
- Local timestamp formats 1 and 2, extension, global timestamp, overflow and sync
  are decoded, because a decoder that skips the ones it does not need desynchronises
  on the first one it meets.
- `encode_software_event` and `encode_local_timestamp` exist so the tests build real
  packet streams rather than asserting against the decoder's own output.
- `timestamp_cycles` scales timestamps by the trace prescaler. **This scaling is
  from the architecture manual and is unconfirmed against a part** (CON-05,
  JLINK-OPEN-03), and the module says so where a reader will see it.

#### JLINK-DD-TIMING — `jlink/timing.py`

`TimingSample` and `TimingResult`: the result type, with no measuring in it.

`TimingResult` carries the method, the samples, the core clock and whether the
target was halted, and derives `seconds`, `microseconds`, `cycles`, `minimum`,
`maximum`, `spread`, `standard_deviation`, `resolution_seconds` and
`is_trustworthy` (false when the interval is under ten times the method's
resolution). `as_dict()` is the plain-types boundary of AD-15.

An empty sample list raises `MeasurementError` rather than reporting zero seconds —
a zero would be indistinguishable from a fast interval.

#### JLINK-DD-CONST — `jlink/constants.py`

The vocabulary and the envelope, as data (JLINK-FR-010): `DebugInterface`,
`ResetType`, `HaltReason` (with an `UNKNOWN` fallback, so a GDB version reporting a
reason this driver has not met does not crash the run), `BreakpointKind`,
`WatchpointKind`, `TimingMethod`, the server's ports, the DEMCR/DWT register
addresses, and `ProbeLimits` — hardware breakpoints, watchpoints, RTT channels,
maximum transfer size, core clock, and `cycle_counter_max_seconds`, the interval
beyond which the 32-bit cycle counter wraps.

`TimingMethod` carries the trade-off of each method in its docstring, next to the
member, because that is where the choice is made.

#### JLINK-DD-SIM — `jlink/simulator.py`, `jlink/simfirmware.py`

A simulated probe **and** a simulated target: `SimulatedFirmware` holds the
execution flow, cycle counts per location, symbols, memory, call stacks, RTT
traffic, ITM events and sections; `SimulatedJLink` answers the MI dialogue.

- `SimulatedFirmware`, `SimulatedSymbol`, the default firmware and the
  identity-record constants are in `simfirmware.py` (#349), re-exported by
  `simulator.py`, which keeps the MI dialogue.
- GDB's view of the core is kept apart from the core's: `gdb_knows_running`
  is set by an `-exec-continue` that leaves the core running and cleared by an
  attach, a step or an interrupt. A `monitor` command (#259) and a memory
  read or write (#239) are refused only while GDB knows the core runs; after
  an attach or a `monitor go` GDB does not know, and passes them on. A
  running core's registers read `0xDEADBEEF`, as the J-Link GDB Server
  answers for them (#349).
- The identity record (UICR CUSTOMER[0], `0x10001080`) holds the generic
  0x0A1B2C, which `sensor_bringup.yaml` finds over the air. `set_device_id`
  writes another; `JLinkProbe.connect` calls it with the sensor of a
  `simulated_target`, so a probe on the simulated sensor 5C1712 reads
  0x5C1712, as a real probe reads its sensor's ID (#471). The specifications
  that erase the part compare that ID with the sensor they name before they
  touch it; `benches/simulated_kepler_bench.yaml` is the bench whose probe
  passes that guard.
- The default firmware puts `sensor.c:40` at 5 000 cycles and `sensor.c:75` at
  69 000 — exactly 64 000 cycles, which at 64 MHz is exactly 1.000 ms. The timing
  tests therefore assert an exact figure rather than a range, and a scaling error of
  any size fails.
- `read_memory` special-cases `DWT_CYCCNT` so the counter advances with simulated
  execution.
- `-break-insert` is split with `shlex.split`, not `split()`: a condition contains
  spaces and quotes, and the naive split truncated `if sensor_count > 3` to
  `sensor_count`.
- A hardware breakpoint is reported as `type="hw breakpoint"`, which is what GDB
  says. Reporting `"breakpoint"` for both made the driver's hardware-breakpoint
  count always zero, so the envelope limit could never trip.
- `SimulatedFirmware.memory` holds bytes that belong to the **part** rather than
  to the program: the identity record at UICR `CUSTOMER[0]` — a validity byte of
  zero and then three identifier bytes in address order, `00 0A 1B 2C`. Raw
  bytes, not a word, because such a record has its own layout and byte order and
  writing it as a word would bake a guess about that into the fixture. The
  identifier renders as `0A1B2C`, which is in the name of the board the
  simulated dongle advertises (BLE-DD-SIM); the two must agree or the bring-up
  specification could not run without hardware.
- **Every `monitor reset` leaves the core halted**, whatever the reset type, as
  the J-Link GDB Server does: on 5C1712 with GDB Server V9.42, `monitor reset 0`
  left DHCSR at `0x00030003` and the firmware silent (#177). The target runs
  again only when the driver resumes it (`-exec-continue` or `monitor go`). This
  replaces D-39's model, in which `monitor reset 0` reset and then ran: that
  made a driver which never resumed the core look correct (D-48).
- **GDB's register cache is modelled** (#178). The registers GDB reports are
  `register_cache`, read from the core (`core_registers`) when GDB sees the
  target stop - attach, a breakpoint, a step, an interrupt - and forgotten
  when it sees the target run, on detach, and on `maintenance flush
  register-cache` (or `flushregs`). A `monitor` command changes the core and
  not the cache, so a read after `monitor reset` is stale until flushed, as on
  a real probe. Before this, a driver that never flushed read correct
  registers here (D-49).
- **An image on disk is programmed** (#239). `load "<file>"` naming a file
  that exists writes its ranges (`read_image`) into memory, reports them as
  `.sec1`, `.sec2`, ... as GDB names an Intel HEX file's sections, and keeps
  them in `loaded_images`; `compare-sections` with that file as the exec file
  compares memory with it. A path that does not exist, or a file holding no
  data, loads the firmware's sections, as before. `erase_flash` - `monitor
  flash erase`, and the simulated Commander's `erase` - erases every byte the
  model holds in the flash (below `0x100000`) and the UICR page (`0x10001000`
  to `0x10001FFF`), as a chip erase did on 5C1712; FICR and RAM keep their
  contents.

#### JLINK-DD-PROBE — `jlink/probe.py`

`JLinkProbe`, the façade: an `Instrument` (CORE-DD-INSTRUMENT) whose transport is a
GDB process or a simulator.

| Group | Members |
|---|---|
| Lifecycle | `connect`, `_post_open`, `load_symbols`, `attach`, `monitor`, `close` |
| Programming | `flash`, `verify`, `erase`, `image_build` |
| Execution | `reset`, `run`/`resume`, `halt`/`stop`, `step`, `wait_for_halt`, `is_halted`, `program_counter`, `registers`, `run_to` |
| Breakpoints | `set_breakpoint`, `set_watchpoint`, `list_breakpoints`, `delete_breakpoint`, `clear_breakpoints` |
| Memory | `read_memory`, `write_memory`, `read_word`, `write_word`, `read_u8`, `read_u16`, `read_integer`, `read_ram`, `write_ram` |
| Symbols | `read_variable`, `write_variable`, `variable_address`, `variable_size`, `_refuse_address_zero`, `_address_of`, `evaluate`, `call_stack`/`backtrace` |
| RTT | `rtt_start`, `rtt_stop`, `rtt_read_lines`, `rtt_lines_within`, `rtt_write`, `rtt_expect`, `rtt_command`, `rtt_log` |
| Timing | `enable_cycle_counter`, `read_cycle_counter`, `measure_time_between` |

Design points:

- `_parse_target` accepts `sim://`, `jlink://`, `gdb://` and `tcp://`, with or
  without a host and port, so one resource string covers the simulator, a local
  probe and a probe on another machine (AD-13).
- **`read_integer` states the byte order; the word accessors do not.** A word is
  little-endian because that is how the core loads one. A record a part was
  *programmed* with - an identifier written at manufacture - is usually in
  address order and need not be four bytes wide, and both are properties of the
  record rather than of the debugger. A misspelled byte order is refused rather
  than treated as little-endian, because it would otherwise read a plausible and
  entirely wrong number.
- **`image_build` is a claim about the file, not about the part** (CORE-DD-FIRMWARE).
  It reads the manifest beside the image the probe flashed, so a test can state
  the version it *put* on a board. Comparing that with what the running firmware
  reports over its own link is then a check on two independent things agreeing;
  a version typed into a specification would make it circular.
- **`rtt_lines_within` counts rather than waits.** `rtt_expect` raises on
  timeout, which a runner records as an error - the wrong verdict for a board
  that started and said nothing. A count is a measurement a limit can fail, so
  silence reads as a failed test (RUN-FR-031).
- Memory transfers are chunked to `ProbeLimits.max_transfer_bytes`; a 1 MB read is
  not one MI command.
- **A variable at address 0 is refused** (JLINK-FR-041, #352).
  `read_variable`, `write_variable` and `variable_address` take `&name` first
  (`_address_of`) and raise if it is 0. A variable the linker discarded can
  keep its debug entry with address 0, and GDB reports it as static storage
  there: on 5C1712 `m_freq` read `0x20000400`, the vector table's initial
  stack pointer. The check takes `&(name)`, parenthesised so that `a + 1` is
  not taken as `(&a) + 1`. An expression with no address, such as `$pc`, is
  not checked, nor one that may have a side effect - an increment, an
  assignment (`>>=` and `<<=` included) or a call (`_MAY_HAVE_SIDE_EFFECT`) -
  since the check would evaluate it a second time. Any parenthesis counts, so
  a cast is not checked either. The check costs one more MI command per access.
- **`attach` halts the core** (JLINK-FR-004, #349): `monitor halt` and a
  register-cache flush after `-target-select`. An attach halted the core on
  5C1712 (#95), but one made after an earlier client resumed the core with
  `monitor go`, which GDB never sees, found it running while GDB took it for
  stopped - and the driver's own `close` ends that way. On 5C1712 a container's attach
  to such a server found the core running: `halt` returned without halting,
  because the driver already believed it halted, and every register read
  `0xDEADBEEF`. `monitor halt` on a halted core changes nothing. `halt` on a core already
  halted reports its innermost frame (`_innermost_frame`), not address 0.
- **`close` resumes the core unless `leave_halted` is set** (JLINK-FR-006). The
  core is halted on attach, and `-target-detach` leaves it halted:
  observed on an nRF52840 with J-Link V9.42 as DHCSR `0x00030003` and a sensor
  that stopped advertising until reset. `close` therefore sends `monitor go`
  before detaching.
- **`reset(halt=False)` resumes the core after the reset** (#177). The GDB
  Server halts the core after `monitor reset` whatever the reset type, so
  `reset` sends `monitor reset 0` and then `run()` (`-exec-continue`). It
  resumes through GDB rather than with `monitor go` so that GDB's view of the
  target agrees with the core, as it does after `run()`: a later `halt()` sends
  `-exec-interrupt` to a target GDB knows is running.
  `reset(halt=True)` sends `monitor reset` and `monitor halt` and leaves it
  halted.
- **`restore(images, keep=(NRF52_UICR,))` puts a known image set back**
  (#264). It halts the core, reads every kept range, flashes each image in
  order with `preserve=keep` - so an image holding a UICR record, which erases
  the page (#69), has it written back at once - then reads the ranges again and
  raises if any differs, before leaving the core running (`run=True`) or
  halted. `RestoreResult` carries every `FlashResult`, the ranges as read
  before, and `unchanged`, so a specification can assert on it.
- **`backup(directory, regions=None)` reads the target into a backup that
  `restore` puts back** (#239, JLINK-DD-BACKUP). It resets with the core
  halted, reads every region twice (`_read_twice`; on `gdb` the core stays
  halted between the reads), writes each as Intel HEX, and requires the two
  reads to agree and the file to read back as the bytes. The halt is what
  keeps the firmware from writing its data pages during the read; the second
  read catches a fault in the transfer or the read, not a firmware write; only then is the
  manifest written, so a backup that failed cannot be restored by mistake. The
  default regions are the nRF52840's whole flash and its UICR: a reference
  image can bring another SoftDevice and bootloader, and the sensor is
  restored only when those come back. Halting stops a SoftDevice's radio
  (JLink_Integration_Notes §4.2), so the step ends, in a `finally`, with the
  reset that lets the core run (`run=True`), whether or not it succeeded.
- **`restore(backup=...)` takes a backup instead of images.** The manifest
  and its files are checked (`load_backup`) before anything is sent to the
  part. `_erase_for` decides the erase: as asked, else on only when the
  backup holds the whole part (`NRF52_WHOLE_PART`, the flash and UICR); from
  a backup of less an unstated erase is refused with a `ConfigurationError`
  naming what it would lose (`not_held`), since that would be gone for good.
  `_save_before_restore` then takes a pre-restore backup with `backup(...,
  label="pre-restore")` under `pre_restore` (by default the directory
  holding the backup's own): the whole part before an erase, the backup's
  regions otherwise, and every kept range the backup does not hold; with
  `backup_first=False`, an erase still saves those kept ranges, which would
  otherwise exist only in memory. Then the part is reset, the kept ranges
  read, the chip erased (UICR too), each region's file flashed without
  `preserve` and verified - the UICR region first (`_uicr_first`), so the
  page that carries the part's configuration is in place before the rest - the kept ranges the backup does
  not hold written back (`covered`), and every region read back and its
  SHA-256 compared with the manifest's (`_check_regions`). A range the backup
  holds - by default UICR - is restored from the backup, not written back: the
  erase has taken it, and writing back the pre-restore bytes over the
  programmed ones would fail. The erase also covers the SoftDevice caveat
  (QS-01 and QS-01b chip-erase 5C1712 to go between s140 6.1.0 and 7.2.0) and makes
  the erased bytes the backup's files leave out read erased. `RestoreResult`
  adds `backup`, `erased`, `regions` (`name -> address, size, sha256,
  matched`) and `pre_restore`. Any exception while erasing or programming -
  the probe's, or the host's, such as an `OSError` - is raised again as a
  `BenchToolsError` from it by `_restore_failed`, saying the part is erased
  (or not) and partly programmed with the core left halted, the restore to
  re-run, the pre-restore manifest, and to reset the part once recovered. `restore` with images keeps its #264 behaviour unless
  `erase=True`; an erase then saves the kept ranges first, under
  `results/jlink_pre_restore` unless `pre_restore` says otherwise.
- **`reset` and `flash` halt a running core first** (`_stop_if_running`,
  #259). GDB refuses every `monitor` command while the target runs ("Cannot
  execute this command while the target is running"), so after
  `reset(halt=False)` the next reset, and the one `flash` makes, failed on
  5C1712. Both now send `-exec-interrupt` through `halt()` when the driver
  has the core running; `flash(reset=False)` halts it before `load`. A core
  already halted is not interrupted, which would wait for a stop that never
  comes.
- **`read_memory` and `write_memory` halt a running core too**, and leave it
  halted (#239). GDB refuses `-data-read-memory-bytes` while the target runs:
  the first Kepler reference run, on 5C168B on 2026-12-10, stopped at the read
  of the ID word after the backup's `reset(halt=False)`. The accessors built
  on them (`read_word`, `read_u8`, `read_integer`, `write_word` and the rest)
  do the same. The halt is logged at INFO, since the target stops doing its
  work, a sensor stops advertising, until a `reset` or `run`.
- **`flash` times the programming, not only `load`** (#472). The J-Link GDB
  Server takes `load` into its flash cache and programs the flash at the
  `-file-exec-and-symbols` of the symbol load that follows. On 5C1712 on
  2026-12-10, `load` of 821 888 bytes returned in 0.23 s, a read of the first
  4 bytes loaded was answered from the cache in 0.01 s, and the symbol load
  took 27.96 s; on 5C168B on 2026-12-09 the same pattern gave 0.20 s and
  28.1 s. `flash` stops its clock after the symbol load, so with a path
  `FlashResult.seconds` and the "flashed ... (load, programming and
  symbols)" log include the programming (28.22 s logged on 5C1712). A flash
  of the image already held (no path) loads no symbols; its time is the
  load's alone, and the log says "load only".
- **`reset` flushes GDB's register cache** (`_flush_register_cache`, #178).
  GDB never sees what a `monitor` command does to the core, so after `monitor
  reset` it still reported the registers it had read before: on 5C1712 the
  first `program_counter()` after `reset()` returned the pre-reset PC while
  `monitor reg pc` gave `0x00000A80`, the reset handler. `reset` therefore sends
  `maintenance flush register-cache` after the reset (after `monitor halt` when
  halting, before `run()` when not), and raises if GDB refuses it, rather than
  let a later read return a value the core no longer holds.
- **`flash(path)` loads the file by name, then reads it as the executable** for
  `verify`. GDB 15.2 on Windows exited with status 3 after `file` then `load` of
  an Intel HEX file on a mapped drive ("has changed; re-reading symbols");
  `load <file>` first did not. ELF and Intel HEX both work, and HEX images are
  verified section by section like ELF ones.
- **`flash(preserve=...)` keeps named ranges.** Flashing an nRF52840 image whose
  HEX holds a UICR record erased the whole UICR page, including a sensor ID at
  `0x10001080` the image did not contain. Each preserved range is read after the
  reset, written back after programming and verification if it changed, and
  read again; a range that will not stick raises.
- **Structures are parsed before strings.** `_parse_gdb_value` recognises
  `{name = value, ...}` first and splits it at top-level commas outside quotes and
  nested braces (`_split_fields`); before, a structure holding a `char *` came
  back as that pointer's string.
- **`erase` resets and halts first, then checks.** On an nRF52840 running its
  firmware, `monitor flash erase` reported "Flash erase: O.K." and erased
  nothing; from reset with the core halted it erased flash and UICR. The word at
  `blank_check_address` (default 0) must then read `0xFFFFFFFF`, or `erase`
  raises.
- **`rtt_start` does not require `monitor rtt start`.** J-Link GDB Server V9.42
  rejects it and serves RTT channel 0 on its RTT port unasked, so the command is
  sent but an error is ignored.
- **Identity falls back to the server banner.** J-Link GDB Server V9 answers
  `monitor version` with "Unsupported remote command"; when that yields nothing,
  `_read_identity` uses `GdbServer.probe_identity()` of a server the driver
  started. For a server it only attached to, the identity says no version was
  reported rather than guessing.
- `_counter_delta` handles the cycle counter's 32-bit wrap; over a 64 MHz core that
  is every 67 s, well inside a plausible measurement.
- `measure_time_between` dispatches on `TimingMethod` to `_run_to_breakpoint`,
  `_measure_target_variables` or `_measure_swo`, and every path returns the same
  `TimingResult`, so a specification asserting on `microseconds` does not care which
  method produced it.
- `VerifyResult.matched` is false for an empty section list: "nothing was compared"
  must never render as a pass (JLINK-FR-022).
- The RTT client is attached automatically when the transport's responder is a
  simulated probe, so a simulated bench exercises the RTT paths rather than skipping
  them.
- `connect(attach=False)` reads RTT without ever stopping the target: the GDB
  Server is started with `-nohalt`, `_post_open` does not attach, and `rtt_start`
  sends no `monitor rtt start` (V9.42 serves RTT unasked). A GDB attach halts the
  core even with `-nohalt`; on 5C1712 that dropped the BLE link and the
  SoftDevice then faulted (#95). `JLinkRttReader` is the same class with
  `attach=False` forced, registered as driver `jlink-rtt`, so a specification
  that needs it is refused a bench offering an ordinary `jlink`.
- `rtt_samples` takes a number from each of the next N matching RTT lines,
  discarding lines already buffered - they were logged before the test asked.

#### JLINK-DD-SEGGER — `jlink/segger.py`

`SeggerJLinkProbe`, the `segger` backend (#71): a `JLinkProbe` subclass, so a
bench registers and checks it as one, whose operations are J-Link Commander
runs instead of GDB/MI commands. `JLinkProbe.connect(backend="segger")` calls
`open_segger` through a registry (`register_backend`, `backend_opener` in
`probe.py`), so `probe.py` does not import the module that builds on it.

- **One Commander run per operation.** Nothing is held open, so a failed run
  leaves no session behind. `_run` refuses every run on a link opened with
  `attach=False` (RTT only), as the `gdb` backend's RTT-only link does.
- **Flash**: `r`, `h` (left out for `reset=False`; `loadfile` still resets
  and halts the MCU itself, which its own message says), `loadfile <image>`.
  The image is read on the host (`JLINK-DD-IMAGE`), and `_compare` reads each
  range back with `savebin` in one run and compares it: the per-range verdict
  `compare-sections` gives `gdb`. Sections are the image's ranges (ELF
  segments, HEX runs), since nothing reads section names.
- **Erase**: `r`, `h`, `erase` (chip erase), then the blank-check word read in
  a run of its own, as `gdb`'s erase is checked (issue #69).
- **Memory**: `savebin <file>, <addr>, <n>` into a scratch file, which is read
  and removed; `w4` for whole aligned words and `w1` for the rest. A write is
  read back in a **new** run, so the read is the part's and not the DLL's
  flash cache, and raises if it differs. `verify=None`, the default, reads
  back memory and not a write any byte of which falls in the peripheral
  (`0x40000000`-`0x5FFFFFFF`) or system (`0xE0000000` up) region
  (`is_register_address(address, size)`, over the whole range): a
  write-1-to-clear bit reads back 0. `verify=True` or `False` decides either
  way; the CLI's `write --no-read-back` passes `False`.
- **Run control**: `reset` is `r` with `h` or `g`; `run` always sends `g`,
  whatever this instance did before (the CLI's `halt` and `run` are two
  instances); `halt` returns a `HaltInfo` with no location. After each,
  `core_is_halted` reads DHCSR (`S_HALT`, bit 17) in a run of its own and
  `is_halted` reports that. `run` and `reset(halt=False)` raise if the core
  is still halted; `halt` raises if Commander's exit let the core run again
  (seen once, JLink_Integration_Notes §4.3); `reset(halt=True)` only logs it,
  since `restore` resets halted and `loadfile` halts for itself. The DHCSR
  run's connect leaves a running core running, and a halt made by `h` does not
  survive Commander's exit, so `halt` raised every time it was tried (nRF52840 5C1712, J-Link OB V8, Commander V9.42,
  2026-11-14, JLINK-OPEN-05). Each of these is two Commander runs.
- **Close**: a run of `g` if the probe ran anything and `leave_halted` is not
  set (JLINK-FR-006).
- **RTT**: `RttClient` over `RttLoggerBackend`; the core is let go first
  (`run`). If the client fails to start after the logger did, the logger is
  stopped. On Windows the logger runs in a process group of its own and
  `finish` sends it CTRL_BREAK, which V9.42 obeys at once; it ignores a key
  on a pipe. `rtt_stop` and close call the source's `finish` before the client
  stops, so its last pump reads what the logger wrote as it quit. The CLI's
  `rtt` sends no further Commander run while the logger reads.
- **Refusals**: `GDB_ONLY_OPERATIONS` maps each GDB-only method to the reason,
  and `_install_refusals` replaces each with one raising
  `UnsupportedOperationError` (a `ConfigurationError`) that names the
  operation and the backend, before anything is sent. `session` refuses too.
- **Backup** (#239): `_read_twice` reads every region twice in one Commander
  run - `r`, `h`, then `savebin` of each region, then of each again - since
  ending a run let a halted core go on 5C1712 (§4.3 of the notes) and the
  firmware could change its data pages between two runs. Inside the run the
  halt keeps the firmware from writing; the second pass catches transfer and
  read faults only. `backup` and `restore(backup=...)` are otherwise the base
  class's.
- Results carry `backend` (JLINK-FR-009): `FlashResult`, `VerifyResult` and
  `RestoreResult` have the field, `as_dict` reports it, and `JLinkProbe.backend`
  is `"gdb"`, `SeggerJLinkProbe.backend` `"segger"`.

#### JLINK-DD-COMMANDER — `jlink/commander.py`

Running SEGGER's tools for the `segger` backend.

- `JLinkCommander.command_line`: `-NoGui 1 -Device <d> -If <i> -Speed <s>
  -AutoConnect 1 [-USB <sn>] -CommandFile <f>`. Each option was read from the
  V9.42 binary's strings on 2026-11-13 (ETB-RISK-004); none was run against a
  probe. `run` writes `exitonerror 1`, the commands and `q` to a command file
  in a per-runner scratch directory, runs it with a timeout, and passes the
  output to `check_output`.
- `check_output` fails a run on a non-zero status **or** on any line holding
  one of `ERROR_MARKERS`, each a message the binary prints: whether
  `JLink.exe` exits non-zero when `ExitOnError` stops it is not documented
  locally. `CommanderError` carries the tool's last lines. The two notices
  "J-Link connection not established yet ..." and "Target connection not
  established yet ..." are not markers: Commander V9.42 connects lazily and
  prints both on every successful run (JLINK-OPEN-05). `JTAGConf>` is a
  marker: it is printed when `-If JTAG` meets an SWD-only target, and the run
  then exits 0 with nothing else said.
- `identify` runs `f`, which connects to the probe and not to the target, so
  that the banner is printed; an empty command file never connects.
- `parse_banner` reads `S/N:`, `Firmware:`, `Hardware version:` and the
  Commander version, formats found in the binary.
- `file_argument` quotes a file name only if it holds white space; whether
  Commander accepts the quotes is unverified and logged.
- `RttLoggerBackend` is an `RttSource`: it starts `JLinkRTTLogger.exe -Device
  -If -Speed [-USB] -RTTChannel <n> <file>` (channel always given: the
  logger's default is 1), reads new bytes from the file at each poll, reports
  a logger that stops by itself with what it printed, and refuses `rtt_send`
  (`RttReadOnlyError`). Each session writes its own file
  (`rtt_channel_<n>_<session>.log`), so nothing is replayed and the read
  position is that file's. An old file that cannot be removed - another
  logger still writing it - is a `ConnectionFailedError` saying so. `finish` sends a newline and closes the logger's
  input, waits `quit_timeout` for it to exit and close its file, and only then
  terminates it; the file stays readable until `rtt_close`. An exception,
  `BaseException` included, while waiting for the logger to start stops it. `SimulatedReadOnlyRtt` makes the simulator's RTT
  read-only in the same way.

#### JLINK-DD-SIMCOMMANDER — `jlink/simcommander.py`

`SimulatedCommander` runs the same command files against the `SimulatedJLink`
target the simulated GDB uses: memory, flash, halted state and RTT are that
model's. Its output lines are the binary's message texts, so `check_output`
is exercised on real wording, and `savebin` writes a real file. `log` keeps
every command file run. `exit_resumes` (default on) models what was seen once
on the bench: ending a Commander session let a halted core run.
`savebin` of DHCSR returns `0x00030003` or `0x00050001` from the model's
halted state, the values 5C1712 gave. `erase_works=False` makes `erase` say
"Erasing done." and erase nothing, and
`flash_matches=False` corrupts what `loadfile` writes, so the backend's own
checks are shown to catch both. With no image on disk, `firmware_image` gives
the simulated firmware's flash sections with a byte pattern. It is a module
of its own because `simulator.py` is at pylint's module-length limit.

#### JLINK-DD-IMAGE — `jlink/image.py`

What an image writes, read on the host for the `segger` backend's read-back.
Intel HEX: record types 00, 01, 02 and 04, with 03 and 05 skipped, each
record's length and checksum checked, and the bytes merged into contiguous
`ImageRange`s. ELF: 32-bit little-endian only, the `PT_LOAD` segments with
file bytes, at their physical address. A raw binary is refused, as on `gdb`.

`write_intel_hex(address, data)` writes the other way, for a backup (#239):
extended linear address (04) and data (00) records of 16 bytes, none crossing
a 64 KiB boundary, and an end-of-file record. A record whose bytes all read
`ERASED` (`0xFF`) is left out by default, so a mostly empty 1 MB flash makes a
small file; what is left out reads erased only on an erased part, which is why
a backup is restored after a chip erase.

#### JLINK-DD-BACKUP — `jlink/backup.py`

A backup on disk (#239). `backup_regions` turns the `regions` argument into
checked `(name, address, size)` entries - `(address, size)`, `(name, address,
size)`, a mapping or `NAME=ADDRESS:SIZE`, numbers as `0x` strings allowed -
and refuses an empty or overlapping region, a repeated name, or a name that
cannot be part of a file name; `None` gives `NRF52_BACKUP_REGIONS`, the whole
1 MB flash (`NRF52_FLASH`) and UICR (`0x10001000`, `0x310`, as `NRF52_UICR`).
`NRF52_WHOLE_PART` is what a chip erase takes, the same two ranges, and
`NRF52_UICR_RANGE` the UICR page; `not_held` gives the parts of ranges no
region of a backup holds.
`new_backup_directory` makes a new directory named by the UTC time
(`20261209T101500Z`, then `-2`, `-3` in the same second) and never reuses one,
so no backup is written over another. `BackupResult` holds the directory, a
`BackupRegion` per region (name, address, size, file, the SHA-256 of the
region's bytes and of the file), the backend, the time, the `benchtools`
version and a `label` (`pre-restore` for the backup `restore` takes first); `manifest` is the path `restore(backup=...)` takes, and
`write_manifest` writes `jlink_backup.json` (`format:
benchtools-jlink-backup`, `version: 1`). `load_backup` reads a manifest, or
the directory holding one, and refuses a manifest of another format, regions
that overlap or repeat a name (through `backup_regions`), a file named
outside the directory, a missing file, a file whose SHA-256 differs
from the manifest's, and a file whose bytes - the erased ones it leaves out
filled in by `region_bytes` - differ from the region's SHA-256. `covered`
splits `restore`'s kept ranges into those a backup holds and the rest.

#### JLINK-DD-CLI — `jlink/cli.py`

Sub-commands `info`, `flash`, `backup`, `restore`, `verify`, `erase`, `reset`,
`run`, `halt`, `read`, `write`, `var`, `stack`, `rtt`, `time`, emitting JSON
(AD-15). `backup DIRECTORY [--region [NAME=]ADDRESS:SIZE]...` and `restore
[IMAGE...] [--backup PATH] [--keep ADDRESS:SIZE]... [--erase|--no-erase]
[--no-backup-first] [--pre-restore DIRECTORY]` (#239); `restore` with both images and `--backup`, or with neither, is a usage
error, and both leave the core running unless `--halt`. `halt`, `reset`
without `--run`, and `run --until` set `leave_halted`, since a halted core is their
purpose; every other sub-command leaves the target running (JLINK-FR-006). `--backend
{gdb,segger}` (default `gdb`), `--commander` and `--rtt-logger` choose the
backend and its tools (#71); `write --no-read-back` is refused on `gdb`, which
never reads back; `info` and `erase` report the backend, and `info`
reports no program counter on `segger`. The `time` sub-command adds a
`warning` key when the result is not trustworthy, so a figure quoted from a shell
script carries the same caveat the API gives.

---

### 5.5 BLE — `benchtools.instruments.nordic_dongle` and `firmware/nordic_dongle`

One element in two languages (AD-16). The host units come first, then the
firmware units; `BLE-DD-PROTOCOL` is the interface both sides are built from.

#### BLE-DD-PROTOCOL — `protocol.py` and `firmware/include/protocol.h`

The header is the contract: command table, event table, error table and size
limits (`PROTOCOL_*`), as X-macro tables the firmware expands into its dispatch
table and the host's test suite parses. Each table takes its entry macro as
the parameter `X`, so each user passes a macro of its own and none is
`#undef`'d (#379). `protocol.py` is the host's parser for the same
grammar: `parse_line` returns a `Reply`, an `Event`, or `None` for a line that
is not ours - a boot banner, a stray newline.

Points that matter:

- A value may be empty (`name=` for a sensor advertising no name) and may
  contain `=`; only the first `=` of a token separates. A token with no `=` is
  kept under its own name, which is how the positional words of
  `ok Nordic PCA10059 proto=1.0` survive.
- The advertised name is the one value that may hold a space: the firmware
  writes it as received, last in `+sensor` (`cmd_parser.c`), and before the
  last field of its line elsewhere: `data=` in `+adv` (`ble_scanner.c`),
  `known=` in the `select` reply and `connected=` in the `selected` reply
  (`cmd_parser.c`); the `connect` reply carries no name. The name is sliced
  from the line, never re-joined, so its spacing is kept (#415):
  - in a `+sensor` line everything after the first `name=` token is the
    name, a part holding `=` included (`_NAME_LAST_EVENTS`);
  - in a line that ends in one of the fields of `_FIELDS_AFTER_NAME`, the
    name is everything between `name=` and the single space before that
    field, so a part holding `=` is kept and overwrites no field (#430);
  - in a line where no later token holds `=`, the name is the rest of the
    line;
  - only in a line of some other shape, which the firmware does not write,
    is each word with no `=` joined onto the name and a part holding `=`
    read as a field. Each key that a line carries more than once is listed
    in the line's `repeated`, so an overwrite is reported, not silent
    (BLE-DD-SESSION).

  `test_protocol.py` `TestFirmwareFieldOrder` reads the firmware's format
  strings and fails if `+sensor` stops ending in `name=%s` or another line
  stops ending in one field of `_FIELDS_AFTER_NAME` after the name (#430).
  The firmware behaviour is taken from its sources and the simulator; no
  spaced name has yet been seen from a real dongle or sensor.

  **Decision: host side only** (the owner's choice on #415). Alternatives,
  named by what #415 rules out ("no dongle firmware change and no protocol
  version change"), not listed in the decision itself:
  - the firmware escapes or quotes the name, with a protocol version change;
  - the firmware writes `name=` last in every line, as it does in `+sensor`.

  Neither was taken: each needs every dongle reflashed, and a host that also
  reads the older protocol still needs this parser. The host can recover the
  name from the field order the firmware already writes, and
  `TestFirmwareFieldOrder` fails if that order changes. No Kepler sensor
  advertises a name with a space (#415). Recorded by #427.
- Only the line terminator (`\r`, `\n`) comes off the end of a line, here
  and in `DongleSession`, so a name's own trailing spaces are kept and a
  name of spaces only is not read as no name (#430). `name_has_space` tests
  for any whitespace, matching the split.
- Addresses are validated and upper-cased, and carry an optional `/<type>`
  suffix. The type travels with the address everywhere because connecting with
  the wrong one fails by never finding the device - the least diagnosable
  failure in BLE.
- No I/O and no state, so every shape is a one-line test rather than a hardware
  session.

#### BLE-DD-SESSION — `session.py`

`DongleSession`: command in, reply out, with events queued beside it.

- Lines are classified before use, so an advertising report that arrives while a
  command is outstanding is never mistaken for its reply. Nothing is discarded:
  that report is exactly what a profile capture must not lose.
- `collect(duration, on_event, stop)` reads events; `stop` ends collection on a
  predicate. That predicate is what lets a capture be bounded by the *dongle's*
  clock: against a simulator, whose clock advances as fast as it is read, a
  wall-clock bound would collect eight minutes of advertising in a quarter of a
  second (defect D-16).
- `wait_for_event` is satisfied by an event already queued, so a caller that
  asks a moment late is not made to wait for a second one.
- Each event gets `host_time` (wall clock) and `monotonic_s`
  (`time.perf_counter`, the clock S2-LP packets are stamped with) as its line
  is read, and the latest `+disc`'s is kept as `last_disconnect_s` (#243).
- A line whose `repeated` is not empty is logged as a `ble_repeated_field`
  warning, with the line and the keys, and noted in the session log, because
  one of its fields may have been replaced by a part of an advertised name
  (#430).
- Session logging lives here because this is the only place that sees the whole
  conversation, including lines the driver ignored. A log that omits what the
  tooling discarded cannot explain why it discarded it. Flushed per line.

#### BLE-DD-PROFILE — `profile.py`

`AdvertisingEvent` and `AdvertisingProfile`. Three subtleties, each handled here
rather than left to whoever reads the numbers:

| Subtlety | Handling |
|---|---|
| One advertising event is up to three packets (channels 37/38/39) | Reports within `COALESCE_WINDOW_S` (5 ms) are one event; the first is kept, so the interval is measured from the same point each time |
| The specification *requires* jitter: advDelay is a uniform 0-10 ms added to every interval | `expected_jitter_s` states what a conforming sensor shows (2.89 ms); `within_specification` allows for it; the inferred nominal interval subtracts the mean 5 ms |
| A missing beacon and a lost USB line look identical | The firmware counts what the radio delivered, the host counts what arrived, `is_complete` compares them |

Intervals are subtracted as integer microseconds and converted once. Subtracting
two floats puts an exactly nominal 100 ms interval at 0.09999999999999998, which
fails a limit written as ">= 0.1" - a sensor rejected by floating-point
representation rather than by behaviour (defect D-15).

#### BLE-DD-SCRIPT — `script.py`

`CommandScript`, `ScriptTest`, `ScriptStep`, `PrefixTimeout`; `parse_script`,
`load_script`, `longest_prefix`. The document that specifies the sensor's command set, read as the test of it
(AD-23). Running it is BLE-DD-SCRIPTRUN.

Design points:

- **The reader is strict and the diagnostic names the line.** A row that cannot
  be read, a step number used twice in one test, a delay that is not a positive
  duration: each is refused. These documents are maintained by hand, and a row
  skipped quietly is a command nobody tested and nobody missed.
- **What a row is, is decided by its cells.** `delay <ms>`, `connect <sensor>`
  and `disconnect` act on the dongle; any other command goes to the sensor. An
  expected response of `<disconnect>` says the sensor will drop the link. The
  Timeout and Note columns are optional, and a table naming none of the step
  columns is prose.
- **Variables are substituted as the rows are read**, from a `| Variable |
  Default |` table that must come before the first step, overridden by the values
  given for the run. An undeclared name, a value for one, or a required variable
  left unset is refused naming the line, so a misspelt `--var` cannot leave a
  default silently in force. The syntax is Robot Framework's, `${NAME}`.
- **Timeouts by command prefix are decided as the rows are read** (#60). A
  `| Command prefix | Timeout (ms) |` table before the first step is kept as
  written and resolved when the variables bind, so a `--var` value reaches a
  `${NAME}` in it; the values given for the run (`timeouts=`) then replace the
  row for the same prefix, ignoring case, or add one. Each command row with an
  empty Timeout cell takes the longest prefix it starts with
  (`longest_prefix`), and `ScriptStep.timeout_from` records why - `Timeout cell`
  or `prefix WR (document)` - so the runner needs no knowledge of the table.
  The Timeout heading is a step table's too; the Command prefix heading is what
  makes the table a prefix table.
- **The reader is split from the runner** because together they passed the
  1000-line limit; `_Reader` holds the state of one document being read, so each
  kind of row has one place.
- **Outcomes are plain strings**, not the runner's `Status`: an instrument may
  not import the runner (CORE-NFR-009), and these strings end up in a document
  a person reads.

#### BLE-DD-SCRIPTRUN — `script_run.py`

`run_script`, `StepResult`, `ScriptRun`, `EventLog`. Runs a document read by
BLE-DD-SCRIPT, one step at a time.

- **One result per step, the first that applies.** ERROR when the system
  returned a failure code (a `BenchToolsError` from the dongle, including no
  reply where one was expected); SKIP when nothing was expected; FAIL when the
  reply differs; PASS when it matches. Silence where nothing was expected stays
  a SKIP, so a command that never answers can still be sent. A run is ERROR,
  else FAIL, else PASS.
- **A skipped step must never read as one that passed.** `ScriptRun` reports
  passed, failed, errored *and* skipped, and `CommandScript.checks` says how many
  rows make a claim at all.
- **The time is the dongle's, quoted at 10 ms and kept at microseconds.**
  `RESOLUTION_S` is what the report shows; `StepResult.elapsed_s` is what was
  measured and `clock` is which clock measured it (BLE-NFR-005). For a
  `<disconnect>` step it is the write to the `+disc`; a reason of `0x08` means a
  supervision timeout, so the figure includes the dongle's 4 s wait.
- **Each result says how long it could wait, and why.** `_timeout_for` takes the
  step's own timeout - its cell's or its prefix's, settled by BLE-DD-SCRIPT -
  else the run's default for what it waits for: `timeout` for a reply or a
  `<disconnect>`, `listen` for a listening window. `StepResult.timeout_s` and
  `timeout_from` carry it into the report's Timeout column, the JSON and the
  `TX` line of the event log (#60).
- **A step never raises.** Its outcome *is* its result: an exception from one
  command would abandon the rest of a document. The handlers catch
  `BenchToolsError` only, so a bug still surfaces.
- **A link the document opened is closed** in a `finally`, pass or fail.
- **A `connect` step makes `CONNECT_ATTEMPTS` tries at most, whatever the
  failure.** It calls `open_link(attempts=1)` for each, because the driver's own
  retry on 0x3E would otherwise multiply them, and writes each failed try to the
  event log as a `CONNECT` line with no result before the next (#180).
- **The event log is written as it happens**, one tab-separated line per event,
  flushed per line so an interrupted run still leaves it, and kept on the
  `ScriptRun` as well. Its time is the host's to the millisecond; the dongle's
  measurement travels in the RX line's data.

#### BLE-DD-LATENCY — `latency.py`

`ResponseSample` and `ResponseTiming`: the result type for a command/response
round trip, with no measuring in it.

`ResponseSample.value` is what a reply reports: the text after its first
` = `, trimmed (#102). A specification compares it with the same value from
elsewhere - a VERSION frame's SHA against `RD SHA` - where the rest of the
reply is not carried.

Two clocks are carried: the dongle's (the measurement) and the host's (the
cross-check). `resolution_s` is 1 us for the first and 1 ms for the second - not
the microsecond `perf_counter` will print, because the figure carries USB
polling and OS scheduling. `quantisation_s` is the connection interval: a reply
cannot arrive between connection events, so a latency inside one interval says
where the write landed, not what the firmware did, and `is_trustworthy` is false
there.

Deliberately a sibling of `JLINK-DD-TIMING` rather than a shared type: the two
measure different things with different floors. If a third instrument needs
statistics of this shape, the place for them is `benchtools.analysis`.

#### BLE-DD-CONST — `constants.py`

The command set, event names, error codes, address types and the firmware's
capability envelope, as data. Every name here also appears in `protocol.h`, and
`test_firmware_protocol.py` compares the two (BLE-NFR-003).

`DongleError.coerce` and `AddressType.coerce` fall back rather than raising, so
a dongle running newer firmware that reports a code this driver has not met
degrades instead of crashing a run. `DongleLimits` holds the `PROTO_MAX_*`
figures so the driver refuses an over-long payload with a clear message rather
than letting the firmware truncate it silently, and states both clocks'
resolutions - 1 us on the dongle, 1 ms on the host - in one place.

`CONNECT_ATTEMPTS` (3) bounds both ways into a link, a `connect` step and
`open_link`, so the two cannot drift apart. `REASON_NOT_ESTABLISHED` is the
`+disc` reason `open_link` tries again on.

`DISCONNECT_EVENT_TIMEOUT` (6 s) outlasts the 4 s supervision timeout: a sensor
that has just reset cannot acknowledge `disconnect`, and its `+disc` came
3.9 s later on hardware (#251). `CONNECT_RECOVERABLE` lists the `connect`
refusals that are about the dongle rather than the sensor (4, 7, 10), and
`DONGLE_RESET_SETTLE` the time a reset dongle is given to return on USB.

#### BLE-DD-DONGLE — `dongle.py`

`link_times()` (#243) gives `opened_s`, the `+conn state=ready` event's
`monotonic_s` kept by `open_link`, and `closed_s`, BLE-DD-SESSION's
`last_disconnect_s` when it is later than that, else `None`. It polls the
session first, so a `+disc` still in the port is counted, stamped when read. The session keeps
it, not the driver, because a link a command ends (a sensor reset) has its
`+disc` consumed by whichever wait reads it.

`poll_states(request, interval, duration, pattern)` (#242) counts its polls
first (`_poll_slots`: `floor(duration / interval) + 1`, so the last is not lost
to rounding), sends each at its time on `perf_counter` (`_sleep_until`), skips a
slot whose time passed during a slow reply (`_next_slot`: the first slot still
due, by `ceil`, so none is sent late), and keeps each state
once while it repeats (`_state_of`: the pattern's first group, or the whole
reply; None when a group took no part). A command that fails is counted
(`_poll_once`) and the states are kept. It returns `states`, `times`,
`sequence`, `count`, `polls`, `skipped`, `unmatched` and `failed`.

`refresh_sensors()` passes each sensor of the table to `_report_spaced_name`,
which logs a `ble_name_with_space` warning, with the address and the name, and
notes it in the session log for a name that holds a space (#415), a trailing
space or a name of spaces only included (#430): the host parses such a name
whole, but it breaks the rule that a name holds no space, and a line of a
shape the parser does not know could still cut it, so it is reported rather
than trusted silently (BLE-FR-001). `select()` takes the name from the table
entry when it has one, not from the reply, so a selected sensor carries the
name the scan reported.

`NordicDongle`, the façade: an `Instrument` (CORE-DD-INSTRUMENT) whose transport
is a serial port or a simulator.

| Group | Members |
|---|---|
| Lifecycle | `connect`, `_open`, `_close`, `_post_open`, `_read_identity`, `reset` |
| Discovery | `scan`, `refresh_sensors`, `sensors`, `find_sensor`, `select`, `selected` |
| Link | `open_link`, `close_link`, `is_linked`, `connection_interval_us` |
| UART | `write`, `command`, `measure_response_time` |
| Advertising | `measure_advertising_profile` |
| Logging | `start_log`, `stop_log`, `log_note`, `log_path` |
| Firmware | `firmware_version`, `firmware_built`, `firmware_built_at`, `protocol_version`, `protocol_is_compatible`, `expect_firmware`, `check_firmware`, `enter_dfu`, `update_firmware`, `ensure_firmware` |

Design points:

- `_normalise_resource` turns a bare `COM5` into `serial://COM5`. Without it the
  factory would read it as a network host, which is the right default everywhere
  else in the package and exactly wrong here.
- `_post_open` checks the firmware's protocol version against the driver's and
  refuses a mismatch at connection time, rather than failing three commands later.
  Only the **major** version is fatal. A minor difference means one side has
  commands the other lacks, which shows up per command and is recoverable; a
  major difference means the two disagree about what a line means, which is not.
  `update_firmware=True` suspends the check entirely, because refusing to talk
  to an out-of-date dongle would mean refusing to fix it.
- `_read_identity` parses `fw=` and `built=` out of the `ver` reply and puts the
  **build**, not the protocol version, in `Identity.firmware`. A report reader
  needs to know which image produced the numbers; the protocol version is a
  property of the conversation, not of the evidence.
- The capture in `measure_advertising_profile` is bounded by the dongle's clock
  with the host's wall clock as a backstop, so a sensor that goes silent still
  ends the capture.
- The connection interval is taken from the `+conn` event rather than a later
  query, because it is the floor under every latency measured on that link.
- `open_link` tries a link that fails to establish again, up to
  `CONNECT_ATTEMPTS` in all (#180). A `+disc` during the attempt raises
  `LinkLostError`, an `InstrumentError` carrying the dongle's reason; only
  reason 0x3E is retried, because it says nothing about the sensor, where a
  closed connect window (`reason=timeout`) or a missing service does. Each
  failed attempt that is retried is logged as a warning with a
  `ble_connect_attempt` record (CORE-FR-064) - address, attempt, attempts,
  reason - and a note in the session log, so a flaky link stays in the
  evidence. `_open_link_once` is one attempt; each has its own `timeout`.
- Each attempt reads what has already arrived and discards old link events
  before `connect`, and notes the dongle's clock just before it;
  `_next_link_event` skips a `+conn` or `+disc` stamped earlier, which is
  the end of an earlier link reported late (#251). A `connect` refused with a
  code in `CONNECT_RECOVERABLE` is recovered by `_recover_connect`:
  `disconnect`, then `reset(reselect=True)` if it is still refused, each step
  a `ble_connect_recovery` record. `reset` closes the port, waits
  `DONGLE_RESET_SETTLE`, and reopens it, because the dongle leaves USB.
- `sample_command` sends one command N times, each start an interval after the
  last, and takes a number from each reply into a `SampleSet`. A reply without
  a number raises, naming it: a `NACK` is not a reading to average in.

#### BLE-DD-FIRMWARE — `firmware.py`

Build identity and refresh, kept out of `dongle.py` because it is about images
on disk rather than about the link.

| Unit | Responsibility |
|---|---|
| `FirmwareBuild` | What the build produced: version, build instant, protocol, model, hex, DFU package, SHA-256. Loaded from `firmware_manifest.json` (BLE-DD-VERSION), located from a manifest, a build directory or a project directory. |
| `FirmwareStatus` | The comparison: `version_matches`, `date_matches`, `matches`, `is_older`, `compared`, `updated`, and `describe()` for a log line. |
| `parse_build_date` | ISO 8601 text to an aware UTC instant, or `None`. |
| `run_nrfutil` | The default flasher: `nrfutil dfu usb-serial`, with its output carried into the exception when it fails. |

Design points:

- **The date is compared, not only the version.** During development every image
  is `1.1.0`; comparing versions alone would call a week-old dongle up to date.
  This is the case the unit exists for.
- `is_older` is three-valued. A build date the driver cannot order - a
  `local:` date from a compiler macro, or anything not ISO 8601 - gives `None`,
  not `False`: "unknown" and "no" are different answers, and only one of them
  justifies leaving the dongle alone.
- `matches` is false when there is nothing to compare against. A run that never
  established which image was under test has not established that it matched.
- The package is required only when flashing. Checking a dongle against a build
  that was never packaged is a legitimate thing to do, and `make dfu` is the
  advice to give if flashing is then asked for.
- After flashing, the driver reconnects and re-reads `ver`. "The tool reported
  success" and "the dongle is running the image" are different facts, and only
  the second one is worth recording.

#### BLE-DD-VERSION — `firmware/include/firmware_version.h`, `firmware/src/firmware_version.c`, `Makefile`

One version string, in a header the firmware compiles and the Makefile greps, so
the image and the manifest cannot disagree - the failure mode that would make
every comparison above meaningless.

The build date is injected as `-DFIRMWARE_BUILD_DATE`, derived from
`SOURCE_DATE_EPOCH` when set, so a reproducible build reproduces its date. When
nothing injects it, `firmware_build_date()` falls back to the compiler's
`__DATE__` and `__TIME__`, rearranged once at first call as
`local:Sep-05-2026T20:13:52`. It is tagged `local:` precisely so the host refuses
to treat it as an instant: the compiler macros carry no timezone and no ordering.
It carries no spaces because the link protocol splits fields on them; the
macros' own form arrived at the host as `local:Sep` (issue #34).

The date is held in **one translation unit**, `firmware_version.c`, whose object
the Makefile deletes before every build. This is not tidiness: the date arrives
through `CFLAGS`, and make does not recompile a file because a command line
changed. Without the deletion an incremental build would leave the *first*
build's date in the image while the manifest carried today's - and the host,
comparing the two, would report a dongle as out of date immediately after
refreshing it, for ever. One compile per build buys the guarantee that the two
cannot disagree. CI pins `SOURCE_DATE_EPOCH` to the commit's timestamp, so its
several make invocations all stamp one identity.

`make manifest` writes `firmware_manifest.json` beside the image - version,
build instant, protocol, model, hex, DFU package, SHA-256 - which is what
BLE-DD-FIRMWARE reads and what CI uploads with the artefacts.

#### BLE-DD-BOOTLOADER — `firmware/src/bootloader.c`

Entry into the Nordic USB bootloader is by **pin reset**. The PCA10059 open
bootloader in nRF5 SDK 17.1.0 is built with `NRF_BL_DFU_ENTER_METHOD_PINRESET 1`
and `NRF_BL_DFU_ENTER_METHOD_GPREGRET 0`: it enters DFU after a pin reset and
ignores `GPREGRET`. So the firmware drives P0.19 low, which on the PCA10059 is
wired to nRESET (`BSP_SELF_PINRESET_PIN`, the method Nordic's own USB DFU trigger
uses). If the chip is still running 10 ms later the pin is not wired on this
board, and it falls back to `NVIC_SystemReset()`.

Before that it still sets `GPREGRET` to `BOOTLOADER_DFU_START` (0xB1), for a
bootloader built to honour it. The write goes through `sd_power_gpregret_clr/set`
while the SoftDevice is enabled and straight to `NRF_POWER->GPREGRET` when it is
not - writing the peripheral directly under an enabled SoftDevice is undefined.

`cmd_parser` sends the reply first, so the host receives `ok dfu=1` rather than
a silence it would have to interpret. It keeps servicing USB until the transmit
queue is empty (`cdc_acm_tx_idle()`) and a further 50 ms have passed, bounded at
250 ms. The grace period is needed: a transfer is complete for the dongle once
the USB peripheral has it, and resetting at that point lost the reply every time
on a PCA10059 under Windows (issue #33).

#### BLE-DD-SIM — `simulator.py`

A simulated dongle and the sensors it can hear, satisfying `Streamer`
(CORE-DD-MOCK): `respond()` answers commands, `poll()` produces advertising.

The model is exact rather than lifelike. Advertising events are placed on a
virtual microsecond clock at the nominal interval plus a rotating pattern of
advertising delays (0, 3, 7, 10 ms), so a 100 ms sensor reads as a mean of
exactly 105 ms with a spread of exactly 10 ms. The clock advances only when the
host reads, so a two minute capture runs in milliseconds and still produces the
intervals a two minute capture would.

The default population is part of the contract the tests assert against:
`SENS-0A1B2C` at 100 ms, `SENS-0B2C3D` at 250 ms missing one beacon in five (so gap
detection has something to find), and an unnamed, unconnectable beacon (so
filtering and refusals have something to work on). The names carry the board
identifier as six hex digits because that is how these boards name themselves,
and `SENS-0A1B2C` is the identity record the simulated part carries (JLINK-DD-SIM)
- the two have to agree or the bring-up specification could not be run without
hardware. `drop_every` models a dongle
whose USB queue could not keep up, which is what `is_complete` exists to detect;
`drop_burst` makes each cycle lose a run of lines rather than one (taken as 1
when below 1, and as `drop_every` when above it). As the firmware does
(`cdc_acm_report_drops`, BLE-DD-CDC), the lost lines are reported in one
`+drop` once there is room, each counting the lines lost since the previous one
(#429). The firmware sends the report from its main loop, so it usually goes
before the next line, but a line an event handler queues first goes ahead of
it, and the report carries the time of that main-loop pass. The simulator
always puts the report first, before the next line sent or the next command's
reply, and stamps it with that line's time or the time of the command.
`SimulatedSensor.not_established` makes that many connection attempts link and
then end with reason 0x3e, as seen on hardware after a sensor reset (#180).
`connect_outcome="pending"` leaves a connection being made (`connecting`), so
`connect` is refused - `err 7` at protocol 1.5, `err 10` before it - until
`disconnect` (1.5 only) or `reset` ends it (#251).

#### BLE-DD-SIMWORLD — `benchtools/simulated/world.py`

What the simulated instruments share. Each is built on its own from a `sim://`
resource; the sensor they all touch on a real bench, and the supply it runs
from, are kept here once per process (#121). `kepler_sensor(id)` makes a
`KeplerSensorModel` on first use and returns the same one after. The simulated
GPD-3303D registers itself on construction, held weakly, and `supply_volts`
reads its channel 2 terminals - 0 V while the output is off - which is how
`kepler_battery.yaml` wires 5C1712. `rtt_source("kepler-5C1712")` is the
periodic RTT line a simulated probe writes when the bench's `simulated_target`
option wires it to the sensor, and `target_sensor_id` the sensor's ID, which
that probe's UICR then holds (#471). `reset_world` forgets all of it, for a test that
must start clean.

The air (#122) has a clock of its own, in seconds, which only a listening
receiver moves. `air(["kepler-5C1712"])` is what a simulated S2-LP kit wired to
the sensor hears: its `next_transmission` asks every sensor in range when it
next sends, moves the clock to the earliest and returns that copy of the
frame. A 10 s alive period therefore costs a test nothing, and nothing is sent
while no receiver listens. The receive gap between two polled receives is
modelled by the S2-LP simulator, not by the air.

#### BLE-DD-KEPLERSIM — `benchtools/simulated/kepler.py`

The Kepler sensor 5C1712 as the simulated instruments see it: version, SHA,
identifier, battery (unloaded and loaded), machine and MCU temperature, alive
period, preamble length and reset reason, and the replies its BLE console gives.
The simulated dongle lists it at `D1:8D:3B:4C:19:96`, advertising every 2 s as
the real one roughly does, and answers through `KeplerResponder`, which looks
the model up on each command so a copy of the dongle's sensor list does not fork
it. `ECURESET HARD` answers, resets the model (reason 4) and drops the link with
reason 0x08, as on the bench (#251).

Reply formats are those of V11.00.0000-95, captured in the 2026-10-04
qualification: the command is echoed as sent and the unit follows the number
(`ACK RD BATTERY = 2789mV`). The ranges of `WR ALIVE-PERIOD` (10-900) and
`WR PREAMBLE-LENGTH` (32-1023) and the `OUT OF RANGE` refusal come from the
sensor firmware's parameter table. **Open items**, assumed rather than captured:
`ACK RD BATTERY-LOADED = <n>mV` and `ACK WR PREAMBLE-LENGTH <n> Pairs` (taken
from V11.01, written in the V11.00 style); a loaded battery 20 mV below the
unloaded one; an MCU 3.5 C above the machine temperature; `NACK Invalid Command`
for anything else.

Its radio (#122). `transmit` returns the next copy of the next frame, with its
readings taken when it is sent: a VERSION frame `VERSION_DELAY_S` (8 s, #85)
after a reset, and an ALIVE frame every alive period, three copies each, repeat
0 to 2, 100 ms apart (31 to 229 ms on 5C1712, #293). `version_frame` and
`alive_frame` build the 83 and 35 bytes the Kepler plugin's decoder reads
(RF_CAP 6, type version 1); the header bytes, PCB code 3 and an ALIVE frame's
vibration figures are copied from frames 5C1712 sent, and the "SI updated" bit
is set in an ALIVE's first copy only, as V11.00 and V11.01 send it (#95). A
reset applies the stored preamble length to the radio (`radio_preamble_length`),
restarts the alive period and schedules the VERSION frame; `WR ALIVE-PERIOD`
starts a new period. Each `Transmission` carries the transmitter's
`RadioSettings` (`KEPLER_433_TRANSMITTER`): the register values and masks a
receiver must match (frequency, data rate, modulation, sync length, packet
format, length field, RX mode, CRC, and no whitening, FEC, Manchester, 3-of-6 or
802.15.4g coding) and the sync word 0xB19C0CA7, taken from
`s2lp_kepler_433_rx.regs`, with PCKTCTRL6 at its reset value. `ticks` is the
same in every copy of a transmission and 1 in the first frame after a reset,
as captured. **Open items**
in the radio: the frame's version is `RD VERSION` alone, the owner's V11 rule,
although the V11.00.0000-95 build captured on 2026-10-04 appends a space and the
SHA (`frame_version_with_sha` sends that); the first ALIVE comes one alive
period after a reset or a new `WR ALIVE-PERIOD`; battery and temperature are
rounded to 20 mV and 0.1 C; `ticks` counts one per transmission (it rose by 13
between two ALIVEs in the 2026-10-25 capture, unit unknown); that capture sets
"SI updated" in every copy of an ALIVE, against #95, on firmware not recorded.
**Limitations**: the receiver's host-side timestamps are real time, so frames
the air clock puts seconds apart arrive milliseconds apart on the host; and one
sensor's frames go to whichever simulated kit takes them first, so two kits on
one air would share them. The simulated bench has one kit.

#### BLE-DD-DFUHOST — `dfu.py`, `NordicDongle.send_package`

The host's half of a Secure DFU transfer. `load_package` reads the zip
`nrfutil pkg generate` writes and orders its images as nrfutil does:
SoftDevice and bootloader, SoftDevice, bootloader, application. `SecureDfu`
runs Nordic's procedure over two callables - a Control Point write that
returns the response, and a Packet write: a receipt every 8 packets, for the
dongle's flow control (a reduced protocol may refuse it, which is not an
error), then for the init packet and
then the firmware in objects of the bootloader's size, *create*, write in
244-byte pieces, *CRC* - the target's offset and CRC32 of everything received
must match what was sent - and *execute*.

A refusal is a result: `send_image` returns the stage it stopped at (`init`,
`firmware`) with the result code and any extended error, and `DfuResult`
names them as a test compares them - `Success`, `InvalidObject`,
`ExtendedError` with `FwVersionFailure`, `HwVersionFailure`,
`SdVersionFailure`. A response to another request is a broken transfer and
raises `DfuError`; a receipt or CRC that does not match is lost data.

Data lost on the link is sent again (#271). On 5C1712, over links that
connected at a 30 ms interval and carried 20-byte pieces (receipts every 160
bytes, so an ATT MTU of 23), both its SDK 15.2 bootloader (V1.01.0000) and the
V2.00.0000 one it was upgraded to lost a 20-byte piece of the first data
object when it was written straight after the object's create, and said so in
the next receipt with offset 0 and CRC 0. The SDK 15.2 one refused that object
created again with `InvalidObject`. With 0.15 s or 0.5 s after each data
create, nothing was lost, which points to writes arriving while the object's
flash page is erased; that cause is inferred, not traced in the bootloader.

With a `receipts` source, `SecureDfu` checks every receipt that has arrived
after each Packet write: its offset must be past the last receipt's and not
past what was sent, and its CRC must be that of the bytes sent up to it. At
the first that does not match, or if an object's final CRC does not, it stops
and sends the image again from its init packet, which makes the bootloader
start the image again, up to `retries` times (3 by default), calling
`on_retry` with the reason each time. Each retry waits `create_pause` after
each data object's create: `RETRY_CREATE_PAUSE` (0.15 s) on the first, doubled
on each after. An object is never created again after a loss. Only an image
still lost after every retry raises `DfuError`. `create_pause` starts at 0, so
a link that loses nothing is not slowed; it can be set from the start. A
notification that is not a receipt is ignored, and those that arrive before
an object's first write are taken and not checked. `DfuResult.retries` counts
the retries, and `bytes_sent` includes what was sent again.

`NordicDongle.send_package(package, target, timeout)` finds the bootloader by
address or by the start of its name followed by `DFU` - `KAPPA_5C1712` finds
`KAPPA_5C1712-0FDFU` - with a fresh scan before each image, opens a link and
waits for `+dfu state=ready`, runs the image, and disconnects: the bootloader
resets after executing an image. It is a method of the dongle, not a separate
instrument, because a second instrument on the same serial port could not open
it. Each transfer is a `ble_dfu` event-log record. The receipts are the `+rx`
events the dongle reports, taken as they were read with each reply: polling
for them after every Packet write would add 10 ms a write, and a receipt read
later is checked after the next write, while the object's CRC covers the last.
Each retry is a warning in the log and a note in the session log.
`send_package` passes `retries`, `prn` (the receipt interval, 8) and
`create_pause` through to `SecureDfu`.

A bootloader link that fails to establish - linked, then `+disc reason=0x3e` -
is tried again, as `open_link` tries a UART link (#180): up to
`connect_attempts` (`CONNECT_ATTEMPTS`, 3) in all, each failed attempt logged
as a warning, a `ble_connect_attempt` record and a session-log note, and no
other failure tried again (#275). Both go through `_retry_not_established`.
`send_package` had made one attempt; in a Kepler run on 5C1712 both bootloader
links in a row failed so, 0.15 s after linking. Each attempt keeps the connect
window, and none starts once the transfer's `timeout` has passed.

What each link allowed is recorded (#274). `_open_dfu_link` returns the
`+dfu state=ready` event, whose `att_mtu` is the link's effective ATT MTU when
its DFU service was found. Each `dfupkt` reply gives the `piece` that write was
split into and the `att_mtu` it used; the MTU exchange can end after
`+dfu state=ready`, so the writes override it. `DfuResult.links` has one entry
per image linked (`image`, and the `att_mtu` and `piece_size` of the write with
the smallest piece, kept together; the ready event's `att_mtu` until a write),
because a package's images can
reach two bootloaders, the old one and the one it installed; `att_mtu` and
`piece_size` are the smallest over the transfer. Both are in the `ble_dfu`
record and its message. After each image, a session-log note gives its link's,
`DFU image <n> of <m> (<kind>): ATT MTU <mtu>, <piece>-byte pieces`. A reply
without `att_mtu` falls back to the piece plus 3. In #271 the piece size had to
be worked out from the receipts, and receipts 144 bytes apart, where a 4-byte
tail piece fell in the window, were first taken for losses. A dongle before
protocol 1.8 reports neither: both are None, the note says so, and the
transfer runs as before.

#### BLE-DD-DFUSIM — `dfu_target.py`

`SimulatedBootloader` answers the Control Point as an SDK 17 bootloader does,
with real CRC32 bookkeeping, and keeps the init packets and firmware it
executed. It does not decode an init packet, so a refusal that follows
validation - a wrong key, another board, a downgrade - is configured with
`refuse_init` and returned at the init packet's execute, where the real one
returns it. The simulated dongle gives a sensor a bootloader with
`SimulatedSensor.bootloader`: a link to it reports `+dfu state=ready`, and
`dfucp` and `dfupkt` reach it. The simulated 5C1712 enters its bootloader on
`SESSION SWDL` and then advertises at `D1:8D:3B:4C:19:97` as
`KAPPA_5C1712-0FDFU` (`SimulatedSensor.present`).

With `prn_supported`, it keeps the receipt interval it is given and, after that
many Packet writes, queues a receipt in `receipts`; the simulated dongle
reports each as `+rx` before its `dfupkt` reply. `lose` names Packet writes,
counted from 1, whose data is dropped; the next receipt is then offset 0 and
CRC 0, as 5C1712's was (#271). A data object created again drops what was
received of it since the last execute, or, with `refuse_recreate`, is refused
with `InvalidObject` as the SDK 15.2 bootloader refused it.

`att_mtu` (247 by default) is the effective ATT MTU of its link (#274). The
simulated dongle splits each `dfupkt` into pieces of `att_mtu` less 3, each one
Packet write here, as the firmware does, so receipts and `lose` count pieces.
An `att_mtu` outside 23 to 247 is refused. At protocol 1.8 it reports
`att_mtu=` in `+dfu state=ready`, and `piece=`, `pieces=` and `att_mtu=` in the
`dfupkt` reply; set to protocol 1.7, it reports neither. The
simulated 5C1712's bootloader links at 23, as both of the real one's did.

#### BLE-DD-CLI — `cli.py`

Sub-commands `info`, `scan`, `select`, `profile`, `cmd`, `monitor`, `firmware`,
`script`, emitting
JSON. `script --timeout PREFIX=MS`, repeatable, passes timeouts by command
prefix to the document (#60); its destination is `prefix_timeouts`, apart from
the top-level `-t/--timeout` link timeout, and a value that is not `PREFIX=MS`
is refused naming the flag. `--log` records the whole session beside whatever the sub-command prints:
that file is the evidence, the JSON is the summary. `profile` and `cmd` add a
`warning` key when the result is incomplete or not resolvable, so a figure
quoted from a shell script carries the same caveat the API gives. `firmware`
exits 1 on a mismatch, so a build step stops rather than publishing numbers
taken with the wrong image; `--update` refreshes the dongle instead.

`select` and `--select` go through one helper, `_choose` (BLE-FR-071). An
address is selected as given. Anything else is a name or part of one: a scan
with the firmware's name filter first, then - if that heard no name containing
the target, ignoring case, because the filter is case-sensitive - an unfiltered
scan, and `select_by_name` chooses the strongest match (BLE-FR-026). The
driver's `select()` is unchanged: it matches a name exactly, and a
specification names its sensor by address. `--addr` and `--select` are an
argparse mutually exclusive group on `profile`, `cmd` and `monitor`, so giving
both exits 2; `cmd --addr` selects the address before connecting, where it was
previously ignored (#124).

---

#### BLE-DD-TEST — `firmware/test/`

Host-side unit tests for the firmware: Unity, built by CMake, run by CTest.

The seam is the **SDK boundary**. `test/support/include/` holds fake headers -
`ble_gap.h`, `nrf_ble_scan.h`, `app_usbd_cdc_acm.h`, `nrfx_timer.h` and the rest
- placed ahead of everything on the include path, so the firmware's own sources
compile unchanged and what runs under test is the code that runs on the dongle.
Each fake does the least that keeps the firmware honest, with one deliberate
exception: where behaviour depends on the SDK's *semantics* rather than its
signature - `ble_advdata_search` returning the offset of the payload, not of the
length byte - the fake implements the semantics, because a stub returning a
constant would hide exactly the mistake worth finding.

| Binary | Unit under test | Fakes linked |
|---|---|---|
| `test_timestamp` | `timestamp.c` | SDK |
| `test_cdc_acm` | `cdc_acm.c` | SDK |
| `test_ble_scanner` | `ble_scanner.c` | SDK, host link |
| `test_nus_client` | `nus_client.c` | SDK, host link, scanner |
| `test_cmd_parser` | `cmd_parser.c` | SDK, host link, scanner, UART client |

A binary links only the fakes it needs: a fake beside the module it stands in
for is a duplicate symbol, which is why there is no reset-everything helper and
each `setUp` resets what its own binary has.

Three points about state. The firmware's modules hold static state with no
reset - as they do on the dongle, where the only reset is a reset - so:
`cmd_parser_init` clears the selection (it is "start from a known state", which
the target wants too); `test_cdc_acm` drains whatever the previous test left in
flight, which exercises the drain path as a side benefit; and the two timestamp
tests that must run before initialisation are run first, deliberately and in
writing, with everything after them made order-independent by measuring deltas.

The critical-region fakes keep the SDK's brace-pair shape rather than being flat
calls, so the misuse of defect D-23 cannot compile here either.

`app_timer.h`, `nrf_drv_clock.h` and `nrf_sdh_soc.h` in `test/support/include/`
are used by no test: no test links `main.c`. They declare what `main.c` calls,
so that the MISRA C:2012 check in `style.yml`, which reads the firmware against
these stand-ins, sees every function declared (Rule 17.3, #379).

#### BLE-DD-CDC — `firmware/src/cdc_acm.c`

USB CDC ACM as a line transport, with a 32-line outgoing queue.

Output is queued, never written from a radio event handler: a burst of
advertising reports arrives faster than USB will take it, and blocking in the
handler would delay the next radio event and corrupt the very measurement being
made. When the queue is full a whole line is **dropped and counted**, never
truncated - half a line is a parse error in the host and would look like a
protocol fault rather than congestion.

`cdc_acm_process()`, in the main loop, reports drops: when `m_dropped` has
moved since the last report and a slot is free, it queues
`+drop t=<us> count=<lost since the last report>` (`cdc_acm_report_drops`,
#396). It never queues the report into a full queue, so a full queue does not
make every pass of the main loop one more dropped line. If an event handler
takes the free slot first, the report is itself dropped and counted, and the
next pass reports it with the rest; the counts always add up to `m_dropped`.

Input is read a byte at a time (which is how the CDC driver reports it) and
assembled into a line; an over-long line is discarded rather than acted on in
part.

#### BLE-DD-TIMESTAMP — `firmware/src/timestamp.c`

A 1 MHz TIMER (TIMER3; TIMER0 belongs to the SoftDevice) captured on demand and
extended to 64 bits by counting overflows in its interrupt.

Not `app_timer`: that counts 32.768 kHz RTC ticks, resolving 30.5 us, which is
the same order as the jitter being measured. The 32-bit hardware counter wraps
every 71.6 minutes at 1 MHz, so the overflow count is re-read after the capture
and the capture repeated if it changed - a read that straddles an overflow
cannot return a stale figure, and at most one retry is ever needed.

`timestamp_format_us` (inline, in `timestamp.h`) writes a count as decimal
text into a `TIMESTAMP_TEXT_SIZE` buffer and returns it, so it can stand in a
format's argument list with `%s`. Every 64-bit value the dongle reports - `t=`,
`uptime_us`, `t_tx`, `t_rx`, `dt_us` - goes through it: the Makefile build
links newlib-nano, which has no long long conversion and printed "lu" (#256).
It is in the header so the unit-test fakes, which replace `timestamp.c`, keep it.

#### BLE-DD-SCANNER — `firmware/src/ble_scanner.c`

Scanning, the sensor table and advertising-report timestamping.

- The timestamp is taken **first**, before the payload is parsed: every
  microsecond spent before it is added to the interval being measured.
- Discovery and profiling share one scan; only the reporting differs. Profiling
  filters to one address in the firmware, because forwarding every packet from a
  busy room over USB is what causes the drops that would then be misread as the
  sensor missing an advertising event (AD-18).
- A 100 ms window inside a 100 ms interval is a continuous scan: a duty-cycled
  scan would add its own gaps to the sensor's, and afterwards the two would be
  indistinguishable.
- The sensor table is bounded and does not evict: once full, a new address is
  ignored rather than displacing one the host may already have selected.
- A name is kept up to 31 bytes, the most an advertising payload holds; at 23 a
  Kepler sensor's 25-character name lost its last two characters (#241). Each
  sensor also keeps the latest scan response (`PROTOCOL_MAX_ADV_DATA`, an
  active scan only) and the company ID of a manufacturer-specific record in
  either payload, because a Kepler sensor moved its company ID into the scan
  response (TX-941). `+sensor` reports them as `mfr=` and `sr=`, before the
  name, which stays last because it may hold a space.
- Addresses are formatted most significant octet first, as they are written,
  while the stack stores them the other way round. They are written and read,
  as `AA:BB:CC:DD:EE:FF` with an optional `/<type>`, without `<stdio.h>`
  (MISRA C:2012 Rule 21.6), and payloads written as lower-case hex likewise.
- The module's interface is `ble_scanner_*` (`scanner_*` before #379).

#### BLE-DD-NUS — `firmware/src/nus_client.c`

Nordic's UART Service as a command/response channel. Connects, discovers,
subscribes, and provides write and timed-command operations.

The round trip is timestamped at both ends in the dongle: when the write is
handed to the SoftDevice, and when the notification arrives. The write timestamp
is the instant the request left the application, not the antenna - the
difference is bounded by the connection interval, which is reported alongside so
the figure can be read correctly. USB is serviced while waiting for a reply, so
a five second timeout does not cost the host five seconds of advertising events.

A connection being made is tracked (`nus_client_is_connecting`) from an
accepted `connect` until the link comes up or the window closes. `disconnect`
during it cancels it with `sd_ble_gap_connect_cancel` and reports
`+disc reason=cancelled`; if the stack completed the connection first, the
link is dropped as soon as it is reported, before discovery. Without this, a
connection the host had given up on went on being made, and if it found the
sensor the dongle was linked without the host knowing (#251).

#### BLE-DD-CMD — `firmware/src/cmd_parser.c`

The dispatcher: one line in, exactly one `ok` or `err` line out.

Argument bounds come from `PROTOCOL_COMMAND_TABLE`, so the checks and the
documented command set cannot drift. Each handler has one exit (ETB-STD-002
§23.1): a refusal is kept in a local and sent as the one `err` reply at the
end, so a command still replies exactly once. Handlers are attached **by name** rather
than by position, and `cmd_parser_init` verifies at start-up that every
documented command has one - a command documented with no implementation would
otherwise answer "unknown command" at a bench. A timeout waiting for a sensor is
reported as an error, not as a round trip of the timeout's length, which would
enter the log as a measurement.

`connect` and, from protocol 1.3, `cmd` take an optional `timeout=<ms>`; the
connect window defaults to 15 s and the reply wait to 2 s. Reading those
arguments is BLE-DD-CMDARGS, kept apart so `cmd_parser.c` stays under the
800-line limit. From protocol 1.5 `connect` answers `err 7` while a
connection is being made, and adds the SoftDevice's code (`nrf=0x..`) to
`err 10`.

#### BLE-DD-DFU — `firmware/src/dfu_client.c`, `firmware/src/cmd_dfu.c`

A GATT client for Nordic's Secure DFU service, so the dongle can carry a
firmware update to a sensor in its bootloader (#244). The dongle carries
bytes; the host runs the procedure (BLE-DD-DFUHOST).

`dfu_client_init` adds the vendor base `8EC9xxxx-F315-4F60-9FB8-838830DAEA50`
and registers service 0xFE59 with discovery, beside the UART service. When a
link's discovery finds it with its Control Point (0x0001) and Packet (0x0002),
notifications are turned on at the Control Point's CCCD through the GATT queue
and `+dfu state=ready` is reported; a service without both is `incomplete`.
The queue keeps requests in order, so no Control Point write overtakes the
CCCD write. `dfu_client_control` writes a request (write with response) and
waits, servicing USB, for the notification that answers it; a notification
that arrived before the request is not taken as its answer.
`dfu_client_packet` writes without a response, straight to the SoftDevice
rather than through the GATT queue, which passes `NRF_ERROR_RESOURCES` for a
write command to its error handler instead of retrying; the client waits for
a transmit buffer. It splits each write to the link's effective MTU less 3,
because a transfer can start before the MTU exchange ends (a 144-byte write
was refused on 5C1712's bootloader), and returns the piece size and the number
of pieces written. `dfu_client_att_mtu` is the link's effective ATT MTU, 0
with no DFU link; every `+dfu` event carries it as `att_mtu=` (#274). The
dongle does not report a later MTU change, so the piece size each `dfupkt`
reply gives is the one a write actually used. It does its own flow control: when an
accepted Control Point request has set a receipt interval (opcode 0x02), it
waits for the bootloader's receipt after every that many packets, counted
from the last object created. Without it, writes outran the bootloader's 17
packet buffers and data was lost. A DFU link asks for a 7.5 ms interval when
its service is found; a UART link keeps its own, the floor under its
latencies. On 5C1712 a 298 KB application took 108.8 s, against 190.7 s at
30 ms.

`cmd_dfu.c` holds the commands, apart from `cmd_parser.c` for its 800-line
limit: `dfucp <hex> [timeout=<ms>]` answers `ok len= data=` with the response,
or `err 8` when none came; `dfupkt <hex>` answers `ok len= piece= pieces=
att_mtu=` (the ATT MTU is the piece plus `DFU_CLIENT_ATT_OVERHEAD`, the one the
write used), or `err 7` when the queue stayed full. A refused write answers in
the `err` form every command uses, without the pieces written before it: the
host ends the transfer on any `err`. Both answer `err 4` on a link with no
DFU service. Protocol 1.8, firmware 1.8.0 (`piece=`, `pieces=` and `att_mtu=`
are new in 1.8, #274).

#### BLE-DD-CMDARGS — `firmware/src/cmd_args.c`

`cmd_args_timeout` reads one `timeout=<ms>` token against the bounds its caller
gives - `PROTOCOL_CONNECT_*` or `PROTOCOL_CMD_*` - and says separately whether
the token was a timeout and whether its value was good, so a malformed one is
refused rather than read as an address. `cmd_args_connect` reads `connect`'s
address and timeout in either order, and `cmd_args_scan_filter` the options of
`scan start`.

Numbers are read by `cmd_args_unsigned` and `cmd_args_signed`, which clear
`errno` before `strtoull`/`strtoll` and test it after (MISRA C:2012 Rules 22.8,
22.9): a number that does not fit in 32 bits is refused (`err 3`) rather than
wrapped. Hex is decoded and encoded without `<stdio.h>`; a token that is not
an even number of hex digits is refused whole, where `sscanf` had accepted a
lone first digit.

#### BLE-DD-MAIN — `firmware/src/main.c`

Start-up and the main loop: clock, timestamp, USB, SoftDevice, GATT, discovery,
scanner, UART client, then `cdc_acm_process()` and one command line per pass.
The BLE observer dispatches to the scanner first (so reports are timestamped
before anything else looks at them), then the UART client, then discovery.

#### BLE-DD-BUILD — `firmware/ses/`, `firmware/config/sdk_config.h`, `firmware/scripts/`

A SEGGER Embedded Studio project with `SDK_ROOT` as its one external macro, a
flash placement putting the application above the S140 SoftDevice at 0x27000,
and a minimal `sdk_config.h` enabling only what is used - SDK components test
their own switch with `NRF_MODULE_ENABLED`, which reads an undefined symbol as
disabled, so a component enabled without its settings fails to compile and names
the missing symbol. `package_dfu.sh`/`.bat` wrap the built hex for the dongle's
factory bootloader with `nrfutil`, since a PCA10059 has no onboard debugger.

The Makefile beside the SES project is the headless build: CI cannot licence an
IDE, and "the firmware builds" is worth knowing on every push. It is modelled on
Nordic's own armgcc makefiles and includes the SDK's `Makefile.common`, with
`gcc/nordic_dongle_gcc_nrf52.ld` repeating the flash and RAM figures the SES
project carries - if the SoftDevice changes, both change together. It states
the language, `-std=gnu11`, which overrides the `-std=c99` that
`Makefile.common` puts before `CFLAGS`, and adds `-Wextra` to the objects of
`src/*.c` only, with the SDK's include folders as `-isystem` for them so that
the SDK's own warnings are not reported against this project's code (#379,
ETB-STD-002 §7.1, §7.2).

`compile_check.sh` compiles every unit against real SDK headers inside the
`canembed/canembed-arm` image, which carries GCC 10.2.1 and nRF5 SDK 15.2.0.
It is a cross-version check - the firmware targets 17.1.0 - so it lists, rather
than hides, the lines using SDK 17 API that the older SDK lacks. Its value is
that it needs no bench and no Nordic download: it found seven defects the
document-and-test discipline had not (SWE.4 report §4.4).

---

### 5.6 S2LP — `benchtools.instruments.s2lp`

An ST S2-LP development kit over USB. The board runs **ST's own CLI firmware**
(AD-20), so every unit here is host-side and the firmware's command set is an
external interface.

#### S2LP-DD-CONST — `constants.py`

The boards and their bands, the modulation and strobe codes, the FIFO and
payload limits, and `COMMANDS`: the firmware's command names with the argument
types ST declares for each. Written down so that a driver mistake - a command
that does not exist, or an argument that does not fit - fails as a named error in
a test rather than as a timeout on the bench.

#### S2LP-DD-REGS — `registers.py`

The device's register map: 123 registers by name and address, each with its reset
value, its access and its named bit fields. `Field` extracts and inserts bits;
`Register.describe` renders one readable line; `contiguous_runs` groups the
sparse map into blocks that can be read in one command each.

Design points:

- **It is what makes "read all registers" useful.** A dump of 123 hex bytes says
  nothing. `PCKTCTRL3 = 0xC0  PCKT_FRMT=3` says what the radio was configured to
  do, and `registers_differing_from_reset` answers the question behind the
  question: what has this radio been set up to do?
- **`Field.insert` refuses a value too wide for its field.** Truncating silently
  would write a different configuration from the one asked for, and the read-back
  would agree with the truncation.
- **Reserved bits are not fields.** Anything this map names, the datasheet names.
- **It holds facts, not prose** (S2LP-NFR-002): addresses, reset values, field
  names and bit positions. Field descriptions belong in the datasheet, and the
  vendor's wording stays in the vendor's document.
- The dump reads **contiguous runs**: 15 commands instead of 123, which on a
  115200 baud link is the difference between instant and not.

#### S2LP-DD-CONFIG — `configuration.py`

Register values read from a file, applied to a radio and checked against it.
The list of settings lives in a file rather than in a test because the person
who works out the settings is rarely the person writing the specification, and a
setting that moves should not require a code change.

| Unit | Responsibility |
|---|---|
| `RegisterSetting` | One register, the value asked for, and the line it came from |
| `RegisterConfiguration` | The settings of one file, **in the file's order** |
| `ConfigurationCheck` | What the radio holds against what the file asked for: `mismatches`, `unexpected`, `matches` |
| `parse_register_file` / `load_register_file` | Text or file to a configuration |
| `format_register_file` | A configuration back out as text |

Design points:

- **Forgiving about punctuation, strict about content.** These files are written
  by hand and exported by tools that each punctuate differently, so the
  separator may be a space, `=`, `:` or `,`; `#`, `;` and `//` start comments;
  and a register may be named by address. But every line ends up written to a
  radio, so an unknown register, a value that does not fit a byte, a read-only
  register, a register named twice, or a line that is not a setting is an error
  naming the file and the line.
- **Values are hexadecimal**, with or without `0x`. Guessing per line - `10` as
  ten in one file and sixteen in the next - is exactly the ambiguity that
  produces a radio configured almost right.
- **A C `#define` line is deliberately not accepted.** Supporting it would mean
  deciding whether a `#` starts a comment by looking at what follows it, and a
  format where a typo turns a setting into a comment silently is worse than one
  that refuses the line.
- **The file's order is kept**, because some settings only take effect written
  after another; `_runs_of` still groups consecutive addresses into single
  writes without reordering.
- **A register set twice is an error, not last-wins.** A file that sets a
  register twice does not say what it wants.
- **Two verification modes** (S2LP-FR-019). The loose check answers "is what
  this test needs set?"; the strict check adds "and is nothing else set?",
  which is what catches a register left behind by whatever ran before. The
  loose check reads only the registers the file names; the strict one reads the
  whole map, because it has to.
- **Applying verifies by default.** A write is acknowledged by the firmware, not
  by the radio: "the command was accepted" and "the register holds the value"
  are different facts.
- **`reset` decides what the file is written on top of** (S2LP-FR-021).
  `"defaults"` writes every writable register back to its documented value;
  `"power"` takes the radio through shutdown and back. Either is *confirmed* by
  read-back before anything is applied, because "the reset was commanded" and
  "the radio is at defaults" are different facts and the file is written on top
  of the second. The default is `"none"`: wiping 123 registers is a larger
  action than applying three and should be asked for.
- **The reset strobe is not one of the choices.** ST's command header calls
  `SRES` a "reset of all digital part, except SPI registers", so a radio reset
  that way comes back configured exactly as it was. Offering it here would
  invite precisely the mistake this option exists to prevent.
- **`format_register_file` omits read-only registers.** A captured file that
  names one cannot be applied, and a record that cannot be replayed is a trap.

#### S2LP-DD-PROTOCOL — `protocol.py`

The host's half of ST's CLI line protocol, and nothing else: it formats a command
line and parses a reply, and knows nothing about radios.

`format_command` checks arguments against the types the firmware declares, so an
out-of-range value is caught naming the command rather than producing a terse
firmware error. `parse_reply` collects the reply's brace-delimited tags and keeps
every line verbatim. The reply shapes are the ones a kit sent (2026-09-27, #76):
the command named in parentheses, `{{(Name)} API call...`, and most getters
answering in a tag called `value`.

Details that bite:

- **How a value is written depends on the command, not on the value.** ST's
  `&tx`/`&t2x`/`&t4x` print bare hex, `&td` signed decimal, and one command a
  `%.1f` float. The caller chooses `Reply.hex_number`, `Reply.number` or
  `Reply.real`, because `{value:70}` is 0x70 from one command and seventy from
  another. Read as decimal, an RSSI register of `D4` is 4 - wrong by 104 dB.
- **Signs are kept.** `S2LPQiGetRssidBm` answers `-116.0`; dropping the sign
  gives an impossible +116 dBm that nothing downstream would question. The
  power setting is signed too, although ST's table declares it `w`, so this
  module adds its own letter `i` for a signed argument.
- **`FIRMWARE_ERRORS`** lists the interpreter's own error lines (`no such
  command`, `wrong number of arguments`, ...), sent instead of a reply.

#### S2LP-DD-SESSION — `session.py`

Commands out, replies in, every line logged.

- **`commands_sent`** counts the commands `send` has written since the session
  was made; the stop character is not one. The traffic layer compares it to
  tell whether anything was asked of the board since a stop (#293).
- **`last_stop_acknowledged`** says whether the last `stop()` got its
  `StopCmd`, so a loop really was running and has ended (#299).
- **`write_line`, `read_line`, `drain`** send one line as it is (logged,
  counted, the receive buffer kept), read one, and discard what is pending:
  the ETB kit firmware's probe and session use them. **`adopt_log`** takes
  over another session's open log through its `hand_over_log`, so the log
  carries on when the driver changes session (#84, S2LP-DD-KITHOST).

- **Where a reply ends** is decided by counting braces, because the firmware
  closes some replies on the first line and others five lines later. Waiting for
  a fixed number of lines would truncate half the command set. The command's
  echo and the `>` prompt are not part of a reply; an echo that ran into the
  reply on one line (seen with `SdkEvalRfboardIdentification`) is split off at
  the reply's `{{`.
- **An interpreter error fails at once**, as a `ProtocolError` naming the
  command, rather than as a timeout.
- **`execute` matches an interpreter error to its command by the echo**
  (`_read_reply` with the line sent, #483). ST's firmware echoes each line
  character by character before it answers it (bench, 2026-12-11). An error
  after the echo of a line this session sent earlier (the last
  `LINES_SENT_KEPT`, 8, are kept from `send` and `write_line`) is that line's
  answer, arriving late: it is noted in the log and skipped. An echo that is
  empty once its prompts are removed never matches, though the probe's empty
  lines are among those sent. Any other echo,
  a corrupted echo of the command included, is no evidence of a late answer,
  so the error stays the command's. An error after an echo of the command cut
  short or joined to other characters is raised with the echo in the message
  (`the board echoed 'dkEvalRfboardIdentification 0', not the line sent`),
  since the firmware did not receive the command as sent. After the command's
  own echo, or with no echo at all, the error is raised as before, so a
  firmware that lacks the command is still reported at once.
- **`drain` reads past a blank line.** ST's firmware echoes a line end as a
  blank line and sends the answer to the line after it, so a drain that took
  a blank line for silence left the answer to be read later (#483).
- **`execute` takes only its own command's reply.** A send interrupted by a stop
  acknowledges *after* the stop does; that stale reply is skipped and kept in
  `unclaimed` rather than taken as the next command's answer.
- **The port timeout is set once**, to `READ_POLL`, and never changed per read.
  Changing it reconfigures a serial port, and on Windows that lost bytes from
  replies - the same fault as #61 on the GPD-3303D.
- **`stop()` sends a single `S`**, with no terminator: ST's firmware polls the
  port for that character inside its loops. Sent to an idle board it sits in
  the command buffer and spoils the next command, so `stop()` waits for the
  `StopCmd` acknowledgement and, when none comes, ends the line and swallows the
  `no such command` it produces. The write keeps any half-read reply in the
  transport buffer (`Transport.write(keep_buffer=True)`).
- `collect()` yields replies as they arrive, so a caller can log each packet as
  it lands; a batch cut short returns what arrived rather than raising, because
  a truncated capture is a fact the caller needs.
- The **raw session log** is written here: every line, both directions,
  host-timestamped, flushed per line.

#### S2LP-DD-PACKETS — `packets.py`

`Packet` (direction, payload, RSSI, both clocks, error, the firmware's extra
fields, the decode and `decoder`, the name a loaded plugin gives the decoder
that made it, `""` for none or a decoder that is not a plugin's, #340),
`Capture` (the packets, the rejected receptions, and how they were
taken), `PacketLog` (JSON Lines, one object per line), `BoardClock`, and
`packet_from_reply`, which turns one receive report into a packet.

The design point is `Capture.gaps`. The radio is re-armed after every packet -
by the host in a polled capture, and by ST's own loop in a batch capture - and a
packet arriving while it is re-armed is not lost so much as *invisible*. A
capture records how many times it re-armed and who did it (`rearm`), and
`is_continuous` is true only when it never did, so "nothing was transmitted" and
"we were not listening" stay distinguishable. A count of what was missed is not
available from this hardware path, and this package does not invent one.

**Board time is in microseconds** (measured: 2,041,139 counts in 2,043 ms), and
the 32-bit counter wraps every 71.6 minutes; `BoardClock` unwraps it by counting
a smaller reading as one wrap.

JSON Lines rather than one JSON document, so a capture interrupted half way
through is still a readable file - which is the usual case, since a capture is
usually interrupted on purpose. Each `PacketLog` writes its own `run`
identifier on every packet record, so a file appended to by two runs says
where the second begins (#243).

Every `Packet` also carries `monotonic_s`, `time.perf_counter` when the host
made it from the board's report, logged with it (#243). It is the clock the BLE
dongle's events carry, so a frame and a link event can be compared within one
run; unlike `host_time` it does not move when the wall clock is set.

#### S2LP-DD-S2LP — `s2lp.py`

`S2lpDevkit`, the façade: an `Instrument` (CORE-DD-INSTRUMENT) over a serial
transport.

| Group | Members |
|---|---|
| Lifecycle | `connect`, `_normalise_resource`, `_post_open`, `_read_identity`, `reset` |
| Registers | `read_register(s)`, `write_register(s)`, `read_all_registers`, `dump_registers`, `registers_differing_from_reset`, `read_field`, `write_field`, `strobe`, `restore_defaults` |
| Radio | `configure_radio`, `radio_info`, `frequency_hz`, `set_frequency`, `modulation`, `set_modulation`, `power_dbm`, `power_level_dbm`, `set_power_dbm`, `rssi_dbm`, `configure_packets`, `packet_info`, `payload_length`, `set_payload_length` |
| Traffic | from S2LP-DD-TRAFFIC: `prepare_traffic`, `transmit`, `transmit_batch`, `receive`, `capture`, `stop` |
| Frame measures | from S2LP-DD-MEASURES: `dut_intervals`, `dut_census`, `dut_transmissions`, `dut_distinct` |
| Logging | `start_log`, `start_packet_log`, `log_note`, `log_path`, `packet_log_path`; `_record` writes every packet as an `rf_packet` event record (S2LP-FR-080); `read_setup` reads `radio_info`, `read_all_registers`, the power at `PA_LEVEL_MAX_IDX` and the EEPROM and logs them as one `rf_setup` record (S2LP-FR-084) |

Design points:

- **`_post_open` identifies and configures nothing.** Connecting must not retune
  a radio somebody left set up.
- **The board is the caller's to name.** ST's firmware never reports it
  (`SdkEvalRfboardIdentification` answers with no tags), so no board is
  assumed. A named board's band is enforced: the radio would accept a frequency
  outside it and transmit into a filter and matching network that do not pass
  it. Without a board, only the synthesiser's own ranges are checked.
- **Reset checks cover writable registers only.** Status registers are never at
  a "reset value" on a live radio. A power reset through ST's firmware lands at
  the defaults with ten registers set (`AFTER_SHUTDOWN_EXIT`), and is checked
  against that.
- **`write_field` reads, modifies and writes**, so the other fields of the
  register keep their values. Writing a field's value to the whole register is
  the mistake this method exists to prevent.
- **A register read is checked against the addresses that came back.** The
  firmware interleaves address and value; if the addresses are not the ones asked
  for, neither are the values.
- **Verification is `radio_info()` after configuration**, not the values that
  were sent. The two differ whenever a setting is not reachable.

#### S2LP-DD-TRAFFIC — `traffic.py`

`dut_samples` and `dut_frame` take `decoder`: a callable, a decoder's name from
the plugins loaded, or `None` for the only one (CORE-FR-067, #238).
`measure_preamble` and `check_preamble` take it too. `kepler_samples` and
`kepler_frame` are the same with `decoder="kepler"`, kept for one release.

Both take `where` (ANA-DD-FRAMES `matches`, #243), and `dut_samples` a dotted
field; `dut_frame` returns the packet's `monotonic_s`. The measures over a
window are S2LP-DD-MEASURES.

`TrafficMixin`: send, receive and capture, split from S2LP-DD-S2LP so that each
can be read on its own. It relies on the driver's session, clock, packet log and
register access. Three facts found on a kit (#76) shape it:

- **The radio's interrupt has to be routed.** ST's send and receive wait for an
  interrupt that, out of reset, reaches nothing. `prepare_traffic` puts nIRQ on
  S2-LP GPIO3 (GPIO_MODE 2, output; the CLI's help numbers the modes one lower,
  which makes the pin an input), unmasks the interrupts the firmware waits for,
  enables the board's input, and confirms the board reads the line high. It
  runs on the first send or receive, not on connecting, and again on the first
  one after `restore_defaults` or `power_cycle` (#179). The defaults undo the
  routing: GPIO3_CONF returns to 0xA2, a digital output driving GND, so the
  line reads 0 whatever IRQ_STATUS holds. They also undo the receive setup
  (TIMERS5 back to 1) and PCKTLEN, so `_forget_traffic_setup` drops all three.
  The `SRES` strobe keeps the SPI registers, so `reset` drops nothing.
- **The TX source has to be the FIFO.** PCKTCTRL1.TXSOURCE powers up as 3, a PN9
  test pattern that the radio sends indefinitely. A send is refused until it is
  0 (`configure_packets`, or a register file).
- **PCKTLEN has to match the payload.** Given fewer bytes the radio waits in TX
  for the rest, so a send sets the length first when it differs.

Every wait is the host's, because the firmware's are unbounded: a receive that
times out is stopped on the board, and a send that never completes is stopped
and the radio aborted before the error is raised. A batch capture switches
`S2LPGetNBytesReportAll` on, so ST's loop re-arms the radio before printing each
report rather than after, and keeps rejected receptions (CRC, address filter)
apart from packets.

**Streaming** (`stream`) has two modes (#87).

* **`batch`, the default.** It starts ST's receive loop once
  (`S2LPGetNBytesBatch 0 <count or 0xFFFFFFFF>`), as ST's own GUI does, with
  `S2LPGetNBytesReportAll` on so the board re-arms before printing each
  report. It then decodes, records and yields each report as it arrives. No
  host round trip falls between frames.
* **`polled`.** It receives one frame at a time with `S2LPGetNBytes` asking for
  0xFFFF bytes, which ST's firmware takes as "one packet, whatever its length".
  It then reads the chosen registers in one command (by default 0x9E-0xA2:
  AFC correction, PQI, carrier sense with SQI, RSSI). The host re-arms after
  each frame, and gaps under about 105 ms were missed on the bench.

Before the first receive of a session, `prepare_receive` sets receiving up as
ST's GUI does - an infinite RX timeout (`S2LPTimerSetRxTimeoutUs 0`) and
low-power receive off - read from the kit while the GUI was receiving.
Asking for registers in batch mode is refused, because the loop cannot read
them. Both modes stop the board however the stream ends, including when the
caller stops iterating (the batch generator's `finally`). With a count, the
loop's closing reply is read before the last frame is handed over, so a caller
that stops there leaves nothing running. An `until` callable ends a stream
from another thread, by cancelling the wait in the session (`ReadCancelled`).

`kepler_samples` takes a decoded field from the next N Kepler transmissions of
a given sensor and frame type. Copies of one transmission are recognised by
their repeat number, which the decoder reads from wherever the type keeps it -
byte 8, or byte 9 in TWF and CONFIG, whose permute control byte is at 8 - and a
copy whose repeat number is not higher than the last one's starts a new
transmission. Bytes cannot be compared instead: on V11.00.0000 and V11.01.0000,
ALIVE_STATUS's "SI updated" bit is set in the first copy only (#95). Kepler
TX-1049, released in V11.02.0000, takes the bit when the first copy is built
and sends it in every copy (`API_Radio_Field_Load_AliveStatus`, b6c96beae;
#252). The rule stays for the older firmware. The V10.00.0000 and V10.99.0000
loaders also clear the bit after loading it. Whether V10 rebuilds the field for
each copy was not traced, so this document claims V10's copies differ only as
far as that loader shows.

`kepler_frame` returns the whole decode of the next frame of a given type from
a given sensor, with its payload as `raw`, for a frame whose fields are text or
are compared with each other (#102). The first copy heard is taken: the copies
of one transmission carry the same fields. No frame within the timeout raises
`MeasurementError`, since the specification waiting on it has nothing to check.

Each call starts its own batch receive and stops it on return. Reports that
arrive with the stop are logged, and `_put_aside` keeps them in `_set_aside`
instead of dropping them, with the session's `commands_sent` at that moment.
That is done on both ways a batch ends: the caller leaving the loop, and the
caller leaving partway through the frames drained at the end of the timeout.
`_take_set_aside` hands them over only while `commands_sent` is unchanged:
any command to the board - a send, a receive, a register write, a reset, the
identification on reconnecting - means they were heard before something the
caller did. `kepler_frame(since_last=True)` looks through those frames first,
decoded with its own decoder, and leaves the ones after its match set aside
for the next call. The next copy of a Kepler packet comes 31 to 229 ms behind
the one returned, and is set aside only if it arrives during the stop, which
takes about 4 ms (#293). It is off by default, because
a frame set aside was sent before the call: a step waiting for a frame that
answers a command sent since must not get one. Without it, a timeout names
the matching frames that were set aside (S2LP-FR-085). A frame that arrives
after the stop and before the next call's receive starts is still missed. On
the bench kit (COM4, 2026-10-25) that gap, from the `StopCmd` acknowledgement
to the echo of the next `S2LPGetNBytesBatch`, was 26 to 27 ms over four
back-to-back calls; anything the caller does between two calls adds to it:
most of it is the three commands sent before the loop restarts
(`S2LPIrqGetStatus`, `S2MGpioGetValue`, `S2LPGetNBytesReportAll`), about 7 ms
each. The stop itself took 3.5 to 4.4 ms, and 33.5 ms when a copy arrived
during it.

#299 removes two of those three commands (S2LP-FR-086). `_turn_report_all_on`
sends `S2LPGetNBytesReportAll 1` once per connection: the firmware keeps it
until its MCU resets, and `_open` forgets it, since a reconnect may follow a
reset. On the bench kit, 31 of 31 reports over 20 batches carried the
report-all fields with it sent once. `_stop_and_collect` records
`_own_stop_at`, the session's `commands_sent`, when the board acknowledged the
stop. If nothing has been sent since, `_ready_for_receive` reads IRQ_STATUS,
which clears what the stop left pending (#99). It checks the `S2MGpioGetValue`
line only if more is pending, within `TRAFFIC_IRQS`, than a clean stop leaves
(`CLEAN_STOP_IRQS`, from 0x09605002). Every other path checks the line as
before: the first receive, a command since the stop, and an unacknowledged
stop. After `_forget_traffic_setup` the next receive goes through
`prepare_receive`, which checks the line. The stops in `_stream_polled` and
`_capture_batch` do not record `_own_stop_at`, so they keep the full check.

On the bench kit (2026-10-27) the line read high after the IRQ_STATUS read in
2 300 host stops:
- 2 294 of them left the clean value: all 300 in the first probe, and 1 994 of
  2 000 in the second, 76 of those with a frame arriving during the stop;
- 5 left 0x09607002 and 1 left 0x00000601. Under the safeguard these get the
  line check.

None left #99's 0x09607003, so that exact case has not been reproduced on
hardware. The safeguard gives it the line check too. With both changes, the
gap between two back-to-back calls was 12.0, 11.0, 12.0 and 12.0 ms, the four
times one call's return was followed by another's receive (2026-10-27).

Limits:
- `_report_all_on` tracks the firmware only as far as the driver sees it. On
  the NUCLEO kit the serial port belongs to the ST-LINK, so a reset of the
  target MCU alone does not close the port. That covers its reset button, a
  brown-out and a watchdog: ReportAll is not sent again until the next
  connection.
- A caller that sends `S2LPGetNBytesReportAll 0` through `session` is not seen
  either. The interrupt-routing flags already had the same exposure.

#### S2LP-DD-MEASURES — `measures.py`

`FrameMeasuresMixin` (#243), split from S2LP-DD-TRAFFIC so that the receive
path and the measures can each be read on their own; it receives with
`TrafficMixin.stream`. Four measures work over a window or a packet log (`log`,
an input path). `_frames_for` receives in batch mode for `window` seconds, or
until a caller's `enough` says so, or reads the log without touching the board,
decoding again with the plugin's decoder when one is loaded.
`dut_intervals`, `dut_census`, `dut_transmissions` and `dut_distinct` select
from those frames and hand them to ANA-DD-FRAMES. `dut_transmissions(count=n)`
live ends the receive when the first copy of transmission n + 1 is heard, so
the last kept is complete. `positions` asks the plugins for a
`frame_positions` hook, and refuses with a `ConfigurationError` when none has
one.

#### S2LP-DD-EEPROM — `eeprom.py`

The RF board's identification EEPROM (#80), read through ST's
`EepromReadPage`, which its CLI's `help` hides. Page 0 holds, per ST's
middleware: byte 0 programmed (not 0x00/0xFF), byte 1 the crystal code, byte
3 the band code (0 169, 1 315, 2 433, 3 868, 4 915, 5 450 MHz). The bench kit
reads `03 04 09 02 ...`: a 50 MHz crystal and the 433 MHz band.

In S2LP-DD-S2LP, `_read_identity` reads page 0 at connection (a read; nothing
is configured). `band` is the named board's range, or else the EEPROM's; a
named board whose range differs from the EEPROM's band is refused with a
`ConfigurationError`, so a bench file naming the wrong board fails at connect
rather than tuning into a filter that does not pass it.

#### S2LP-DD-PREAMBLE — `preamble.py`

A transmitter's preamble length, measured from PQI (#89). PQI (LINK_QUALIF2)
reads 0 unless the radio's PQI check is on (QI.PQI_TH > 0). With the check on
it counts the preamble heard: 2 x pairs - 1, up to the 8-bit ceiling of 255.
Measured on the kit against sensor 5C1712 at 32, 48 and 128 pairs.

`PreambleMeasurement` holds one source's PQI readings; the measurement is the
maximum, because a frame caught part-way reads low. `check_preamble` compares
it with a configured length and returns `pass`, `fail` (longer than set, or
shorter beyond the tolerance) or `unmeasurable` (no frame, or an expected
value at or past the ceiling, where every longer preamble reads the same).

In S2LP-DD-TRAFFIC, a polled stream that reads PQI switches the PQI check on
if it is off and puts QI back when the stream ends (`_enable_pqi`), so a 0
cannot pass for a result. `measure_preamble` and `check_preamble` receive in
polled mode and attribute frames by the decoder's sensor ID.

#### S2LP-DD-KEPLER — `plugins/kepler/decoder.py`, `tables.py`

Moved out of `benchtools.instruments.s2lp` into the Kepler device plugin (#238); the S2-LP driver reaches it only as the decoder `kepler`.

`decode_kepler_frame` turns a Kepler sensor payload into a dictionary: the
common header, then the fields of its PL_TYPE (VERSION, ALIVE and
INSTALL_ASSIST, TWF, CONFIG, FFT, FFT2, CMD, RESPONSE). Offsets and encodings are
the sensor firmware's (`api_radio_transport_cfg.h`, `api_radio_field.c`).
Units are converted only where the firmware defines them - temperature in
0.1 °C, battery in 20 mV steps - and permuted contents are reported as sent. A
payload too short for its type, or of an unknown type, raises
`KeplerFrameError`; a longer one, or one with another RF_CAP, is decoded with a
warning. Checked against frames from sensor 5C1712 received on the kit.

**FFT2 type version 2 (#255).** Kepler TX-1140 inserts FFT ODR, sample count and
first bin, each a big-endian uint16, at 21, 23 and 25, and moves the 84 bytes of
bins from 21 to 27, so the frame grows from 105 to 111 bytes
(`api_radio_transport_cfg.h` FFT2 content rows, `API_Radio_Field_Load_FftWindow`,
`API_RADIO_TRANSPORT_TYPE_CAPABILITY_FFT2` = 2; traced on the reference project's
`develop` at e638d66df). The decoder chooses the layout from the type version,
byte 5 bits 7:3. Version 1, which V10.01.0000 to V11.01.0000 send, is decoded
as before. Version 2 adds `fft_odr`, `fft_samples` and `fft_first_bin`, and
takes `bins` from 27. It also adds `fft_bin_hz` (ODR / N, `None` when N is 0)
and `fft_bins_valid`, the number of slots that hold a real bin,
`min(96, N / 2 - first_bin)` and never below 0. Slot i is bin first_bin + i,
and slots past N / 2 are padding. A version 2 frame shorter than 111 bytes
raises `KeplerFrameError`, since reading it at version 1's offsets would shift
every bin. `FRAME_TYPES` keeps 105 as FFT2's minimum.

**Layouts are chosen by type version (#287).** `LAYOUTS` maps each PL_TYPE to
the type versions the decoder knows, each with its length and decoder. The
versions are the firmware's `API_RADIO_TRANSPORT_TYPE_CAPABILITY_*` values
(`api_radio_transport_cfg.h`, mapped per APDU by
`API_Radio_Field_Load_TypeHardwareCapability`): 1 for VERSION, ALIVE and
INSTALL_ASSIST, TWF, CONFIG and FFT, 1 and 2 for FFT2, and 0 for CMD, which
falls to that switch's default. These values are pinned at e638d66df; the
firmware is not read at run time. A frame whose version is not listed is
decoded with the highest listed version below it, or the lowest listed one when
it is below them all, and a warning names both versions (for example "ALIVE
type version 2; decoded as version 1"). The owner chose decoding with a known
layout on #287 over decoding only the header: it keeps the bench working
through a firmware change that only appends fields. A version below every
known one takes the lowest because V10.00.0000 writes all of byte 5 as its HW
capability (4, `API_RADIO_TRANSPORT_HW_CAPABILITY_VALUE`), so every V10.00
frame reads as version 0, and the oldest layout is the nearest to it (PR #289
review); TWF is the exception, because its V10.00 layout is listed as version 0
(#313, below). The length check and the "beyond the layout" note use the chosen
version's length, and a frame too short for a fallback layout says which
version it declared and which was used. RESPONSE is built by the
gateway, not the sensor, so its RF_CAP and type version are not checked.

**TWF type version 0 is V10.00's 96-byte layout (#313).** A V10 sensor on the
bench, 5C314E (BLE name `KAPPA_5C314E_V10.00.000`, RF_CAP 4, byte 5 0x04, FW
capability 2), sends 96-byte TWF frames, which version 1's 100-byte layout
refused. Their layout is the reference project's at the V10.00.0000 tag
(`api_radio_transport_cfg.h` TWF rows; `api_radio_field.c`,
`api_radio_llc.c`, `api_vibration.c`); V10.00.0001, V10.00.1000 and V10.99.x
have the same rows, and none of them writes a type version. There is no
Permute Control byte: the frame counter is at 8, temperature at 9, battery 11,
PARAM 12, FREQ 14, packet number and count 16 and 18, ticks 20, the SI figures
22-27 and the 32 samples (big-endian int16) 28-91, each one byte earlier than in
version 1. Time taken is 24 bits at 92-94, capped at 0xFFFFFF, and kept as
`time_taken_us`: it is documented as microseconds in the V10 source
(`app_normal.c:1501`, `API_Radio_Field_WaveSampleTimePut`), but the timer behind
it has not been traced. The group ID is at 95; there is no sync attribute. PARAM bits 4:2 are reserved, so `param`
carries `reserved` in place of `permute`. The ODR is sent as configured, not
compressed, so `odr_hz` equals `freq_code`. `API_Vibration_PacketGet` sends the
samples in distance order (`packet + slot*delta`), so the frame carries
`permute_method` "distance" with `permute_implied` true, and `frame_positions`
places its samples as it does a version 1 frame's. `_twf_v0` decodes it;
`LAYOUTS[4]` is `{0: 96, 1: 100}` and `FRAME_TYPES` holds 96 as TWF's minimum.
Version 1 is decoded exactly as before, and a 96-byte frame that declares
version 1 is still refused. No 96-byte frame was
recorded: the layout is the firmware's, checked against frames built from it,
not yet against one received.

**V10.01.x's TWF is 99 bytes, under RF_CAP 5 (#335).** V10.01.0000, .1000 and
.2000 (RF_CAP 5, byte 5 `(1 << 3) | 4`, FW capability 4) declare TWF type
version 1, V11's version, but their TWF rows in `api_radio_transport_cfg.h`
are V10.00's up to 91; `api_radio_field.c` widens time taken to 32 bits at
92-95, no longer capped, and adds the sync attribute, so the group ID is at
96 and the sync attribute at 97-98. `api_vibration.c` is unchanged from
V10.00, so the samples are in distance order and PARAM bits 4:2 reserved.
The RF_CAP tells it from V11's 100-byte layout, not the length:
`RF_CAP_LAYOUTS` holds layouts that belong to one RF_CAP, looked up by
`_layout` before `LAYOUTS`, and `RF_CAP_LAYOUTS[5][4][1]` is 99 bytes,
`_twf_v1001`, which is `_twf_v0` with those three fields. A frame decoded with
such a layout gets no RF_CAP warning; other RF_CAP 5 frames keep the shared
layouts and the warning. An RF_CAP 6 TWF of 99 bytes is still refused. Confirmed on
the bench on 2026-11-14: 5C1712 on V10.01.2000 sent 99 such frames, every one
decoded with no warning (time taken 629 879 µs, group 1, sync attribute 54403;
`docs/aspice/qualification/2026-11-14/335_5c1712_v1001/`).

**V10's CONFIG is 20 bytes (#335).** V10.00.0000, V10.01.2000 and the
V10.01.2000-323 build on the bench send CONFIG with no Permute Control byte:
the frame counter at 8, the multiplex at 9 and five big-endian values at 10-19
(`API_Radio_Field_Load_Config`), in order, parameter `mux * 5 + slot` of V10's
own list (`NUM_CONFIG_MUX` 8), not V11's. `_config_v10` decodes them with
`permute_method` "none" (implied) and no `parameters`, since naming them from
V11's table would be wrong. It is listed as CONFIG version 0 (V10.00 writes no
type version) and as `RF_CAP_LAYOUTS[5][5][1]`; `FRAME_TYPES` holds 20 as
CONFIG's minimum. A 20-byte CONFIG under RF_CAP 6 is still refused. On the
bench on 2026-11-14 the decoder refused 183 such frames from 5C1712 (V10.00)
and 5C1705 and 5C168B; the same 96-byte V10.00 TWF frames from 5C1712 (104)
were the first received, and decoded with `_twf_v0` as written from source
(`docs/aspice/qualification/2026-11-14/335_5c1712_v10/`).

**Checked against the firmware (#151).** The Kepler project's rf_monitor and
this decoder disagreed; the sensor firmware at V11.00.0000-96-g25a54b97a
(`software/source` of the reference project) settled each point:

| Point | Firmware | This decoder | rf_monitor |
|---|---|---|---|
| Frame counter | high nibble the repeat, 1-based (`API_Radio_LLC_FrameCountLoad`, llc.c:118); on VERSION, ALIVE and CMD at 8, TWF and CONFIG at 9; none on FFT, FFT2, RESPONSE | Right | Right bits, but read on frames that have none |
| Permute Control at 8 | TWF and CONFIG only (transport.c:554) | Right | Right |
| ALIVE RMS, velocity, peak-to-peak | unsigned 16-bit (field.c:153-155) | Right | Signed - wrong |
| ALIVE status | phase bits 5:2, install assist bit 7 (field.c:1627) | Right | `(s>>2)&0x3F` folds install assist into the state - wrong |
| VERSION | version 53 bytes at 16; ticks u16 at 81; 83 bytes (cfg.h:479, 281) | Right | 57-byte version; ticks u32 needing 85 bytes, so never decoded - wrong |
| CONFIG | mux at 10, values at 11; 60 parameters by `APP_Normal_ParamsSaveToRadio` | Right offsets, unnamed until now | Right, and named; parameters 5 and 6 mislabelled |
| TWF | layout to 100 bytes with time taken, group and sync attribute; FREQ a compressed ODR code | Right | Right offsets, no trailing fields; FREQ called Hz |
| FFT, FFT2 | no counter; temperature at 8 | Right | Byte 8 called a counter - wrong |
| RESPONSE | parameter u16 at 12-13, payload at 14, minimum 14 bytes (transport.c:2003-2168, app_sync.c:1258) | Wrong until now: one byte at 12 | Right |
| STARTUP (type 0) | never sent | Rejected - right | Named |

The decoder now reads RESPONSE as the firmware builds it, and adds the names
the screens need: `kepler_tables.py` (S2LP-FR-081 … -083) holds the 60
configuration parameters in the firmware's order with their units and
enumerations - "Transit Max Time" and "Transit Wait Time" for parameters 5
and 6, as the firmware sends them, where rf_monitor said "Transit Wait Time"
and "Transit Wake Time" - `config_parameter` (none `mux*5 + slot`, distance
`mux + slot*12`, polynomial `permute_poly_any_size(60, mux*5 + slot, repeat)`),
`permute_poly` with the firmware's constants, `twf_sample` (none
`packet*32 + slot`, distance `packet + slot*(N/32)`, polynomial
`permute_poly(N, packet*32 + slot, repeat)`), `odr_hz`, `reset_reasons`, and
the PCB, product and phase names. CONFIG frames carry `parameters`, TWF
`odr_hz` and `axis`, VERSION `reset_reasons`, `pcb`, ALIVE `phase_name`, every
frame `product`.

`frame_positions` (#243), the plugin's hook for `dut_transmissions`, places a
TWF frame's 32 samples in its axis's `packet_count * 32` by `twf_sample`, and a
CONFIG frame's five values among the 60 parameters by `parameters`; other
frames, and a TWF frame without a packet count, it does not place. Under the
polynomial the copies of one TWF packet are not disjoint: `twf_sample`, with
the repeat number as the polynomial's version, maps some slots of two copies
to the same sample.

#### S2LP-DD-SIM — `simulator.py`

A register file with a radio attached, satisfying `Responder` (CORE-DD-MOCK).
Writing PCKTCTRL3 changes what the packet-format query answers; a strobe flushes
a FIFO; a packet queued on the simulated air is delivered to exactly one receive
and is then gone.

Its replies are the shapes a kit sent (#76), echo and prompt included. The
behaviours modelled are the ones that mislead: a receive with nothing on the air
sends nothing until stopped; a stop sent to an idle board spoils the next
command; a stopped send acknowledges after the stop; send and receive never
finish until the interrupt is routed; the power-on TX source is PN9; a payload
shorter than PCKTLEN never goes; and a packet arriving while the radio is not
armed is counted and lost. A write to a read-only register is accepted and
discarded, as the hardware discards it - which is what the driver's refusal
(S2LP-FR-013) protects a test from.

Wired to the simulated bench's air (`air`, set by `S2lpDevkit.connect`'s
`simulated_targets` option, BLE-DD-SIMWORLD), a receive with nothing queued
takes the next frame the simulated Kepler sensor sends (#122). `_hears` compares
the radio's registers with the frame's `RadioSettings`, each register under its
mask, and its sync word with SYNC3..0 or, with `PCKTCTRL1.SECOND_SYNC_SEL`, with
PCKT_FLT_GOALS3..0. A frame that matches is queued with RSSI -70 dBm and the PQI
of the whole preamble, `expected_pqi(pairs)`; one that does not is counted in
`unheard` and lost, so a wrong register file hears nothing. Either way the
board's timer moves on by the air time since the last frame taken, so board
times between frames are air times.

#### S2LP-DD-CLI — `cli.py`

Sub-commands `info`, `registers`, `radio`, `config`, `packets`, `tx`, `rx`,
`capture`, `stream`, `preamble`, `strobe`, emitting JSON (AD-15); `stream` prints one JSON
line per frame, with `--decode <decoder>` from a `--plugin` and `--registers`. `--log` and `--packet-log` open both
logs at once; `--board` names the kit board; `--setup` applies a register file
straight after connecting. `rx` with nothing on the air exits 1 and says why
that is not the same as the air being quiet; `capture` adds a warning when the
capture was not continuous.

#### S2LP-DD-KITFW — `firmware/s2lp_kit`

The ETB S2-LP kit firmware (AD-32), for the NUCLEO-L053R8 with the S2-LP
board. Its commands, records and wiring are in `firmware/s2lp_kit/README.md`.

| File | Role |
|---|---|
| `src/startup.c`, `stm32l053r8.ld` | Reset: copy `.data`, clear `.bss`, run `main`; the vector table, naming only the handlers used |
| `src/l053.h` | The STM32L053 registers and bits used, from RM0367 |
| `include/hal.h`, `src/hal_l053.c` | The board: 32 MHz from HSI16 and the PLL; SPI1 at 8 MHz, mode 0; USART2 at 115200 with a receive interrupt; TIM2 as a microsecond timer with its upper half counted on overflow; EXTI line 0 (PC0, falling) for nIRQ; PC7 high for the TCXO |
| `src/s2lp.c` | SPI transactions: header 0x00 write, 0x01 read, 0x80 command; the two status bytes kept; the 32-bit interrupt status read, which clears it |
| `src/ring.c` | 16 records between the interrupt (producer) and the main loop (consumer), lock-free; a record that will not fit still takes a sequence number and counts an overflow |
| `src/rx.c` | `rx_start`: abort, READY, nIRQ on GPIO3, mask data ready, discarded and FIFO error, clear the status, arm. `rx_on_irq`: time, status; a frame takes the FIFO count, the payload and the host's registers; a discard or FIFO error a rejection; then flush and RX at once, and the deaf time kept |
| `src/tx.c` | `tx_send` (#463): 1 to 128 bytes; nothing touched unless MC_STATE0 reads READY (`TX_RESULT_NOT_READY`); PCKTLEN1/0 saved, the TX FIFO flushed, PCKTLEN1/0 set to the length, the payload written to the FIFO, IRQ_STATUS read to clear it, TX strobed; then IRQ_STATUS polled every 100 µs (`TX_POLL_US`) until TX data sent, a TX FIFO error or 3 s (`TX_TIMEOUT_US`). Sent: the TX FIFO flushed again. Otherwise SABORT, flush, and the status cleared. Then PCKTLEN1/0 restored, on every path. GPIO3, the interrupt mask and the EXTI interrupt are not touched |
| `src/cmd.c` | Line parsing and answers; while receiving only `rx`, `stat` and `id` are taken; `tx <hex>` answers `err shutdown` at once while `hal_radio_in_shutdown()`, else `ok`, `err tx timeout`, `err tx fifo error` or `err not ready` from `tx_send` (`cmd_tx_answer`, a switch with `err bad argument` as its default); `cmd_format_record` writes a record as its line |
| `src/main.c` | Releases SDN, then loops: one queued record out, one byte of host input in |

The interrupt handler takes nIRQ again while the line is still low, up to four
passes, so an event that arrives while the status is being read is not left
waiting for an edge.

**Interrupt priority.** USART2's interrupt comes first: priority 0x00, against
0x40 for EXTI0_1 and TIM2. USART2 has no FIFO, so a host byte overruns after
two byte times, 174 µs at 115200, while a frame's interrupt takes up to 393 µs.
Overruns and a full input queue are counted (`uart_overruns`).

**The FIFO count.** RX_FIFO_STATUS is read whole and held to 128. The datasheet
gives NELEM_RXFIFO as bits 6:0, which cannot count a full FIFO.

**Stopping.** `rx stop` sends every record still queued before its answer, so a
later `rx start` empties nothing that was not sent. A line longer than
`PROTO_LINE_MAX` is refused, not run cut short.

**The board clock.** It runs from HSI16, not a crystal. In run 2 it gained
about 0.4% on the host's clock. Board times are good for intervals within a
run, not as absolute time.

The interrupt and the main loop share no SPI traffic: while receiving, only the
interrupt touches the radio. The queue's indices are `volatile` and there is no
link-time optimisation; one would need a compiler barrier in `ring_commit`. The firmware does not set PM_CONF3 before the RX strobe,
as ST's library macros do; ST's CLI does not either.

**Transmit** (#463). `tx` is refused while receiving, so it never shares the
radio with the interrupt. It is polled rather than taken on nIRQ, because nIRQ
is routed and masked for reception only, and reception's handler reads, and so
clears, the interrupt status. IRQ_STATUS reports TX data sent with the mask at
0: on the kit, after `tx`, IRQ_MASK read `00000000` and the send still ended
on it. The TX FIFO is flushed after a send because NELEM_TXFIFO read 1, not 0,
after sends of 20 and 128 bytes. The send blocks the main loop for its length,
36 ms for 128 bytes on the Kepler setup, and at most 3 s; host input is queued
by the UART interrupt meanwhile.

The host tests (`firmware/s2lp_kit/test`) build everything but the board and
startup files against `test/support/fake_hal.c`, which models the S2-LP's SPI
protocol: a register file, an RX FIFO, a TX FIFO that FIFO writes fill and the
TX strobe sends (PCKTLEN bytes of it, raising TX data sent or what the test
sets instead), an interrupt status cleared on reading, a log of command
strobes, and one microsecond per SPI byte. `hal_radio_in_shutdown` reads the SDN pin's output
register on the board and the fake's flag in the tests; MC_STATE0 reads 0, READY,
unless a test sets it.

#### S2LP-DD-KITHOST — `kit_firmware.py`, `kit_driver.py`

The host side of the ETB kit firmware (AD-32, S2LP-DD-KITFW). `S2lpDevkit`
talks to either firmware; what differs on the kit firmware is here.

| Unit | Role |
|---|---|
| `probe(session)` | First drains the lines the board is sending, then sends a line end and drains its answer, so `id` starts a line of its own: a partial command line an earlier session left on the board (#483) would otherwise join it, and the kit firmware would answer `err unknown command` and be taken for ST's. Both firmwares answer an empty line with nothing; ST's answers a partial one `no such command` after a blank echo line, which the drain reads past. Then it discards what is left in the receive buffer, a line cut short included (`Transport.discard_input`, which empties a serial port's operating-system buffer too), noting the count in the log. Then sends `id` and reads lines for up to 1 s. `ok etb-s2lp-kit ...` anywhere in a line is the kit firmware's identity, and what came before it is noted in the log: on the first connection after the kit firmware is flashed over ST's, the end of ST's start-up banner can still be in the USB serial buffer and arrive joined to the answer (#465). ST's firmware never sends that text, so it cannot be taken for the kit firmware. ST's command interpreter answers `no such command`, recognised anywhere in a line as well, so a joined banner does not make the probe wait out its 1 s; its prompt is then drained. When neither answer comes within the 1 s, the board may be inside ST's receive or transmit loop, left running by an earlier session: there ST's firmware reads the port only for its stop character `S` and drops everything else, `id` included. Seen on the bench (#483): taken for an idle board, the `S` of the next command, `SdkEvalRfboardIdentification`, stopped the loop and the rest was refused as `no such command`. So `_stop_a_loop_left_running` sends `S` (straight to the transport, as the session may be a `KitSession` from an earlier connection) and waits up to 1 s for `StopCmd`, noting either outcome; with no acknowledgement it ends the line the `S` was left in. The board is then taken for ST's firmware, as before: a board that is really silent fails at its first ST command, with a timeout. Nothing is retried. |
| `KitSession` | A `S2lpSession` (the raw log, line reading, `commands_sent`) with the kit protocol: `ask` (one line out, the answer after `ok`; `err` raises `ProtocolError`; records that arrive first are kept), `read` and `write` in transfers of up to 128, `command`, `shutdown`, `stat`, `rx_start`, `rx_stop` (the records still queued and the counters, kept as `last_counters`), `next_record`. Every write keeps the transport's receive buffer, so records on their way are not dropped. ST's `send`, `execute` and `read_reply` raise `InstrumentError` naming the firmware, so an ST-only method of the driver says why it cannot run. |
| `parse_identity`, `parse_record`, `KitRecord` | The `id` answer and the `f`/`r` record lines. A line that does not parse is not a record. |
| `KitFirmwareMixin._choose_session` | Run by `_open` after the session starts. `firmware="st"` skips the probe; `"kit"` makes a board that does not answer as the kit firmware an error; `"auto"` (the default) follows the answer. On the kit firmware the session becomes a `KitSession` that takes over the open log (`S2lpSession.adopt_log`), the line protocol version must be 1 or 2 (`KIT_PROTOCOLS`), and a board left receiving (`stat` running) is stopped. |
| `_read_kit_identity` | DEVICE_INFO1/0 through `rd`: part 0x03 or an error; the firmware's name and version as the identity's firmware. No crystal, library version or EEPROM: they are ST's firmware's. |
| `_shutdown`, and the kit branches of `read_registers`, `write_registers`, `strobe` | `sdn`, `rd`, `wr`, `cmd` in place of ST's commands. |
| `_stream_kit`, `_stop_kit`, `_kit_packet` | `stream` on the kit firmware, whatever the mode: the PQI check on if PQI is read (`_enable_pqi`), `rx start` with the registers' addresses, then one packet per record until the count, the time or `until`. Each packet has `extra["seq"]`, the board time unwrapped by the session's `BoardClock`, the registers by name and what `_interpret_registers` makes of them, and the decode; a rejection has `error` and `extra["irq_status"]` set to the interrupt status. A sequence number beyond the one expected sets `extra["lost_before"]` and is noted in the log. `rx start` is sent inside the stream's `try`, so a start the board refuses is still followed by `rx stop`, which an idle board answers. On every exit `rx stop` is sent, its counters kept (`kit_counters`), QI put back, and the records it returned yielded while the count allows, the rest set aside (`_put_aside`) with the command count taken after QI is restored. A stop the board does not answer is raised; the board is then still receiving and refuses register writes, so QI is left on, which the log says, and `KitSession.receiving` stays set so `stop()` tries again. Records lost after the last one sent appear in no gap, only in `overflows`; the difference is noted in the log. |
| `KitSession.transmit`, `can_transmit`; `KitFirmwareMixin.can_transmit`; `KitFirmwareMixin._transmit_kit` | `transmit` on the kit firmware (#463, S2LP-FR-101). `can_transmit` is true from line protocol 2 (`TX_PROTOCOL`), and always on ST's firmware. On protocol 1 `transmit` raises `InstrumentError` naming the firmware and saying it cannot transmit, before anything is sent. Otherwise: more than 128 bytes is a `ConfigurationError`; the TX source must be the FIFO (`_check_tx_source`); `tx <hex>` is sent and its answer awaited for at least `TX_TIMEOUT` + `TX_MARGIN` (4 s), whatever the caller passes. If even that runs out, `KitSession.resync_needed` is set and the next `ask` first sends `id` and sets aside every line before its answer (`_resync`), so a late `tx` answer is never read as another command's. An `err` answer is a `KitRefusal` (a `ProtocolError`) carrying the firmware's text in `reason`; the driver maps `tx timeout`, `tx fifo error`, `shutdown` and `not ready` to an `InstrumentError` with the text of `TX_REFUSALS`, and a timeout to one saying the next command resynchronises. The firmware restores PCKTLEN, so `_payload_length` is not changed, unlike on ST's firmware; the packet is recorded as there. `prepare_traffic` is not run: the firmware does not wait on nIRQ. |
| `SimulatedKitFirmware` | The protocol answered in process, for the tests: a register file at reset values, frames and rejections queued and sent one per poll while receiving, a queued record marked dropped taking a sequence number unsent, and what is still queued sent before `rx stop`'s answer. `tx` records the payload (`transmitted`) and leaves PCKTLEN, or answers as `tx_outcome` says (`late`: no answer until the next command, ahead of that one's); in shutdown it answers `err shutdown`, and after `cmd 61` `err not ready`; with `protocol=1` it answers `err unknown command`, as V1.00 does. |

`stream` checks the mode, then on the kit firmware takes this path before the
batch-mode refusal of registers: per-frame registers cost the kit nothing, so
they are allowed in either mode, at most eight. `transmit_batch`, `receive`,
`capture` and ST's radio calls are refused on the kit firmware through
`KitSession.execute` and `send`; `transmit` is refused there only on line
protocol 1.

---

### 5.7 PSU — `benchtools.instruments.gpd3303d`

A GW Instek GPD-3303D: two programmable channels, 30 V and 3 A each, over
RS-232 or its USB-serial port. It answers `*IDN?` and nothing else from
IEEE 488.2, so the units below take the transport and lifecycle from
CORE-DD-SCPI and replace `*CLS`, `*RST` and the error queue with this supply's
own.

The supply's third output - the fixed 2.5 / 3.3 / 5 V rail - is outside the
element: it is selected by a front-panel switch that no command reaches, so
there is nothing about it a driver could set or measure.

#### PSU-DD-CONST — `constants.py`

Ratings, programming and read-back resolution, the reply terminator, the
status-word layout, line rates, and the CV/CC and tracking vocabularies. Each
value that describes the instrument's behaviour is taken from ETB-IF-001. They are here so an out-of-range setting can be
refused *before* it is sent: this supply rejects it without replying, keeps
its previous setting and reports it only through `ERR?`, so a test that asked
for 35 V would run at the previous setting and never be told.

#### DMM-DD-CONST — `constants.py`

What the 1604 is, and what its protocol says: link settings, the handshake
states that power the interface, frame layout and field positions, the
seven-segment patterns, the key characters, and the published reading rate.
Each entry cites the source it came from.

The segment table is the load-bearing one. It is a bitmap, not a character
code, and the identifying relationship is that `8` is every segment (`0xFE`)
and `0` is that less the middle (`0xFC`). That relationship is what fixes bit 1
as the middle segment and bit 0 as the decimal point rather than a segment.

`RANGES` holds each range's full scale and resolution from the instruction
manual, keyed by measurement type and coupling, in the order Up steps through
them; `FREQUENCY_RANGES` the two frequency ranges, chosen by the gate flag.
`GATE_TIME`, `CONFIRM_TIMEOUT` and `READ_POLL` are the timing the driver's waits
are built from. The two annunciator bits the manufacturer's note places
differently from the summary first used - Touch-Hold and auto-range-set, both
bit 1 - follow the note (#115).

#### DMM-DD-PROTO — `protocol.py`

Pure decoding: ten bytes to a `Reading`. It knows nothing about serial ports,
because a wrong number originates here and this is the part that must be
testable without a meter, a port, or a simulator.

| Group | Members |
|---|---|
| Decoding | `decode`, `digits_text`, `unit_and_scale`, `resistance_scale`, `find_frame_start` |
| Framing | `frame_problem`, `FrameAssembler.feed`, `.frames`, `.residue`, `.pending`, `.clear` |
| Result | `Reading`, `Reading.held`, `Reading.is_live`, `Reading.function` |

`FrameAssembler` exists because frames and command echoes share one direction
of one link. It separates them **by structure rather than by value**: complete
frames are extracted first, and whatever remains is echo. Searching the stream
for the echoed character instead would be wrong, and not rarely — `0x61` is
both the Up key and the seven-segment pattern for a `1` carrying its decimal
point, so an ordinary reading of 1.0 volts contains one.

`Reading.held` is deliberately a property over three separate annunciators —
Hold, Touch-Hold, and the Min-Max review. A caller should not have to know
which of the three froze the display in order to know that the number is not
this moment's.

**Validation is how the assembler resynchronises** (DMM-FR-028).
`frame_problem` requires every display byte to be a listed pattern, the units
field to name a measurement and at most one decimal point. A carriage return
that begins a candidate failing those checks is moved to the residue and the
search resumes one byte later, so a stream joined part-way through a frame
yields the next real frame rather than a plausible wrong number.

**The resistance multiplier is derived** (DMM-FR-016). The frame says which
resistance range is selected but not whether the display is in ohms, kilohms
or megohms. `resistance_scale` divides the range's resolution by the value of
the last displayed digit; the ratio must be 1, 1 000 or 1 000 000, or the
reading carries no value and `Reading.problem` says why (DMM-OPEN-08). This is
right whichever display convention the meter uses, which is why it replaced
the assumed factor of 1 000.

#### DMM-DD-DMM — `dmm.py`

`Tti1604`, the driver façade.

| Group | Members |
|---|---|
| Lifecycle | `connect`, `_normalise_resource`, `_post_open`, `_read_identity`, `check_errors` |
| Stream | `_receive`, `_drain`, `_next_frame`, `_discard_input`, `_patience` |
| Keys | `press`, `_send_character` |
| Confirmation | `current_state`, `_await`, `last_reading` |
| Function | `select_volts`, `select_millivolts`, `select_amps`, `select_milliamps`, `select_ohms`, `select_ac`, `select_dc`, `select_hertz` |
| Range | `select_auto_range`, `set_range` |
| Mode | `remote`, `local`, `is_remote` |
| Reading | `read`, `read_many`, `measure` |

`check_errors` is a documented no-op: the meter has no error queue, and a
driver that pretended otherwise would be inventing a clean bill of health.
`_post_open` enters remote mode and does nothing else — in particular it does
not press Operate, which toggles.

Design points added by #115:

- **The link is read as a stream** (DMM-FR-027). `_receive` calls
  `Transport.read_available()` with the transport's timeout fixed at
  `READ_POLL` and loops to its own deadline. It never varies that timeout per
  read, because pyserial reconfigures the port on every change and on Windows
  loses bytes in flight (ETB-SWE3-002 LL-07). Before #115, `_drain` used
  `read_raw()`, which on a serial port only ever times out.
- **Every deadline is on `_clock`**: `time.monotonic` on a port, and a
  simulated meter's virtual clock when talking to one, so the 20 s allowed for
  a 10 s gate costs a test nothing.
- **Selections are confirmed from the readings** (DMM-FR-029). Each `select_*`
  presses its key, then `_await`s a reading whose measurement type, coupling or
  Hz flag shows the change, within `CONFIRM_TIMEOUT` (more for frequency). The
  failure names the function and range the readings show. AC/DC on resistance
  is refused before any key is sent. With remote mode declined there are no
  readings to confirm by, and the key is pressed unconfirmed.
- **Ranges** (DMM-FR-030). `set_range` moves one step per pass - Up or Down
  towards the target, or Auto/Man to lock the present range - and confirms
  each, the passes bounded by the number of ranges. `select_auto_range` presses
  nothing when the meter is already auto-ranging; it used to toggle.
- **`measure` is fresh** (DMM-FR-031): `_discard_input` empties the transport,
  the operating system's buffer and the assembler, one complete frame is
  discarded, and the next returned.
- **Waits allow for the gate** (DMM-FR-032). `_patience` is the settling time,
  plus two gate times when the last reading was a frequency one; the frequency
  paths name the gate they are moving to, since the last reading describes the
  gate being left.
- **Echoes** are matched only among the bytes left once frames are extracted,
  and the echo buffer is cleared before each key is sent, since nothing
  received before the write can be its echo.

Design points added by #181, from the meter on the bench (2026-10-28):

- **Blank frames while ranging** (DMM-FR-035). Selecting ohms on an open
  input, the meter stepped through its six ranges with a blank display - a
  decimal point and no digit - for 2.8 s, then showed 0FL (`fc 8e 1c`).
  `Reading.blank` names such a frame; `measure` reads on past blank frames for
  up to `RANGING_TIME` (6 s) and returns a display still blank by then as it
  is. A single frame read too early was why open-circuit ohms looked like no
  overrange in QS-09.
- **Frequency with no signal** (DMM-FR-036). With an open input the meter
  echoed the Hz key and then sent no frame for 30 s, though its display kept
  measuring; it ignored every key sent over the link, Hz and remote included,
  until V was pressed on its front panel. `select_hertz` treats an echo
  followed by no frame, or only the one in flight as the key went, as that
  state; more frames showing another function are a refused key. It sets
  `_silent_in_hertz` and raises `_stalled_in_hertz()`, which says how to
  recover. While it is set, `_check_stalled` - at the start of `read`,
  `current_state` and each key (`_send_character`, which every `_await`
  follows) - listens for `STALL_CHECK` (2.5 s: two 1 s gates and a margin, in
  case the state was entered with a signal whose first reading came late,
  which is not known to happen and is unverified on hardware) and raises the
  same; `_take_frames`, the one place frames are decoded, clears it on the
  first frame. An unechoed key also names Hz as a possible cause, for a
  meter left in it before the driver connected.
- **No reading is not the last reading.** `_await` reports "no reading
  arrived" when none did. It used to report the reading from before the key as
  if it were the meter's state, which is how QS-09's "readings show ac_volts"
  hid a meter that had in fact switched to Hz.

`read` logs each measurement with `log_reading`: its measurement as the quantity, value, unit, AC, display text and over range; a reading with no value (over range) is not logged as a number (DMM-FR-034).

#### DMM-DD-SIM — `simulator.py`

A behavioural model rather than canned frames: front-panel state, key handling,
and frame encoding built from the same segment table the decoder reads, so the
two cannot disagree. It reproduces the two states in which a real meter is
silent — local mode, and Operate off — because both look like a dead link from
the far end and neither is a fault.

Since #115 it also draws the display at each range's resolution from
`RANGES`, auto-ranges after a change of function (`range_index=None`, the
default), shows OFL beyond a range, refuses Hz on DC and AC/DC on resistance,
and keeps a schedule on a virtual clock: a reading every 0.4 s, or once per
gate measuring frequency, restarted by a key that changes what is measured.
`poll_within(timeout)` delivers only what is due in time (CORE-FR-062), so a
driver wait shorter than the meter's fails here. Fault injection:
`drop_keys`, `ignore_keys`, `garbage`.

Since #181, frequency with a value of 0 - no signal - is `stalled`: no frames,
and every key over the link ignored, echo included, as the bench meter did.
`press_front_panel(key)` is the operator's key, which works regardless.
`ranging_frames` (0 by default) blank frames follow each change of function
while auto-ranging.

#### DMM-DD-CLI — `cli.py`

`benchtools dmm`. Reports `held` beside every value, and `--reject-held` turns
a frozen display into a non-zero exit. No `on` sub-command exists, because
Operate toggles.

#### PSU-DD-PSU — `psu.py`

`Gpd3303D`, and the two records it returns.

| Group | Members |
|---|---|
| Lifecycle | `connect`, `_normalise_resource`, `_post_open`, `_read_identity`, `reset` |
| Setting | `set_voltage`, `set_current_limit`, `configure_channel`, `_check_tracking` |
| Reading | `voltage_setpoint`, `current_limit`, `measure_voltage`, `measure_current`, `measure_power`, `read_channel`, `read_all`, `channel_mode` |
| Status | `status`, `read_event_queue`, `output`, `tracking` |
| Switching | `output_on`, `output_off`, `set_output`, `is_output_on`, `all_outputs_on`, `all_outputs_off` |

Design points:

- **`ChannelReading` carries the mode with the numbers.** A voltage reading
  alone cannot say whether the supply was holding the voltage it was asked for
  or holding a current limit instead, and those are different experiments.
  `regulated` answers the question a test usually means by "is it on": energised,
  in constant voltage, and at its setpoint.
- **Per-channel output is emulated** (AD-19). `_parked` maps a channel to the
  setpoint it was switched off at, and membership of that map *is* what parked
  means - deriving it from the supply's global switch as well would be two facts
  that can disagree. `output_off` programs the channel to zero and opens the
  real switch only when every channel is parked; `set_voltage` on a parked
  channel updates the parked value rather than the live one, so setting a
  voltage can never energise a rail as a side effect.
- **`_check_tracking` refuses what the supply would discard** (AD-21,
  PSU-FR-006). In series and parallel tracking the supply drives CH2 from CH1
  and silently discards anything sent to CH2, so `set_voltage`,
  `set_current_limit`, `output_on` and `output_off` raise for that channel,
  naming the mode. The mode is read at the moment of the write, not cached: it
  is a front-panel switch and can move between two commands. `all_outputs_on`,
  `all_outputs_off` and `reset` deliberately do not call it - they act on the
  supply's real switch and on CH1, and a safe state must be reachable in every
  mode. An undecodable mode warns and allows, so that one unconfirmed status
  bit cannot disable setting altogether.
- **The current limit is never parked.** It is the protection for whatever is
  connected, and it applies whether the channel is on or off. `reset` leaves the
  limits alone for the same reason: a reset that silently raised them would be
  the opposite of safe.
- **`configure_channel` sets the limit before the voltage**, so a channel coming
  up at a new voltage is never even briefly protected by the previous test's
  limit.
- **Commands are paced** on a real link (`_pace`, `DEFAULT_COMMAND_INTERVAL`).
  The supply has a small input buffer and no flow control; a command it drops is
  silent, and the next query answers perfectly well while the rail is not where
  the test believes it is. A simulated or loopback link is not paced - there is
  no buffer to overrun, and 50 ms a command would cost the suite minutes.
- **`_post_open` changes nothing.** Connecting to a supply that is powering a
  board must not disturb the board, so it identifies the supply, reads its
  status, and stops.
- **Error checking is off by default.** At 9600 baud a poll after every command
  doubles the time of a sweep, and the range checking that matters is done in
  the driver. `read_event_queue` uses `ERR?` and carries its text verbatim.
- **The protocol is the instrument's, not the manual's** (ETB-IF-001). Replies
  are read to CR; `status()` accepts the spaced V1.09 form and the manual's
  compact form, reads the two-line legend the V1.09 sends, takes the output
  from bit 6 and the tracking pair bit 2 first; `in_current_limit` requires
  the channel to be on; `regulated` allows 1.5 read-back steps. The component
  view, the decisions and the lessons behind them are in ETB-SWE3-002.

`measure_voltage` and `measure_current` log each value with `log_reading`, with its channel; `read_channel` measures through them, so its readings are logged too (PSU-FR-044).

#### PSU-DD-SIM — `simulator.py`

A supply *with a load on it*, which is what makes it worth having: a channel
whose load draws more than its limit falls into CC and its voltage drops, so a
driver that ignores the mode fails a test here rather than on the rig.

`SimulatedChannel.output()` is the whole of regulation in two branches - a
voltage source until the current it would have to deliver exceeds the limit,
then a current source at that limit with the voltage left to the load.

It is not built on CORE-DD-SIM: that class splits messages on `;` and on a
space, which is SCPI's grammar and not this supply's - `VSET1:3.300` is one
command, not a header and a sub-system. It models the single output switch, and
it **rejects** an out-of-range setting exactly as the hardware does - setpoint
unchanged, `Data out of range.` for `ERR?` - which is the behaviour PSU-FR-002
exists to protect a test from. An unrecognised command is
met with silence, as the hardware meets it, so a driver that misspells one sees
a timeout in a test rather than only on the bench.

Its replies are copied from captures of a real supply (ETB-IF-001 Annex A): CR
terminator, read-back formats, the `STATUS?` legend, and the supply's own error
texts. It does not reproduce the 0.1 V shortfall `VOUT` shows on the bench, or
reply timing.

#### PSU-DD-CLI — `cli.py`

Sub-commands `info`, `read`, `set`, `on`, `off`, `status`, emitting JSON
(AD-15). Two deliberate choices, both about not damaging what is connected:
`set` programs a channel and does **not** energise it (`--on` does that,
explicitly), and `off` with a channel number reports in its output that the
channel is parked at zero volts rather than disconnected. `read` adds a
`warning` key when a channel it read is in current limit.

---

### 5.8 PICO — `benchtools.instruments.pico2_test_board` and `firmware/pico2_test_board`

A Raspberry Pi Pico 2 reads a Sensirion SHT30-DIS on a DollaTek SHT30-D module
over I2C and reports the temperature, with its name, copyright, version and
commit, over USB CDC. It also drives three indicator LEDs, set by `wr` and read
back by `rd` (#328), and is a frequency generator, its settings written by the
same `wr`, read by `rd` and run by `routine` (#202). One element across two languages, like BLE: `include/protocol.h` is
the interface both halves are built from.

The board is the **PICO2 Test Board** since #330 (2026-11-13); it was the Pico 2
SHT30 Temperature Sensor before, and the version was reset to `V1.00.0000` with
the new name. Its use is described in the PICO2 Test Board User Manual
(ETB-PICO-002).

#### PICO-DD-PROTOCOL — `firmware/pico2_test_board/include/protocol.h`

The single definition of the host link. Two X-macro tables: `PROTO_COMMAND_TABLE`
(`name, min_args, max_args, help`) generates the firmware's dispatch table and
handler prototypes; `PROTO_ERROR_TABLE` (`symbol, code, text`) generates
`proto_error_t` and the error texts. `PROTO_VERSION` is `2.2` (2.0, #131: `rd`
replaces `ver` and `temp`, and `reset` is renamed `ecureset`; 2.1, #328: the
`wr` command and the three LED options of `rd`; 2.2, #202: `routine`, and `wr`
and `rd` of the frequency generator's settings); the firmware
does not report it, and the host checks it only against the header. Limits:
`PROTO_MAX_LINE` 64 (command, terminator included), `PROTO_MAX_REPLY` 192,
`PROTO_MAX_TOKENS` 4.

| Command | Reply |
|---|---|
| `rd name` | `ACK rd name = PICO2 Test Board` |
| `rd copyright` | `ACK rd copyright = (c) 2026 Dermot Murphy` |
| `rd version` | `ACK rd version = V1.00.0000` |
| `rd sha` | `ACK rd sha = <7 hex digits, or unknown>` |
| `rd temperature` | `ACK rd temperature = <°C, 2 dp>`, or `ACK rd temperature = Error` when no reading could be made |
| `rd led-red`, `rd led-yellow`, `rd led-green` | `ACK rd <option> = on` or `ACK rd <option> = off` |
| `rd <other>` | `NAK rd <other> = Error` |
| `rd`, `rd name 1`, `rd a b c` | `err 2 wrong number of arguments`: only a generator setting takes a channel |
| `rd <setting> [<ch>]` | `ACK rd <setting> <ch> = <value>` (PICO-DD-FGEN) |
| `wr led-red on`, `wr led-red off` (and `led-yellow`, `led-green`) | `ACK wr <option> = on` or `ACK wr <option> = off`, the state read back after the write |
| `wr led-red <v>`, a value other than `on` or `off` | `NAK wr led-red = Error`; nothing changes |
| `wr <setting> [<ch>] <value>` | `ACK wr <setting> <ch> = <value>`, or `NAK wr <setting> <ch> = Error` (PICO-DD-FGEN) |
| `wr <other> ...`, an option that is neither an LED nor a generator setting | `NAK wr <other> = Error`, for example `NAK wr led-blue = Error` |
| `wr`, `wr a`, `wr a b c d`, `wr led-red 2 on` | `err 2 wrong number of arguments`: an LED takes no channel |
| `routine freq start [<ch>]`, `routine freq abort [<ch>]`, `routine freq results [<ch>]`, `routine all abort` | `ACK routine ... = <status>` or `NAK ...`, as `protocol.h` states (PICO-DD-FGEN) |
| `status` | `ok status=0x<hhhh>` |
| `sreset` | `ok` |
| `ecureset`, `bootsel` | `ok` (the reboot follows the reply) |
| `help` | one `# <name> - <help>` line per command, then `ok` |
| `ver`, `temp`, `reset` | `err 1 unknown command` since 2.0 |

An `rd`, `wr` or `routine` reply is a whole line with no `ok` in front, in the
`ACK`/`NAK` form the other bench devices use; everything after `= ` is the
value, spaces included. The command table gives `rd` one or two arguments, `wr`
two or three and `routine` two or three. `help` lists `help`, `rd`, `wr`,
`routine`, `status`, `sreset`, `ecureset` and `bootsel`, one line each, then
`ok`: nine lines.

| Code | Symbol | Meaning |
|---|---|---|
| 1 | `PROTO_ERROR_UNKNOWN` | unknown command |
| 2 | `PROTO_ERROR_ARGS` | wrong number of arguments |
| 3 | `PROTO_ERROR_TOO_LONG` | line too long |
| 4 | `PROTO_ERROR_NO_SENSOR` | the sensor did not acknowledge |
| 5 | `PROTO_ERROR_CRC` | the sensor checksum did not match |
| 6 | `PROTO_ERROR_BUS` | I2C bus timeout |

#### PICO-DD-VERSION — `firmware/pico2_test_board/include/firmware_version.h`, `src/firmware_version.c`

`FIRMWARE_NAME` (`PICO2 Test Board` since #330; `Pico 2 SHT30 Temperature
Sensor` before), `FIRMWARE_COPYRIGHT` (`(c) 2026 Dermot Murphy`) and
`FIRMWARE_VERSION` (`V1.00.0000` since #330, which renamed the board and reset
the version; before it, `V1.02.0000` was #202, which added the frequency
generator's commands, `V1.01.0000` was #328, which added the `wr` command, and
the baseline was `V1.00.0000`) are edited here
and nowhere else, each as a single quoted string so that
`SWE4-UT-PICOFWPROTO` can read it as text. The version is
`V<major>.<minor, 2 digits>.<patch, 4 digits>`, semantic, and bumped with every
change to the firmware or its host driver (PICO-FR-002). `FIRMWARE_GIT_SHA` is
injected by CMake (PICO-DD-BUILD); a build that does not inject it gets
`unknown`. The strings are defined once, in `firmware_version.c`, as
`firmware_g_name`, `firmware_g_copyright`, `firmware_g_version` and
`firmware_g_sha`. The build date and `FIRMWARE_TITLE` are gone (#131).

#### PICO-DD-BOARD — `firmware/pico2_test_board/include/board_config.h`

Wiring constants, each overridable with `-D`: `BOARD_I2C_INSTANCE` 0,
`BOARD_I2C_SDA_PIN` 4, `BOARD_I2C_SCL_PIN` 5, `BOARD_I2C_BAUD_HZ` 100000,
`BOARD_I2C_TIMEOUT_US` 10000 (ten times a six-byte transfer at 100 kHz),
`BOARD_SHT30_ADDRESS` 0x44. The indicator LEDs (#328, PICO-FR-011), each lit by
driving its pin high: `BOARD_LED_RED_PIN` 18 (pin 24), `BOARD_LED_YELLOW_PIN` 19
(pin 25) and `BOARD_LED_GREEN_PIN` 20 (pin 26).

The frequency generator (#202): `BOARD_SYS_CLOCK_HZ` 150 MHz,
`BOARD_DAC_PIO_DIVIDER` 24, `BOARD_DAC_BCK_PIN` 7 (pin 10; the word select,
WSEL, is the next GPIO up, GP8, pin 11, because PIO side-set drives consecutive
pins), `BOARD_DAC_DATA_PIN` 6 (pin 9) and `BOARD_FGEN_GPIO_PIN` 15 (pin 20,
channel 3). The DAC board is an Adafruit UDA1334A. Its DIN, BCLK and WSEL on
GP6, GP7 and GP8 are the bench wiring as the owner rewired it on 2026-11-13;
they were GP9, GP10 and GP11 on 2026-11-12, and DIN was GP12 before that. Its
VIN on VBUS (5 V, pin 40; the board has its own 3.3 V regulator) and its `MUTE`
not connected are the bench wiring as the owner stated it on 2026-11-12; VIN
was 3V3(OUT) and `MUTE` GP13 before. `BOARD_DAC_MUTE_PIN` is therefore
deliberately left undefined: no pin is driven for `MUTE`, and a board that
wires it builds with `-DBOARD_DAC_MUTE_PIN=13U`. The board pulls `PLL`, `SF0`
and `SF1` low (audio mode, I2S format) and its `SCLK` is low, which selects the
16 to 50 kHz sample-rate range. Channel 3 on GP15 is as #202 designed it; it was
not part of the owner's statement.

#### PICO-DD-HAL — `firmware/pico2_test_board/include/hal.h`, `src/hal_pico.c`

The only seam between portable code and the board (PICO-NFR-001): I2C write
and read with STOP, returning `HAL_STATUS_OK`, `HAL_STATUS_ERR_NACK` or `HAL_STATUS_ERR_TIMEOUT`;
millisecond delay; line output (the HAL appends LF); uptime;
reboot; reboot to bootloader; and the indicator LEDs (#328): `hal_led_set(led, on)`
lights or extinguishes one, and `hal_led_get(led)` says whether it is lit, for a
`hal_led_t` of `HAL_LED_RED`, `HAL_LED_YELLOW` or `HAL_LED_GREEN`; an
out-of-range LED is ignored by the one and reads as off from the other.
`hal_init` makes the three LED pins outputs, driven low (off), before it brings
up I2C, so the LEDs are off from boot and again after `ecureset` (PICO-FR-011).
`hal_led_get` reads the pin's output latch (`gpio_get_out_level`), so `rd` and
`wr` report what the pin is driven to rather than a remembered value
(PICO-FR-009). For the frequency generator (#202): `hal_critical_enter` and
`hal_critical_exit` keep the audio-stream interrupt out; `hal_dac_start(render)`
starts the I2S stream, which runs from then on; `hal_dac_mute(mute)` drives the
DAC's `MUTE` input; and `hal_pwm_start` and `hal_pwm_stop` run channel 3.
`hal_dac_mute` drives a pin only in a build that defines `BOARD_DAC_MUTE_PIN`,
when `hal_init` also makes that pin an output, high (muted); otherwise, as on
the bench, it does nothing and the DAC is never muted (PICO-DD-BOARD).
`hal_pico.c` implements it on the Pico SDK -
`i2c_write_timeout_us`/`i2c_read_timeout_us` (a short count or
`PICO_ERROR_GENERIC` is a NACK, `PICO_ERROR_TIMEOUT` a timeout),
`stdio_puts_raw` for output (no CRLF translation), `watchdog_reboot` and
`reset_usb_boot`. The board unique ID went with #379: nothing read it
(MISRA C:2012 Rule 8.7). Both reboots flush stdio and wait 50 ms
first so the `ok` reaches the host. It is the only file that includes SDK
headers, and it holds the two MISRA deviations (Rule 21.6 for the SDK's own
output routine, Dir 4.6 for SDK prototypes).

#### PICO-DD-SHT30 — `firmware/pico2_test_board/src/sht30.c`

* `sht30_crc8`: bitwise CRC-8, polynomial 0x31, initial 0xFF, no reflection, no
  final XOR; check value CRC(0xBE 0xEF) = 0x92 (datasheet).
* Conversion: `T_mC = round(175000 · S / 65535) − 45000`,
  `RH_m% = round(100000 · S / 65535)`, in 64-bit intermediate arithmetic
  because 175000 · 65535 exceeds 32 bits. Results fit `int32_t` exactly.
* `sht30_decode`: checks both CRCs before writing anything to the caller's
  reading (PICO-FR-026).
* `sht30_measure`: write `0x2400` (single shot, high repeatability, no clock
  stretching), `hal_delay_ms(16)` (datasheet max 15 ms), read six bytes, decode.
* `sht30_read_status`: write `0xF32D`, read three bytes, CRC-check.
* `sht30_soft_reset`: write `0x30A2`, wait 2 ms (datasheet max 1.5 ms) only if
  it was acknowledged.

HAL errors map to `SHT30_STATUS_ERR_NACK` / `SHT30_STATUS_ERR_TIMEOUT`; a NULL
pointer is `SHT30_STATUS_ERR_PARAM`. Status-register bits are `SHT30_STATREG_*`.

#### PICO-DD-TEXT — `firmware/pico2_test_board/src/text.c`

A bounded line builder in place of `snprintf` (MISRA Rules 21.6, 17.1).
`text_t` holds the caller's buffer, its capacity, the length and an `overflow`
flag; every append is bounded and sets the flag rather than writing past the
end. Formats: string, unsigned decimal and fixed-width upper-case hex (16
bit). The token, milli-unit and 8-bit hex formats went with #379: nothing in
the firmware used them (MISRA C:2012 Rule 8.7). `text_centi` (#131,
PICO-FR-027) writes milli-units to two places:
it rounds the magnitude half away from zero (`(|m| + 5) / 10`, in unsigned
arithmetic, which holds for `INT32_MIN`), then adds the sign only if the
rounded value is not zero, so that −0.004 is `0.00` and never `-0.00`.

#### PICO-DD-PARSER — `firmware/pico2_test_board/src/cmd_parser.c`

*Line assembly* (`cmd_line_push`): CR ignored; LF completes the line; a line
that reaches `PROTO_MAX_LINE − 1` characters switches to discarding until the
next LF, which then returns `CMD_LINE_RESULT_OVERFLOW` so that no part of it runs
(PICO-FR-004).

*Dispatch* (`cmd_execute`, split into `cmd_lookup`, `cmd_run` and
`cmd_finish` to stay within the 60-line function limit, with a single return
each): tokenise in place on space and tab, counting tokens
past `PROTO_MAX_TOKENS` without storing them so an over-long command fails its
argument check rather than being truncated; look the first token up
(case-sensitive); check the argument count; run the handler, which writes its
whole reply line - `ok …`, or for `rd`, `wr` and `routine`, `ACK …` or `NAK …` - into an empty
buffer. A handler returning an error sends `err <code> <text>` instead, and
whatever it wrote is discarded. A reply that overflowed is replaced by `err 3`,
never sent truncated. `ecureset` and `bootsel` set a pending action that runs
only *after* the reply has been written (PICO-FR-030). Sensor status maps, for
`status` and `sreset`: CRC → 5, timeout → 6, NACK/parameter → 4.

*`rd`* (`cmd_rd`, #131): the single option is matched exactly against
`cmd_rd_fields` - `name`, `copyright`, `version`, `sha`, each bound to its
`firmware_g_*` string - and answered `ACK rd <option> = <value>` without
touching the sensor (PICO-FR-005, -006). `temperature` is not in that table,
because it is measured: `cmd_rd_temperature` calls `sht30_measure` and writes
`text_centi` of the milli-degrees, or `Error` on any sensor failure, still as an
`ACK` - the command was understood, and it is the reading that failed
(PICO-FR-027). Any other option is answered `NAK rd <option> = Error`, the option
echoed as received (PICO-FR-007). `rd` always returns `PROTO_ERROR_NONE`; an
option count other than one is refused by the generic argument check with
`err 2`. *(Revised by #328:)* an option not in `cmd_rd_fields` is then looked
up in `cmd_leds` (below) and answered with `cmd_led_state`, also without
touching the sensor (PICO-FR-009). *(Revised by #202:)* `rd` takes one or two
tokens. `cmd_rd` first asks `cmd_fgen_is_setting` whether the option is a
generator setting, and if it is passes the command to `cmd_fgen_rd`, which takes
an optional channel. Any other option must stand alone; a second token is
refused with `err 2`, and the option is answered by `cmd_rd_plain` as above.

*LEDs* (#328): `cmd_leds` binds each option - `led-red`, `led-yellow`,
`led-green` - to its `hal_led_t`. `cmd_led_lookup` finds an option in it,
matched exactly, or returns NULL. `cmd_led_state` gives `on` or `off` from
`hal_led_get`, the pin's output latch, so a reply says what the pin is doing and
not what was asked.

*`wr`* (`cmd_wr`, #328, PICO-FR-008; revised by #202): takes two or three
tokens, one `wr` for the LEDs and the generator's settings. `cmd_wr` looks the
option up as an LED first. An LED takes no channel: anything other than exactly
an option and a value is refused with `err 2`, so `wr led-red 2 on` is `err 2`.
For an LED, `cmd_wr_led` checks that the value is exactly `on` or `off`, case
included; if it is, `hal_led_set` is called and the reply is
`ACK wr <option> = ` followed by `cmd_led_state` read back after the write.
Otherwise the reply is `NAK wr <option> = Error`, the option echoed as received,
and `hal_led_set` is not called, so nothing changes. Any option that is not an
LED goes to the generator's `cmd_fgen_wr` (PICO-DD-FGEN), which NAKs one it does
not know: `wr led-blue on` answers `NAK wr led-blue = Error`. `routine` is passed
to `cmd_fgen_routine`. `rd` of a plain option and `wr` of an LED return
`PROTO_ERROR_ARGS` for a wrong count and `PROTO_ERROR_NONE` otherwise.
`cmd_value_begin` writes the `<ACK|NAK> <rd|wr> <option> = ` prefix that every
`rd` and `wr` reply shares; `cmd_rd_begin` is a wrapper on it for `rd`.

#### PICO-DD-FGEN — `firmware/pico2_test_board/src/fgen.c`, `cmd_fgen.c`, `hal_pico.c`

The frequency generator (PICO-FR-080 … -089). `fgen.c` is portable and holds the
settings, the routine state and the synthesis. `cmd_fgen.c` turns `wr`, `rd`
and `routine` into calls on it. The values are integers: millihertz, thousandths
of a percent and thousandths.

- **Sample rate.** The PIO state machine runs at 150 MHz / 24, two cycles per
  bit, 64 bits per frame: a 3.125 MHz bit clock and 48 828.125 Hz, so 0.45 fs
  is 21 972.66 Hz. An integer divider avoids fractional jitter into the DAC's
  PLL, which regenerates its clock from WS (audio mode). The board holds `SCLK`
  low, which selects the 16 to 50 kHz range. The first design ran at
  97 656.25 Hz (divider 12), outside that range, and the outputs were silent
  (2026-11-13).
- **DDS.** Each DAC channel has a 32-bit phase accumulator and reads a
  4096-entry table with linear interpolation. The step is about 11 µHz.
- **Tables.** `sine` and `sine2` use the sine table. The others are built at
  start by summing harmonics up to 0.45 fs, at most 256, because the DAC's
  filter is flat to 0.45 fs and a harmonic above it aliases. The sum is
  normalised to full scale, so overshoot cannot clip.
- **Stream.** PIO shifts 32-bit words, MSB first, entered at the instruction
  that drops WS, so the left word goes first. Two chained DMA channels play two
  256-frame buffers; the interrupt refills the one just finished with
  `fgen_render`. Rendering is integer only. The stream never stops, so the DAC
  stays locked; an idle channel is mid-scale.
- **Concurrency.** The interrupt reads a channel only while it is `Running`. The
  main loop writes a channel's fields only inside `hal_critical_enter()` or
  while it is not running, and a `wr` touches only the stored settings.
- **Finite runs.** The cycle count is decremented at each phase wrap, and the
  channel ends at the wrap. `Complete` is set when the last sample is rendered,
  up to two buffers (5.2 ms) plus the DAC's filter delay before it leaves the
  output.
- **Mute.** The DAC is unmuted, with a 50 ms settle, before the first start and
  muted by `fgen_poll` 50 ms after the last channel stops, so the buffers and
  filter drain first. *(Revised by #202, on merging #328:)* these calls go
  through `hal_dac_mute`, which drives a pin only when `BOARD_DAC_MUTE_PIN` is
  defined. On the bench `MUTE` is not connected (2026-11-12), so the DAC is never
  muted: a channel that is not running renders mid-scale silence
  (`fgen_silence`), and nothing holds the DAC silent at power-up before the
  firmware runs.
- **Channel 3.** A PWM slice: `fgen_pwm_config` picks the divider and wrap. In a
  finite run the interrupt at the end of cycle N-1 writes compare level 0, which
  latches at the wrap ending cycle N, so no extra pulse appears; the interrupt
  at that wrap releases the pin low.

#### PICO-DD-MAIN — `firmware/pico2_test_board/src/main.c`

`stdio_init_all`, `hal_init`, soft-reset the sensor (a failure is ignored so
that `rd name` still answers, PICO-FR-005), then for ever: `getchar_timeout_us(1000)`,
accept 0–0x7F, push into the line, execute on READY, report on OVERFLOW.

#### PICO-DD-BUILD — `firmware/pico2_test_board/CMakeLists.txt`, `pico_sdk_import.cmake`

`PICO_BOARD=pico2`, `PICO_PLATFORM=rp2350-arm-s`, C11 (the SDK requires
`static_assert`; MISRA C:2012 Amendment 3 covers C11). The firmware's own
sources, and only those, compile with `-Wall -Wextra -Wconversion -Wshadow
-Wstrict-prototypes -Werror`. Links `pico_stdlib`, `pico_unique_id`,
`pico_bootrom`, `hardware_i2c`, `hardware_watchdog`; stdio on USB, not UART;
`pico_add_extra_outputs` produces the `.uf2`. The SDK is found from
`PICO_SDK_PATH`, or fetched at tag 2.1.1 with `-DPICO_SDK_FETCH_FROM_GIT=ON`.
The program name is `PICO2 Test Board`.

The commit SHA (#131, PICO-FR-002): at configure time
`git rev-parse --short=7 HEAD` is run in the source directory and passed as
`FIRMWARE_GIT_SHA`; without git, or outside a checkout, the value is `unknown`.
So that a new commit re-configures the build, the files that hold HEAD are added
to `CMAKE_CONFIGURE_DEPENDS`: `HEAD` and `logs/HEAD`, and, when a branch is
checked out, its ref and `packed-refs`. Each is resolved with
`git rev-parse --git-path`, which finds it in a worktree too (where `.git` is a
file), and a file that does not exist is skipped. The SHA is printed as a
configure-time status message.

#### PICO-DD-TEST — `firmware/pico2_test_board/test/`

Host build (CMake + Unity v2.6.0 + CTest) of `cmd_parser.c`, `cmd_fgen.c`,
`fgen.c`, `sht30.c`, `text.c` and `firmware_version.c`, unchanged, against
`support/fake_hal.c`.
The fake records every I2C write, answers reads from a queue (an empty queue is
a NACK - an absent sensor), accumulates delays, captures output lines, and
records how many lines had been sent when a reboot was requested. It also
models the three LEDs, all off after `fake_hal_reset`: `fake_hal_led(led)` says
whether one is lit, and `fake_hal_led_writes()` counts `hal_led_set` calls, so a
test can show that a refused `wr` wrote nothing (#328). Built with the
target's warning set as errors plus `-fsanitize=address,undefined`.
`FIRMWARE_GIT_SHA` is fixed at `0123abc`, so that the tests exercise the
injected path.

#### PICO-DD-CONST — `benchtools/instruments/pico2_test_board/constants.py`

The command and error tables, `NAME`, `COPYRIGHT`, protocol version (`2.2`),
sensor, default address, status bits and datasheet accuracy, mirrored from the
firmware headers and checked against them by `SWE4-UT-PICOFWPROTO`.
`RD_OPTIONS` lists the `rd` options - the five values, the three LEDs and the
generator settings - and `RD_ERROR` is `Error`. For the LEDs (#328): `LEDS` is
`red`, `yellow`, `green`; `LED_OPTIONS` is `led-red`, `led-yellow`, `led-green`;
`LED_ON`, `LED_OFF` and `LED_STATES` are `on` and `off`; `led_option(colour)`
gives the option for a colour and raises `ValueError` for any other. For the
generator (#202): `FGEN_SETTINGS` is `freq`, `freq2`, `wave`, `duty`, `amp`,
`ratio` and `cycles`, `FGEN_CHANNELS` 1, 2 and 3, `FGEN_DEFAULT_CHANNEL` 1 and
`FGEN_GPIO_CHANNEL` 3. `WR_OPTIONS`, the `wr` options, is `LED_OPTIONS` followed
by `FGEN_SETTINGS`. `COMMANDS` gives `rd` one or two arguments, `wr` two or
three and `routine` two or three.
`raw_to_celsius` and `raw_to_percent` repeat the firmware's integer arithmetic
exactly, and `milli_to_centi_text` repeats `text_centi`; the simulator uses all
three, so that its readings are ones the firmware could produce.

#### PICO-DD-DRIVER — `benchtools/instruments/pico2_test_board/thermometer.py`

`Pico2TestBoard` (`PicoSht30` before #330; the old name, and
`SimulatedPicoSht30` for the simulator, are kept as aliases in the package
`__init__`) is registered as the bench drivers `pico2-test-board` and `pico2`,
and under the names before #330, `pico-sht30` and `thermometer`. It
subclasses CORE-DD-SCPI for its transport and lifecycle and
replaces the SCPI parts: `_post_open` reads the identity (not `*CLS`) and
refuses a device whose `rd name` is not `NAME`; `_read_identity` builds the
identity from it (firmware `<version> (<sha>)`, no serial number);
`read_event_queue` is empty. Both command forms share `_send`, which writes a
line and reads lines skipping `#` lines.

* `execute()` is for the control commands: it returns the `key=value` fields of
  an `ok` reply, raises `SensorError(code, text)` for `err`, and
  `ProtocolError` for anything else.
* `rd(option, channel=None)` sends `rd <option>`, or `rd <option> <channel>`
  when a channel is given, refuses a reply for another option (or channel) with
  `ProtocolError`, raises `RdRefusedError` for `NAK` and `SensorError` for
  `err`, and returns the value of an `ACK` (PICO-FR-047). A generator setting
  read with no channel is expected back for channel 1.
* `wr(setting, value, channel=None)` (#328, revised by #202) is one method for
  the LEDs and the generator. An LED option is sent as `wr <option> <value>`;
  a channel given with it raises `ValueError` before anything is sent. A
  generator setting is sent as `wr <setting> <channel> <value>`, channel 1 if
  none is given. Any other option is sent as given, for the firmware to NAK.
  It raises `WrRefusedError` for `NAK` and returns the value of the `ACK`: for
  an LED the state read back, for a setting the value stored (PICO-FR-049,
  -085). `rd`, `wr` and the `routine` methods share `_acknowledged`, which
  matches `^(ACK|NAK) (.+?) = (.*)$`, checks that the reply echoes the command,
  and takes the error to raise for `NAK`.
* `freq_start`, `start_freq`, `abort_freq`, `abort_all` and `freq_status` send
  `routine` (#202, PICO-FR-085); a `NAK` raises `CommandRefusedError`.
  `freq_status` with no channel reads one line for each channel and returns a
  list of `FreqStatus`.
* `led(colour)` is `rd led-<colour>` and returns True for `on`; `set_led(colour,
  lit)` (the argument was `on` before #330; YAML reads a bare `on` key as
  true, so a test sequence could not name it) is `wr led-<colour> on|off` and returns the state read back, raising
  `ProtocolError` if it is not the one written. Both raise `ValueError` for an
  unknown colour before anything is sent (`led_option`), and `_led_state`
  refuses a state that is neither `on` nor `off` with `ProtocolError`.
* `firmware_info()` is four `rd` reads - name, copyright, version, sha - cached
  until `refresh` or a reboot; `name`, `version` and `sha` are properties.
* `read()` is `rd temperature`: `Error` raises `NoReadingError`, and a value not
  matching `^-?\d+\.\d{2}$` raises `ProtocolError`. The raw-word cross-check
  and the humidity are gone (#131): the reply carries neither.
* `reset()` sends `ecureset` and forgets the cached identity.

`FirmwareInfo` (name, copyright, version, sha), `Reading` (temperature, text,
timestamp) and `SensorStatus` are frozen dataclasses with `as_dict()` for JSON
reports. `NoReadingError` and `CommandRefusedError` are `InstrumentError`s;
`RdRefusedError` and `WrRefusedError` are `CommandRefusedError`s, so a caller
can catch any refusal with the one class.
`connect()` takes a bare port name as a serial port.

`read` logs the temperature with `log_reading` in degC, with the firmware's text (PICO-FR-048).

#### PICO-DD-SIM — `benchtools/instruments/pico2_test_board/simulator.py`

`SimulatedPico2TestBoard` answers the firmware's command set with its exact reply
text, checking argument counts against `COMMANDS`. The ambient temperature is
quantised to a raw word, converted to milli-degrees with the firmware's integer
arithmetic and formatted with `milli_to_centi_text`, so the simulator is held
to the same arithmetic and rounding as the firmware. `rd` answers name,
copyright, `version` (default `V1.00.0000`) and `sha` (default `0c0ffee`), and
`NAK` for any other option. *(Revised by #328:)* `leds` maps each LED option to
whether it is lit, all off at construction and again on `ecureset` (as the
firmware's `hal_init` leaves them); `rd led-<colour>` answers its state and
`wr` answers `ACK wr <option> = on|off`, or `NAK wr <option> = Error` for an
unknown option or a value other than `on` or `off`, changing nothing.
*(Revised by #202:)* it also models the frequency generator - the same settings,
limits, statuses and restart rule (PICO-FR-086) - behind the same single `wr`:
an LED option is handled as above, and `wr` of an LED with a channel answers
`err 2`; a generator setting takes an optional channel; any other option
answers `NAK wr <option> = Error`. Faults: `sensor_present = False`, `corrupt_next`
(one reading) and `bus_timeout` each make `rd temperature` answer `Error`, and
`status` and `sreset` answer `err 4`, `err 5` and `err 6` respectively. It
counts measurements, reboots (`ecureset`) and bootloader requests. An optional
`on_bootloader` callable is invoked after `bootsel` has been answered;
PICO-DD-FLASH's simulated board uses it to present its bootloader drive.

#### PICO-DD-CLI — `benchtools/instruments/pico2_test_board/cli.py`

`benchtools pico2` (#330; the top-level command also accepts `pico2-test-board`
and the names before #330, `thermo`, `pico-sht30` and `sht30`) with sub-commands `info` (name, copyright, version, sha),
`rd <option>` (argparse `choices` from `RD_OPTIONS`, so an unknown option is
refused before anything is sent; the LED options included since #328),
`rd <option> [channel]` taking a channel for a generator setting since #202,
`wr <setting> [channel] value...` (#328, revised by #202: one command for the
LEDs and the generator, its `choices` from `WR_OPTIONS`. For an LED, exactly one
value, `on` or `off`, is required, and anything else is refused by argparse
before anything is sent; it prints `{"option", "value"}` with the value read
back, and exits 1 if that is not the value written. For a generator setting it
prints `{"setting", "channel", "value"}`), `routine freq|all start|abort|results
[channel]` (#202), `temp [--count N --interval S]`, `status`,
`sreset`, `ecureset`, `bootsel` and `flash`, emitting JSON (AD-15), `--json PATH`
to also write it to a file. Exit status 0 on success, 1 on a connection or
instrument error.

`flash <uf2> [--expect-version VX.YY.ZZZZ] [--drive D] [--any-image] [--no-verify]
[--bootloader-timeout S] [--port-timeout S]` is marked `standalone`: `main`
does not connect to the thermometer first, because the Pico may already be in
its bootloader with no port to open. Its handler builds a `PicoFlasher` - or,
for a `sim`/`mock` resource, a `SimulatedRp2350` and the flasher wired to it -
prints `FlashResult.as_dict()`, and exits 1 if any check failed. A
`FlashError` (or any `BenchToolsError`) is printed as `error: ...` on stderr and
exits 1 (PICO-FR-075).

#### PICO-DD-FLASH — `benchtools/instruments/pico2_test_board/flash.py`

Reflashing with no BOOTSEL press (PICO-FR-070 … -076). The RP2350 boot ROM's
UF2 drive was chosen over `picotool load -x`: it needs no extra tool on the
bench PC, and the boot ROM checks what it is given. The module has four parts.

- **`Uf2Image`** (frozen dataclass). `load()` reads the file and `parse()`
  checks it: a whole number of 512-byte blocks, each with the three magic
  numbers (`0x0A324655`, `0x9E5D5157`, `0x0AB16F30`) and a payload of at most
  476 bytes. It collects the family IDs of blocks that carry one, and the
  payload of every main-flash block. `for_rp2350` is true when every family is
  one an RP2350 accepts - `rp2350-arm-s`, `rp2350-arm-ns`, `rp2350-riscv`, and
  the `absolute` and `data` families an SDK 2.x build may place ahead of the
  image; `rp2040` is not among them. `is_thermometer` looks for the firmware name
  `PICO2 Test Board` (`NAME` in PICO-DD-CONST) followed by a NUL
  in the payload. `version` is the version string, matched as
  `V\d+\.\d{2}\.\d{4}` followed by a NUL, and `sha` the 7-character
  lower-case hexadecimal commit SHA followed by a NUL; each is empty unless
  exactly one distinct such string is present. *(Revised by #131: was the title
  `Pico2-SHT30-Thermometer` and an ISO 8601 build date, `built`.)*
- **Operating-system seams**, each a plain function. `candidate_roots()` lists
  the mount points to search: `C:\` to `Z:\` on Windows (A: and B: are skipped,
  since probing an empty floppy drive can stall), `/media/*/*`,
  `/run/media/*/*`, `/media/*` and `/mnt/*` on Linux, `/Volumes/*` on macOS;
  any other system raises `FlashError` asking for `--drive`.
  `find_bootloader_drives()` keeps the roots whose `INFO_UF2.TXT` has a
  `Board-ID: RP2350` line. `find_pico_ports()` lists serial ports with USB
  vendor ID 0x2E8A through pyserial. `touch_1200()` opens the port at 1200 baud
  and closes it. A `SerialException` or `OSError` from that open or close is
  returned as a note, not raised: on Windows the Pico reboots while pyserial is
  still configuring the port, which raises `PermissionError(13, 'A device
  attached to the system is not functioning.')` even though the reset worked.
  Whether it worked is decided by the bootloader drive appearing; if it does
  not, the wait for the drive times out. It returns `None` when the port opened
  and closed cleanly. `copy_image()` writes the file to the drive and `fsync`s it;
  an `OSError` is raised as `FlashError` only if the drive is still there.
- **`PicoFlasher`** takes every seam, plus a clock and a sleep, as constructor
  arguments, so tests and the simulated board replace any of them.
  `flash(path, expect_version, any_image, verify)` runs in order:
  1. Load and check the image; refuse a non-RP2350 image, and a
     non-thermometer image unless `any_image`.
  2. `_enter_bootloader`: if exactly one bootloader drive is present (or the one
     named by `drive`), use it - method `already-in-bootloader`. Otherwise
     open the port: if it answers, record its `firmware_info()` (`rd name`,
     `copyright`, `version`, `sha`) as `before`, send `bootsel` -
     method `bootsel`; if opening raises a `BenchToolsError`, note it and call
     the 1200-baud touch, adding any note it returns - method `1200-baud`.
     Then poll for the drive.
     With neither a drive nor a port, raise.
  3. Copy, then poll until the drive is no longer listed.
  4. Unless `verify` is off or the image is not the thermometer (each recorded
     as a note), `_verify`: take the port given, or poll for exactly one
     Raspberry Pi port; poll until the thermometer opens (connecting checks
     `rd name`, PICO-DD-DRIVER); read `firmware_info()` as `after`; record the
     checks, each `{expected, actual, ok}`: `name` against `NAME`; `version`
     against `expect_version` if given, otherwise against the image's
     `version` - or, if the image has no single version, a note that the
     version was not compared; and `sha` against the image's `sha` - or, if it
     has no single SHA, a note. *(Revised by #131: was `ver`, with checks
     `title`, `version` (only if expected) and `built`.)*

  Every poll goes through `_wait_for(condition, timeout, what)`, which checks
  every 0.25 s and raises `FlashError("timed out after N s waiting for <what>")`.
  The timeouts default to 15 s for the drive to appear, 15 s for it to go, and
  20 s for the port. More than one drive or port raises, naming them. A
  mismatch is not raised: it is in the `FlashResult`, whose `ok` is true only if
  every check passed and whose `as_dict()` is the JSON the command line prints.
- **`SimulatedRp2350`** is the board for `sim://` (PICO-FR-076). It holds a
  `SimulatedPico2TestBoard` whose `on_bootloader` makes a temporary directory
  appear as the drive, with an `INFO_UF2.TXT` naming `RP2350`; a 1200-baud
  touch does the same. Its `copy` writes the image with `copy_image`, removes
  the drive, leaves the bootloader, and sets the simulated firmware's version
  and SHA to the image's (keeping its own where the image has none, and the
  name `unknown` for a non-thermometer image), so verification by `rd` sees
  what a real board would report. While in the bootloader it has no serial port.
  `flasher(**kwargs)` returns a `PicoFlasher` wired to it; `close()` removes
  the temporary directory.

What this unit cannot do is reach a Pico whose firmware has crashed or does
not enumerate on USB: that still needs BOOTSEL or an SWD probe. The 1200-baud
reset relies on `PICO_STDIO_USB_ENABLE_RESET_VIA_BAUD_RATE`, which Pico SDK
2.1.1's `stdio_usb.h` turns on by default when the application does not use
TinyUSB directly, as this firmware does not; this was read from the SDK source
on 2026-10-03 and confirmed the same day on a real Pico 2 running this
firmware, on Windows, where `flash` reached the bootloader by each of its three
methods (PICO-OPEN-05, closed). Also on 2026-10-03, `flash` installed the `rd`
firmware of #131 (built from commit `5c80ae7`) by `bootsel` and its checks
`name`, `version` (`V1.00.0000`) and `sha` (`5c80ae7`) all passed. Drive
discovery on Linux and macOS has not been tried on hardware.

---

### 5.9 SER — `benchtools.instruments.serial_capture`

A host-side instrument that records the lines a device prints on a serial port
(#247). It writes nothing to the port. The command set is a thin layer over the
driver's methods, so a specification can call either, and both behave the
same.

#### SER-DD-CONST — `benchtools/instruments/serial_capture/constants.py`

The defaults (115200 baud, `8N1`, a 5000 ms window, 2 s timeout), the ranges
`WR BAUD` (50 to 4 000 000) and `WR WINDOW` (1 to 3 600 000 ms) accept, the
format parts (`DATA_BITS`, `PARITIES`, `STOP_BITS`), `MAX_LINES` (100 000),
the read poll (`READ_POLL`, 50 ms, set on the transport once, as in
S2LP-DD-SESSION) and the idle sleep. The words of the command set: the routine
name `CAPTURE`, the statuses `Not Started`, `Running`, `Aborted` and
`Complete` (#202), `ON`, `OFF`, `PATTERN_OFF`, the refusal reasons
`INVALID VALUE`, `OUT OF RANGE`, `BUSY` and `NOT FOUND`, `NACK Invalid
Command`, and the `LINE` prefix of the live output.

#### SER-DD-DRIVER — `benchtools/instruments/serial_capture/capture.py`, `errors.py`

`SerialCapture` subclasses `Instrument` (CORE-DD-INSTRUMENT). It is built from
a function `make_transport(baudrate, char_format)` rather than a transport, so
that `set_baudrate` and `set_format` can close the port and open it again with
the new settings; if the port refuses them, the old transport is rebuilt and
the error raised (SER-FR-004). Both are refused with `CaptureBusyError` while a
capture runs. `connect()` takes a bare port name as a serial port, builds one
`SimulatedSerialDevice` for `sim://` and hands the same one to every transport
it makes, and passes `baudrate`, `bytesize`, `parity` and `stopbits` to a
serial transport only. `parse_format` splits `8N1` into its parts.

The capture runs on a daemon thread:

* `start_capture(window_ms, pattern)` refuses a second capture, applies the
  settings it is given, discards the transport's input, calls the
  simulator's `restart()` when there is one, and starts the reader with a new
  `_Run`. It returns at once with the `Running` result, taken before the
  reader starts, so the reply says the capture started even if it has
  already ended.
* The reader (`_read_until_done`) reads what has arrived with
  `read_available` and `READ_POLL`, and `split_lines` cuts it into lines at
  CR, LF, CRLF or LFCR, keeping a part line and the byte that would complete
  a pair in the run's `_LineState`, escaping a byte that is not ASCII, and
  keeping a line that reaches `_MAX_LINE_BYTES` with no ending, the ending
  that follows it then being its own. A `TransportTimeoutError` is no
  data; a `TransportError` from the simulator's `MockTransport` (nothing
  pending) sleeps `IDLE_SLEEP`; any other error is raised. `_read_lines` returns the time the read returned with its lines, and that
  arrival time is both each line's `elapsed` and what is checked against the
  window, so a slow `on_line` cannot push lines out of it. It stops when the
  window has run out, or when lines arrive after it (`Complete`), when a line matches (`Complete`), or when the run's
  own `stop` event is set (`Aborted`). An exception ends the capture
  `Aborted` with its text in `error`, and is logged.
* Each `_Run` has its own `stop` event, set by `_stop_reader`, which then
  joins the reader (`_join_reader`, up to `_JOIN_TIMEOUT`). `start_capture`
  joins the last reader too and refuses with `CaptureBusyError` if it is
  still alive, so no reader outlives its capture into the next.
* `_record` keeps nothing once the run is no longer `Running`, and numbers each line, keeps it with its time from the start in a
  `deque` of `MAX_LINES`, searches the pattern in it, and for the first match
  keeps the line, its number and the first group, if the pattern has one. It
  logs the line with `log_event(..., "line", "LINE <n> = <text>", ...)` at
  DEBUG; while `WR LINES ON` it also puts that text on the run's `shown`
  queue (bounded to `MAX_LINES`; a line that does not fit is counted in
  `unshown`), or, with no `on_line`, logs it at INFO instead (SER-FR-007,
  SER-FR-008).
* A second thread per run (`_show_until_done`) takes the queue in order and
  hands each line to `on_line` through `_show`, so a slow `on_line` never
  holds up the reader. The reader sets the run's `read_done` when it
  finishes, after queuing its last line, and the thread ends when, after a
  timed-out `get`, `read_done` is set and the queue is empty - so a line
  queued just after the timeout is still shown; a stopped run's
  waiting lines are dropped and added to `unshown`. `_stop_reader` sets
  `stop` only on a run that is `Running`, and joins the show thread only
  then, so aborting an ended capture neither waits for nor drops its live
  lines. `_finish_live_output`, called by `close()` and `start_capture`,
  waits up to `_JOIN_TIMEOUT` for them - not at all when this thread holds
  `output_lock`, which showing them needs - then sets `stop` and waits one
  more moment; `start_capture` refuses with `CaptureBusyError` if the thread
  still has not ended (an `on_line` that never returns). `stop_live_output`
  sets `stop` for a caller that cannot wait. `wait_capture` warns when the
  thread outlives it.
* `output_lock` is an `OutputLock`: a re-entrant lock that records its
  owning thread, so `held()` can tell the driver not to wait.
  `start_capture` joins only the last reader itself and leaves the last show
  thread to `_finish_live_output`. `_show` returns whether it handed the line
  over; a line a stop overtook while it waited for the lock is counted in
  `unshown`. Every wait for a thread is `join_thread`, which joins in
  `READ_POLL` steps so that Ctrl-C can interrupt it on Windows. `_show` waits for `output_lock`
  in `READ_POLL` steps, giving up once the run is stopped, and logs an
  exception from `on_line` as a warning. `wait_capture` joins this thread
  after the reader, so every live line is shown before the result is
  returned, and `_join_reader` joins both.
* `wait_capture(timeout)` joins the reader, by default for what is left of
  the window plus the connect timeout, and raises `InstrumentError` if it is
  still running. `capture()` is `start_capture` then `wait_capture`.
* `results()` builds a frozen `CaptureResult` (status, count, lines, pattern,
  match, match number, value, elapsed, error, unshown) under the lock; `summary()` words it as
  `ROUTINE RESULTS CAPTURE` does, adding `N unshown` when there are any, and `as_dict()` gives it as JSON.
* `line(n)` is the text of a kept line, or `IndexError`.
* `command(request)` runs one command through SER-DD-CONSOLE, logs the
  command and its reply, and returns the `Reply`.

`lines_on` changes only through `set_lines`, which only `WR LINES` calls.
`close()` aborts a running capture before it closes the port.

#### SER-DD-CONSOLE — `benchtools/instruments/serial_capture/console.py`

`execute(capture, text)` collapses runs of spaces, takes the first word as
the verb (`RD`, `WR` or `ROUTINE`, in any case) and dispatches through a
table; anything else is `NACK Invalid Command`. Each handler checks the word
count first and returns a frozen `Reply` (command as sent, text, `ok`, value).

* `RD` reads through a table of getters; `RD LINE <n>` is handled before it.
  A getter that has nothing (no match, no value) is `NOT FOUND`.
* `WR PATTERN` is handled before the spaces are collapsed: `execute` splits
  the command as sent at its first two runs of white space and takes the rest
  as the pattern, so it keeps its case and its spaces; `WR PATTERN OFF` clears
  it. `WR
  WINDOW` and `WR BAUD` share `_number`: not all digits is `INVALID VALUE`,
  busy is `BUSY`, a `ValueError` from the setter is `OUT OF RANGE`, and any
  other error (the port refused the rate) is `INVALID VALUE`.
* `ROUTINE <START|ABORT|RESULTS> CAPTURE` and `ROUTINE ABORT ALL` call the
  driver; an abort answers with the status after it, and a `CaptureBusyError`
  from `start_capture` is `BUSY`. `WR PATTERN` drops only the line's own
  CR/LF, so a trailing space stays in the pattern; `OFF` with white space
  around it clears the pattern and is answered `ACK WR PATTERN OFF`.

#### SER-DD-SIM — `benchtools/instruments/serial_capture/simulator.py`

`SimulatedSerialDevice` is a streaming responder (CORE-DD-SIM): it keeps
nothing to answer, records what is written to it in `received` (a test checks
that stays empty), and from `poll()` returns the next line of its script,
ended with `ending` (`\r\n` by default), once `(n + 1) × interval` seconds of real time have passed
since `restart()`. Until the first `restart()`, and after the last line, it
returns nothing. The default script is a boot banner, a self test start, a
battery voltage and a self test pass, 50 ms apart.

#### SER-DD-CLI — `benchtools/instruments/serial_capture/cli.py`

`benchtools serial [-r RESOURCE] [--baudrate N] [--format 8N1] [--timeout S]
[-v] [COMMAND ...]`. It connects with an `on_line` that prints, runs each
argument as a command - or each non-blank line of standard input when there
are none - and prints each reply. A capture still running at the end is
waited for and `ROUTINE RESULTS CAPTURE` is run; Ctrl-C aborts it. Each command is run and
its reply printed holding the driver's `output_lock`, so a reply is printed
before the live lines that follow it. Ctrl-C while closing calls
`stop_live_output` and closes again, and exits 1. Exit
status 1 if a connection failed or any reply was `NACK`, else 0.

### 5.10 PSCOPE — `benchtools.instruments.picoscope3000`

The PicoScope 3000D series MSO (#200), reached through Pico Technology's
`ps3000a` C library rather than a transport. The driver (PSCOPE-DD-SCOPE) holds
the settings and does the scaling; below it, PSCOPE-DD-SDK and PSCOPE-DD-SIM
offer the same methods, one calling the C library and one modelling the bench
unit, and the driver is built with either. The numbers it uses are in
PSCOPE-DD-CONST, each marked there as measured on the bench's 3405D
(2026-11-13), taken from the specification page, or taken from the SDK header
and unverified. The interface note is `docs/picoscope3000/PicoScope3000_Notes.md`.

#### PSCOPE-DD-CONST — `benchtools/instruments/picoscope3000/constants.py`

The enumerations, each an `ScpiEnum` whose `code` is the SDK's value:
`Channel` (A to D; `sdk_index` A = 0, `number` A = 1, and `parse`, which takes
a letter in any case, a number 1 to 4 or its text, and raises `ValueError`
otherwise), `Coupling` (AC 0, DC 1), `ThresholdDirection` (`ABOVE`, `BELOW`,
`RISE`, `FALL`, `EITHER`, in the header's order; `RISE` measured),
`DigitalDirection` (`DONT_CARE` to `EITHER`) and `WaveType` (`SINE` to
`DC_VOLTAGE`), the last two in the header's order and unverified.

The tables: `RANGES`, SDK range index 1 to 10 to full-scale volts, and
`RANGE_VOLTS`; `OFFSET_LIMITS`, the offset limit per range as
`ps3000aGetAnalogueOffset` gave it; `DIGITAL_PORTS` (port 0 is the SDK's 0x80,
port 1 0x81); `DIGITAL_BITS` (8); `STATUS_NAMES`, only the statuses whose
meaning was seen on the bench (0x00, 0x03, 0x0E, 0x0F), and `status_text`,
which words one of those and gives any other by number, so no meaning is
repeated from memory; `POWER_STATUSES` (0x119, 0x11A, 0x11E, unverified: the
bench unit opened with 0); and `UnitInfo`, the `PICO_INFO` keys.

The functions: `sample_interval_s(n)`, 2^n ns for n below 3 and (n − 2) × 8 ns
from 3; `timebase_for(seconds)`, the timebase with the longest interval not
above *seconds* (0 below 1 ns), refusing zero and negative intervals;
`range_for_volts(volts)`, the index of the smallest range covering ±*volts*,
`ValueError` above 20 V. `ModelLimits` is the frozen capability envelope -
channels, bandwidth, sample rate, memory, digital ports and threshold range,
full-scale code (32 512), generator frequency and voltage limits, and
`digital_outputs` 0 - and `PS3405D_LIMITS` the bench's unit.

#### PSCOPE-DD-SDK — `benchtools/instruments/picoscope3000/sdk.py`

The seam. `find_library(sdk_path)` returns the first of `_candidates`: the
platform's file name (`ps3000a.dll`, `libps3000a.dylib` or `libps3000a.so`)
in *sdk_path* and in `PICOSDK_PATH`, each also with `lib` appended; then, on
Windows, `C:\Program Files\Pico Technology\SDK\lib` and every
`C:\Program Files\Pico Technology\PicoScope*` (PicoScope 7), and elsewhere
`/opt/picoscope/lib`, `/usr/local/lib` and the macOS PicoSDK framework; then
`ctypes.util.find_library`. With none, it raises `OptionalDependencyError`
naming PicoScope 7, the PicoSDK, `sdk_path` and `PICOSDK_PATH`.

`Ps3000aSdk(serial, sdk_path, library)` is one unit. The library is loaded on
the first `open()`, not on construction or import: `WinDLL` on Windows,
`CDLL` elsewhere, with its folder added by `os.add_dll_directory` so its own
DLLs are found; a test passes *library* instead. `open()` calls
`ps3000aOpenUnit` with the serial, or NULL for the first unit; a status in
`POWER_STATUSES` with a valid handle is passed back to
`ps3000aChangePowerSource`. A non-zero status, or a handle not above 0, resets
the handle and raises `ConnectionFailedError` with `status_text`. `close()`
calls `ps3000aStop` and then, in a `finally`, `ps3000aCloseUnit`, and drops
the buffers.

Every other method is one C call with `ctypes` types, its status passed to
`check(status, what)`, which raises `InstrumentError` naming the call and
the status and carrying `(status, what)` as its event: `unit_info` (an
80-byte buffer; `""` when the call fails), `maximum_value`,
`analogue_offset_limits` (returned as lowest, highest), `set_channel`,
`set_digital_port`, `timebase` (`ps3000aGetTimebase2`, oversample 1, segment
0; the interval in seconds and the most samples), `set_simple_trigger`,
`run_block` (oversample 1, segment 0, no callback), `is_ready`, `stop`,
`get_values` and `set_siggen`. `set_digital_trigger` first switches the simple
trigger off, then sets `PS3000A_TRIGGER_CONDITIONS_V2` with only `digital`
true, the `(bit, direction)` pairs, and no channel properties beyond the
auto-trigger time. `get_values` gives `ps3000aSetDataBuffer` one buffer per
channel and port, keeps them referenced in `_buffers` until the values are
copied out, calls `ps3000aGetValues` from sample 0 without downsampling, and
returns a `BlockData` of the raw codes - each digital code masked to its low
8 bits - and the overflow mask. `set_siggen` calls
`ps3000aSetSigGenBuiltInV2` with the offset and peak-to-peak in microvolts,
the same start and stop frequency, and no sweep, shots or trigger.

#### PSCOPE-DD-SIM — `benchtools/instruments/picoscope3000/simulator.py`

`SimulatedPs3000a` has the methods and arguments of `Ps3000aSdk` and records
every call in `calls`, so a test can check what the driver sent. It reports
the 3405D's variant, a simulated serial (`SIM/0001`) and driver version
`simulated`, the measured full-scale code and the measured offset limits; a
range outside `RANGES` raises as the unit's status 0x0F does.

Each channel sees a `ChannelSignal` - `SINE`, `SQUARE`, `TRIANGLE` or `DC`,
with a frequency, amplitude and offset - by default a 1 kHz sine of 1 V
amplitude on A, a 1 kHz square from 0 to 3.3 V on B, a 2 kHz triangle of
0.5 V amplitude on C and 1.2 V DC on D, any of them replaced by the
`simulated_signals` given to `connect`. Once the signal generator is set,
channel A sees its output instead. `_code` digitises a voltage with the
channel's range and offset and clips it at ±32 512; `get_values` sets a
channel's overflow bit when any of its codes reaches full scale. The digital
inputs are `counter(t)`, a 16-bit count at 2 kHz, so D0 is a 1 kHz square
wave and each higher bit runs at half the rate of the one below; port 0 is
its low byte and port 1 its high byte.

`timebase` refuses, with status 0x0E, a timebase faster than `_FASTEST` allows
for the number of channels and ports on: 0 with one, 1 with two, 2 with three
or four, 3 with five or six. The bench unit's refusals of timebase 0 with two
channels, 1 with four and 2 with four and a port were measured; the step at
three is assumed. It also refuses a length beyond the
memory divided as measured (`_memory_share`: 1, 2, 4, then 8 with four
channels and a port). `run_block` searches the signal for the trigger, in
steps of the sample interval but never longer than 1 µs, for at most 200 000 steps
after the pre-trigger samples: an analogue trigger by direction and threshold
code (`_analog_hit`), a digital one when every named bit meets its condition
at once (`_bit_matches`). With no edge found and no auto-trigger the block
never becomes ready, as on the unit; with one, it starts at once.
`get_values` then samples every channel and port from the pre-trigger start.

#### PSCOPE-DD-SCOPE — `benchtools/instruments/picoscope3000/scope.py`

`PicoScope3000` subclasses `Instrument` (CORE-DD-INSTRUMENT) with
`auto_check_errors` off, since the unit has no error queue: each call raises
for itself. `SIMULATOR_CLASS` is `None`, because a simulated unit is not a
`Responder` on a transport; `connect` handles `sim://` itself. `EVENT_SOURCE`
is `PSCOPE`.

`connect(resource, timeout, sdk_path, initialise, simulated_signals)` builds a
`SimulatedPs3000a` for `sim...`, a `Ps3000aSdk` for `pico://[serial]` (also
`pico`, `usb` and `usb://`), and refuses anything else with
`ConfigurationError`; an initialise that fails closes the unit before the
error is raised. `_post_open` reads the full-scale code from the unit, logs
the identity, and sends every setting the driver holds, so the unit starts
in a known state: channel A on at ±5 V DC with no offset, B to D off, both
digital ports off at 1.5 V, the trigger off. The driver also starts at
timebase 127 (1 µs), 10 000 samples and a pre-trigger fraction of 0.2.
`_read_identity` takes the variant, serial and driver version from
`unit_info`.

The settings are held in the driver and sent as they are made:

* `configure_channel` builds a new `ChannelSetup` from the arguments given and
  the old values, rounds the range up with `range_for_volts`, asks the unit
  for the range's offset limits, sends the set-up, and only then keeps it, so
  a refused setting changes nothing. `enable_channel` is `configure_channel`
  with `enabled` alone.
* `configure_digital_port` converts the threshold to the SDK's level,
  threshold / 5 V × 32 767, refusing more than ±5 V.
* `set_timebase` and `set_sample_interval` (through `timebase_for`) set the
  timebase; `set_record_length` the length and the pre-trigger fraction.
* `configure_edge_trigger` converts the level to a code,
  (level + offset) / range × full-scale code, refusing a level off the
  channel's range. `configure_digital_trigger` checks each bit and its port and
  passes `(bit, code)` pairs to `set_digital_trigger`. `disable_trigger`
  switches the simple trigger off.

`capture(timeout)` lists the channels and ports that are on and refuses an
empty list; asks the unit for the timebase with the length (`sdk.timebase`,
which raises if it is not available, and gives the interval); runs the block
with round(length × pre-trigger fraction) samples before the trigger; and polls
`is_ready` every 5 ms until the deadline, when it calls `stop` and raises
`AcquisitionTimeoutError`. `_scale` then builds each analogue record with
`Waveform.from_codes` (ANA-DD-WAVEFORM) from a `WaveformPreamble` of the
interval, the pre-trigger count as the point offset, range / full-scale code
as the multiplier and −offset as the zero, and gives it the full-scale code so
clipping is detected; and each digital bit as a `Waveform` of
`(code >> bit) & 1` with `y_unit` `bit` and a full-scale code of 2, so a bit
never reads as clipped. Channels whose overflow bit is set go into
`overrange`, with a warning. The result is a `BlockCapture` (analogue and
digital records, interval, timebase, overrange) with `bits(n)` and
`to_csv(path)`.

`capture_single` returns the analogue records only, as the TDS3014B driver
does, refusing a channel asked for that is not on; `measure_channel_spread`
captures at least two channels and passes them to `measure_channel_spread`
(ANA-DD-MEASURE); `save_csv` is `waveforms_to_csv`. `set_signal_generator`
checks the waveform, the frequency (0 to 1 MHz) and |offset| + amplitude / 2
against ±2 V from the limits, then sends the offset and amplitude in
microvolts; `signal_generator_off` sends `DC_VOLTAGE` at 0 V.

#### PSCOPE-DD-CLI — `benchtools/instruments/picoscope3000/cli.py`

`benchtools pscope [-r RESOURCE] [--sdk-path DIR] [--timeout S] [--json PATH]
[-v] {info,capture,siggen}`, reached from the top-level command as `pscope`,
`picoscope` or `picoscope3000`, with `sim://` the default resource. `info`
prints the identity and `unit_info()`. `capture` sets the channels named with
`-c` (others off), `--range`, `--coupling` and `--offset`, the ports named with
`--digital` and `--threshold`, `--interval`, `--samples` and `--pre-trigger`,
then a digital trigger from `--digital-trigger BIT:COND ...` (`D` before the
bit allowed, `RISE` if no condition), or an analogue one from `--trigger`,
`--level` and `--slope`, or none, with `--auto-ms`; it prints the interval,
timebase, points, channels over range, each channel's minimum, maximum,
peak-to-peak and mean, and each bit's high fraction and edge count, and writes
`--csv` and `--plot` when asked. `siggen` sets `--wave`, `--frequency`, `--vpp`
and `--offset`, or `--off`. The result is printed as JSON and also written to
`--json`. Exit status 0; 1 when the connection fails or the driver raises
`BenchToolsError` or `ValueError`; 2 for a malformed `--digital-trigger`.

### 5.11 PPK — `benchtools.instruments.ppk2`

The Nordic Power Profiler Kit II (#342), reached over USB CDC through the
serial transport, in the kit's own binary protocol (AD-31). The driver
(PPK-DD-DRIVER) records raw bytes; PPK-DD-PROTOCOL turns them into amps and
logic levels, and PPK-DD-MEASUREMENT turns those into the figures a test
checks. Every protocol fact is in PPK-DD-CONST, read from Nordic's Power
Profiler app on 2026-11-14 and checked against the bench's kit where it could
be. The interface note is `docs/ppk2/PPK2_Notes.md`.

#### PPK-DD-CONST — `benchtools/instruments/ppk2/constants.py`

The kit's USB identity (`USB_VENDOR_ID` 0x1915, `USB_PRODUCT_ID` 0xC00A); the
opcodes the driver sends (`CMD_AVERAGE_START` 0x06, `CMD_AVERAGE_STOP` 0x07,
`CMD_DEVICE_RUNNING_SET` 0x0C, `CMD_REGULATOR_SET` 0x0D, `CMD_SET_POWER_MODE`
0x11, `CMD_GET_METADATA` 0x19, and `CMD_TRIGGER_SET` 0x01, which only the
simulator reads); the modes (`MODE_AMMETER` 1, `MODE_SOURCE` 2, with `MODES`
and `MODE_NAMES`); `VOLTAGE_RANGE` (0.8 V to 5.0 V); the sample rate (100 000
a second, `SAMPLE_PERIOD` 10 µs, four bytes each); the sample word's fields
(ADC bits 0 to 13, range 14 to 16, counter 18 to 23, logic 24 to 31) and
`ADC_MULT` (1.8 / 163 840); `RANGES` (5) and `DEFAULT_MODIFIERS`, Nordic's
starting calibration; the spike filter's weights (0.18, 0.06 in the top range)
and length (3 samples); `MAX_DURATION` (120 s, every sample kept);
`METADATA_TIMEOUT` (3 s); `STOP_SETTLE` (50 ms); and `REENUMERATE_WAIT` (3 s,
for a kit off USB after its port closed).

#### PPK-DD-PROTOCOL — `benchtools/instruments/ppk2/protocol.py`

`parse_metadata(text)` reads the kit's `Name: value` lines up to `END` into a
dict keyed in lower case: an `int` for a whole number, a `float` for any other,
`None` for `-nan`, the text otherwise; a line with no colon is skipped.
`Calibration` holds the seven per-range tuples (`r`, `gs`, `gi`, `o`, `s`, `i`,
`ug`); `from_metadata` takes `<key><range>` from the metadata, keeping the
default where the value is missing, zero, `None` or not a number (`_number`),
as Nordic's app does (`meta[key] || default`). `amps(range, adc, vdd_mv)` is Nordic's formula:
`raw = (adc − o) × ADC_MULT / r`, then
`ug × (raw × (gs × raw + gi) + (s × vdd / 1000 + i))`. `adc(range, amps,
vdd_mv)` inverts it, solving the quadratic, for the simulator, clipped to the
ADC's scale and rounded to a count of 4. `split_word(word)` gives the ADC
reading times 4, the range (capped at 4), the counter and the logic byte.
`SampleDecoder(calibration, vdd_mv, spike_filter)` is fed bytes in order and
keeps a word split across two feeds; per word it counts as `lost` the samples
the counter skipped (modulo 64), converts the reading, applies the spike
filter when switched on, and appends to `amps` (`array("d")`) and `logic`
(`array("B")`). The filter keeps two rolling averages; on a range change it
starts a run of three samples replaced by the average (the slower one in the
top range, whose first two samples keep the previous averages), as Nordic's
`getAdcResult` does. The command builders return the bytes:
`metadata_command`, `start_command`, `stop_command`, `running_command(on)`,
`mode_command(mode)` (refusing any but 1 and 2) and `regulator_command(volts)`,
millivolts high byte first, through `millivolts`, which refuses a voltage
outside `VOLTAGE_RANGE`.

#### PPK-DD-MEASUREMENT — `benchtools/instruments/ppk2/measurement.py`

`Measurement` holds `amps`, `logic`, the `mode`, `volts`, `lost`, and how its
pulses are marked: a `threshold` with an optional `release`, or a `line`, not
both, checked on construction (a line 0 to 7; a release only with a threshold
and not above it). `samples`, `duration`, `average`, `peak` and `minimum`
(`None` with no samples) and `charge` (the sum times the period) are computed
when read. `bits(line)` gives one logic input as 0 and 1. `pulses` is computed
once, from the line or with `pulses_above(threshold, release)`, which holds a
pulse high from the first sample at or above the threshold until the first
below the release. `find_pulses(amps, high, period, source)` walks the high
flags: each run from a rising to a falling edge is a `Pulse` (start, width,
charge, average, peak); a run that began at the first sample or is still high
at the last is counted in `incomplete`. `PulseResult` gives `count`, `widths`,
`charges`, `min_width`, `max_width`, `mean_width`, `total_charge`,
`mean_charge` and `mean_interval` (first to last rising edge over the gaps),
each `None` where it has no value. `summary()` is one line with the units
scaled; `as_dict(with_samples)` is JSON-ready.

#### PPK-DD-DRIVER — `benchtools/instruments/ppk2/ppk2.py`

`find_ppk2_ports()` lists the ports whose USB identity is the kit's, from
pyserial's `list_ports` (none without pyserial). `_resolve_port` turns
`ppk2://` or `ppk2://<serial>` into a port, looking again every 0.1 s for up to
`REENUMERATE_WAIT`; none is a `ConnectionFailedError`, two for `ppk2://` a
`ConfigurationError` naming both. `Ppk2.connect` maps the resource - `sim://`,
`ppk2://...`, a URL, or a bare port taken as `serial://` - to a transport, and
opens it unless asked not to. `_open` retries a `ConnectionFailedError` every
0.1 s up to `REENUMERATE_WAIT`. `_post_open` sends `AVERAGE_STOP`, waits
`STOP_SETTLE`, drops the input, then `_read_metadata` sends `GET_METADATA`
once and reads until `END` or `METADATA_TIMEOUT`, taking the calibration, the
mode and the voltage. `set_mode` sends `DEVICE_RUNNING_SET 0` then
`SET_POWER_MODE`; `set_voltage` checks `voltage_limit` and the range before
sending; `power` refuses to switch on while the mode is not known, or a
source-mode kit whose voltage is not known or is above the limit, and never
refuses switching off; each logs its record. `measure` checks the duration and the pulse options, then
`_record` drops the input, sets a 0.5 s read timeout, sends `AVERAGE_START`,
reads raw bytes until it has the duration's samples, and always sends
`AVERAGE_STOP`, waits `STOP_SETTLE` and drops what followed; a read with
nothing or the overall deadline (duration plus timeout) is an
`InstrumentError` naming the samples received. The bytes are decoded after
sampling has stopped, cut to the duration, and logged (`ppk_measurement`, and
a `reading`). `_close` sends `AVERAGE_STOP` and closes the port.

#### PPK-DD-SIM — `benchtools/instruments/ppk2/simulator.py`

`SimulatedPpk2` answers `respond` command by command, splitting a write by
each opcode's length and keeping a part command for the next: `GET_METADATA`
returns the metadata text with Nordic's default calibration, the voltage, the
mode and hardware number 1; the others set its state and return nothing. Every
command is kept in `received`. While sampling, `poll_within` returns 1 000
samples (10 ms of its clock) per read, each the current at that moment -
nothing with the DUT power off, else 20 µA with a 5 mA pulse of 5 ms every
100 ms - encoded in the most sensitive range below 90 % of the ADC's scale,
with the counter and D0 high during a pulse. Not sampling, it moves its clock
on by the timeout and raises `TransportTimeoutError`. `lose_samples` leaves
samples out halfway through the next chunk, the counter running on.

#### PPK-DD-CLI — `benchtools/instruments/ppk2/cli.py`

`benchtools ppk2 [-r RESOURCE] [--timeout S] [--voltage-limit V]
[--no-spike-filter] [--json PATH] [-v] {list,info,measure,mode,voltage,power}`,
reached from the top-level command as `ppk2` or `ppk`, with `sim://` the
default resource. `list` prints `find_ppk2_ports()` without opening a kit.
`info` prints the identity, `info()` and the metadata. `measure` takes
`--duration`, `--threshold` with `--release` or `--line`, `--pulses` (every
pulse listed; otherwise only the figures) and `--csv` (`time_s`, `current_a`,
`logic` per sample). `mode`, `voltage` and `power` set the kit; `voltage` and
`power on` exit 2 before opening anything without `--voltage-limit`, since
the command line reads no bench file. `power on` adds `note`
(`POWER_ON_NOTE`): the DUT power lasts only while the command holds the kit's
port, and is cut when the command exits and the port closes (#480); the
`power` help and the epilog say the same, and point to one `Ppk2` held open in
one script, or a specification, to power and measure together. The result is
printed as JSON and also written to `--json`. Exit status 0; 1 when the
connection fails or the driver raises `BenchToolsError` or `ValueError`; 2 for
a missing voltage limit.

### 5.11A SHAKER — `benchtools.instruments.shaker`

The shaker (#246): an exciter driven by one channel of the PICO2 Test Board's
frequency generator, holding one sensor, in two modes (AD-36): calibrated with a
reference accelerometer that a device plugin provides (AD-35), then used with
the device under test in its place, the drive set open loop from the
calibration, at any frequency within the bench's limits, with its expected
deviation. The driver (SHAKER-DD-DRIVER, `shaker.py` and its mixins
`closed_loop.py` and `open_loop.py`) owns the board's driver, the modes, the limits, the safety,
the open-loop setting and the closed loop that aids calibrating; SHAKER-DD-VIBRATION turns a capture into the figures measured;
SHAKER-DD-CALIBRATION is the calibration, its fit, uncertainty and validity, and
(`expectation.py`) the setting and expected deviation at any frequency. The interface note is
`docs/shaker/Shaker_Notes.md`.

#### SHAKER-DD-CONST — `benchtools/instruments/shaker/constants.py`

`STANDARD_GRAVITY` (9.80665 m/s² per g); the identity (`MANUFACTURER`,
`MODEL`); the default channel (2) and waveform (`sine`); the defaults and
ranges of the bench options: `DEFAULT_AMP_MAX_PCT` 50, `DEFAULT_FREQ_RANGE_HZ`
10 Hz to 200 Hz within `GENERATOR_FREQ_RANGE_HZ` 10 Hz to 12 kHz,
`DEFAULT_ON_LIMIT_S` 600 within `ON_LIMIT_RANGE_S` 1 s to 3600 s,
`DEFAULT_SETTLE_S` 2, `DEFAULT_TOLERANCE_PCT` 5, `DEFAULT_MAX_ITERATIONS` 8
within `MAX_ITERATIONS_LIMIT` 20; the loop's own constants
(`DEFAULT_START_PCT` 25 % of the limit, `MAX_STEP_RATIO` 2, `MIN_AMPLITUDE_PCT`
0.5, `NOISE_FLOOR_MM_S` 0.05); the analysis's (`DEFAULT_BAND_LOW_HZ` 2,
`TONE_SEARCH` ±0.5 %, `TONE_STEPS` 21); the capture settings
(`CAPTURE_RATES_HZ` 50 to 3200, `MIN_CAPTURE_S` 5, `SAMPLES_RANGE` 1024 to
16384); the calibration file's `CALIBRATION_FORMAT`, `CALIBRATION_VERSION`
(2) and `MEASURES` (`tone`, `band`); `MODES` (`calibration`, `use`);
`DEFAULT_REPEATS` 2 within `MAX_REPEATS` 10; `COVERAGE_PROBABILITY` 0.95,
`T95_TABLE` (Student's t at 95 %, two-sided, for 1 to 30, 40, 60 and 120
degrees of freedom) and `T95_INFINITE` 1.960;
`DEFAULT_CALIBRATION_MAX_AGE_DAYS` 90; `DEFAULT_MASS_TOLERANCE_PCT` 20;
`DEFAULT_MAX_UNCERTAINTY_PCT` 10; `DEFAULT_MAINS_HZ` 50 and `MAINS_BAND_HZ` 2;
`REFERENCE_INTERFACE_VERSION` `"1"`.

#### SHAKER-DD-REFERENCE — `benchtools/instruments/shaker/reference.py`

The reference interface, version 1, as the runtime-checkable
`typing.Protocol` `ReferenceAccelerometer`: `interface_version`, `axis`,
`capture(frequency_hz) -> AccelerationCapture`, `describe() -> dict` and
`close()`; `restore_settings()` optional. `check_reference(reference, where)`
returns the reference, or raises a `ConfigurationError` naming each member
missing or not callable (and `restore_settings` when present but not
callable) or another `interface_version`. `REFERENCE_HOOK` is the plugin
hook's name (`reference_accelerometer`). `AccelerationCapture` is frozen: the samples in g,
the rate, the axis, the range and what else the reference reported, with
`duration_s`. `capture_settings(frequency_hz, rates, min_seconds,
samples_range)` picks the lowest rate at or above ten samples a cycle and
200 Hz, and the smallest power-of-two count that holds `min_seconds`, capped
at the largest; no rate is a `ConfigurationError`. `rms(values)`.

#### SHAKER-DD-VIBRATION — `benchtools/instruments/shaker/vibration.py`

`fit_tone(samples, rate, frequency)` removes the mean and fits `a·sin + b·cos`
by least squares (a 2×2 normal matrix, `_fit`) at `TONE_STEPS` frequencies
across ±`TONE_SEARCH` of the frequency given, refines the best by a parabola
through it and its neighbours, and returns the frequency and the peak
amplitude; a frequency at or above half the rate, or a capture of under two
cycles, is a `MeasurementError`. `velocity_rms_of_tone(peak_g, f)` is
`peak × 9.80665 × 1000 / (2π f) / √2` in mm/s. `band_velocity_rms(samples,
rate, low, high)` takes the Hann-windowed spectrum of
`benchtools.analysis.spectrum`, divides each bin by `2π f`, and sums the
energy with the window's Parseval scale `N / (2 Σw²)`. `analyse(capture,
frequency, amplitude_pct, band_low_hz)` returns a frozen `Vibration`: the
frequency, tone frequency, peak and RMS acceleration, tone and band velocity,
band, axis, rate, count, setting and details, with `value(measure)` and
`as_dict()`.

#### SHAKER-DD-CALIBRATION — `benchtools/instruments/shaker/calibration.py`

`CalibrationPoint` (frequency, setting, velocity, peak acceleration, band
velocity, pass, and the tone's fitted frequency `tone_frequency_hz` when
measured) and `Calibration` (points, measure, when, generator, exciter,
reference, mounted mass, `mounting`, reference uncertainty, passes, notes, source,
`sha256`; `traceable`, true only when the reference says so, and `against`,
the reference's name from `reference_name`).
`fit(f)`, at a calibrated frequency only (`calibrated`, within 0.1 %), returns
a `Fit`: the settings, the mean velocity at each made non-decreasing (a note
when a point was lifted), the repeatability (`_repeatability`: the relative
sample standard deviation pooled over the settings, with `sum(n - 1)` degrees
of freedom), the interpolation error (`_interpolation`: each inner setting
predicted linearly from the settings either side, the largest relative error,
settings below `INTERPOLATION_FLOOR_MM_S` 0.2 mm/s left out), the reference's
uncertainty; `_uncertainty` combines `s × √(1 + 1/n)`, the interpolation and
the reference's in quadrature (`combined_pct`), takes the Welch-Satterthwaite
`degrees_of_freedom` (`None` for infinite) and `coverage_factor(dof)` (Student's
t from `T95_TABLE`, linear in 1/dof between entries), and gives
`uncertainty_pct`; notes for one pass, one setting, points left out, an
unknown reference uncertainty, and a reference that is not traceable.
`mains_harmonic(f, mains, band)` gives the multiple of mains within the band, or
`None`. `Fit.amplitude_for(v)` inverts the mean polyline within
`velocity_range_mm_s` only, else `None`. The use mode's reading at any
frequency is `expectation.py`'s `expectation_for` (below). `amplitude_for(f, v)` is the loop's start: piecewise linear from (0, 0),
in proportion beyond the last point, on `log f` between two calibrated
frequencies, `None` outside them. `velocity_for` is the forward reading.
`problems(channel, measure, max_age_days, board_serial, shaker_id, now)` lists
why the calibration is not valid: no points, a frequency of fewer than two
settings, another channel, board or exciter, no exciter named, another
measure, an unreadable date, a date more than 5 minutes ahead of `now`, or
older than `max_age_days` (`age_days`; 0 for no limit). `warnings(board_serial)`
says when the board's serial is missing on either side. `save(path)` writes the JSON (`format`, `version`, `created`, `measure`,
`repeats`, `generator`, `shaker`, `reference`, `mounted_mass_g`,
`reference_uncertainty_pct`, `mounting` (`null` when not given), `notes`, `frequencies_hz`, `points` (each with `tone_frequency_hz` when measured), `fits`) with LF line
ends, making the folder, and keeps its SHA-256; `load` reads the bytes and
keeps their SHA-256; `load` and `from_dict` refuse another format or version
(asking for a new calibration), an unknown measure, a point that is not
numbers, or a mass or uncertainty that is not a number, as a
`ConfigurationError`; a file without `mounting` or `tone_frequency_hz` loads.
`utc_now()` dates a calibration.

`expectation.py` (SHAKER-FR-007, SHAKER-FR-013) holds `ShakerLimitError` (a
`ConfigurationError`) and `expectation_for(calibration, f, v=None, amp_max_pct,
max_uncertainty_pct, mains_hz)`, which returns an `Expectation`. With one
calibrated frequency only that frequency is answered (`CalibrationRangeError`
otherwise). `_response(f)` gives the curve of (setting, velocity) at `f`: a
calibrated frequency's mean polyline (`calibrated`, across term 0); between
two calibrated frequencies `brackets` finds them - the nearest either side,
passing over one whose own `uncertainty_pct` is above `max_uncertainty_pct`
unless the frequency asked is within `MAINS_BAND_HZ` (2 Hz) of it, its own
band; the first and last are always eligible - and `_interpolated` (naming any
frequency interpolated across) takes
each setting of either, the velocity log-log in frequency (`v1^(1-t) v2^t`,
`t = ln(f/f1)/ln(f2/f1)`, each fit read by `forward`, in proportion beyond its
ends), and the across term is the larger of `left_out_error` at `f1` and at
`f2` (the inner frequency predicted from its two neighbours, the largest
relative error over the settings, velocities below `INTERPOLATION_FLOOR_MM_S`
left out; `predictors` takes the nearest fit either side whose own
`uncertainty_pct` is at most `max_uncertainty_pct`, passing over the others,
and the note names those passed over), or, with no inner frequency, `difference(f1, f2)` (the largest
relative difference between the two fits); beyond the span
(`extrapolated`, with a warning) the nearest fit, the across term the
difference to the next fit times `max(1, distance in log f / span of the two
in log f)`. The source fit's `combined_pct` is the larger of the two.
`inverse(curve, v)` reads the setting; beyond the measured velocities
`_extrapolate` takes it in proportion from the end point and gives the
velocity-extrapolation term, the difference from continuing the end
segment's slope, relative to the setting (none with no positive slope), with
a warning. The three terms (calibration, across-frequency, velocity
extrapolation) combine in quadrature; the dof is the source fit's scaled by
Welch-Satterthwaite with the two added terms as Type B at infinite dof
(`dof × (u_c / u_fit)⁴`), and k is `coverage_factor`. A setting above
`amp_max_pct` or below `MIN_AMPLITUDE_PCT` is a `ShakerLimitError`; nothing
else is refused. Warnings: an extrapolation, `U` above `max_uncertainty_pct`,
and mains (`mains_warning`, 2 Hz of a multiple of `mains_hz`). Without a
velocity it gives `table` (`_table`), the velocity at each setting of the
curve and `amp_max_pct`, each marked within the measured range or not, with
its own velocity-extrapolation term (`forward_term`, the proportional reading
against the end segment's slope continued) and deviation (`_expanded`), and
`max_velocity_mm_s`. The over-ceiling warning gives each source fit's
`repeatability_pct` (pass-to-pass scatter), as does `_fit_warning`. Every
`Expectation`'s notes carry `REPRODUCIBILITY_NOTE`: U is within one mounting
and excludes reproducibility between calibrations (SHAKER-OPEN-06). `tone_deviation` gives the mean, standard deviation and
largest relative deviation of the points' `tone_frequency_hz` from the
frequency set at the source frequencies, or `measured: false`. The
`Expectation` carries what was calibrated against (`reference_name`) and
`traceable`, and `as_dict()`.

#### SHAKER-DD-SIMULATOR — `benchtools/instruments/shaker/simulator.py`

`ExciterModel`: `output(amp)` follows the board's measured `amp` bend
(`_DAC_BEND`, from the PICO2 Test Board manual); `acceleration_g(f, amp)` is
`gain × drive × r² / hypot(1 − r², r / Q)` with `r = f / f0` and a resonance
`f0 = 20 Hz × (1 − 0.08 × drive)`, so the gain at one frequency depends on the
drive. `SimulatedReference(generator, channel, model, seed)` reads, from the
simulated board, whether the channel runs a sine and its frequency and `amp`,
and returns a capture at `capture_settings`' rate and count: the tone (with
the model's clock error), a second harmonic, Gaussian noise and the
quantisation of a ±16 g 16-bit sensor; only noise when the channel is not
running.

#### SHAKER-DD-DRIVER — `benchtools/instruments/shaker/shaker.py`

`Shaker(generator, reference, mode, check, ...)` takes the mode (`_mode`:
`calibration` with a reference, `use` with none, a reference in the use mode or
a check in the calibration mode refused), validates every option (limits,
on-limit, settle, tolerance, iterations, measure, age limit, passes, exciter,
masses, reference uncertainty; a `ConfigurationError` naming it) and adopts the
board driver's transport. `connect` (`@input_paths("calibration")`) refuses an
option not in `_OPTIONS`, loads the calibration file if it exists, chooses the
mode (`calibration` with a reference or on `sim://`, else `use`), refuses the
calibration mode on hardware without a reference and the use mode with one,
opens `Pico2TestBoard.connect`, and takes `SimulatedReference` on `sim://` (the
reference in the calibration mode, the check in the use mode) or
`_open_reference(options)` for the `reference` or the `check`, which
calls `REGISTRY.hook_of(plugin, REFERENCE_HOOK)(**options)` and
`check_reference`s what it returns, closing it when refused; options the hook
does not take are a `ConfigurationError`, its other failures an
`InstrumentError`; on any failure what was opened is closed. The use mode
without `shaker_id`, or a negative `mains_hz`, is refused. The channel is
stopped on opening whether or not `initialise` is asked. `check_frequency` and `check_amplitude` raise
`ShakerLimitError` before anything is sent. `on` stops a running channel, then
writes `wave sine`, `freq`, `amp` and `cycles = ceil(f × on_limit_s)` and runs
`routine freq start`. `off` aborts the channel. `_safely(action)` aborts the
channel on any exception and raises it. `measure` captures from the reference
or, in the use mode, the check (`_sensor`), and analyses; with neither it is
refused. `calibration_status()` gives `valid`, the problems, the warnings,
the file, SHA-256, date, age, `calibrated_against`, `traceable`, `mounting`,
frequencies and each fit's range, velocity at `amp_max_pct`, uncertainty,
coverage factor, `within_max_uncertainty` and `warning` (`_fit_warning`: `U`
above `max_uncertainty_pct`, or mains). `open_loop.py` holds `Setting` and
`OpenLoopMixin`, which `Shaker` inherits with `calibration_status`,
`_mains_notes`, `_mass_warnings`, `_valid_calibration`, `load_calibration`,
`expect` and `set_velocity`. `_expectation(f, v)` checks the frequency
against the bench's limits, refuses with no valid calibration (an explicit
`ConfigurationError`), takes `expectation_for` with `amp_max_pct`,
`max_uncertainty_pct` and `mains_hz`, adds the calibration record (file,
SHA-256, date, age, reference, exciter, mass, mounting), the mass warnings
(`_mass_warnings`: a mass not known, or differing by more than
`mass_tolerance_pct`) and the calibration's `warnings`, and logs each warning
at WARNING. `expect(f, v=None)` returns it and logs `shaker_expectation`;
nothing is sent. `set_velocity(f, v, verify)` refuses `verify` with no
reference or check, takes `_expectation`, `check_amplitude` before anything
is sent, switches on, and returns a `Setting`: the setting, mode, expected
deviation, coverage factor, basis and source frequencies, tone frequency
deviation, notes, `calibrated_against` and `traceable`, the calibration and
the warnings; with `verify` it waits `settle_s`, reads the
reference or check, and gives the velocity, its error and `within_uncertainty`.
`closed_loop.py` holds `checked_number`, `Regulation`, `Hold` and
`ClosedLoopMixin`, which `Shaker` inherits. `regulate` (the calibration mode
only, `_need_reference`) starts (`_start_amplitude`) from `calibration.amplitude_for` (same
measure) or `DEFAULT_START_PCT` of the limit; it measures, stops within the
tolerance, at the limit, or after `max_iterations`; otherwise the next setting
is the secant through the last two points (if their slope is positive and the
velocities above `NOISE_FLOOR_MM_S`) or in proportion, limited to ×2 and ÷2 and
to [`MIN_AMPLITUDE_PCT`, limit] (`_step`, `_next_amplitude`). Not reached, it
stops the channel. `hold` (the calibration mode only) measures at least twice
for the duration. `calibrate` (the calibration mode only) needs `shaker_id`,
checks every setting, notes and warns of each frequency near mains
(`_mains_notes`),
measures each frequency and setting `repeats` times over the whole grid, stops
after each frequency and in a `finally`, records the date, board, channel,
exciter, reference (its `traceable` made a bool), mass (`mounted_mass_g` or the reference's `mass_g`) and
reference uncertainty (`reference_uncertainty_pct` or the reference's
`uncertainty_pct`), and saves. Each logs its record (`shaker_on`, `shaker_off`,
`shaker_measurement` with a `reading`, `shaker_setting`, `shaker_regulation`,
`shaker_hold`, `shaker_calibration`). `_close` stops the channel (an error
ignored), closes the reference or check, then the board; `detach` closes without stopping.

#### SHAKER-DD-CLI — `benchtools/instruments/shaker/cli.py`

`benchtools shaker [-r RESOURCE] [--channel N] [--amp-max PCT] [--freq-range
LOW HIGH] [--on-limit S] [--mode calibration|use] [--calibration PATH]
[--max-age DAYS] [--shaker-id ID] [--mass GRAMS] [--mounting TEXT]
[--max-uncertainty PCT] [--mains HZ] [--measure tone|band]
[--plugin PATH] [--reference KEY=VALUE ...] [--check KEY=VALUE ...] [--json
PATH] [-v] {info,on,off,measure,status,set,expect,regulate,calibrate}`, `sim://` by
default; `set` takes `--verify` and `--hold`, `calibrate` `--repeats`;
`expect FREQUENCY [VELOCITY]` returns the `Expectation` and sends nothing but
the stop on opening. `--max-uncertainty` and `--mains` are warning thresholds.
Reference and check options are typed (`int`, `float`, `true`/`false`, text); a malformed one exits
2. Every command but `on` stops the shaker in a `finally`; `on` detaches. The
result is printed as JSON and written to `--json`. Exit status 0; 1 when the
shaker cannot be opened or the driver raises `BenchToolsError` or
`ValueError`.

#### SHAKER-DD-KEPLERREF — `plugins/kepler/reference.py`

The Kepler plugin's reference, provided as the hook `reference_accelerometer`
(`open_reference`). `KeplerScreenReference(dongle, axis, min_seconds,
reply_timeout, owns_dongle)` sends only requests starting `RD ` or
`ROUTINE SCREEN ` (`ask` refuses others). `read_identity` reads `RD ID`,
`VERSION`, `SHA`, `MODE` and `SCREEN-SETTINGS`, and keeps the settings found.
`capture(f)` records with `ROUTINE SCREEN START <rate> <count>`, the rate and
count from `capture_settings` over the routine's own rates (50 Hz to 3200 Hz)
and counts (1024 to 16384), refusing a recording outside 2 s to 60 s, waits with
`ROUTINE SCREEN RESULTS`, reads `RD LIVEDATA-SAMP-SCALE` (range `8 << index`
g) and `RD LIVEDATA-<axis>` (244-byte frames of big-endian int16 counts,
`counts_to_g`), asking once more with a doubled window if short, and adds the
sensor's own `RD SCREEN-VEL-RMS` to the details. `restore_settings` records
once with the settings found, so the sensor is left as it was. `close` closes
the link and the dongle only if it opened them. `open_reference(resource,
address, axis, dongle, ...)` opens a `NordicDongle` unless given one, and scans,
selects and links when it owns the dongle or the dongle is not linked.

### 5.12 RUN — `benchtools.runner`

#### RUN-DD-SPEC — `spec.py`

The specification model: `TestSpec` → `TestCase` → `Step` → `Expectation`, all
frozen dataclasses built by `from_mapping` classmethods that validate as they go
and raise `SpecError` naming what to fix. `load_mapping` reads JSON with the
standard library and YAML when `pyyaml` is present. `TestSpec.instruments_used`
collects the aliases referenced anywhere, so the runner can verify the bench
before starting. `TestSpec` and `TestCase` set `__test__ = False`: their names
would otherwise make pytest try to collect them.

A `parameters` block is applied first, on the raw mapping: `substitute_parameters`
replaces every `{param: name}` with the value, or with the value rendered
through `format` (`{param: period, format: "WR ALIVE-PERIOD {}"}`), so a
parameter can stand wherever a literal could and is validated by the same
rules. An undefined name is refused with the list of those defined.
`TestSpec.parameters` carries the values into the run record and report (#95).

An `instruments:` entry is a driver name or a mapping with `driver` and
`event`; `_parse_instruments` splits them into `instrument_drivers` and
`instrument_events`, validating each name and refusing two aliases one name
(RUN-FR-008).

A `requires:` block (#239, RUN-FR-071) is read by `required_benchtools`, which
`TestSpec.from_mapping` and `BenchConfig.from_mapping` call first, once the
document is known to be a mapping and before anything else in it is parsed, so
a file written for another `benchtools` is refused with the versions. The file
is named by its path, else by its name, else "(unnamed)". It is
read as written, before the parameters are applied. It takes only the key
`benchtools`; anything else, or a block that is not a mapping, raises the
file's own error, `SpecError` or `BenchConfigError`. `VersionRequirement.parse`
reads the value: clauses separated by commas, each `==`, `>=` or `<` and a
version; a look-ahead in `_CLAUSE` refuses `<=`, `>`, `!=` and the like as
malformed clauses rather than reading `<` and a version `=0.05.0000`. `parse_version` reads a version, `0.05.0000` or its tag form
`v0.05.0000`, as a tuple of integers, and `satisfied_by` pads the two tuples
with zeros to one length and compares them, so `0.10.0000` comes after
`0.09.0000` and no package such as `packaging` is needed. A version the
installed `benchtools.__version__` does not satisfy raises
`ConfigurationError` naming the file, the requirement and the installed
version, before any instrument is opened; the command line reports it and exits
2. The requirement is kept, as text, in `TestSpec.requires` and
`BenchConfig.requires`.


#### RUN-DD-LIMITS — `limits.py`

`TextLimit` (#242) takes exactly one of `equals`, `one_of` and `matches`, with
`ignore_case` for any of them and a required `reason` for `matches`, which is
checked with `re.fullmatch` on the stripped text and compiled at load. A
`one_of` item that is a number compares only with a plainly written number;
a true, false, null or list item is refused, saying to quote ON and OFF; an
empty text is a value like any other. `Limit` refuses any bound, nominal or
tolerance that is not finite, on every path, a tolerance beside a saved value
included (`_optional_number`). `Expectation._limit_for`
builds it when the limit has `matches` or `one_of` or a text `equals`, and
refuses a numeric key beside them; `ignore_case` and `reason` on a numeric
limit are refused. `Expectation._deferred` keeps a limit whose `min`, `max` or
`one_of` items name saved values, checks it at load with the widest stand-in
for each, and `limit_against` builds it once the steps have run, refusing a
saved bound that is not finite and decoding a saved item read off a link.
`scale` and `format` beside a text limit, and `equals` with `nominal`, are
refused at load. An unresolved saved limit is reported as such, not as
`None`.

`Limit` supports `minimum`, `maximum`, `equals` with `tolerance` or
`tolerance_percent`, in any consistent combination, validated at construction.
`from_mapping` accepts `min`/`max`/`nominal` aliases because that is what reads
naturally in YAML, and ignores unknown keys because an expectation carries
name/unit/scale alongside them. `check()` returns a `LimitOutcome` carrying the
rendered limit text and, on failure, by how much the value missed. A `None` or NaN
value fails rather than passing.

#### RUN-DD-RESOLVE — `resolve.py`

Driver methods return whatever suits them: a float, a dataclass, a dict keyed by
channel, a tuple of records and a result object. `resolve_path` addresses into
that with a dotted path, trying each element as a mapping key (by string then by
int, because YAML gives keys as text while a channel-keyed dict uses ints), then a
sequence index, then an attribute, then a zero-argument method. This is the price
of AD-08 and is confined to this module.

#### RUN-DD-BENCH — `bench.py`

`InstrumentConfig` and `BenchConfig` model the bench; `Bench` holds the live
instruments. Drivers are selected from a registry by name (`register_driver`), so
a specification names data rather than code. Instruments connect on first use, so
a suite touching one instrument does not require the whole bench powered up, and
`close()` releases whatever was opened even after a failure. `require()` fails
fast when the bench lacks an alias the specification uses. `is_simulated` is true
when `--simulate` was given *or* every configured resource is a simulator, which
is what lets every report disclose it.

Before an instrument connects, each option its driver's `connect` declares as an
input file (CORE-DD-PATHS) is resolved against `BenchConfig.directory`, the bench
file's own directory (RUN-FR-007). A file found nowhere is passed on unchanged and
the locations searched are logged as a warning, since a simulator may never read
it and the driver that does says what is missing. A bench built in code
(`BenchConfig.simulated`) has no directory, and the search starts at the working
directory.

`describe_instruments()` asks every instrument the run actually opened what it
is - driver, model, serial number, resource, and the firmware build where the
instrument reports one - and is called *after* the run rather than before, so an
instrument the suite refreshed in setup is recorded as the one that produced the
measurements. It never opens an instrument to describe it: doing so would change
what the run did. An instrument that will not identify is recorded with an
`identity_error` rather than dropped, because silence about the bench is worse
than a recorded failure.

Event-log names (RUN-FR-008, AD-28): `InstrumentConfig.event` is the bench's
name for an instrument, validated and unique within the bench. `name_events`
takes the specification's, renaming any instrument already open;
`event_source_for` resolves specification, then bench, then the driver's
`EVENT_SOURCE`; `check_event_sources` refuses two instruments a run uses that
would share a name, defaults included. `get` connects inside `connecting_as`,
and `describe_instruments` records each instrument's `event`.


#### RUN-DD-RESULTS — `results.py`

`Status` (PASS/FAIL/ERROR/SKIP) with a `severity` ordering and a `worst()`
aggregator, so roll-up from measurement to step to case to run is one rule applied
at each level. `MeasurementRecord`, `StepRecord`, `CaseRecord` and `RunRecord` are
plain data with `as_dict()`; `RunRecord.requirements_verified` groups cases by
requirement and reports the worst outcome of each. `RunRecord.instruments` holds
what the bench said it was, keyed by alias (RUN-FR-037): a measurement without
the instrument that made it is not evidence, and for a programmable instrument
the firmware build decides whether the number means what it appears to mean.
`RunRecord.benchtools` is the `benchtools` version that made the run, by
default the installed `__version__`; `benchtools_ref` and `benchtools_dirty`
are the git commit of the package and whether it had changes (None and False
for an installed package that is not a checkout); `requires` maps
`specification` and `bench` to the requirement each stated. `as_dict` writes
all four (RUN-FR-072, #239).
Report writers read only these, so a new format needs no change to the engine.

#### RUN-DD-RUNNER — `runner.py`

The built-in `compute` step (`_action_compute`, `COMPUTE_OPERATIONS`, #242)
makes one number from `a` and `b`, references resolved by the runner as for any
step: `difference`, `absolute_difference`, `sum`, `product`, `ratio`. A value
read off a link as text or bytes is read as a number; an input or a result that
is not finite is refused.

`BenchRunner` resolves each step's `do:` to a bound method on a bench instrument —
rejecting private names, and on an unknown name listing what is available — calls
it, extracts the declared measurements and checks them. A `BenchToolsError`, a
`TypeError` from wrong arguments, or any other exception becomes an **error**; a
measurement outside its limit becomes a **failure**. Setup failures abort the
suite; teardown runs in a `finally`. `BUILTIN_ACTIONS` holds actions not bound to
an instrument (currently `sleep`, so a settling time is stated explicitly rather
than hidden in a driver).

A `do:` that names a **property** rather than a method is read when the step
runs, and rejects `with:` arguments (RUN-FR-036). Refusing properties would
force a driver to wrap `firmware_version` in a `get_firmware_version()` for the
runner's benefit, which is the tail wagging the dog; reading it at resolution
time would report the value from before the step rather than at it.

After references are resolved, each argument the bound method declares as an
input file (CORE-DD-PATHS) is resolved against the directory of the
specification being run (RUN-FR-017). A file found nowhere is a
`ConfigurationError` naming the action, the argument and every location
searched, and so a step **error**.

The runner writes its progress as structured records through `log_event`
(RUN-FR-060, #135): `run_start` with the plan from `_plan` - the whole tree,
each test case marked selected or not - then `case_start`/`case_end` per test
case (a test case not selected has only `case_end`), `step_start`/`step_end`
per step with `phase` (`PHASE_SETUP`, `PHASE_TEST`, `PHASE_TEARDOWN`), `case`
and `step` indices, and `run_end` with the verdict, in a `finally`, so a run
refused before setup still starts and ends in the log. The `run_start` plan
also names the bench, whether it is simulated, the plugins, the `benchtools`
version, commit and changes, and the `requires` stated (RUN-FR-072).
`benchtools_source` finds the commit with `plugins.source_ref` on the package's
folder, and only when git tracks its `__init__.py` there, so a package
installed inside another repository's tree is not given that repository's
commit: a development checkout reports the last release's version number, and
the commit is what tells one build from another. Step records are DEBUG,
the rest INFO. `_execute_step` returns the record with the resolved arguments
and the result, which `run_step` puts in `step_end`.

`run(spec, selection)` runs only the test cases named in `selection`; empty
runs them all (RUN-FR-059). A test case left out gets a `CaseRecord` with
status SKIP and `skip_reason` `NOT_SELECTED` ("not selected"), so the record
lists every test case and says why one was not executed. Setup and teardown run
regardless. `check_selection(specs, selection)` raises `SpecError` for a name no
specification contains, naming the test cases there are; the command line calls
it before the bench is opened. `RunRecord.selection` carries the selection into
the JSON record, the markdown header and the JUnit properties.

#### RUN-DD-CONTROL — `control.py`

`RunControl` holds what an operator has asked of a run and where the run is,
under one `threading.Condition` (RUN-FR-061 … -065, #136). The runner calls
`begin(suite, validator)`, `checkpoint(phase, case, step)` before every step,
and `finish()`; the server's threads call `request(message)`.

- `checkpoint` records the position, then waits while paused and nothing is
  pending, and returns the pending `Command` - `ABORT`, or `RESTART_FROM` with a
  target - or `None`. In teardown (`interruptible=False`) it only records.
- `request` validates and accepts: an unknown command, no run, anything but
  status in teardown, a restart in setup, pause when paused, resume when not, and
  a second abort are refused with the reason. `restart_test` becomes
  `RESTART_FROM` the current test case, step 0. A restart target is checked by
  the runner's validator. Every request is logged as `control`, and every action
  the runner takes as `control_applied`.
- `ControlServer` is a `socketserver.ThreadingTCPServer` bound to `HOST`
  (127.0.0.1) only, one JSON request and reply per line, requests longer than
  4 KiB refused. Port 0 binds a free port; `start` logs `control_listening`.

In the runner, `run_steps` calls `checkpoint` before each step and raises
`_Interrupted` with the steps done for a command. `_run_tests` replaces the
plain loop over test cases with one that obeys it: on abort the interrupted
test case is an ERROR, `ABORTED`, and the rest SKIP with that rationale; on a
restart `_restart` drops the records at or after the target that will run again,
marks test cases jumped over `SKIPPED_BY_OPERATOR`, and `run_case(case, index,
first, kept)` resumes at the target step with the earlier steps' records kept.
After the last test case it checks once more, so a restart asked during the last
step is honoured and a pause holds the run before teardown. `_restart_refusal`
walks the steps from the target on, with `_references_in` finding each saved
name a step's arguments and expectations use, and refuses a name neither saved
nor saved earlier in that walk. An abort in setup becomes the setup error.

`READ_SETUP` (#157): `request` sets a flag, not a pending command, so it neither ends a pause nor competes with an abort. `checkpoint` returns it when nothing else is pending; the runner calls `_read_setups` - `read_setup` on every connected instrument that has one, a failure logged as a warning - then checks the checkpoint again and runs the step. After the last test case it does the same and carries on. Refused in teardown and with no run (RUN-FR-066).

#### RUN-DD-REPORT — `report.py`

`write_json` (lossless), `format_markdown`/`write_markdown` (verdict, then
requirements, then problems, then all measurements; simulation disclosed), and
`write_junit` (a limit failure is `<failure>`, an execution error is `<error>`, the
requirement is the classname). `summary_line` gives a one-line console or commit
status; a simulated run's line says `(simulated)` after the verdict, as every
report file does (RUN-FR-006, #431).

The markdown report carries an **Instruments** table - alias, driver, model,
firmware, resource - from `RunRecord.instruments`, omitted when the run recorded
none. It sits with the verdict rather than in an appendix: whoever reads the
numbers needs to know, on the same page, which dongle and which firmware build
produced them.

The Instruments table carries each instrument's event-log name, so a line in
the event log can be traced to the instrument in the report (RUN-FR-008).

The markdown summary has a `benchtools` row and the JUnit properties a
`benchtools` property, written by `benchtools_text` - the version, then the
commit's first 12 characters and "with uncommitted changes to benchtools" when
the package folder has any (changes elsewhere in the checkout are not
counted), or "not a git checkout" - and a `Requires benchtools` row and a `requires benchtools, <file>`
property for each stated, written by `requires_text` (RUN-FR-072, #239).

The Parameters row and the `parameter <name>` properties write each value
through `parameter_text`. An integer parameter named `address` or ending
`_address` is written `0x%08X`, since addresses are always shown in hex
(the owner's rule of 2026-12-10, #239). The first Kepler reference run's
report gave `id_address = 268439680`. A text value, such as a BLE address,
is written as it is. The JSON record keeps the number.


#### RUN-DD-CLI — `cli.py` and `benchtools/cli.py`

`benchtools run` takes one or more specifications, a `--bench` or `--simulate`,
and report destinations; with several specifications the report paths are suffixed
so they do not overwrite. Exit status is 0 pass, 1 failure or error, 2 usage.
`benchtools/cli.py` dispatches `run`, `scope`, `drivers` and `backends` by name
rather than nesting argparse parsers, so each tool keeps its own complete
`--help`.

---

### 5.13 VIEW — `benchtools.viewer`

#### VIEW-DD-STATE — `state.py`

`RunState.apply(record)` dispatches on the record's `kind` to `_on_<kind>`;
a record without one changes nothing (VIEW-FR-003). `run_start` resets the
state, keeps the plan's suite, source, bench, simulation, selection,
requirements, parameters, and the `benchtools` version, commit, changes and
`requires` (#239), and builds the tree
from the plan - setup, test cases (PENDING, or NOT
SELECTED), teardown - each step described by `describe_step`, which writes the
instrument alias upper case, the method in words and each argument as `name
value`, a saved-value reference as `<name>`, or uses the step's description.
`step_start`/`step_end` and `case_start`/`case_end` update the step or test
case they name by phase and index; a step beyond the plan is added, for a log
attached without its `run_start`. `case_start` with `first_step` returns the
steps from there to PENDING. `control_listening` records the control port;
`control_applied` records the position and pause, and a restart returns later
test cases to PENDING. `snapshot()` is a deep copy, so a server thread can
serialise it outside the lock.

#### VIEW-DD-SERVER — `server.py`

Device plugins (VIEW-FR-047, #238; `plugin_panels.py`): the hub keeps a fresh
state per plugin panel for each log it follows (`dut_panels`), feeds each
received frame to every one, and serves one by name at `/api/panel`.
`/api/plugins` lists the plugins and their panels' scripts, which
`static/plugins.js` loads after the page's own; `/plugin/<plugin>/<file>`
serves a file from a panel's static folder and nothing outside it. A run
started from the page loads its specification's and bench's plugins
(`run_plugins`, then `Hub.plugins`, which starts new panels); a followed log's plugins are not
loaded, because a plugin runs code: `missing_plugins` names them in
`/api/plugins` and logs the `--plugin` that would load them. `plugins.js`
looks again every 5 s and loads each script once.

Everything the viewer shows of one device is its panel's (#303). A panel
(`Panel`) lists its tabs on the RF page; `/api/plugins` gives them, and
`plugins.js` adds a button per tab, `<panel>.<tab>`, before ST GUI. The RF page's
tabs are a registry in `app.js` (`registerRfView(id, {element, load})`):
Frames and ST GUI register themselves, a panel's script registers its tabs, and
the page calls `load(entered)` when a tab is chosen, every second while it
shows and when the sensor changes; a tab whose script has not loaded shows a
note. `GET /api/panel?name=&sensor=&...` passes the request's other parameters
to the panel's `view` as options (`panel_call` checks them against its
signature: an option it does not take is a 400 naming it). `POST /api/panel`
`{name, action, sensor}` calls the panel's `action`; a panel without one, or
an action it refuses, is a 400. `Hub.panel_reports(sensor)` asks each panel's
`report` for its sections; one that fails is logged and left out. The
`/api/sensor`, `/api/twf`, `/api/diagnostics` and `/api/diagnostics/reset`
endpoints are gone: they were Kepler's.

`Hub` follows one event log with `EventTail`, on a thread polling every 0.2 s.
Under one condition it appends each record with a sequence number (the last
`KEEP_RECORDS`, 5 000, are kept), applies it to `RunState` and notifies
waiters. `follow(path, port)` starts afresh on another log and bumps the
generation. `since(sequence, generation)` returns, under the same lock, the
current sequence and generation, the records after *sequence* (all when the
generation changed) and the state, so a record is never counted seen without
being returned (VIEW-FR-005).

`ViewerServer` is a `ThreadingHTTPServer` on `HOST`. `_Handler` refuses any
request whose `Host` is not `127.0.0.1`, `localhost` or `::1`, and any POST
without `X-Benchtools: 1` (VIEW-FR-002). `GET /` and `/static/<file>` serve the
page from `static/`, refusing a path resolving outside it. `/api/events` writes
`reset`, `record` and `state` events, then waits on the hub, with a keep-alive
comment every 15 s. `/api/control` sends the request with `send_control` to the
control port - given on attach, else announced in the log - and returns the
runner's reply, 409 without a port and 502 when the runner does not answer.
`/api/attach` follows another log. `Catalogue` lists specification files
(`.yaml`, `.yml`, `.json`) with their test cases and warning, or why one will
not load, and bench files. `Launcher.start` checks the request against the
catalogue - specification, bench, test cases, the warning acknowledged on
hardware - refuses a second run while one it started is in progress, and runs
`python -m benchtools run` with `--event-log`, `--control 0`, `--json`,
`--markdown`, `--test` for each test case ticked and `--acknowledge` when
acknowledged, its console to a file beside them (VIEW-FR-007, -008).

**From another PC (#141).** `ViewerServer` takes `token`, `read_only` and `tls`, and refuses a non-loopback host (`is_loopback`) without a token. With a token, `_authorised` compares the presented token - `Authorization: Bearer`, else the `benchtools_view` cookie - with `hmac.compare_digest`, and refuses with 401; the Host check is then skipped, the token being the guard. `GET /?token=` with the right token (`_sign_in`) sets the cookie (HttpOnly, SameSite=Strict, Secure under TLS) and redirects to `/`. `_post_refusal` refuses, in order, a missing token, a read-only viewer, and a missing guard header or wrong Host. `tls` wraps the listening socket. `main` makes a token with `new_token` (32 random bytes) for a non-loopback `--bind`, prints the address with it, flushed, and warns when it is plain HTTP. The POST API is a table of handlers (`_POST_API`) like the GET API (VIEW-FR-025 … -027).

**A client that goes away (#294).** `ViewerServer.handle_error` replaces `socketserver`'s, which prints a traceback to stderr. When the error being handled is one of `_CLIENT_WENT_AWAY` - `ConnectionAbortedError`, `ConnectionResetError` or `BrokenPipeError`, or over `--tls` `ssl.SSLEOFError` or `ssl.SSLZeroReturnError` - it logs one WARNING line with the client's address and the error: a browser tab closed while loading, or a probe that is not HTTP answered with an error it does not wait for. It is a warning because `main` sets the log level to WARNING, so an INFO line would never be printed. Any other error goes to the default handler, traceback and all (VIEW-FR-046).

#### VIEW-DD-TRAFFIC — `traffic.py`

`classify(text)` names a line `sent` (`>> `, `> `; a GDB/MI token stripped),
`received` (`<< `, `< `, `console `), `event` (`< +`, `async `, `rtt: `) or a
`note` (VIEW-FR-010). `Traffic.feed(record)` skips the runner and structured
records, notes each source's driver from its logger, and keeps per source a
deque of the last `KEEP_EXCHANGES` (2 000) entries. A sent line opens an
exchange and becomes the source's open one; a received line joins the open
exchange - setting `reply_t` and `ms` on the first - however many events came
between; with none open it is `unasked`. `view(t0, t1, limit)` copies, per
source, the entries whose command was sent within the window, or the latest
*limit*. `PsuPanel` and `JlinkPanel`, ported from the Embedded Test Bench monitor's
`sources.py` (#82), rebuild the front panels from the same lines and give
`rows()`; `panel_for(logger)` picks one by driver (VIEW-FR-011).

`Hub._apply` feeds every record to the state, the traffic and the source's
panel - created from the first line whose logger names a driver, since the
first may be the transport's - and starts traffic and panels afresh on
`run_start`. `Hub.instruments(t0, t1)` returns both; `GET /api/instruments`
serves it, `?t0=&t1=` refused unless finite numbers (VIEW-FR-012).

#### VIEW-DD-RADIO — `radio.py`

`RfFrames.feed` takes `rf_packet` records (S2LP-FR-080): a transmitted packet
is counted as sent; a received one is decoded with the plugins' decoders (`plugins.decode`) if the
driver did not, its problem stated when the radio rejected it or it would not
decode, and appended to a deque of `KEEP_FRAMES` (1 000) with a one-line
summary of its fields - the `frame_summary` hook's of the plugin whose
decoder read the frame, so that with two device plugins each describes its own
frames, else `plain_summary`. For a record whose decode names its decoder
(`decoder`, #340) that plugin is `Registry.plugin_of_decoder`'s and the frame
is not decoded again; for a record with no decode, one from an older log that
names none, or one naming a decoder no loaded plugin provides, it is
`Registry.decode_with_plugin`'s, decoding the bytes, every plain value but the type
and sender. Per sensor it keeps the frames heard, last time, RSSI and the latest
frame of each type with the fields that plugin's `sensor_fields` hook picks
(none without one, #303). A hook that raises does not stop the view.
`view(sensor)` filters to one sensor (VIEW-FR-013, -014).

`BleAir.feed` takes the dongle session's `< +event key=value ...` lines,
parsed by `parse_fields` (integers as numbers): `adv` and `sensor` update a
device table by address - name, adverts, RSSI latest and mean, first and last
board time in microseconds - and `adv` reports go to their own deque; other
events (`scan`, `conn`, `disc`, ...) to the event list. `view()` gives each
device's mean interval as the board-time span over the adverts less one
(VIEW-FR-015). `Hub.radio` and `Hub.bluetooth` serve them, the latter with the
dongle's exchanges from VIEW-DD-TRAFFIC, at `/api/radio?sensor=` and
`/api/ble`.

#### VIEW-DD-GRAPHS — `graphs.py`, `static/graphs.js`

`Readings.feed` keeps every `reading` record with a numeric value and a time,
keyed `<source> <quantity>[ ch<n>]`, `KEEP_POINTS` (5 000) per series;
`charts()` groups them one chart per unit, titled from `UNIT_NAMES`
(VIEW-FR-016). `advertising(adverts, address, expected_ms)` picks the device
heard most unless one is named, takes its adverts with a board time, and gives
three charts with `x: "dongle"`: the interval between consecutive adverts in
ms, the interval less the expected period or the median, and RSSI - each at
seconds on the dongle's clock from its first advert, because the dongle reports
adverts in batches and the host's times bunch together (VIEW-FR-017).
`step_markers(state)` lists each started step's start time and name. `Hub.graphs`
serves all three at `/api/graphs?ble=&expected_ms=`, the latter refused unless a
finite number.

`graphs.js` draws each chart as SVG with no library: `niceTicks` gives round
y-ticks covering the data (and zero for a delta chart), x-ticks on the host's
clock to the places the step needs, or seconds on the dongle's; 2 px lines in
the categorical palette's fixed order, points when there are few, a legend
above when there are several series and the series named in the title when one;
dashed step markers with their name as a tooltip, on charts of the host's
clock only; a crosshair and tooltip with each series' nearest value. The
palette (`--series-1` … `-8`, light and dark) passed the dataviz palette
validator on both surfaces; its light-mode contrast warning is answered by the
legend and the hover values (VIEW-FR-018).

#### VIEW-DD-TAGS — `tags.py`

`Tagger.tag(record)` gives every record, as the hub reads it and before
anything else sees it, `record["tags"]` (VIEW-FR-020, -021): `kinds` -
`rf_rx`/`rf_tx` for `rf_packet` by direction, `reading`, `runner` for
`run_`/`case_`/`step_` records, `control`, `ble_adv` for a dongle's `< +adv` line;
`sensor` from `sensor_of` - a frame's decoded sensor ID, decoding the payload
if the driver did not, or the six hex digits after the dash in a BLE line's
`name=`; and `test`, the run and test case in progress, `"<run>. <suite> >
<test case>"` with `setup` and `teardown`, moved on by `run_start`,
`case_start` and a teardown `step_start`, cleared after `run_end`. A test case
not selected tags its own `case_end`. `Tagger.tests` lists every label in
order, and the state snapshot carries it as `tests`.

#### VIEW-DD-STEPEVENTS — `step_events.py`

`StepEvents.feed(record)` sees every record in log order, as `Hub._apply` reads
it (VIEW-FR-048). A `step_start` names the step - phase, test case (for a
`test` step only) and index - and starts it afresh with its start time and a
deque of `KEEP_STEP_RECORDS` (5 000); every record after it goes to that step,
a record pushed out of a full deque counted in `dropped`, until the step's
`step_end` sets its end time, or `run_end` ends it. The start and end records
themselves are not kept: the step's row holds what they say. The run as a whole
keeps at most `KEEP_RUN_RECORDS` (50 000), counted in `total`: past it, the
steps that started longest ago - `steps` holds them in the order they last
started, a step that runs again moved to the end and its old records taken out
of `total` - lose their oldest records first, each counted in its step's
`dropped`. `run_start` forgets every step and sets `total` to 0. A record belongs to a step by its place in the log, not by
its time, so a record stamped inside a step but logged after it is not the
step's: the runner runs one step at a time, and the log is the order in which
things were recorded. `view(phase, case, step, started)` lists the step's
records with `t`, `dt` (seconds from the step's start), `source`, `level`,
`kind`, `text` and a `category` - `error` or `warning` by level, then `frame`
(`rf_packet`), `measurement` (`reading`), `runner`, `control`, and otherwise
`command`, `reply`, `event` or `note` by `classify` (VIEW-DD-TRAFFIC); and none
when *started* is not the start the records were kept from.

`step_view(state, events, phase, case, step)`, which `Hub.step` calls under the
hub's lock, finds the step in the run's state - `ValueError` when there is
none - and returns a copy of it, with its measurements and their limits, and
its records from `StepEvents.view` given the state's start time, so a step that
`case_start` or `restart_from` has marked to run again (its `started` cleared)
shows none. `GET /api/step?phase=&case=&step=` serves it, `step_query` reading
the query: a phase that is not `setup`, `test` or `teardown`, a step or test
case index that is not a whole number, and a step the run does not have are
refused with 400. It is the same for a run followed live and a finished log
opened with `--event-log` or attached: the hub reads both the same way.
`Hub.follow` takes each view it rebuilds for a new log - `_PER_LOG`, the step
events among them - from a new hub, so the list is made in one place.

#### VIEW-DD-STATUS — `status.py`, `static/status.js`

`InstrumentStatus.feed` keeps per source (not `TEST`, `BENCH` or the runner's
records) whether the link is open - from the transport's `opened`/`closed`
lines, open if first seen otherwise - the time, level and text of its last
record; `view(now)` gives each a state: `closed`, `error` or `warning` by the
last level, `silent` after `SILENT_AFTER_S` (30 s), else `ok` (VIEW-FR-022).
`progress(state)` counts, from the run's state, the steps to run - setup, the
steps of test cases neither not selected nor skipped, without the unrun steps
of a test case already ended, and teardown - and those done; names the test
case at the position, or the phase; and, while running and once
`MIN_STEPS_FOR_ESTIMATE` (3) have a duration, sums `_expected` over the
remaining steps: the last duration of the same action with the same arguments,
else the action's mean, else the mean of all (VIEW-FR-023, -024).
`Hub.status(now)` serves both at `/api/status`.

`status.js` polls it every second and draws the fixed footer on every page:
the state badge, the test case, "Steps n / m", "About … left" or "Time left:
estimating", and a chip per instrument with a status-palette dot, its name and
"ok"-time or its state in words, its last line as the tooltip.

#### VIEW-DD-KEPLER — `plugins/kepler/panel.py`, `view.py`, `static/kepler.js`, `static/kepler.css`

Moved into the Kepler device plugin (#238), as its panel `kepler`; the page loads `kepler.js` from `/plugin/kepler/`, and asks `/api/panel?name=kepler` for the view.

Since #303 the panel is `KeplerPanel`, which holds every rf_monitor screen -
`KeplerView` (below), `SensorSeries`, `TwfAssembler`, `Diagnostics` and
`SyncTracker` (VIEW-DD-SENSOR, -TWF, -DIAG) - feeds each frame to all of them,
and lists its tabs (`TABS`): Latest Data, Config, Identification, Environment,
Short Interval, Ticks, TWF, Diagnostics, Sync. `view(sensor, tab, axis,
buffer)` gives a tab's data, and refuses a tab it does not have with a
`ValueError` (a 400); `action("reset", sensor)` resets the Diagnostics;
`report(sensor)` gives the report's Kepler sections as data (VIEW-DD-REPORT).
`kepler.js` builds the tabs' elements itself, registers them with
`registerRfView`, and loads `kepler.css`, the colours of the frame types and
byte roles. The plugin's `frame_summary` (a CONFIG frame's parameters by name,
the header left out) and `sensor_fields` (`SUMMARY_FIELDS`) hooks give the RF
page's summaries.

`RfFrames` now remembers the frame its last `feed` added (`last_frame`), and
the hub hands it to `KeplerView.feed`, which keeps the last `KEEP_LATEST` (500)
frames with `byte_roles` (bytes 0-6 header, 7 type, 8 permute control when the
frame has one, the counter at 8 or 9, the rest payload; a V10.00 TWF frame,
whose `permute_implied` is set, has no permute control byte and its counter at
8, and `header_rows` shows its order as "Distance (none sent; the firmware's
order)", #313), `header_rows` and
`payload_rows` - every decoded field not the header's, ticks also as
DD:HH:MM:SS, a CONFIG frame's parameters by name with their units; per sensor,
each configuration parameter's latest value, keyed by the parameter the
firmware's mapping says the slot carries (S2LP-FR-081); and per sensor its last
VERSION frame. `view(sensor)` gives the latest 50 frames, the 60-row
configuration table with block, unit, time, and `disabled` for an enable set
to 0, the `CONFIG_GROUPS` summaries, and the identification - of the sensor
chosen, or the first heard (VIEW-FR-028 … -030). `/api/panel?name=kepler&sensor=` serves
it. The frames list's summary names a CONFIG frame's parameters and leaves the
product out.

`kepler.js` fills the Latest Data, Config and Identification tabs from
`/api/panel?name=kepler&tab=`, every second while one is shown; Latest Data has
its own pause, holding the newest reply until resumed.

#### VIEW-DD-SENSOR — `plugins/kepler/series.py`

`SensorSeries.feed` takes each frame `RfFrames` adds (as `KeplerView` does) and
keeps, per sensor, `KEEP_POINTS` (1 000) per series. A copy is plotted only if
it is the first heard of its frame: repeat 0, or a later repeat more than
`REPEAT_WINDOW_S` (1 s) after the last plotted frame of its type (and, for TWF,
packet) - so a lost first copy is replaced by the next, and no frame is
plotted twice, where rf_monitor plotted every copy. Temperature and battery
(VERSION's loaded battery) from ALIVE, TWF and VERSION; from ALIVE, per axis,
acceleration RMS and peak to peak through `to_mg` and velocity through
`to_mm_s` - full scale `8 << si_scale` g, `32767 / full scale` counts per g,
mg `raw * 1000 / cpg`, mm/s `raw * 10 / cpg` - each point keeping its raw
count, and the ticks; from TWF, its three SI values by SI type (0 acceleration,
1 velocity, 2 peak to peak, 3 magnetometer frequency, 4 amplitude, both
counts). `view(sensor, axis)` gives the Environment, Short Interval and Ticks
charts, the tick delta `max(0, next - this)` (VIEW-FR-031 … -033).
The Kepler panel serves it, `/api/panel?name=kepler&tab=environment` (or
`short`, `ticks`) `&axis=` (#303; it was the viewer's `/api/sensor`). The RF
page's Environment, Short Interval (with an X/Y/Z selector) and Ticks tabs draw
them with
`lineChart`, whose tooltip adds a point's raw count; Zoom in and out halve or
double the span about the time last hovered, and Reset restores it.

#### VIEW-DD-TWF — `plugins/kepler/twf.py`, `benchtools/analysis/spectrum.py`

`TwfAssembler.feed` keys a TWF frame by sensor, buffer - B when the param's
`twfb` bits are set - and axis, and keeps a `_Capture` per key: packet count,
permutation, TWF scale, ODR (`odr_hz`), and the samples per `(packet,
version)` - the version being the repeat under the polynomial, 0 otherwise,
where copies are the same. A different packet count or permutation, or packet
0 after the capture completed, starts a new one; a completed capture is kept
as `complete`. `_Capture.waveform` places each sample at the plugin's own
`tables.twf_sample(method, packet, slot, N, version)` (#303; the viewer's
assembler asked for it through a hook) in mg at `(8 << twf_scale) * 1000 / 32767` per
count, `None` where unheard (VIEW-FR-034). `spectrum`, in
`benchtools.analysis.spectrum` because it names nothing of Kepler's, fills
gaps with
`fill_gaps`, applies a Hann window, and gives `|X(k)| * 2 / N` per bin -
NumPy's `rfft`, else `_fft` (radix 2) or a direct transform for a length that
is not a power of two (VIEW-FR-035). `view(sensor, buffer, axis)` falls back to
the other buffer and gives the waveform with its gaps as nulls, the spectrum
and the reception figures, signal Excellent ≥ 99 %, Good ≥ 95, Fair ≥ 80,
else Poor. The Kepler panel serves it,
`/api/panel?name=kepler&tab=twf&buffer=&axis=` (it was `/api/twf`).

Three choices differ from rf_monitor, each from the firmware (#151): the
buffer is the frame's, not guessed by alternation; the scale is the TWF scale,
param bits 13:12, not the SI scale; the ODR is decoded from its code. The RF
page's TWF sub-tab draws the waveform and spectrum with `lineChart`, which now
breaks its line at a null, draws only what is inside its span (clipped), and
labels a numeric x-axis in its unit; Zoom in/out/Reset act on the waveform
within the capture (VIEW-FR-036).

#### VIEW-DD-DIAG — `plugins/kepler/diagnostics.py`

`Diagnostics.feed` keeps, per sensor and frame type (`UNKNOWN` when the type
is missing), a `_TypeStats`: packets; frame times - a copy starts a frame when
it is copy 1, or more than `BURST_GAP_S` (1 s) after the last frame - and the
last ten with their deltas; and the burst - the copies heard and the total the
counter states. A burst closes at the next copy 1, when every copy is in, or
when `BURST_GAP_S` passes with none, adding the total to `expected` and the
copies missing to `dropped`; one still arriving is not counted yet. `view`
closes a quiet burst at "now", the latest frame time, and gives the gaps'
mean, population standard deviation, and the shortest and longest with the
times either side (VIEW-FR-037, -038). `reset(sensor)` clears.

`SyncTracker.feed` takes CMD frames by the sensor's ID - REQ_LORES starts
afresh; each parameter names a phase - and RESPONSE frames by the echoed
sensor ID: LORES sets a deadline `t + timer/1000`, HIRES `t + timer/1e6`, with
the slot. `view` gives each sensor heard within `SYNC_IDLE_S` (1 200 s) of
"now" its remaining times and a state - `nack`, `hires` or `fired`
(VIEW-FR-039). Both are timed by the frames, not the viewer's clock: rf_monitor
anchored them to when it processed a frame, so a replayed log's countdowns
meant nothing. The Kepler panel serves both,
`/api/panel?name=kepler&tab=diagnostics` (or `sync`), and `POST /api/panel`
with action `reset` resets (#303; they were `/api/diagnostics` and
`/api/diagnostics/reset`). The RF page's Diagnostics sub-tab draws the
period table (a row's tooltip naming the frames either side of its extremes),
Reset, Auto/Hold and the last ten; Sync the table with its states coloured.

#### VIEW-DD-REPORT — `report.py`, `static/notes.js`

`NotesStore(event_log)` reads and writes `<event log>.notes.json` - fault,
findings, when saved - each note text of at most `MAX_NOTE` characters; with no
event log `save` refuses, and a damaged file reads as empty (VIEW-FR-040).
`GET /api/notes` reads them; `POST /api/notes` saves them, guarded like every
change and so refused by a read-only viewer.

`build_report(hub, sensor)` writes one HTML document with its CSS inline and no
script: when made, by which `benchtools`, from which log, which sensor; the
notes, escaped; the run - with the `benchtools` that ran it and the
`requires` stated, from its `run_start`, written by RUN-DD-REPORT's
`benchtools_text` and `requires_text`, or "not recorded" and "none stated" for
a log written before #239 (RUN-FR-072) - and its test cases; and each panel's sections, from `Hub.panel_reports`
(#303). A panel gives a section as a title and blocks - a table, charts, one
chart, a heading, preformatted text or a note - and `_block` draws each. The
sensor named is the first panel's choice, and when it differs from the one
asked for every panel is asked again for it, so the whole report is of one
sensor. The Kepler panel's sections are the
identification, the Environment, Short Interval (Z) and Ticks charts, each TWF
buffer and axis with its waveform and spectrum, the configuration parameters
received, the period statistics and the latest frames as text (VIEW-FR-041).
With no plugin loaded the report holds the notes and the run alone. `svg_chart`
draws a chart as SVG without a script - gridlines, round ticks, the time or a
unit on the x-axis, a line per series broken at a gap. Print CSS keeps charts
and tables whole (VIEW-FR-042). `GET /api/report?sensor=&download=1` serves it,
as an attachment when asked. The page's Notes & report tab saves the notes on
change and offers Download and Print / save as PDF, which opens the report and
the browser's print dialogue.

The sensor graphs are now in time order whatever order their frames were read
in, which a report from a log stitched together showed was needed.

#### VIEW-DD-STGUI — `st_gui.py`, `static/stgui.js`

`StGui.feed` keeps the latest `rf_setup` record per source, its register keys
back to addresses. `read_setup` logs the keys in hex (`"0x5A"`, #239). A key
in decimal text, as logs before #239 have it, is still read. `rf_setup_rows`, `register_rows` and `regs_text` are ported
from the Embedded Test Bench monitor's `sources.py`: the RF setup in sections, the
registers with fields and a `changed` flag for a writable register off its
reset value, and the register file of every changed writable register.
`st_row` lists a frame as ST's GUI does, a CRC failure (error 2) as "Packet
lost. CRC error". `Hub.st_gui_screen` and `Hub.registers_file` serve
`/api/stgui` and `/api/stgui/regs` (400 before any setup is read); `POST
/api/stgui/refresh` sends `read_setup` to the runner's control channel, so the
port stays with the run (VIEW-FR-043 … -045). The RF page's ST GUI sub-tab
lays them out as ST's GUI does: setup and frames on the left, registers on the
right, each register row expanding to its fields.

#### VIEW-DD-PAGE — `static/index.html`, `app.js`, `app.css`

The Event log tab has Pause/Resume - records arriving while paused are held in `heldBack` and counted, and added on resume - a checkbox per instrument, "Show only" checkboxes per kind (any checked restricts to those), a sensor selector of the sensors seen, and a test selector shown when there are two or more; `shown(record)` applies all of them. One page, seven tabs: Run, Instruments, RF, BLE, Graphs, Event log, Start / attach. RF shows a sensor selector, the sensor table and the frames, a frame's decode on selecting it; BLE the device table, events and the dongle's exchanges; both polled every second while shown. The Instruments tab shows the front panels, a button per source with its count, and that source's exchanges - time, sent, replies, milliseconds - polled every second while shown; a step's text on the Run page, once it has started, opens below it (`toggleStep`) the step's measurements - measured, expected, verdict, reason - and the events recorded during it from `/api/step`, each with its time from the step's start, source, category and text (`stepPanel`); an open step is fetched again every second while it runs, and when it starts again (VIEW-DD-STEPEVENTS). `app.js` opens an
`EventSource` on `/api/events`, keeps the latest state and up to 3 000 records,
and redraws on the next animation frame. The Run page draws each group's
status dot, name, requirement and reason, and each step's text, duration,
result or saved value, measurements and error; a ↻ on each test step restarts
from it. Buttons are enabled from the state: pause when running and not paused,
resume when paused, restart test case in a test case, none in teardown or
without a control port. Abort asks for confirmation. The Event log page shows
time, source and text, with a checkbox per source. The start form fills from
`/api/catalogue`, shows a specification's warning, and sends the ticked test
cases, or none when all are ticked. Colours are CSS variables with a dark set
under `prefers-color-scheme`; the layout narrows to a phone's width without
scrolling sideways.

### 5.14 Dynamic design

This section gives the behaviour over time of the units that hold state or
keep time. §5.1 to §5.13 say what each unit is. This section says what each
unit does over time: the states it moves through and the messages it
exchanges. Each diagram is drawn from the code and names the class and
methods that implement it. A timing value is cited by the name of its constant.
A literal default parameter is cited by parameter name and value.

Units not listed here hold no state between calls beyond their configuration,
or the state they hold is a cache whose behaviour §5 already describes.

#### 5.14.1 J-Link probe: attach, halt and run, reset

Unit: **JLINK-DD-PROBE**. Class `JLinkProbe` (`jlink/probe.py`). The driver
tracks `_attached` and `_halted`. GDB has its own view of the core, and the
driver keeps that view in line with the core.

```mermaid
stateDiagram-v2
    [*] --> Detached : connect()
    Detached --> Halted : attach() - target-select, monitor halt, flush register cache
    Halted --> Running : run() / resume() - exec-continue
    Running --> Halted : halt() - exec-interrupt, wait_for_halt()
    Running --> Halted : breakpoint or step - wait_for_halt()
    Halted --> Halted : reset(halt=True) - monitor reset, monitor halt, flush
    Halted --> Running : reset(halt=False) - monitor reset 0, flush, run()
    Running --> Halted : reset() first calls _stop_if_running()
    Halted --> Detached : close() - monitor go unless leave_halted, target-detach
    Running --> Detached : close() - target-detach
```

**The rule.** GDB does not see what a `monitor` command does to the core. It
also does not see what happened before it attached. After an attach, and after
any `monitor` command that changes the core, GDB's view must be
re-synchronised before a register is read or the core is resumed:

- `attach()` sends `monitor halt` and then `_flush_register_cache()`
  (`maintenance flush register-cache`). An earlier client may have left the
  core running with `monitor go`. GDB would then take a running core for a
  halted one, and the registers read `0xDEADBEEF` (#349).
- `reset()` flushes the register cache after `monitor reset`. Without the
  flush, `program_counter()` returned the PC from before the reset (#178).
- `reset(halt=False)` resumes with `-exec-continue` through `run()`, not
  with `monitor go`, so that GDB knows the core is running. The GDB Server
  halts the core after every `monitor reset` (#177).
- `reset()` first calls `_stop_if_running()`. GDB refuses every `monitor`
  command while the target runs (#259).

`monitor()` is the escape hatch for commands the driver does not wrap. It
flushes the register cache after every command, and `monitor("halt")` marks
the core halted (#396). `_halted` also follows GDB's `*running` and
`*stopped` records: `GdbMiSession.take_exec_state()` returns the last one seen
since it was last read, and `_sync_run_state()` applies it in `is_halted`,
`halt()`, `run()` and `_stop_if_running()`. GDB cannot be brought back in step
after a `monitor go`, so `monitor()` refuses `go` and `g` with a
`ConfigurationError` that says to use `run()` (#428). `halt()` on a core
already halted reports the latest buffered `*stopped` record, with its reason
and breakpoint number, when the core stopped by itself since `run()`
(`GdbMiSession.take_buffered_stop()`, #428); with none buffered it reports
`signal-received` at the innermost frame, as after an attach (#349). Each
buffered stop is reported once, and `monitor()` discards any still buffered,
because the command may have changed the core since.
`close()` sends `monitor go` without telling GDB, because it detaches straight
after; the next `attach()` re-synchronises (#349).

Timing: `attach()` allows 30 s for `-target-select`. `reset()` defaults to
`timeout=30.0` and `halt()` to `timeout=10.0`. `close()` allows 5 s each for
`monitor go` and `-target-detach`.

#### 5.14.2 Dongle session: a command, its reply, and the events between

Unit: **BLE-DD-SESSION**. Class `DongleSession` (`nordic_dongle/session.py`).
Replies and unsolicited events share one line-oriented link. Every line is
classified by `_read_line()` through `parse_line()`.

```mermaid
sequenceDiagram
    participant Driver as NordicDongle
    participant S as DongleSession
    participant T as Transport
    participant FW as Dongle firmware
    Driver->>S: execute(command, args)
    S->>S: _drain() queues events already received
    S->>T: write(line)
    FW-->>T: +sensor ... (event)
    S->>S: _read_line() queues Event with host_time
    FW-->>T: ok ... (reply)
    S-->>Driver: Reply, or DongleCommandError on err
    Driver->>S: wait_for_event(name) or collect(duration)
    S-->>Driver: queued events first, then new ones
```

Timing: `execute()` waits for the session timeout (`DongleSession(timeout=5.0)`
by default) and then raises `TransportTimeoutError`. `collect()` and
`wait_for_event()` read in slices of at most 0.25 s. `poll()` and `_drain()`
wait at most 10 ms per line. `start()` discards what arrives in its first
0.3 s. At most `_EVENT_BACKLOG` (4096) unread events are kept.

#### 5.14.3 Dongle DFU: one image to a bootloader

Unit: **BLE-DD-DFUHOST**. `NordicDongle.send_package()` (`dongle.py`) runs
`run_images()` with `SecureDfu` (`dfu.py`). Each image goes over its own link,
because the bootloader resets after it executes an image.

```mermaid
sequenceDiagram
    participant D as NordicDongle
    participant U as SecureDfu
    participant B as Bootloader
    D->>B: connect: _find_dfu_target(), _open_dfu_link() until +dfu state=ready
    U->>B: RECEIPT_NOTIF_SET, then SELECT, CREATE, write, CRC_GET, EXECUTE for the init packet
    loop each data object
        U->>B: CREATE data object, sleep create_pause
        U->>B: Packet writes via dfupkt
        B-->>U: receipts, checked by _check_receipts()
        U->>B: CRC_GET, then EXECUTE
    end
    Note over U,B: a loss raises _Lost and send_image() starts again from the init packet
    D->>B: disconnect, then the next image
```

Timing: each Control Point request waits 10 s (`_request(timeout=10.0)`) and
an EXECUTE waits `execute_timeout` (30 s by default). `DEFAULT_RETRIES` (3)
bounds the restarts after a loss. `create_pause` rises to `RETRY_CREATE_PAUSE`
(0.15 s) on the first retry and doubles on each later one (#271). Link setup
allows `connect_timeout` plus `SERVICE_DISCOVERY_TIMEOUT` (10 s), and the whole
transfer is bounded by `send_package(timeout=...)`.

#### 5.14.4 S2-LP stream on ST's firmware (batch mode)

Units: **S2LP-DD-TRAFFIC** and **S2LP-DD-SESSION**.
`TrafficMixin.stream(mode="batch")` (`s2lp/traffic.py`) runs
`_stream_batch()` over `S2lpSession` (`s2lp/session.py`). A reply is complete
when its braces balance (`_read_one_reply()`).

```mermaid
sequenceDiagram
    participant C as Caller
    participant D as S2lpDevkit
    participant S as S2lpSession
    participant B as ST CLI firmware
    C->>D: stream(count, timeout, until)
    D->>S: _turn_report_all_on(), send S2LPGetNBytesBatch
    loop each frame
        B-->>S: report reply
        S-->>D: read_reply()
        D-->>C: yield Packet
    end
    D->>S: stop() sends S, without a line end
    B-->>S: remaining reports, then StopCmd
    D->>D: _put_aside() keeps frames the caller did not take
```

A stream that ends by count reads the loop's closing reply in
`_read_loop_end()`. A stream that ends by time, by `until`, or because the
caller stops iterating calls `_stop_and_collect()`. The set-aside frames are
valid only until the next command, by `commands_sent` (#293).

Timing: `S2lpSession.stop(wait=2.0)` waits for `STOP_ACK`. If the
acknowledgement does not come, `stop()` ends the line and swallows the `no such command` that
follows. Each read polls for `READ_POLL` (0.05 s). The command timeout is
`DEFAULT_TIMEOUT` (5.0 s). `_read_loop_end()` waits 2.0 s.

#### 5.14.5 S2-LP stream on the ETB kit firmware

Units: **S2LP-DD-KITHOST** and **S2LP-DD-KITFW**. `KitFirmwareMixin._stream_kit()`
(`s2lp/kit_driver.py`) over `KitSession` (`s2lp/kit_firmware.py`). The board
re-arms the radio itself and reads up to `MAX_REGISTERS` registers per frame.

```mermaid
stateDiagram-v2
    [*] --> Idle : _choose_session() - probe(), rx_stop() if stat() says running
    Idle --> Receiving : rx_start(addresses) - receiving = True
    Receiving --> Receiving : next_record() - one KitRecord per frame
    Receiving --> Idle : rx_stop() answered - records left and counters
    Receiving --> Receiving : rx_stop() not answered - receiving stays True
    Idle --> [*]
```

`_stream_kit()` sets `running` before `rx_start()`. However the stream ends,
`_stop_kit()` then stops the board and restores `QI` if the PQI check was
switched on. A stop that the board does not answer leaves `receiving` set, so
`KitSession.stop()` tries again (#348).

Timing: `probe()` waits `PROBE_TIMEOUT` (1.0 s) for the `id` answer. `rx stop`
waits at least `STOP_TIMEOUT` (5.0 s), because the board first sends every
queued record.

#### 5.14.6 GPD-3303D: tracking guard and parked channels

Unit: **PSU-DD-PSU**. Class `Gpd3303D` (`gpd3303d/psu.py`). The tracking mode
is a front-panel switch. `_check_tracking()` reads it from `STATUS?` at each
write to `TRACKED_CHANNEL` (2) and never caches it. The guard runs in
`set_voltage()`, `set_current_limit()`, `output_on()` and `output_off()`.

```mermaid
stateDiagram-v2
    state mode <<choice>>
    [*] --> mode : write to channel 2, status().tracking
    mode --> Sent : independent
    mode --> Sent : unknown - warning logged
    mode --> Refused : series or parallel - ConfigurationError
    Sent --> [*]
    Refused --> [*]
```

A channel is switched off by parking it. `output_off()` remembers the setpoint
in `_parked` and sends `VSETn:0.000`. When every channel is parked it sends
`OUT0`. `output_on()` restores the parked setpoint and sends `OUT1`.
`all_outputs_off()` and `reset()` act on the real switch and on channel 1, and
are not guarded, so a safe state can always be reached.

Timing: `_pace()` holds each command until `DEFAULT_COMMAND_INTERVAL` (0.05 s)
has passed since the last one. A simulated link is not paced. `reset()`
waits `settle` (0.2 s by default).

#### 5.14.7 TTi 1604: confirmed key presses, ranging and blank frames

Unit: **DMM-DD-DMM**. Class `Tti1604` (`tti1604/dmm.py`). The meter streams a
frame after each measurement once it is in remote mode. A key press is
accepted only when the readings show the state that was asked for.

```mermaid
sequenceDiagram
    participant C as Caller
    participant M as Tti1604
    participant DMM as Meter
    C->>M: set_range(full_scale)
    M->>DMM: press(up, down or auto) - _send_character()
    DMM-->>M: echo of the key
    DMM-->>M: frames
    M->>M: _await() until range_index and auto_range change
    C->>M: measure()
    M->>M: _discard_input(), read() and discard one frame
    DMM-->>M: next frame, read again while blank
    M-->>C: Reading
```

`measure()` throws away everything already received. It then discards the
next frame, which may straddle the call. Frames that are blank while the
meter auto-ranges are read past, up to `RANGING_TIME` (#181).

Timing: the meter sends a frame every `READING_INTERVAL` (0.4 s). An echo is
awaited for `ECHO_TIMEOUT` (0.3 s), with up to 2 resends. A key's effect is
confirmed within `CONFIRM_TIMEOUT` (4.0 s), or within `_patience()` if that is
longer. `_patience()` is `SETTLING_TIME` (2.0 s), plus two gate times
(`GATE_TIME`) when the meter is measuring frequency. Blank frames are read for
up to `RANGING_TIME` (6.0 s). Reads poll for `READ_POLL` (0.05 s). A meter
that is silent in Hz is detected within `STALL_CHECK` (2.5 s).

#### 5.14.8 PICO2 Test Board: frequency generator routines

Unit: **PICO-DD-FGEN**. `fgen.c` keeps a `fgen_state_t` for each of the
`FGEN_CHANNEL_COUNT` (3) channels. The host drives it with
`Pico2TestBoard.freq_start()`, `start_freq()`, `abort_freq()` and
`freq_status()` (`thermometer.py`), through `routine freq start|abort|results`.

```mermaid
stateDiagram-v2
    [*] --> NotStarted : fgen_init()
    NotStarted --> Running : fgen_start()
    Running --> Complete : cycles done - fgen_render() or fgen_gpio_done()
    Running --> Aborted : fgen_abort(), fgen_abort_all()
    Running --> Running : fgen_start() on a finite run restarts it
    Complete --> Running : fgen_start()
    Aborted --> Running : fgen_start()
```

`fgen_start()` refuses a channel that is running with `cycles` 0: the reply is
`NAK`, and the host raises `CommandRefusedError`. Channels 1 and 2 are DAC
channels and reach Complete in `fgen_render()`. Channel 3
(`FGEN_CHANNEL_GPIO`) is PWM and reaches Complete in the PWM interrupt
`fgen_gpio_done()`. Each state change is made inside `hal_critical_enter()`
and `hal_critical_exit()`.

Timing: on a start from mute, the DAC is unmuted and the firmware waits
`FGEN_UNMUTE_SETTLE_MS` (50 ms). `fgen_poll()` mutes the DAC again once no DAC
channel has run for `FGEN_MUTE_HOLD_US` (50 ms).

#### 5.14.9 Serial capture: one capture run

Unit: **SER-DD-DRIVER**. Class `SerialCapture` (`serial_capture/capture.py`).
Each capture is a `_Run`, read by a `serial-capture` thread
(`_read_until_done()`). A `serial-capture-lines` thread shows the live lines.
The status values are in `constants.py`.

```mermaid
stateDiagram-v2
    [*] --> NotStarted
    NotStarted --> Running : start_capture() - discard input, start threads
    Running --> Complete : _finish() - window ended, or pattern matched
    Running --> Aborted : abort_capture() or close() - _stop_reader()
    Running --> Aborted : port failure in _read_run() - error kept
    Complete --> Running : start_capture()
    Aborted --> Running : start_capture()
```

`start_capture()` raises `CaptureBusyError` while a run is Running, or while
the last run's threads have not stopped. A line counts as inside the window by
when it arrived, not by when it was handled.

Timing: the window is `window_ms` (`DEFAULT_WINDOW_MS`, 5000 ms). Reads poll
for `READ_POLL` (0.05 s). Threads are joined within `_JOIN_TIMEOUT` (5.0 s).
`wait_capture()` waits for what is left of the window plus the connect
timeout.

#### 5.14.10 PicoScope: block acquisition

Unit: **PSCOPE-DD-SCOPE**. `PicoScope3000.capture()`
(`picoscope3000/scope.py`) over the SDK wrapper (PSCOPE-DD-SDK).

```mermaid
sequenceDiagram
    participant C as Caller
    participant P as PicoScope3000
    participant SDK as sdk
    C->>P: capture(timeout)
    P->>SDK: timebase(timebase, samples)
    P->>SDK: run_block(pre, post, timebase)
    loop until is_ready()
        P->>SDK: is_ready()
    end
    P->>SDK: get_values(samples, channels, ports)
    P-->>C: BlockCapture, scaled by _scale()
    Note over P,SDK: past the deadline, stop() and AcquisitionTimeoutError
```

Timing: `is_ready()` is polled every 5 ms until `timeout`. The default is
`PicoScope3000(timeout=10.0)`. The pre-trigger fraction is 0.2 by default.

#### 5.14.11 PPK2: sample stream

Unit: **PPK-DD-DRIVER**. `Ppk2.measure()` calls `_record()`
(`ppk2/ppk2.py`). Raw bytes are kept and decoded only after sampling stops,
because decoding takes longer than the kit takes to send.

```mermaid
sequenceDiagram
    participant C as Caller
    participant K as Ppk2
    participant HW as PPK2
    C->>K: measure(duration)
    K->>K: discard_input(), read timeout set to _STREAM_READ
    K->>HW: start_command()
    loop until duration x SAMPLE_RATE samples
        HW-->>K: read_available()
    end
    K->>HW: stop_command(), sleep STOP_SETTLE, discard_input()
    K->>K: SampleDecoder.feed(raw)
    K-->>C: Measurement
```

`_post_open()` sends a stop first, waits `STOP_SETTLE` and discards input. A
measurement left running by a session that died would otherwise stream into
the metadata reply. `_open()` retries for `REENUMERATE_WAIT` while the kit
enumerates again after a close.

Timing: `SAMPLE_RATE` is 100 000 samples a second, `SAMPLE_BYTES` (4) each.
A read with nothing for `_STREAM_READ` (0.5 s) means the kit stopped. The
whole record must finish within its duration plus the timeout
(`DEFAULT_TIMEOUT`, 5.0 s). `MAX_DURATION` is 120 s, `STOP_SETTLE` 0.05 s,
`REENUMERATE_WAIT` 3.0 s and `METADATA_TIMEOUT` 3.0 s.

#### 5.14.12 Runner control channel

Unit: **RUN-DD-CONTROL**. Class `RunControl` (`runner/control.py`), served by
`ControlServer` as JSON Lines on `HOST` (127.0.0.1). The runner calls
`begin()`, then `checkpoint()` between steps, then `finish()`. Operator requests
arrive through `request()`. All state sits under one `threading.Condition`.

```mermaid
stateDiagram-v2
    [*] --> Idle
    Idle --> Running : begin(suite, validator)
    Running --> Paused : pause
    Paused --> Running : resume
    Running --> Running : abort, restart_test, restart_from - pending, returned at checkpoint()
    Paused --> Running : abort or restart - ends the pause, pending set
    Running --> Running : read_setup - Command(READ_SETUP) at next checkpoint()
    Running --> Idle : finish()
    Paused --> Idle : finish()
```

`checkpoint()` blocks while the run is paused and nothing is pending. It never
blocks, and returns nothing, when `interruptible` is false (teardown).
`_refusal()` refuses every request except `status` during teardown. It also
refuses a restart during setup, and any abort or restart while an abort is
pending. Each request and each
applied command is logged as a `control` or `control_applied` event.

Timing: the runner acts on a command only at its next checkpoint, so no
instrument call is interrupted. A request line is at most `_MAX_LINE`
(4096 bytes).

#### 5.14.13 Viewer hub: following a run

Unit: **VIEW-DD-SERVER**, with VIEW-DD-STATE. Class `Hub` (`viewer/server.py`)
follows one event log on a `viewer-tail` thread. `_Handler._events()` streams
to each page as Server-Sent Events. Control requests go to the runner through
`send_control()`.

```mermaid
sequenceDiagram
    participant Log as Event log
    participant H as Hub
    participant P as Page via _events()
    participant R as RunControl
    loop every interval
        H->>Log: poll() - EventTail.read()
        H->>H: _apply(record) to RunState and views, sequence += 1, notify
    end
    P->>H: since(sequence, generation)
    H-->>P: event reset if replaced, then record events and a state event
    P->>H: wait(sequence, KEEPALIVE_S)
    P->>R: POST /api/control - send_control(port, body)
    R-->>P: reply, via the server
```

`follow()` replaces every per-log view (`_PER_LOG`) and increments
`generation`. A page with an older generation is sent `reset` and every
record again.

Timing: the log is read every `interval` (`Hub(interval=0.2)`). A page
with nothing new gets a keep-alive comment every `KEEPALIVE_S` (15.0 s). At
most `KEEP_RECORDS` (5000) records are kept. `send_control()` waits 5.0 s
for the runner's reply.

---

## 6. Review & Approval

Review and approval of this document are not entered in this table. They are
given by the merge of the pull request that last changed the document, and that
merge is the record (ETB-SUP8-001 §5.7). The evidence is the pull request, its
CI result and its merge record: who merged it, when, and the merge commit. The
last row of the revision history names the issue, and the issue links the pull
request.

| Role | Name | Recorded by |
|---|---|---|
| Author | Claude | The commits in the pull request |
| Technical Reviewer | Dermot Murphy | The merge of the pull request that last changed this document |
| Quality Assurance | Dermot Murphy | The merge of the pull request that last changed this document |
| Approver | Dermot Murphy | The merge of the pull request that last changed this document |

> **Note:** This document is under configuration management (SUP.8). Post-approval changes require a change request (SUP.10) and a new document version.
