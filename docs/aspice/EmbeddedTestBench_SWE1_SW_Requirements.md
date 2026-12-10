<img src="../../assets/brand/svg/logos/embeddedtestbench-logo-compact.svg" alt="Embedded Test Bench" width="240">

# Software Requirements Specification

*Automotive SPICE® PAM v4.0 | SWE.1 Software Requirements Analysis*

---

## 1. Document Identification & Control

| Field | Value | Field | Value |
|---|---|---|---|
| **Document ID** | ETB-SWE1-001 | **Version** | [latest, §2](#2-revision-history) |
| **Project** | Embedded Test Bench | **Date** | [latest, §2](#2-revision-history) |
| **Status** | [by location, ETB-SUP1-001 §6.3](EmbeddedTestBench_SUP1_Quality_Assurance_Plan.md#63-document-status) | **Classification** | Internal |
| **Author** | Claude | **Reviewer** | Dermot Murphy |
| **Approver** | Dermot Murphy | **Related Process** | SWE.1 |

> **Note — Reviewer independence (ETB-DEV-002):** The Reviewer and Approver are the same person (Dermot Murphy). This is accepted under deviation record **ETB-DEV-002** (`docs/aspice/EmbeddedTestBench_DEV002_Independent_Review_Deviation.md`) on the basis that Embedded Test Bench has a single human team member.

---

## 2. Revision History

| Version | Date | Author | Description of Change |
|---|---|---|---|
| 0.1 | 2026-09-19 | Claude | Initial |
| 0.2 | 2026-09-23 | Claude | Section 14 added: `DMM-` requirements for the TTi 1604 multimeter (DMM-FR-001…026, DMM-NFR-001…004). Sections 15 to 18 renumbered. |
| 0.3 | 2026-09-23 | Claude | BLE-FR-025 (choose the strongest advertiser) and DMM-FR-045 (the bench states what the simulated meter reads) added; RUN subsection numbering corrected after the section 14 insertion. |
| 0.4 | 2026-09-24 | Claude | RUN-FR-054…057 added: a specification's safety warning, printed before the bench is opened, and the acknowledgement that gates a warned run on real hardware. |
| 0.5 | 2026-09-25 | Claude | BLE-FR-026 (select by name fragment) and BLE-FR-046…049 (connect window, per-command reply wait, a command the sensor disconnects after, failed links closed) added. BLE-FR-102, -105, -106 and -107 revised and BLE-FR-109…116 added for command documents: results in the order error, skip, fail, pass; variables; connect and disconnect steps; per-step timeouts; `<disconnect>`; notes; the event log; the standalone runner (#46, #48). |
| 0.6 | 2026-09-26 | Claude | PSU-FR-002 rationale corrected: the supply rejects an out-of-range setting, it does not clamp it (#64). PSU-FR-003 no longer promises an exact read-back (#64). PSU-FR-021 and -022 describe the status word as the supply sends it, without a line rate (#63). Header version brought into line with this history. |
| 0.7 | 2026-09-30 | Claude | STK-21 and STK-22 added. Section 15 added: `PICO-` requirements for the Pico 2 + SHT30-D thermometer and its firmware (PICO-FR-001…060, PICO-NFR-001…006); CON-09 and ASM-10 added. Sections 16 to 19 renumbered (#104). |
| 0.8 | 2026-10-02 | Claude | #115: CORE-FR-061 (read a stream as it arrives; discard unread input, the operating system's included) and CORE-FR-062 (a virtual-clock simulator is given the read timeout). DMM-FR-016 revised: the resistance multiplier is derived from the range resolution, not assumed. DMM-FR-021 revised: annunciator bit positions follow the manufacturer's note. DMM-FR-027 … -033 (stream reading, frame validation, confirmation from the readings, ranges, fresh measurement, the frequency gate, Hz on AC only), DMM-FR-046 (a simulator with the meter's resolution and reading rate), DMM-FR-070 (command line, already implemented, now declared), DMM-FR-080 and -081 (bench and panel tests). CON-03 corrected; CON-10 added. |
| 0.9 | 2026-10-02 | Claude | #116: RUN-FR-007 (a relative input path in a bench file is found beside the bench file) and RUN-FR-017 (a relative input path in a step is found beside the specification) added, so a run started outside the TestTools checkout behaves as one started inside it. |
| 1.0 | 2026-10-02 | Claude | #124: BLE-FR-071 added - on the command line, `--select` takes an address, a name or part of a name, and `cmd --addr` connects to the address given. |
| 1.1 | 2026-10-02 | Claude | #126: CORE-FR-060 revised - each record carries the short name of the instrument it came from; CORE-FR-063 (each instrument's records carry its own name, set from construction, with a default per driver) and RUN-FR-008 (the specification allocates names, the bench attaches them, the specification wins, no two share one) added. |
| 1.2 | 2026-10-03 | Claude | #127: §15.5 added - PICO-FR-070 … -076, reflashing the Pico 2 thermometer with no BOOTSEL press: reaching the bootloader (an already-mounted drive, `bootsel`, or the 1200-baud reset), checking the UF2, the copy and reboot, confirming the build afterwards, bounded waits and named errors, the `flash` command, and the simulated board. PICO non-functional renumbered 15.6. CON-09 extended to PICO-OPEN-05. §15.5 note and CON-09 updated for the hardware confirmation on a real Pico 2 on 2026-10-03: PICO-OPEN-01 and -05 closed on Windows; PICO-OPEN-02 not yet tested, as no sensor is connected. |
| 1.3 | 2026-10-03 | Claude | #131: the Pico thermometer answers an `rd` command set in place of `ver` and `temp`, and `reset` is renamed `ecureset`. PICO-FR-006 (`rd name`, `copyright`, `version`, `sha`), PICO-FR-007 (`NAK` for an unknown option), PICO-FR-027 (`rd temperature` to two places, or `Error`), PICO-FR-047 (the driver's `rd` and `NoReadingError`) and PICO-FR-061 (`info`, `rd` and `ecureset` on the command line) added. PICO-FR-001, -002 (now the version scheme and the injected commit), -003, -005, -020 … -023, -030, -040 … -042, -046, -050 and -060 revised. PICO-FR-044 (the raw-word cross-check) withdrawn: the reply no longer carries raw words. The convention for a withdrawn requirement is stated in §15. With #127 merged, `flash` confirms the new build by the `rd` command set: PICO-FR-071, -073 and -076 revised, so the image is recognised by the firmware's name and checked by `rd name`, `rd version` and `rd sha` against the version and commit SHA stored in it, in place of `ver`, the title and the build date; the §15.5 note records the `rd` firmware flashed and confirmed on a real Pico 2 on 2026-10-03. CON-09 records that the change has been built and run on a real Pico 2 (2026-10-03), but not yet with the SHT30-D module connected. |
| 1.4 | 2026-10-03 | Claude | #134: RUN-FR-059 added - running a selected subset of a specification's test cases, those not selected recorded as skipped, "not selected". |
| 1.5 | 2026-10-03 | Claude | #135: CORE-FR-064 (an event record's `kind` and `data`) and RUN-FR-060 (the runner's structured run, test case and step records) added. |
| 1.6 | 2026-10-03 | Claude | #136: RUN-FR-061 … -065 added - the run control channel: 127.0.0.1 only, between steps only, pause and resume, abort with teardown, restart with saved values kept, refusals, and every request in the event log. |
| 1.7 | 2026-10-03 | Claude | #137: STK-23 (watch and control a run, issue #130); element `VIEW-`; §16.6 VIEW-FR-001 … -009 - the test run viewer: 127.0.0.1 and nothing from another site, request guards, the run rebuilt from the event log, the Run page, live events, control, starting a run, the safety warning, attaching and the Event log page. |
| 1.8 | 2026-10-03 | Claude | #138: VIEW-FR-010 … -012 added - each instrument's commands paired with their replies, the supply's and probe's front panels, and a step's own traffic. |
| 1.9 | 2026-10-03 | Claude | #139: S2LP-FR-080 (every packet as a structured `rf_packet` record) and VIEW-FR-013 … -015 (the RF and BLE pages) added. The dongle was checked: it already logs every advertising report as `< +adv t=<board us> addr= type= rssi= pdu= ch= name= data=`, so it needed no change. |
| 1.10 | 2026-10-03 | Claude | #140: CORE-FR-065 (`reading` records), PSU-FR-044, PICO-FR-048, DMM-FR-034 (each driver logs its readings) and VIEW-FR-016 … -018 (the Graphs page) added. |
| 1.11 | 2026-10-03 | Claude | #148: VIEW-FR-019 … -021 added - the Event log page's pause and resume, and its filters by instrument, kind of event, sensor and test. |
| 1.12 | 2026-10-03 | Claude | #149: VIEW-FR-022 … -024 added - the status bar: run state and instruments, test case and steps, and the estimated time left. |
| 1.13 | 2026-10-03 | Claude | #141: VIEW-FR-025 … -027 added - the viewer from another PC: access token, read-only, HTTPS, the control channel still on 127.0.0.1. |
| 1.14 | 2026-10-03 | Claude | #151: S2LP-FR-081 … -083 added - CONFIG parameters named, waveform sample order and ODR, and frames decoded as the firmware builds them (RESPONSE layout corrected). |
| 1.15 | 2026-10-03 | Claude | #152: VIEW-FR-028 … -030 added - rf_monitor's Latest Data, Config and Identification screens. |
| 1.16 | 2026-10-03 | Claude | #153: VIEW-FR-031 … -033 added - rf_monitor's Environment, Short Interval and Ticks graphs. |
| 1.17 | 2026-10-03 | Claude | #154: VIEW-FR-034 … -036 added - rf_monitor's TWF screen: reassembly, waveform and spectrum. |
| 1.18 | 2026-10-03 | Claude | #155: VIEW-FR-037 … -039 added - rf_monitor's Diagnostics and Sync screens. |
| 1.19 | 2026-10-03 | Claude | #156: VIEW-FR-040 … -042 added - notes saved with the run, and the report export as HTML, printable to PDF. |
| 1.20 | 2026-10-03 | Claude | #157: S2LP-FR-084 (`read_setup`), RUN-FR-066 (`read_setup` over the control channel) and VIEW-FR-043 … -045 (the ST GUI page) added. |
| 1.21 | 2026-10-04 | Claude | #170: RUN-FR-007 and RUN-FR-017 say "the EmbeddedTestBench checkout" after the repository rename. The requirements are unchanged. |
| 1.22 | 2026-10-04 | Claude | #176: CON-04 and CON-10 restated after the first hardware qualification campaign (TB-SYS5-002). The J-Link and the TTi 1604 have now run against physical hardware, with the defects found named. |
| 1.23 | 2026-10-04 | Claude | #183: product renamed to Embedded Test Bench - document file name prefix `EmbeddedTestBench_`, identifier prefix `ETB-` (was `TB-`), product name in prose. Earlier revision rows keep the names in use when they were written. |
| 1.24 | 2026-10-05 | Claude | #204: Review & Approval table points to the merge of the pull request that last changed the document, which is the review and approval (ETB-SUP8-001 §5.7); no per-change signatures or dates. |
| 1.25 | 2026-10-05 | Claude | #194: the compact brand logo added above the title, the same line in every controlled document (ETB-SUP8-001 §6.3). |
| 1.26 | 2026-10-05 | Claude | #180: BLE-FR-049 revised - a link that fails to establish (HCI reason 0x3E) is tried again, up to three attempts in all as a `connect` step's are, each failed attempt logged; no other failure is tried again, and a `connect` step makes no more attempts than its own. |
| 1.27 | 2026-10-06 | Claude | #60: BLE-FR-119 added - timeouts by command prefix in a command document, with a per-run override and the timeout that applied stated in each result; BLE-FR-112's empty cell now defers to it. |
| 1.28 | 2026-10-22 | Claude | #121: BLE-FR-120 added - a simulated Kepler sensor 5C1712 shared by the simulated dongle, probe and supply. |
| 1.29 | 2026-10-23 | Claude | #264: JLINK-FR-025 added - restore a known image set while keeping UICR. |
| 1.30 | 2026-10-23 | Claude | #244: BLE-FR-121 added - send a Nordic Secure DFU package to a sensor in its bootloader, reporting the bootloader's verdict. |
| 1.31 | 2026-10-23 | Claude | #271: BLE-FR-121 - an image the target did not receive as sent, by its receipts or its CRC, is sent again from its init packet a bounded number of times, waiting after each data object's create, each retry logged. |
| 1.32 | 2026-10-23 | Claude | #275: BLE-FR-121 - a bootloader link that fails to establish is tried again, as a UART link is. |
| 1.33 | 2026-10-24 | Claude | #294: VIEW-FR-046 - a client that disconnects mid-request, over HTTP or TLS, is logged as one warning line, not a traceback. |
| 1.34 | 2026-10-25 | Claude | #293: S2LP-FR-085 - frames reported while a receive stops are set aside, and `kepler_frame(since_last=True)` takes them while no command has gone to the board since. |
| 1.35 | 2026-10-25 | Claude | #210: Version and Date in the identification table are links to the last revision history row, which holds them (ETB-SUP8-001 §6.2). |
| 1.36 | 2026-10-25 | Claude | #238: CORE-FR-066 to CORE-FR-070 (device plugins: loading by path, decoders chosen by name, `plugin:` paths, `plugins:` and `--plugin`, plugins recorded in reports) and VIEW-FR-047 (the viewer's decoder and panels from plugins). S2LP-FR-070, -072 and -073 restated: the Kepler decoder is the Kepler plugin's, and the sample and frame actions take a plugin's decoder. |
| 1.37 | 2026-10-26 | Claude | #242: RUN-FR-067 to RUN-FR-070 (text limits one_of and ignore_case, matches with a reason, bounds from saved values, the compute step) and BLE-FR-122 (poll_states). RUN-FR-024: exact stays the default. |
| 1.38 | 2026-10-27 | Claude | #299: S2LP-FR-086 - between two batch-stream receives only what re-arming needs is sent, so the radio is deaf for less: 11 to 12 ms on the bench kit, down from 26 to 27 ms. |
| 1.39 | 2026-10-27 | Claude | #308: S2LP-FR-086 names every batch-mode stream, `dut_samples` and `kepler_samples` included, and says polled mode is not covered. |
| 1.40 | 2026-10-27 | Claude | #122: S2LP-FR-087 added - the simulated S2-LP kit receives the simulated Kepler sensor's VERSION and ALIVE frames, and only when it is set up for them. |
| 1.41 | 2026-10-28 | Claude | #243: S2LP-FR-088 to S2LP-FR-092 (host-monotonic packet times and a `where` filter; intervals with bursts; a frame-type census; every copy of a transmission compared; distinct values per group, each over a window or a packet log) and BLE-FR-123 (link times on the same clock). |
| 1.42 | 2026-10-28 | Claude | #274: BLE-FR-121 - the result and its event-log record give each link's effective ATT MTU and piece size, and the smallest over the transfer; unknown from a dongle that does not report them. |
| 1.43 | 2026-10-28 | Claude | #181: DMM-FR-035 (a measurement waits past the blank frames of auto-ranging) and DMM-FR-036 (frequency with no signal reported, with how to recover; a key that brings no reading reported as that) added, from the TTi 1604 on the bench. |
| 1.44 | 2026-10-28 | Claude | #247: STK-24 and section 16, `SER-` (SER-FR-001 to SER-FR-013, SER-NFR-001): the serial capture instrument, its `RD`/`WR`/`ROUTINE` command set in the Kepler console's form, capturing, the live line output switched only by `WR LINES`, simulation, bench driver and command line. CORE-FR-063: the default name `SERIAL`. Sections 16 to 19 renumbered 17 to 20. |
| 1.45 | 2026-10-29 | Claude | #247, review of #318: SER-FR-004 - the pattern as sent; SER-FR-006 - CR, LF and CRLF line endings, non-ASCII bytes escaped, a line after the window left out, a port error ending the capture `Aborted` with the error, a stopped reader finished before the abort returns; SER-FR-007 - a live copy that cannot be shown does not end the capture; SER-FR-009 - `error`. The runner is §17, not §15, in §8. |
| 1.46 | 2026-10-29 | Claude | #247, review of #318 round 2: SER-FR-005 - `BUSY` while the last reader has not stopped; SER-FR-006 - LFCR pairs, a line timed and windowed by when it arrived, no line kept after the capture ended. |
| 1.47 | 2026-10-29 | Claude | #247, review of #318 round 3: SER-FR-006 - a line's time is when the read that completed it returned, and showing live lines does not delay reading; SER-FR-007 - every live line shown before the result, an abort dropping those not yet shown, `WR PATTERN OFF` with white space. |
| 1.48 | 2026-10-29 | Claude | #247, review of #318 round 4: SER-FR-007 - a capture that has ended keeps its live lines until shown, closing included; only an abort drops them; at most 100 000 waiting, the rest counted as `unshown`; a start drops the last capture's unshown lines or is refused `BUSY`; a live output still running after the result is warned of. SER-FR-009 - `unshown`. |
| 1.49 | 2026-10-29 | Claude | #247, review of #318 round 5: SER-FR-005 - `ROUTINE RESULTS` gives the live lines not shown; SER-FR-007 - closing waits up to 5 s for the live lines (not at all under the output lock), an abort of an ended capture leaves them, every dropped live line counted as `unshown`; SER-FR-012 - Ctrl-C while closing still closes the port. |
| 1.50 | 2026-10-29 | Claude | #247, review of #318 round 6: SER-FR-007 - a line overtaken by a stop counted as `unshown`, a start under the live output's lock not waiting; SER-FR-012 - every wait interruptible by Ctrl-C. |
| 1.51 | 2026-11-12 | Claude | #328: indicator LEDs on the Pico 2 thermometer. PICO-FR-008 (`wr`), PICO-FR-009 (`rd` of an LED), PICO-FR-011 (the LEDs on GP18, GP19 and GP20, off from boot), PICO-FR-049 (the driver's `wr`, `led` and `set_led`) and PICO-FR-062 (the command line's `wr`) added. PICO-FR-001, -003, -007, -050 and -061 revised for `wr` and the LED options. CON-09: the SHT30-D connected and read on 2026-11-12, and the LEDs confirmed. |
| 1.52 | 2026-11-08 | Claude | #202: §15.5a added - PICO-FR-080 … -089, the frequency generator on the Pico 2: a UDA1334A DAC, the `wr` and `routine` commands and `rd` of its settings. |
| 1.53 | 2026-11-12 | Claude | #202: merged with #328 (LEDs). PICO-FR-001, -003, -007, -008, -049, -061, -062, -085 and -089 revised: one `wr` command for the LEDs and the generator's settings, the argument counts of `rd`, `wr` and `routine`, `WrRefusedError` a `CommandRefusedError`, and `MUTE` not connected on the bench. |
| 1.54 | 2026-11-13 | Claude | #202: PICO-FR-088 revised: the DAC is driven at 48 828.125 Hz, inside the 16 to 50 kHz range that the Adafruit UDA1334A board's `SCLK` selects; at 97 656.25 Hz the outputs were silent. §15.5a: the DAC board is an Adafruit UDA1334A, not a CJMCU-1334, and a sine was seen on channels 1 and 2 on 2026-11-13. |
| 1.55 | 2026-11-13 | Claude | #330: the Pico 2 SHT30 Temperature Sensor renamed the PICO2 Test Board. §5 `PICO-` element row and §15 retitled, with a note on the rename and the user manual (ETB-PICO-002). PICO-FR-002 (name, and the version reset to `V1.00.0000`), -006 and -040 (the name), -049 (`set_led(colour, lit)`), -050 (driver names `pico2-test-board` and `pico2`, the old names kept) and -060 (`benchtools pico2`, the old names kept) revised. |
| 1.56 | 2026-11-13 | Claude | #200: §17, `PSCOPE-` (PSCOPE-FR-001 to PSCOPE-FR-020, PSCOPE-FR-030, PSCOPE-NFR-001): the PicoScope 3000D series MSO - opening and identity, ranges, coupling and offset with the limits measured on the bench's 3405D, timebase, analogue and digital triggers, one block of four analogue channels and sixteen digital bits as `Waveform` records, overrange, timeout and auto-trigger, the signal generator, the simulator, bench driver and `benchtools pscope`; the 3000D MSO has no digital outputs, so digital output is not a requirement. §5 element row; CORE-FR-063: the default name `PSCOPE`; CON-03 revised and CON-11 added. Sections 17 to 20 renumbered 18 to 21. |
| 1.57 | 2026-11-13 | Claude | #201: VIEW-FR-048 added - selecting a step on the Run page shows the events logged between its start and end, with the measurements that decided its verdict beside their limits, for a live and a finished run. |
| 1.58 | 2026-11-13 | Claude | #71: JLINK-FR-007 (a `gdb` or `segger` backend, by configuration and on the command line), JLINK-FR-008 (what the `segger` backend does, the checks it shares with `gdb`, and the refusal of the rest by name), JLINK-FR-009 (results record the backend) and JLINK-FR-091 (the simulator runs Commander command files) added. |
| 1.59 | 2026-11-14 | Claude | #71 review round 1: JLINK-FR-008 revised - register writes not read back by default, `run` always resumes, the core state read from DHCSR, one RTT file per session, the logger asked to quit and its last bytes read, and stopped if its start is interrupted. |
| 1.60 | 2026-11-14 | Claude | #71 review round 3: JLINK-FR-008 - the register-region rule applies to any byte of the written range. |
| 1.61 | 2026-11-14 | Claude | #303: VIEW-FR-047 - everything the viewer shows of one device (RF tabs, a frame's summary, the sensor table's fields, the report's sections) comes from its plugin; with none loaded, only Frames, ST GUI and the run. The sentence on a permuted TWF with no plugin is removed: the waveform is now the plugin's own. |
| 1.62 | 2026-11-14 | Claude | #342: STK-25, and §18, `PPK-` (PPK-FR-001 to PPK-FR-012, PPK-NFR-001): the Nordic Power Profiler Kit II - opening by USB serial number and waiting while it enumerates again, the metadata asked for once, samples turned into amps with the kit's calibration and Nordic's spike filter, mode, voltage within the bench's limit and DUT power, measurements with their average, charge and pulses, logging, the simulator, bench driver and `benchtools ppk2`. §5 element row; CORE-FR-063: the default name `PPK`; CON-12 added. Sections 18 to 21 renumbered 19 to 22. |
| 1.63 | 2026-11-14 | Claude | #342 review round 1: PPK-FR-003 - the lost count a lower bound, a calibration value that is not a number keeping the default; PPK-FR-005 - the DUT power not switched on while the mode, or a source-mode voltage, is not known; PPK-FR-011 - `voltage` and `power on` need `--voltage-limit`, exit 2 without it. |
| 1.64 | 2026-11-14 | Claude | #340: S2LP-FR-080 - the `rf_packet` record names the plugin decoder that made its decode (`decoder`). |
| 1.65 | 2026-11-14 | Claude | #340 review round 1: S2LP-FR-080 - the decoder's name is recorded when a plugin's decoder made the decode. |
| 1.66 | 2026-11-14 | Claude | #84: S2LP-FR-093 .. S2LP-FR-097 (the ETB S2-LP kit firmware: build with no SLA0072 source, line protocol, interrupt-driven receive, record numbering and counts, deaf time) and S2LP-NFR-005. |
| 1.67 | 2026-11-14 | Claude | #84 (driver): S2LP-FR-098 .. S2LP-FR-100 (the host driver on the kit firmware: choosing the firmware on connecting, registers and identity, the stream). |
| 1.68 | 2026-11-15 | Claude | #349: JLINK-FR-004 - the driver halts the core on attaching, since a GDB Server already running does not; JLINK-FR-006's reason follows it. |
| 1.69 | 2026-11-15 | Claude | #349 review round 1: JLINK-FR-004's reason narrowed to what #349 showed: the attach after an earlier client's `monitor go` finds the core running. |
| 1.70 | 2026-11-15 | Claude | #352: JLINK-FR-041 - a variable at address 0 is refused. |
| 1.71 | 2026-11-17 | Claude | #371: the Status cell links to the status rule, ETB-SUP1-001 §6.3. A document's status follows from where it is in the repository (Released, Agreed, In review, In work) and is not written in by hand. Blank lines that split this table removed. |
| 1.72 | 2026-11-17 | Claude | #377: Referenced Documents cite each controlled document at the version of its last numbered revision row, kept by `scripts/doc_versions.py` (ETB-SUP8-001 §6.2). |
| 1.73 | 2026-11-17 | Claude | #368: §5 lists the `DMM-` element, which had requirements but no row; the traceability check now reads its element prefixes from this table. |
| 1.74 | 2026-11-17 | Claude | #366: §3.1 states each requirement's attributes, the verification criterion (its text together with its ETB-RTM-001 row) and the priority rule; every requirement carries its first release, read from the tags. CON-01 and CON-07 record the hardware runs since 2026-10-04. §22 - requirements analysis per element, and the impact of each element on the host, the target and the bench. Review & Approval is now §23. |
| 1.75 | 2026-11-17 | Claude | #366, review round 1 (PR #394): the Requirements Analysis section is numbered §22, after §21 Requirements Traceability. |
| 1.76 | 2026-11-17 | Claude | #364: §21 - each software requirement traces upward to the system requirements it refines, and each non-functional one to its source, in ETB-RTM-001, checked by the suite. |
| 1.77 | 2026-11-17 | Claude | #396: BLE-FR-003 - the firmware reports the lines it could not send in a `+drop` event, each counting those lost since the last. |
| 1.78 | 2026-11-23 | Claude | #415: BLE-FR-001 - an advertised name should hold no space; the host joins a spaced name back together where its parts hold no `=`, and reports each sensor whose name holds a space. |
| 1.79 | 2026-11-23 | Claude | #415, review round 1 (PR #416): BLE-FR-001 - a `+sensor` line keeps the whole name, a part holding `=` included. |
| 1.80 | 2026-12-02 | Claude | #380: CON-04 - #177 and #178 are closed, fixed by PRs #212 and #213. CON-10 - #181 is closed, fixed by PR #317. VIEW-FR-035 - the pipes in `\|X(k)\|` are escaped, so the row no longer splits the table. §22.1 and §22.2 - the re-analysis and operating-environment impact of the #396 change to BLE-FR-003 and the #415 change to BLE-FR-001. |
| 1.81 | 2026-12-04 | Claude | #427: the `+drop` report #396 added to BLE-FR-003 after `v0.03.0000` is now BLE-FR-005, and BLE-FR-003 is back to its baselined text (#405 review F11). §22.1 re-analysis and §22.2 impact rows. |
| 1.82 | 2026-12-04 | Claude | #427, review round 1 (PR #440): BLE-FR-003 keeps its baselined "shall count lines it could not send"; only the post-baseline `+drop` clause moves to BLE-FR-005. |
| 1.83 | 2026-12-04 | Claude | #429: §22.1 - BLE-FR-003 and BLE-FR-005 verification cites the firmware send-fail tests and the host test of a `+drop` counting a run (#405 review F5, F7). |
| 1.84 | 2026-12-04 | Claude | #428: §22.1 - JLINK-FR-031 and JLINK-FR-032 unchanged; the defects against them fixed, and their verification cites the new tests (#405 review F3, F4). |
| 1.85 | 2026-12-04 | Claude | #428, review round 1 (PR #442): §22.1 - the JLINK-FR-031, JLINK-FR-032 row gains its Findings cell (None). |
| next | 2026-12-07 | Claude | #380: re-audit of v0.04.0000, AUD-v0.04-07 - §22.1, SCOPE row: the TDS3014B gap is carried by ETB-DEV-004, not by #363, which closed on 2026-11-17; the bench work is #421. §3.2 adds ETB-DEV-004. |
| next | 2026-12-09 | Claude | #239: RUN-FR-071 (a specification or bench file states the `benchtools` versions it accepts with `requires`, and a run under any other is refused naming both versions) and RUN-FR-072 (every run record and report names the `benchtools` version that made it). §22.1 and §22.2 record the analysis. |
| next | 2026-12-09 | Claude | #239, review round 1 (pre-push): RUN-FR-071 - `<=`, `>` and `!=` are refused as clauses, the requirement is checked before anything else in the file is parsed, and a development checkout reports the last release's version; RUN-FR-072 - the git commit and changes beside the version, and the stated `requires`, are recorded. |
| next | 2026-12-09 | Claude | #239, review round 2 (pre-push): RUN-FR-072 - the commit and changes describe the `benchtools` package folder, not the whole checkout. |
| next | 2026-12-09 | Claude | #239: JLINK-FR-026 added - back up the target's flash and UICR to Intel HEX files and a manifest of their SHA-256 values. JLINK-FR-025 also restores from such a backup, checking it first and every region after. JLINK-FR-100 lists backup and restore. §22.1 re-analysis and §22.2 impact rows. |
| next | 2026-12-09 | Claude | #239, review round 1 (pre-push): JLINK-FR-025 - a restore from a backup chip-erases by default only from a backup of the whole flash and UICR, refusing an unstated erase from one of less; it backs up the part's present state first unless told not to, and saves the kept ranges before any erase; after an erase it programmes UICR first; a failure while programming says how to recover. JLINK-FR-026 - the halt is what keeps the firmware from writing during the read; the second read catches a transfer or read fault. |
| next | 2026-12-09 | Claude | #463: S2LP-FR-101 (the kit firmware's `tx`, one packet of up to 128 bytes, and the driver's `transmit` on it); S2LP-FR-094 gains `tx`; S2LP-FR-098 - the driver speaks line protocols 1 and 2, and refuses a transmit on 1 naming the firmware. §22.1 re-analysis and §22.2 impact rows. |
| next | 2026-12-09 | Claude | #463, review round 1 (pre-push): S2LP-FR-101 - the packet length restored after every send, `tx` refused at once in shutdown and out of READY, the driver's wait floored at 4 s with a resynchronisation on `id`, its refusals, and the configured length left as it was (unlike ST's firmware); the §22.1 verdict partly verified, reception not shown. |
| next | 2026-12-09 | Claude | #246: STK-26, and §18A, `SHAKER-` (SHAKER-FR-001 to SHAKER-FR-012, SHAKER-NFR-001): the shaker - an exciter on the PICO2 Test Board's generator channel, regulated in a closed loop to a velocity RMS on a reference accelerometer that a device plugin provides; limits from the bench file, output off on connect, close and error, a finite run for a lost host; calibration file; simulator; `benchtools shaker`. §5 element row; CORE-FR-063: the default name `SHAKER`; CON-13 added; §22.1 and §22.2 rows. Revised the same day for the owner's two-mode design (the shaker holds one sensor): SHAKER-FR-001, -006 to -009, -011 and -012 - a calibration mode with the reference and a use mode, open loop from a calibration with its uncertainty, validity and mass warning; the closed loop a calibration aid. Review round 1 (pre-push): SHAKER-FR-007 - `max_uncertainty_pct`, mains refused, `shaker_id` required, a calibration naming no exciter or dated in the future refused, a missing serial warned, the traceability of the reference stated, `verify` with nothing to read refused before sending; SHAKER-FR-008 - holding refused in the use mode; SHAKER-FR-009 - `shaker_id` required, mains noted, `traceable` recorded, the uncertainty by Student's t for the effective degrees of freedom with the largest interpolation error; SHAKER-FR-012 - the reference interface version 1, checked on opening; CON-13 - the recomputed uncertainties and the mains check. Owner's approval with changes (2026-12-09), with review round 2: SHAKER-FR-007 - every frequency within the bench's limits accepted, interpolated and extrapolated with the expected deviation widened, `max_uncertainty_pct` and `mains_hz` warning thresholds (warned in the result and the log), refused only beyond `amp_max_pct`; SHAKER-FR-009 - `mounting` and the tone frequency recorded; SHAKER-FR-011 - `expect`, `--mounting`; new SHAKER-FR-013, the expected setting and deviation at any frequency (`expect`); CON-13 - the calibration sweep, the acceptance wording, SHAKER-OPEN-01 closed as not planned, the magnet hypothesis at SHAKER-OPEN-04. Review round 3 (pre-push): SHAKER-FR-007 and -013 - U within one mounting, excluding reproducibility between calibrations, noted in every result; a frequency whose U is above `max_uncertainty_pct` not used as a predictor; the over-ceiling warning gives the pass-to-pass scatter; table rows beyond the settings measured carry their extrapolation term; CON-13 - the 159.2 Hz shift, SHAKER-OPEN-06 and -07. Review round 4 (pre-push): SHAKER-FR-013 - a calibrated frequency whose U is above `max_uncertainty_pct` is not a bracket more than 2 Hz from the frequency asked. |
| next | 2026-12-09 | Claude | #239: CON-04 - the backup and the restore from a backup run on the bench probe on 2026-12-09, on sensor 5C168B, both backends (JLINK-OPEN-06 closed). |
| next | 2026-12-10 | Claude | #481: CORE-FR-064 - a bytes field that carries text, such as a sensor's reply, is written to the event log as text when it decodes as text, with its hex beside it. |

---

## 3. Purpose & Scope

### 3.1 Purpose

This Software Requirements Specification refines the system-level requirements of
ETB-SYS2-001 into software-specific, implementable requirements for **Embedded Test Bench**,
the bench test tooling in this repository. It is the direct input to software
architectural design (SWE.2) and defines the verification criteria used in
SWE.4 to SWE.6.

**Requirement attributes (#366).** Each requirement row carries:

| Attribute | Meaning |
|---|---|
| ID | Unique, with the element prefix of §5 |
| Requirement | The requirement. Its "shall" states the observable result |
| Source | The stakeholder requirements (§4) it refines; the system requirements are traced in ETB-RTM-001 |
| Verification | The method: Test, Inspection, Analysis or Demonstration |
| Release | The first release whose baseline contains it, read from the tags; a requirement on a branch shows the release it is planned for |

**Verification criterion.** A requirement is verified when the observable result
its text states holds in each verification ETB-RTM-001 names for it, run on the
release baseline. For a Test, that verification is the named tests passing in the
release's CI run. For an Inspection, it is the named artefact showing the stated
property. ETB-RTM-001 names the verification for every requirement, and
`tests/test_traceability.py` fails if one is missing. So each requirement's
criterion is its own text together with its own row in ETB-RTM-001.

**Priority.** Every requirement in force is mandatory for its release. An
optional capability is not written as a requirement; it stays an issue until it
is decided. So no per-row priority is carried, and the priority of every row is
"mandatory". A withdrawn requirement is marked withdrawn in its text (for
example PICO-FR-044).

This document satisfies **Automotive SPICE® PAM v4.0, SWE.1 — Software
Requirements Analysis**.

### 3.2 Referenced Documents

| Document ID | Title | Version |
|---|---|---|
| ETB-SYS2-001 | Embedded Test Bench System Requirements Specification | 0.17 |
| ETB-SYS3-001 | Embedded Test Bench System Architecture Description | 0.14 |
| ETB-SWE2-001 | Embedded Test Bench Software Architecture Description | 0.43 |
| ETB-SWE3-001 | Embedded Test Bench Software Detailed Design | 1.105 |
| ETB-SWE4-001 | Embedded Test Bench Software Unit Verification | 1.120 |
| ETB-RTM-001 | Embedded Test Bench Requirements Traceability Matrix | 1.104 |
| ETB-SUP8-001 | Embedded Test Bench Configuration Management Plan | 0.39 |
| ETB-DEV-004 | Embedded Test Bench Deviation Record — System Integration and Qualification on Hardware | 0.4 |

### 3.3 Scope

Embedded Test Bench is host-side software for automated and semi-automated electronics
bench testing. It provides instrument drivers, analysis of captured records, and
a declarative test runner that drives a bench of instruments and produces
pass/fail evidence.

It is a **test tool**: it is not part of any delivered vehicle software and
carries no ASIL classification. It is developed to this process discipline
because measurement results derived from it are used as evidence.

Out of scope: target application firmware, GPIB, hardware fixture design, and
any instrument not listed in §5.

One piece of embedded software **is** in scope, and is the exception that proves
the rule: the bench dongle's firmware (§11). It is part of the instrument, not
part of any product, and it exists because the measurement it makes - a radio
event timestamped to the microsecond - cannot be made from the host side of a
USB link. It is specified, designed and traced here like the rest of the item.

---

## 4. Stakeholder requirements

| ID | Requirement |
|---|---|
| STK-01 | Interface to a Tektronix TDS3014B oscilloscope over Ethernet. |
| STK-02 | Enable up to four oscilloscope channels. |
| STK-03 | Set screen position and volts per division for each channel. |
| STK-04 | Trigger the instrument and capture a plot. |
| STK-05 | Take measurements, for example period, and the spread in time of a number of channels going high. |
| STK-06 | Determine whether VISA must be used. |
| STK-07 | Host further instrument tools in the same repository, sharing common code. |
| STK-08 | Provide an overall bench test runner that drives those tools. |
| STK-09 | Debug and exercise target firmware through a SEGGER J-Link: flash, verify against a binary, run, stop, set breakpoints, read and write RAM, read variables, read and write RTT, log RTT, measure the time between lines of code, and read the call stack. |
| STK-10 | Use the J-Link driver from the test bench, so firmware state is an assertable quantity in a bench test alongside instrument measurements. |
| STK-11 | Run first on a Windows PC; eventually run the entire test bench inside Docker. |
| STK-12 | Possibly express tests in Markdown and translate them to Robot Framework files. |
| STK-13 | Control the sensor supply voltage with a programmable power supply. |
| STK-14 | Send BLE UART commands through a Nordic dongle in command/response mode, read the responses, and measure the time until each response. |
| STK-15 | Scan for BLE sensors, select one, and measure its advertising profile. |
| STK-16 | Provide the dongle's embedded firmware, built with SEGGER Embedded Studio against nRF5 SDK 17. |
| STK-17 | Log the BLE session to a text file. |
| STK-18 | Measure current with a multimeter over RS-232 through a USB converter. *(future when written; implemented by the TTi 1604 driver, `DMM-`, since `v0.01.0000`)* |
| STK-19 | Evaluate a sub-1 GHz radio with an ST S2-LP development kit over USB: program and read every register, transmit, receive, and log all data to a file. |
| STK-20 | Use the kit's existing ST firmware if it is fit for purpose, rather than writing firmware for it. |
| STK-21 | Read the local temperature using a Raspberry Pi Pico 2 and a DollaTek SHT30-D temperature sensor (issue #104). |
| STK-22 | The firmware downloaded to the Pico shall report its title and version number. |
| STK-23 | Watch a bench test run while it goes, and control it: start one or attach to one, pause, restart from a chosen step, or abort, and see each test case, step and instrument's commands and responses (issue #130). |
| STK-24 | Capture what a device prints on its serial port - its console or a test UART - for a time or until an expected line, and check the lines: how many came, whether one matched, and a value one carried (issue #247, Jira TX-1083). |
| STK-25 | Measure the current a device draws with a Nordic Power Profiler Kit II, as its supply or in its supply line: the average current over a window, the charge between edges, and pulse widths and counts (issue #342, Jira TX-1079). |
| STK-26 | Shake a device at a known vibration from the bench: a frequency, and a velocity RMS set from a calibration made on a reference accelerometer, with its uncertainty stated, the device under test in the reference's place, so that a vibration, RMS or machine-on test compares the device with a known stimulus rather than a hand tap (issue #246, Jira TX-1082). |

## 5. Element structure

Requirements are grouped by the element that implements them. Identifier
prefixes are per element so they stay unique as instruments are added.

| Prefix | Element | Rationale for being separate |
|---|---|---|
| `CORE-` | `benchtools.core` | Shared by every instrument: the link, SCPI plumbing, validation, simulator harness. Must contain nothing instrument-specific. |
| `ANA-` | `benchtools.analysis` | Operates on captured records, not live instruments, so it is deterministic and replayable. |
| `INST-` | `benchtools.instruments` | Requirements common to all drivers. |
| `SCOPE-` | `benchtools.instruments.tek3014b` | The oscilloscope driver. |
| `JLINK-` | `benchtools.instruments.jlink` | The SEGGER J-Link debug probe driver. Not a SCPI instrument, and the only element that reaches the target through a debug probe rather than a measurement link. |
| `BLE-` | `benchtools.instruments.nordic_dongle` **and** `firmware/nordic_dongle` | The BLE bench dongle: host driver and the dongle's own firmware. One element, because the protocol between them is one design decision and splitting it across two elements would let the halves drift apart. |
| `S2LP-` | `benchtools.instruments.s2lp` | The ST S2-LP development kit. Unlike the BLE dongle, the firmware is **ST's own** (STK-20), so this element is a host driver only and the firmware's command set is an external interface rather than something this project controls. |
| `DMM-` | `benchtools.instruments.tti1604` | The Aim-TTi 1604 bench multimeter. Separate from `INST-` because it is read as a stream of display frames over an optically isolated serial link, not by query (AD-26). |
| `PSU-` | `benchtools.instruments.gpd3303d` | The GW Instek GPD-3303D bench supply. Separate from `INST-` because its command set is neither SCPI nor shared with any other instrument here, and its single output switch is a hardware constraint that shapes its whole interface. |
| `PICO-` | `benchtools.instruments.pico2_test_board` **and** `firmware/pico2_test_board` | The PICO2 Test Board (the Pico 2 SHT30 Temperature Sensor before #330), a Pico 2 bench thermometer with LEDs and a frequency generator: host driver and the Pico's own firmware. One element for the same reason as `BLE-`: the line protocol between them is one design decision. |
| `SER-` | `benchtools.instruments.serial_capture` | The serial capture instrument: a host-side driver that records a device's serial output. Separate from `INST-` because it has a command set of its own (`RD`, `WR`, `ROUTINE`), and from every other element because it has no hardware of its own beyond a USB serial adapter. |
| `PSCOPE-` | `benchtools.instruments.picoscope3000` | The PicoScope 3000D series MSO: four analogue channels, sixteen digital inputs and a signal generator. Separate from `SCOPE-` because it is a different instrument reached a different way: not a SCPI instrument and not on a message link at all, but a C library (`ps3000a`) called through `ctypes`. |
| `SHAKER-` | `benchtools.instruments.shaker` | The shaker: an exciter driven by a frequency generator channel, calibrated on a reference accelerometer and then set open loop. Separate from `PICO-` because it is not the board: it composes a generator channel, an exciter and a reference into one instrument with two modes, limits and a calibration of its own, and its reference is a device's, provided by a plugin. |
| `PPK-` | `benchtools.instruments.ppk2` | The Nordic Power Profiler Kit II: a supply and current meter sampling 100 000 times a second, with eight logic inputs. Separate from `PSU-` and `DMM-` because it is neither: it streams samples rather than answering for a reading, in a binary protocol of its own, and is a source and a meter at once. |
| `RUN-` | `benchtools.runner` | The bench test runner. |
| `VIEW-` | `benchtools.viewer` | The test run viewer: a browser page onto a run. Separate from `RUN-` because it is a client of the runner - of its event log and control channel - and sits above it in the layering, so the runner never depends on it. |

---

## 6. CORE — instrument-agnostic foundations

### 6.1 Instrument link

| ID | Requirement | Source | Verification | Release |
|---|---|---|---|---|
| CORE-FR-001 | The link layer shall establish a connection to an instrument using the VXI-11 TCP/IP Instrument Protocol over ONC-RPC, implemented without any third-party library. | STK-01, STK-06 | Test | `v0.01.0000` |
| CORE-FR-002 | The link layer shall discover the VXI-11 core channel port via the instrument's portmapper (TCP, falling back to UDP), and shall accept an explicit port override. | STK-01 | Test | `v0.01.0000` |
| CORE-FR-003 | The link layer shall provide a raw TCP socket transport for instruments that expose a SCPI socket. | STK-01, STK-07 | Test | `v0.01.0000` |
| CORE-FR-004 | The link layer shall provide an in-process transport driven by a simulated instrument, and shall not depend on any particular instrument's simulator. | STK-07 | Test | `v0.01.0000` |
| CORE-FR-005 | The link layer shall provide message framing for terminator-delimited responses, length-delimited binary blocks, and responses bounded only by end-of-message. | STK-01 | Test | `v0.01.0000` |
| CORE-FR-006 | The link layer shall provide an optional transport that delegates to a VISA library, which shall not be required for normal operation. | STK-06 | Test | `v0.01.0000` |
| CORE-FR-007 | The link layer shall transfer messages of arbitrary length, chunking writes to the link's negotiated maximum and reassembling chunked responses. | STK-01 | Test | `v0.01.0000` |
| CORE-FR-008 | The link layer shall probe the VXI-11 logical device names used by both VXI-11.2 and VXI-11.3 devices, and shall report which was accepted. | STK-01 | Test | `v0.01.0000` |
| CORE-FR-009 | The link layer shall provide a transport to a child process over its standard input and output, for tools that speak a line protocol rather than listening on a socket. It shall work on Windows as well as POSIX hosts, retain the child's diagnostic output, and report that output if the child exits unexpectedly. | STK-07, STK-09, STK-11 | Test | `v0.01.0000` |
| CORE-FR-017 | The link layer shall provide a serial-port transport, selecting the port by name (``COM5``, ``/dev/ttyACM0``), and shall also accept a port published over TCP so that a container can reach a device attached to another machine. The serial library shall be an optional dependency. | STK-14, STK-18 | Test | `v0.01.0000` |
| CORE-FR-010 | Transport backends and resource-string schemes shall be held in registries, so a new link type can be added from its own module without modifying the factory. | STK-07 | Test, Inspection | `v0.01.0000` |
| CORE-FR-011 | The link layer shall accept a host name, an IPv4 address, or a VISA-style resource string, and shall select a transport automatically. | STK-01 | Test | `v0.01.0000` |

### 6.2 Generic instrument base

Not every bench instrument speaks SCPI. A debug probe (§10) is driven over GDB/MI,
a BLE dongle over its own serial protocol. The lifecycle those drivers share with
a SCPI instrument is therefore specified separately from the SCPI vocabulary, so
the runner can treat any of them as a bench instrument.

| ID | Requirement | Source | Verification | Release |
|---|---|---|---|---|
| CORE-FR-012 | A generic instrument base shall provide the link lifecycle — open, initialise to a known state, close, and use as a context manager — without assuming any particular command language. | STK-07, STK-09 | Test | `v0.01.0000` |
| CORE-FR-013 | The generic base shall hold instrument identification as manufacturer, model, serial number and firmware, populated through a hook each driver implements, and shall cache it until a refresh is requested. | STK-07 | Test | `v0.01.0000` |
| CORE-FR-014 | The generic base shall declare the simulator class used when the resource string selects simulation, so that any driver is verifiable without hardware irrespective of its command language. | STK-07 | Test | `v0.01.0000` |
| CORE-FR-015 | The generic base shall provide an event-queue read and an error check that a driver may override, defaulting to reporting no events for instruments that have no error queue. | STK-07 | Test | `v0.01.0000` |
| CORE-FR-016 | Closing an instrument shall never raise, so that a failure during a measurement cannot be masked by a failure while cleaning up. | STK-07 | Test | `v0.01.0000` |

### 6.3 SCPI instrument base

Extends §6.2 with the SCPI and IEEE 488.2 vocabulary.

| ID | Requirement | Source | Verification | Release |
|---|---|---|---|---|
| CORE-FR-020 | A common base shall provide the link lifecycle: connect, initialise to a known communication state, close, and use as a context manager. | STK-07 | Test | `v0.01.0000` |
| CORE-FR-021 | The base shall provide command and query primitives, including typed scalar queries and compound multi-field queries. | STK-07 | Test | `v0.01.0000` |
| CORE-FR-022 | The base shall parse and cache the ``*IDN?`` response into manufacturer, model, serial number and firmware, and shall degrade rather than fail on a response with fewer fields. | STK-07 | Test | `v0.01.0000` |
| CORE-FR-023 | The base shall provide the IEEE 488.2 mandated operations: reset, clear status, operation complete, event status register. | STK-07 | Test | `v0.01.0000` |
| CORE-FR-024 | The base shall read the instrument's error queue and raise if any event was reported. The default implementation shall follow SCPI-1999 ``SYSTem:ERRor?``, and shall be overridable for instrument families that differ. | STK-07 | Test | `v0.01.0000` |
| CORE-FR-025 | Error queue polling shall be bounded, so a stuck queue cannot hang the caller. | STK-07 | Test | `v0.01.0000` |
| CORE-FR-026 | Connecting shall not reset the instrument's front-panel setup. | STK-01 | Test | `v0.01.0000` |
| CORE-FR-027 | The base shall encode and decode IEEE 488.2 definite- and indefinite-length arbitrary block data, for use by waveform transfer, trace transfer and bulk upload. | STK-04, STK-07 | Test | `v0.01.0000` |
| CORE-FR-028 | The base shall provide raw command and query access, for instrument features a driver does not wrap. | STK-07 | Test | `v0.01.0000` |

### 6.4 Validation and shared types

| ID | Requirement | Source | Verification | Release |
|---|---|---|---|---|
| CORE-FR-030 | A shared enumeration base shall accept a member, a member name or a SCPI mnemonic, case-insensitively, and shall reject anything else with a message listing the valid values. | STK-07 | Test | `v0.01.0000` |
| CORE-FR-031 | Shared validation shall check ranges, channel availability and enumerated choices, raising a message that names the setting, the offending value, the permitted range and the unit. | STK-03, STK-07 | Test | `v0.01.0000` |

### 6.5 Simulator harness

| ID | Requirement | Source | Verification | Release |
|---|---|---|---|---|
| CORE-FR-050 | A build's manifest - the version and build date its build system recorded beside the image - shall be readable by any element that needs it, and the diagnostic for a missing one shall name every path searched and take from the caller the sentence saying how that particular build produces one. | STK-07, STK-16 | Test | `v0.01.0000` |
| CORE-FR-061 | The link layer shall support instruments that send without being asked: reading whatever bytes have arrived without waiting for an end-of-message - which a serial port never signals - and discarding everything received but not yet read, including input held by the operating system, so that a reading taken on request is not one that was waiting in a buffer. | STK-18 | Test | `v0.01.0000` |
| CORE-FR-062 | A simulated instrument that streams on a virtual clock shall be told how long the driver is prepared to wait, so that output due later than that is a timeout, as it is on a real link, rather than data the driver would never have received. | STK-07, STK-18 | Test | `v0.01.0000` |
| CORE-FR-063 | Each instrument shall carry a short event-log name - 1 to 8 characters, an upper-case letter then A-Z, 0-9 or _ - and every record logged by the instrument or by anything it owns (its transport, its sessions) shall carry that name, from the instrument's construction on, so two instruments of one driver are told apart. Without a name given, it shall be the driver's default: `PSU`, `BLE`, `JLINK`, `RF`, `SCOPE`, `DMM`, `TEMP` (Pico 2 + SHT30-D thermometer), `SERIAL` (serial capture instrument, #247), `PSCOPE` (PicoScope 3000D MSO, #200), `PPK` (Nordic Power Profiler Kit II, #342), `SHAKER` (the shaker, #246); a record from nothing named shall be `BENCH` (#126). | STK-19 | Test | `v0.01.0000` |
| CORE-FR-060 | Every instrument's and the runner's log records shall be writable, while a run is in progress, to one event log of one JSON object per line, each carrying the short upper-case name of the instrument it came from (`PSU`, `BLE`, `RF`, `TEMP`, ...) or `TEST` for the runner, so that another program can follow the run as it happens and tell its sources apart. | STK-19 | Test | `v0.01.0000` |
| CORE-FR-064 | A record in the event log shall be able to carry, beside its text, a `kind` naming what happened and a `data` object with its details, so that a reader can follow the run without parsing text. `data` shall be standard JSON - a value that is not finite written as text, bytes as hex except a field that carries text such as a sensor's reply, which is written as text when it decodes as text with its hex beside it, a long sequence cut short and saying so - and a reader that ignores the two fields shall be unaffected. | STK-19 | Test | `v0.01.0000` |
| CORE-FR-065 | A driver shall be able to log a measured value as a `reading` record - quantity, value, unit, and details such as the channel - where it has the value in hand, so a reader of the event log can graph it without parsing the instrument's reply. | STK-23 | Test | `v0.01.0000` |
| CORE-FR-066 | Device-specific code - frame decoders, S2-LP register files, viewer panels, field names for sample actions, and named functions for the viewer's device analyses - shall be loadable at run time from a plugin: a folder holding a Python package, named by path, outside the `benchtools` package. No module under `benchtools/` other than the simulators shall import device-specific code. A folder that holds no plugin, fails to import or register, or has the name of a plugin already loaded shall be refused, naming the folder. | STK-07, STK-08 | Test | `v0.03.0000` |
| CORE-FR-067 | The S2-LP actions that decode frames - `dut_samples`, `dut_frame`, `measure_preamble`, `check_preamble` - shall take the decoder by name from the plugins loaded, or the only one loaded if none is named, and shall refuse, naming the decoders loaded, when the name is unknown or there is no single one to choose. `kepler_samples` and `kepler_frame` shall remain for one release as the same actions with the `kepler` decoder, and, with no `kepler` plugin loaded, shall load the checkout's Kepler plugin with a warning saying what to write instead; so shall Kepler's old register file path `configs/s2lp_kepler_433_rx.regs` when nothing is at it. | STK-08, STK-19 | Test | `v0.03.0000` |
| CORE-FR-068 | An input path `plugin:<name>/<file>` shall name a file a loaded plugin provides - a register file by its name, or a path within the plugin's folder - and shall be refused when the plugin is not loaded, the file is missing, or the path leaves the folder. | STK-08 | Test | `v0.03.0000` |
| CORE-FR-069 | A bench file and a specification shall name the plugins they need in a `plugins:` list of folders relative to the file, and `benchtools run`, `benchtools s2lp` and `benchtools view` shall take `--plugin PATH`, repeatable. A run loads all of them before it starts, and stops before it starts if one cannot be loaded. | STK-08 | Test | `v0.03.0000` |
| CORE-FR-070 | Every run's record, its `run_start` event, its Markdown report and its JUnit properties shall name each plugin loaded, its folder, the git commit the folder is at, and whether the folder had uncommitted changes, or that it is not a git checkout. | STK-08 | Test | `v0.03.0000` |

### 6.6 Simulation

| ID | Requirement | Source | Verification | Release |
|---|---|---|---|---|
| CORE-FR-040 | A shared simulator harness shall provide SCPI message dispatch, compound-message splitting, the IEEE 488.2 mandated queries, an event queue and binary replies, so each instrument's simulator implements only its own behaviour. | STK-07 | Test | `v0.01.0000` |
| CORE-FR-041 | An unrecognised command shall be recorded in the simulated event queue rather than ignored, so that a driver which misspells a command fails a test instead of passing silently. | STK-07 | Test | `v0.01.0000` |

### 6.7 CORE non-functional

| ID | Requirement | Verification | Release |
|---|---|---|---|
| CORE-NFR-001 | The package shall have no mandatory third-party runtime dependencies. | Inspection, Test | `v0.01.0000` |
| CORE-NFR-002 | The package shall run on CPython 3.8 or later. | Inspection | `v0.01.0000` |
| CORE-NFR-003 | Optional dependencies shall be imported lazily, and their absence shall produce a diagnostic naming the missing extra rather than an ``ImportError``. | Test | `v0.01.0000` |
| CORE-NFR-004 | Settings shall be validated before transmission; a rejected setting shall leave the instrument unmodified. | Test | `v0.01.0000` |
| CORE-NFR-005 | All errors shall be reported through a single typed exception hierarchy, and diagnostics shall name the probable cause and the corrective action. | Test | `v0.01.0000` |
| CORE-NFR-006 | Every I/O operation shall be bounded by a timeout. | Test, Inspection | `v0.01.0000` |
| CORE-NFR-007 | Statement coverage of the unit test suite shall be at least 90%. | Test | `v0.01.0000` |
| CORE-NFR-008 | `benchtools.core` shall contain no reference to any instrument, and shall be importable without importing any other element. | Test | `v0.01.0000` |
| CORE-NFR-009 | Dependencies between elements shall point one way only: core, then analysis, then instruments, then runner. | Test | `v0.01.0000` |

---

## 7. ANA — analysis of captured records

| ID | Requirement | Source | Verification | Release |
|---|---|---|---|---|
| ANA-FR-001 | Analysis shall decode raw digitiser codes from binary transfers of 1 or 2 bytes per point, signed or unsigned, big-endian. | STK-04 | Test | `v0.01.0000` |
| ANA-FR-002 | Analysis shall scale a record to seconds and volts using the instrument's preamble, per `Xn = XZEro + XINcr(n - PT_Off)` and `Yn = YZEro + YMUlt(raw - YOFf)`. | STK-04 | Test | `v0.01.0000` |
| ANA-FR-003 | A record transferred as a sub-range shall still report absolute record times. | STK-04 | Test | `v0.01.0000` |
| ANA-FR-004 | Analysis shall detect samples at the digitiser rail and report them, because level estimation and every threshold-derived timing result is invalid on a clipped record. | STK-05 | Test | `v0.01.0000` |
| ANA-FR-005 | Analysis shall export records to CSV, with one shared time column for a multi-channel capture. | STK-04 | Test | `v0.01.0000` |
| ANA-FR-010 | Analysis shall estimate the base and top levels of a two-state signal robustly in the presence of overshoot and ringing. | STK-05 | Test | `v0.01.0000` |
| ANA-FR-011 | Analysis shall locate threshold crossings of a given polarity. | STK-05 | Test | `v0.01.0000` |
| ANA-FR-012 | Crossing times shall be refined by interpolation between the straddling samples, so timing resolution is not limited to the sample interval. | STK-05 | Test | `v0.01.0000` |
| ANA-FR-013 | Edge detection shall apply a hysteresis band to suppress duplicate edges caused by noise near the threshold. | STK-05 | Test | `v0.01.0000` |
| ANA-FR-014 | Thresholds shall be derivable either from each channel's own amplitude as a percentage, or as one absolute voltage applied to every channel. | STK-05 | Test | `v0.01.0000` |
| ANA-FR-015 | Analysis shall measure every period in a record and report mean, minimum, maximum, standard deviation, peak-to-peak jitter and frequency. | STK-05 | Test | `v0.01.0000` |
| ANA-FR-016 | Analysis shall measure the timing spread of an arbitrary number of channels crossing a threshold in a given direction, reporting per-channel times, per-channel skews relative to a reference, the earliest and latest channel, and the overall spread. | STK-05 | Test | `v0.01.0000` |
| ANA-FR-017 | Analysis shall measure pulse widths and transition times. | STK-05 | Test | `v0.01.0000` |
| ANA-FR-020 | Analysis shall render records to an image file host-side. | STK-04 | Test | `v0.01.0000` |
| ANA-FR-021 | A rendered plot shall be annotatable with each channel's measured edge and the resulting spread. | STK-05 | Test | `v0.01.0000` |
| ANA-FR-022 | Analysis shall hold repeated readings of one quantity, each with what it was read from and when, and report how many were taken against how many were asked for, the lowest, highest and mean, and the spread between the lowest and highest. A set that got fewer readings than asked for shall keep those it got. | STK-05 | Test | `v0.01.0000` |

---

## 8. INST — requirements common to all drivers

| ID | Requirement | Source | Verification | Release |
|---|---|---|---|---|
| INST-FR-001 | A driver shall be provided for any instrument answering ``*IDN?``, supporting identification, error-queue reading and raw SCPI, for instruments without a dedicated driver. | STK-07, STK-08 | Test | `v0.01.0000` |
| INST-FR-002 | Each driver shall declare the simulator used for a ``sim://`` resource, so the link layer needs no knowledge of instruments. | STK-07 | Test | `v0.01.0000` |
| INST-FR-003 | Each driver's capability envelope shall be data-driven, so another model in the same family can be supported without code change. | STK-07 | Test | `v0.01.0000` |

---

## 9. SCOPE — Tektronix TDS3014B driver

| ID | Requirement | Source | Verification | Release |
|---|---|---|---|---|
| SCOPE-FR-010 | Enable and disable each of up to four input channels independently. | STK-02 | Test | `v0.01.0000` |
| SCOPE-FR-011 | Report which channels are currently displayed. | STK-02 | Test | `v0.01.0000` |
| SCOPE-FR-012 | Set the volts per division of each channel over 1 mV/div to 10 V/div. | STK-03 | Test | `v0.01.0000` |
| SCOPE-FR-013 | Set the vertical screen position of each channel over -5 to +5 divisions. | STK-03 | Test | `v0.01.0000` |
| SCOPE-FR-014 | Set the input offset, coupling and bandwidth limit of each channel. | STK-03 | Test | `v0.01.0000` |
| SCOPE-FR-015 | Read back the complete vertical setup of a channel. | STK-03 | Test | `v0.01.0000` |
| SCOPE-FR-016 | Apply a complete vertical setup in a single instrument message. | STK-03 | Test | `v0.01.0000` |
| SCOPE-FR-020 | Set the main time base over 4 ns/div to 10 s/div. | STK-04 | Test | `v0.01.0000` |
| SCOPE-FR-021 | Set the horizontal delay. | STK-04 | Test | `v0.01.0000` |
| SCOPE-FR-022 | Set the acquisition record length to a supported value (500 or 10 000 points). | STK-04 | Test | `v0.01.0000` |
| SCOPE-FR-030 | Configure an A-event edge trigger: source, level, slope, coupling and mode. | STK-04 | Test | `v0.01.0000` |
| SCOPE-FR-031 | Report the trigger state and force a trigger. | STK-04 | Test | `v0.01.0000` |
| SCOPE-FR-040 | Arm a single-sequence acquisition and wait for completion within a caller-specified timeout. | STK-04 | Test | `v0.01.0000` |
| SCOPE-FR-041 | Start and stop free-running acquisition. | STK-04 | Test | `v0.01.0000` |
| SCOPE-FR-042 | Select the acquisition mode and, for averaging, the average count. | STK-04 | Test | `v0.01.0000` |
| SCOPE-FR-043 | On acquisition timeout, raise a distinct exception naming the likely cause and reporting the trigger state. | STK-04 | Test | `v0.01.0000` |
| SCOPE-FR-050 | Transfer waveform records from one or more channels of a single acquisition, so the channels share a common time base. | STK-04, STK-05 | Test | `v0.01.0000` |
| SCOPE-FR-051 | Support 1-byte and 2-byte transfer widths and both binary and ASCII encodings, decoding all to identical digitiser codes. | STK-04 | Test | `v0.01.0000` |
| SCOPE-FR-052 | Transfer a caller-specified sub-range of the record. | STK-04 | Test | `v0.01.0000` |
| SCOPE-FR-053 | Report digitiser clipping on a captured record. | STK-05 | Test | `v0.01.0000` |
| SCOPE-FR-060 | Take immediate measurements using the instrument's own engine, including period, frequency, amplitude, rise time and two-source delay. | STK-05 | Test | `v0.01.0000` |
| SCOPE-FR-061 | Report an instrument measurement that could not be computed as an error, not as the instrument's 9.9E37 sentinel. | STK-05 | Test | `v0.01.0000` |
| SCOPE-FR-062 | Provide the N-channel timing spread and host-side period statistics from a single acquisition, using the analysis element. | STK-05 | Test | `v0.01.0000` |
| SCOPE-FR-080 | Capture the instrument's screen over the instrument link and write it to a file. | STK-04 | Test | `v0.01.0000` |
| SCOPE-FR-081 | Fall back to a supported hardcopy format if the requested one is refused. | STK-04 | Test | `v0.01.0000` |
| SCOPE-FR-090 | Provide a behavioural simulator sufficient to exercise every layer above the socket without hardware. | STK-06 | Test | `v0.01.0000` |
| SCOPE-FR-100 | Provide a command-line interface covering identification, capture, screen capture, measurement, period statistics and channel spread. | STK-04, STK-05 | Test | `v0.01.0000` |
| SCOPE-FR-101 | Report the instrument's event queue using the Tektronix ``ALLEv?`` form. | STK-01 | Test | `v0.01.0000` |

---

## 10. JLINK — SEGGER J-Link debug probe driver

The probe is not an instrument in the SCPI sense: it does not answer `*IDN?` and
has no error queue. It is nonetheless a *bench instrument* — it is configured,
it is commanded, and it yields measurements — so it implements the generic base of
§6.2 and is usable from the runner of §19.

### 10.1 Link to the probe

| ID | Requirement | Source | Verification | Release |
|---|---|---|---|---|
| JLINK-FR-001 | The driver shall communicate with the target through the GDB machine interface (GDB/MI), parsing result, asynchronous, stream and prompt records, including nested tuples and lists, C-string escapes, and repeated result names. | STK-09 | Test | `v0.01.0000` |
| JLINK-FR-002 | The driver shall issue MI commands with a sequence token and correlate each reply to its command, shall surface an MI error as a typed exception naming the command and the reason, and shall drain asynchronous records that arrive between commands rather than discarding them. | STK-09 | Test | `v0.01.0000` |
| JLINK-FR-003 | The driver shall locate and launch the SEGGER J-Link GDB Server and a GDB for the target architecture, searching the executable names used on Windows first, on `PATH` and then in the directories the SEGGER and Arm installers use, shall accept a GDB only if it can debug an ARM target, and shall report a clear diagnostic naming the missing tool and where it is normally installed. | STK-09, STK-11 | Test | `v0.01.0000` |
| JLINK-FR-004 | The driver shall attach to a GDB server already listening, whether started by the user or running on another host, and shall not attempt to spawn a server on a host that is not the local one. On attaching it shall halt the core and read its registers afresh, because a client attaching after an earlier one resumed the core with `monitor go`, which GDB never sees, finds the core running, and it would otherwise be taken for halted (issue #349). | STK-09, STK-11 | Test | `v0.01.0000` |
| JLINK-FR-005 | The driver shall close the link and stop only the server it started itself, leaving a server it merely attached to running. | STK-09 | Test | `v0.01.0000` |
| JLINK-FR-006 | When the link closes, the driver shall leave the target's core running unless the caller asked for it to stay halted. The core is halted on attach (JLINK-FR-004) and the GDB Server does not resume it on detach, so a read or a verification would otherwise stop the firmware it was looking at (issue #69). | STK-09 | Test | `v0.01.0000` |
| JLINK-FR-007 | The driver shall offer two backends, selected by the option `backend` in a bench configuration's probe options and by `--backend` on the command line: `gdb`, the default, through the J-Link GDB Server and an ARM GDB; and `segger`, through SEGGER's J-Link Commander (`JLink.exe` command files) and J-Link RTT Logger only, with no GDB. A backend that is neither shall be refused, naming the two. The `segger` tools shall be searched for as the GDB Server is (JLINK-FR-003): on `PATH`, then in the SEGGER install directories, newest release first, with a diagnostic naming the missing tool (issue #71). | STK-09, STK-11 | Test | `v0.03.0000` |
| JLINK-FR-008 | On the `segger` backend the driver shall provide identification, flashing of an ELF or Intel HEX image, verification, erasure, memory read and write, reset, run and halt, restoring an image set (JLINK-FR-025), and RTT reading. It shall verify a flash by reading every range of the image back and comparing it, confirm an erase by reading flash back (as JLINK-FR-023), read back every write to memory - flash, UICR, RAM - in a separate Commander run and raise if it does not hold, but not by default a write any byte of which is in the Cortex-M peripheral or system region, whose write-1-to-clear or write-1-to-set bits do not read back as written; resume the core on every run request, whatever the driver did before; report whether the core is halted from DHCSR read in a run of its own, raising when a run left it halted or a halt did not hold; and leave the core running on close unless asked to leave it halted (as JLINK-FR-006). Each RTT session shall read a file of its own, the logger shall be asked to quit before it is terminated and its last bytes read, and a logger whose start is interrupted shall be stopped. Every other operation - variables, expressions, breakpoints, watchpoints, stepping, registers, the call stack, timing between code locations, `monitor` commands and writing to RTT - shall be refused before anything is sent to the probe, by an error naming the operation and the backend. | STK-09 | Test | `v0.03.0000` |
| JLINK-FR-009 | Every flash, verification, erasure and restore result, and the command line's `info`, shall record which backend produced it, so that a report says which mechanism programmed or erased the part. | STK-09, STK-12 | Test | `v0.03.0000` |

### 10.2 Target configuration

| ID | Requirement | Source | Verification | Release |
|---|---|---|---|---|
| JLINK-FR-010 | The driver shall accept the target device name, debug interface (SWD or JTAG), interface speed, probe serial number, and the core clock frequency, and shall hold each probe's capability envelope — hardware breakpoint count, watchpoint count, RTT channel count and maximum transfer size — as data rather than in code. | STK-09 | Test, Inspection | `v0.01.0000` |
| JLINK-FR-011 | The driver shall load target symbols from an ELF file, reporting a missing or unreadable file before any target operation is attempted. | STK-09 | Test | `v0.01.0000` |

### 10.3 Programming and verification

| ID | Requirement | Source | Verification | Release |
|---|---|---|---|---|
| JLINK-FR-020 | The driver shall programme the target from an ELF or Intel HEX file and report the sections written, their addresses, their sizes and the elapsed time. It shall keep caller-named address ranges across the programming, writing them back and checking they read back, because programming an image that holds part of a page erases the rest of that page (issue #69). | STK-09 | Test | `v0.01.0000` |
| JLINK-FR-021 | The driver shall verify the target's memory against the binary section by section, and shall report per-section verdicts, not merely an overall result. | STK-09 | Test | `v0.01.0000` |
| JLINK-FR-022 | A verification mismatch shall raise, naming the sections that differ. A verification over an empty section list shall be reported as not matched, never as a pass. | STK-09 | Test | `v0.01.0000` |
| JLINK-FR-023 | The driver shall erase the target's non-volatile memory, from reset with the core halted, and shall confirm the erasure by reading the flash back rather than trusting the server's report, raising if it did not happen. | STK-09 | Test | `v0.01.0000` |
| JLINK-FR-024 | The driver shall report what the build system recorded about the image it programmed - the version and the build date - from the manifest beside that image, so a test can state the version it put on a part rather than repeating one into a specification where it would go stale. | STK-09, STK-16 | Test | `v0.01.0000` |
| JLINK-FR-025 | The driver shall programme a given list of images in order - for example SoftDevice, bootloader, application and settings - in one step usable in a specification's teardown, reading the given ranges (by default the nRF52's UICR) before programming, writing them back after any image that disturbs them, and reading them again at the end. A range that does not read as it did, or an image that does not verify, shall be an error. In place of the list it shall take a backup made under JLINK-FR-026: it shall refuse the backup before anything is sent to the target if a file is missing or its SHA-256, or the bytes it holds, differ from the manifest's; back up the target's present state first, unless told not to; chip-erase the target first by default only when the backup holds the whole flash and UICR, and otherwise refuse unless the erase is stated, naming what an erase would lose; save every kept range the backup does not hold before an erase; programme and verify each region's file, UICR's first after an erase; restore a kept range the backup holds from the backup and write back one it does not hold; and read every region back and compare it with the manifest's SHA-256, a difference being an error. A failure while programming shall say that the part is erased or partly programmed, how to re-run the restore and where its state before the restore was saved. | STK-08 | Test | `v0.02.0000` |
| JLINK-FR-026 | The driver shall back up named regions of the target's memory - by default the nRF52840's whole flash and its UICR - reading them with the core held halted from a reset, so that the firmware cannot write them during the read, into one Intel HEX file per region and a manifest recording each region's name, address, size and file, the SHA-256 of the region's bytes and of the file, the backend and the `benchtools` version. Each backup shall go into a new directory, so that none is written over another. Each region shall be read twice, to catch a fault in the transfer or the read, and its file read back; reads that differ, or a file that does not read back as the bytes, shall be an error and leave no manifest. The step shall end with a reset that lets the core run, unless asked to leave it halted. | STK-08, STK-09 | Test | `v0.05.0000` |

### 10.4 Execution control

| ID | Requirement | Source | Verification | Release |
|---|---|---|---|---|
| JLINK-FR-030 | The driver shall reset the target, optionally halting at the reset vector, and shall run, halt, resume and single-step the core. | STK-09 | Test | `v0.01.0000` |
| JLINK-FR-031 | The driver shall report whether the core is halted, its program counter, and its register values. | STK-09 | Test | `v0.01.0000` |
| JLINK-FR-032 | The driver shall wait for the target to halt with a bounded timeout, and shall report the reason for the halt — breakpoint, watchpoint, step, signal or an unrecognised reason — rather than only that it stopped. | STK-09 | Test | `v0.01.0000` |
| JLINK-FR-033 | The driver shall set a breakpoint by source location, function or address, optionally temporary, optionally conditional, and optionally forced into hardware; it shall list, delete and clear breakpoints. | STK-09 | Test | `v0.01.0000` |
| JLINK-FR-034 | The driver shall refuse to set more hardware breakpoints than the probe's envelope allows, reporting the limit, rather than letting the request fail on the target. | STK-09 | Test | `v0.01.0000` |
| JLINK-FR-035 | The driver shall set watchpoints on a variable or address for write, read, or either access, within the probe's watchpoint envelope. | STK-09 | Test | `v0.01.0000` |
| JLINK-FR-036 | The driver shall run the target to a given location, reporting whether it arrived there or halted for another reason. | STK-09 | Test | `v0.01.0000` |

### 10.5 Target state

| ID | Requirement | Source | Verification | Release |
|---|---|---|---|---|
| JLINK-FR-040 | The driver shall read and write target memory of arbitrary length, splitting transfers to the probe's maximum transfer size, and shall provide byte, half-word and word accessors. | STK-09 | Test | `v0.01.0000` |
| JLINK-FR-041 | The driver shall read and write a variable by name, returning integers, floating-point values, booleans, strings and structures (as a field-by-field mapping, nested as the type nests) as the debug information describes them, and shall report a variable's address and size. A variable the debug information places at address 0 shall be refused, naming it, rather than read or written: on a Cortex-M address 0 is the vector table, and such a variable is one the linker discarded or a null pointer followed (issue #352). | STK-09 | Test | `v0.01.0000` |
| JLINK-FR-042 | The driver shall evaluate an arbitrary expression in the target's context. | STK-09 | Test | `v0.01.0000` |
| JLINK-FR-043 | The driver shall read a field of one to eight bytes as an integer in a byte order the caller states, because the byte order and width of a record programmed into a part are properties of that record and not of the core that loads it. A width or byte order outside what is supported shall be refused, since a misspelling would otherwise read a plausible and entirely wrong number. | STK-09 | Test | `v0.01.0000` |
| JLINK-FR-045 | The driver shall read the call stack, reporting for each frame its level, function, source file and line, and the frame address. | STK-09 | Test | `v0.01.0000` |

### 10.6 Real Time Transfer

| ID | Requirement | Source | Verification | Release |
|---|---|---|---|---|
| JLINK-FR-050 | The driver shall read from and write to an RTT channel without halting the core. | STK-09 | Test | `v0.01.0000` |
| JLINK-FR-051 | The driver shall read RTT as whole lines, retaining a partial line until its terminator arrives, and shall report how many lines are waiting. | STK-09 | Test | `v0.01.0000` |
| JLINK-FR-052 | The driver shall wait for RTT output matching a regular expression with a bounded timeout, and on timeout shall report both the pattern sought and the text that did arrive. | STK-09 | Test | `v0.01.0000` |
| JLINK-FR-053 | The driver shall send a command over RTT and return the matching response, so a firmware console is usable as a test interface. | STK-09, STK-10 | Test | `v0.01.0000` |
| JLINK-FR-054 | The driver shall report how many RTT lines arrive within a bounded interval, so that "the target is running" is a measurement a limit can fail rather than a timeout that raises. A target that started and said nothing is a failed test, not a broken bench. | STK-09, STK-10 | Test | `v0.01.0000` |
| JLINK-FR-055 | The driver shall log every RTT line to a file as it arrives, flushed per line so the log survives a target or host failure, and shall retain the complete history independently of the lines consumed by reads. | STK-09 | Test | `v0.01.0000` |

### 10.7 Timing between lines of code

| ID | Requirement | Source | Verification | Release |
|---|---|---|---|---|
| JLINK-FR-060 | The driver shall measure the elapsed time between two locations in the target's code, by a method the caller selects, and shall report the result in cycles and in seconds together with the method used. | STK-09 | Test | `v0.01.0000` |
| JLINK-FR-061 | The driver shall provide measurement by the Cortex-M DWT cycle counter, enabling the trace unit and the counter, and shall account for the counter's 32-bit wrap. | STK-09 | Test | `v0.01.0000` |
| JLINK-FR-062 | The driver shall provide measurement by the host clock, for targets with no cycle counter, and shall not present its result as more precise than the host clock permits. | STK-09 | Test | `v0.01.0000` |
| JLINK-FR-063 | The driver shall provide measurement from a target timer captured into variables by the firmware, given the timer's frequency. | STK-09 | Test | `v0.01.0000` |
| JLINK-FR-064 | The driver shall provide measurement from SWO/ITM trace, decoding the ITM packet stream, so that the interval is measured **without halting the core**. | STK-09 | Test | `v0.01.0000` |
| JLINK-FR-065 | Every timing result shall report the resolution of the method that produced it, and shall be flagged as not trustworthy when the measured interval is not large enough with respect to that resolution. Halting methods shall declare that they halt the target. | STK-09 | Test | `v0.01.0000` |
| JLINK-FR-066 | The driver shall repeat a timing measurement and report minimum, maximum, mean, spread and standard deviation over the repetitions. | STK-05, STK-09 | Test | `v0.01.0000` |
| JLINK-FR-067 | A timing result derived from no samples shall raise rather than report zero. | STK-09 | Test | `v0.01.0000` |

### 10.8 Bench and command-line use

| ID | Requirement | Source | Verification | Release |
|---|---|---|---|---|
| JLINK-FR-080 | The probe shall be registered as a bench driver, so a bench configuration and a test specification reference it by name like any instrument. | STK-10 | Test | `v0.01.0000` |
| JLINK-FR-081 | Every probe operation usable as a test step shall return a value or a record of plain types, so a declarative specification can assert on it without driver-specific code. | STK-10, STK-12 | Test | `v0.01.0000` |
| JLINK-FR-090 | A simulated probe shall answer the GDB/MI dialogue the driver uses, with a deterministic firmware model — symbols, memory, call stacks, RTT traffic, ITM events and a known interval between two locations — so the driver is fully verifiable without a probe or a target. | STK-09 | Test | `v0.01.0000` |
| JLINK-FR-091 | The simulated probe shall also run the J-Link Commander command files the `segger` backend writes, against the same simulated target, printing the messages the real tool prints, so that both backends are verifiable without a probe or a target. | STK-09 | Test | `v0.03.0000` |
| JLINK-FR-100 | A command-line interface shall expose identification, flashing, verification, erasure, backup and restore, reset, run, halt, memory and variable access, the call stack, RTT and timing, emitting JSON so results are usable from a script. | STK-09, STK-12 | Test | `v0.01.0000` |
| JLINK-FR-101 | The driver shall be able to read RTT without ever stopping the target: the GDB Server started with `-nohalt` and GDB never attached. A bench shall be able to offer this as a distinct driver, so a specification that requires it is refused a probe that would attach. | STK-09, STK-10 | Test | `v0.01.0000` |
| JLINK-FR-102 | The driver shall take a number from each of the next N RTT lines matching a pattern, counting only lines that arrive after it is asked, and return what it got when fewer arrive in time. | STK-09, STK-10 | Test | `v0.01.0000` |

### 10.9 JLINK non-functional

| ID | Requirement | Verification | Release |
|---|---|---|---|
| JLINK-NFR-001 | The driver shall add no mandatory third-party runtime dependency. | Inspection, Test | `v0.01.0000` |
| JLINK-NFR-002 | The driver shall run on Windows and on Linux, with no POSIX-only facility on either the process link or the RTT link. | Inspection, Test | `v0.01.0000` |
| JLINK-NFR-003 | Both links to the probe — GDB/MI and RTT — shall be capable of being TCP connections to a host other than the one running the driver, so that the driver can run inside a container while the probe is attached elsewhere. | Test, Inspection | `v0.01.0000` |
| JLINK-NFR-004 | A measurement shall never be reported without the method that produced it and that method's resolution. | Test | `v0.01.0000` |

---

## 11. BLE — Nordic dongle and its firmware

The element has two halves that must agree: firmware on an nRF52840 dongle, and
a host driver. Requirements are written once and apply to whichever half
implements them; §11.6 says which.

### 11.1 The host link

| ID | Requirement | Source | Verification | Release |
|---|---|---|---|---|
| BLE-FR-001 | The dongle and the host shall communicate over USB CDC with a line protocol in which a command is one line, a reply is one line beginning ``ok`` or ``err``, and an unsolicited event is one line beginning ``+``. The protocol shall be defined in a single artefact that both halves are built from. An advertised name should hold no space, because the protocol splits fields on spaces; the host shall keep the whole name of a `+sensor` line, where the name is last, shall join each part of a name that holds no `=` back onto it in other lines, keeping its spacing, and shall report each sensor whose name holds a space, because elsewhere a part that holds `=` cannot be told from a field (#415). | STK-14, STK-15 | Test, Inspection | `v0.01.0000` |
| BLE-FR-002 | Every command shall produce exactly one reply, including when it fails, so that a lost reply is detectable rather than appearing as a hang. A failure shall carry a numeric code and text. | STK-14 | Test | `v0.01.0000` |
| BLE-FR-003 | The firmware shall queue outgoing lines rather than block a radio event handler on the USB endpoint, and shall count lines it could not send. | STK-15 | Test, Inspection | `v0.01.0000` |
| BLE-FR-004 | The host shall be able to reconcile what it received against what the dongle sent, and a capture that lost lines shall be reported as incomplete rather than analysed as if complete. | STK-15, STK-17 | Test | `v0.01.0000` |
| BLE-FR-005 | The firmware shall report the lines it could not send to the host in a `+drop` event, sent once the queue has room, carrying the number lost since the previous one (#396; moved out of BLE-FR-003 by #427). | STK-15 | Test | `v0.04.0000` |
| BLE-FR-010 | Every event shall carry a timestamp taken on the dongle, resolving one microsecond, taken as close to the radio event as the stack allows. The timestamp shall not wrap within a measurement session. | STK-14, STK-15 | Test | `v0.01.0000` |
| BLE-FR-011 | The host shall record its own arrival time beside the dongle's timestamp, and shall not present the host figure as the measurement. | STK-14 | Test | `v0.01.0000` |
| BLE-FR-012 | The firmware shall report, on request, the version and the build date of the image it is running. The build date shall be the instant the image was built, in UTC, and shall be produced from a single source shared with the build. | STK-14, STK-16 | Test, Inspection | `v0.01.0000` |
| BLE-FR-013 | The firmware shall, on request, answer first and then restart into its bootloader, so that the host can refresh it over the same link without the operator touching the hardware. | STK-14 | Test | `v0.01.0000` |
| BLE-FR-014 | The host shall compare the version and build date on the dongle against those of a named build, shall report a difference in either as a mismatch, and shall be able to refresh the dongle and confirm afterwards that the intended image is running. | STK-14, STK-16, STK-17 | Test | `v0.01.0000` |

### 11.2 Scanning and selection

| ID | Requirement | Source | Verification | Release |
|---|---|---|---|---|
| BLE-FR-020 | The dongle shall scan for advertising devices for a given duration and report each device once, with its address, address type, signal strength and advertised name. | STK-15 | Test | `v0.01.0000` |
| BLE-FR-021 | A device that advertises no name shall be reported with an empty name rather than omitted. | STK-15 | Test | `v0.01.0000` |
| BLE-FR-022 | Scanning shall be filterable by name, by address and by minimum signal strength, and the filter shall be applied in the firmware. | STK-15 | Test | `v0.01.0000` |
| BLE-FR-023 | The host shall select one sensor, by index, address, name or object, and that selection shall persist for later commands. The address type shall travel with the address. | STK-15 | Test | `v0.01.0000` |
| BLE-FR-024 | Selecting an address that no scan has seen shall be permitted, so a suite that knows its sensor need not scan first. | STK-15 | Test | `v0.01.0000` |
| BLE-FR-025 | The host shall be able to choose the sensor heard most strongly, so that a specification can address whichever board is on the bench without naming one. Strength is received power at the dongle and is a property of the link at that moment, not of which board is nearest; a tie shall resolve to the lower scan index, so that repeating a scan selects the same board rather than alternating. Choosing from an empty scan shall be refused where it happens, because the alternative surfaces at connect time and reads as a link fault rather than an empty room. | STK-15 | Test | `v0.01.0000` |
| BLE-FR-026 | The host shall choose, from the last scan, the strongest sensor whose advertised name contains a given fragment, ignoring case unless asked not to, and shall name the sensors it heard when none matches. The firmware's own name filter is case-sensitive. | STK-15 | Test | `v0.01.0000` |

### 11.3 UART over BLE

| ID | Requirement | Source | Verification | Release |
|---|---|---|---|---|
| BLE-FR-040 | The dongle shall connect to the selected sensor, discover Nordic's UART Service, and subscribe to its notifications. | STK-14 | Test | `v0.01.0000` |
| BLE-FR-041 | The connection interval shall be reported, because it bounds every latency measured over that link. | STK-14 | Test | `v0.01.0000` |
| BLE-FR-042 | The host shall write bytes or text to the sensor without waiting for a reply. | STK-14 | Test | `v0.01.0000` |
| BLE-FR-043 | The host shall send a command and return the sensor's reply, in one operation. | STK-14 | Test | `v0.01.0000` |
| BLE-FR-044 | A sensor that does not reply within the timeout shall be reported as a timeout, not as a round trip of the timeout's length. | STK-14 | Test | `v0.01.0000` |
| BLE-FR-045 | A payload longer than the firmware accepts shall be refused by the host before transmission, naming the limit. | STK-14 | Test | `v0.01.0000` |
| BLE-FR-046 | A connection attempt shall listen for the sensor continuously for a window the host sets, 1 to 60 s, 15 s by default: a sensor that advertises every 9 s was missed by a fixed 5 s window at half duty. A dongle whose firmware cannot take the window shall be sent none, and the host shall log that it keeps its own. | STK-14, STK-15 | Test | `v0.01.0000` |
| BLE-FR-047 | The host shall set, per command, how long the dongle waits for the sensor's reply, 0.1 to 60 s: some commands take longer than others. A wait outside that range shall be refused before transmission; a dongle whose firmware cannot take it keeps its fixed 2 s, and the host shall log that the wait asked for was not honoured. | STK-14 | Test | `v0.01.0000` |
| BLE-FR-048 | The host shall send a command after which the sensor is expected to drop the link - a reset - and report whether it did within a timeout and, if so, the time from the write to the disconnection on the dongle's clock and the reason the link ended. A sensor that stays connected is a result, not an exception. | STK-14 | Test | `v0.01.0000` |
| BLE-FR-049 | A connection attempt that fails shall leave no link half-open: the host shall disconnect before reporting, so the next attempt is not refused. The report shall say whether the sensor never linked or linked but its UART service was not found, and a failure the dongle has already reported shall end the wait for it. A link that fails to establish - the dongle ends it with HCI reason 0x3E - shall be tried again, up to three attempts in all, the same bound as a `connect` step (BLE-FR-111), and each failed attempt tried again shall be logged with its number and reason, so a flaky link stays visible; no other failure shall be tried again. A `connect` step shall make no more attempts than its own bound, and each of its failed attempts shall be in the run's event log (BLE-FR-115). | STK-14 | Test | `v0.01.0000` |

### 11.4 Time until response

| ID | Requirement | Source | Verification | Release |
|---|---|---|---|---|
| BLE-FR-050 | The round trip from request to reply shall be measured on the dongle's microsecond clock, timestamped when the request is handed to the stack and when the notification arrives. | STK-14 | Test | `v0.01.0000` |
| BLE-FR-051 | The host's own round trip shall be measured and reported separately, as a cross-check on the link rather than as the sensor's latency. | STK-14 | Test | `v0.01.0000` |
| BLE-FR-052 | A command shall be repeatable, with minimum, maximum, mean, spread and standard deviation reported over the repetitions. | STK-14 | Test | `v0.01.0000` |
| BLE-FR-053 | Every latency result shall report the clock that produced it, that clock's resolution, and the connection interval; and shall be flagged as not trustworthy when the measured latency cannot be told apart from the connection interval. | STK-14 | Test | `v0.01.0000` |
| BLE-FR-054 | A latency result derived from no samples shall raise rather than report zero. | STK-14 | Test | `v0.01.0000` |

### 11.5 Advertising profile

| ID | Requirement | Source | Verification | Release |
|---|---|---|---|---|
| BLE-FR-030 | The dongle shall report every advertising event from a chosen address, timestamped, with signal strength, channel and payload. | STK-15 | Test | `v0.01.0000` |
| BLE-FR-031 | The host shall derive the advertising interval: mean, minimum, maximum, spread and standard deviation. | STK-15 | Test | `v0.01.0000` |
| BLE-FR-032 | Advertising reports of one event on several channels shall be coalesced into a single advertising event, so that the interval measured is between beacons and not between channels. | STK-15 | Test | `v0.01.0000` |
| BLE-FR-033 | The analysis shall account for the advertising delay the Bluetooth specification requires (0 to 10 ms per interval), stating the jitter a conforming sensor shows, so that correct behaviour is not reported as instability. | STK-15 | Test | `v0.01.0000` |
| BLE-FR-034 | Advertising events the sensor did not send shall be counted, against a nominal interval supplied by the caller or inferred from the capture, and the two cases shall be distinguishable. | STK-15 | Test | `v0.01.0000` |
| BLE-FR-035 | The proportion of the capture in which the sensor kept to its rate (duty cycle) and the proportion of expected events received shall be reported. | STK-15 | Test | `v0.01.0000` |
| BLE-FR-036 | A capture too short for statistics shall report the counts it has and raise only when a statistic is actually asked for. | STK-15 | Test | `v0.01.0000` |

### 11.6 Firmware, tooling and bench use

| ID | Requirement | Source | Verification | Release |
|---|---|---|---|---|
| BLE-FR-060 | The session shall be loggable to a text file: every line in both directions, host-timestamped, flushed per line so a session that then hangs still has a complete log. | STK-17 | Test | `v0.01.0000` |
| BLE-FR-061 | The log shall include lines the driver ignored, since a log that omits what the tooling discarded cannot explain why it discarded it. | STK-17 | Test | `v0.01.0000` |
| BLE-FR-062 | Comments shall be writable into the log, so a measurement can be annotated with what it was verifying. | STK-17 | Test | `v0.01.0000` |
| BLE-FR-070 | A command-line interface shall expose identification, scanning, selection, advertising profile, command/response timing and event monitoring, emitting JSON. | STK-14, STK-15 | Test | `v0.01.0000` |
| BLE-FR-071 | On the command line, `select` and every sub-command's `--select` shall accept an address, an exact name, or part of a name in any case, choosing as BLE-FR-026 does; `cmd --addr` shall connect to the address given; and `--addr` with `--select` shall be refused as a usage error rather than one silently winning. An operator types part of a name, because the advertised name carries the firmware version and changes on every reflash (#124). | STK-14, STK-15 | Test | `v0.01.0000` |
| BLE-FR-080 | The dongle shall be registered as a bench driver, and a simulated dongle shall answer the same protocol with a deterministic sensor population, so every operation is verifiable without a dongle, a sensor or a radio. | STK-08, STK-15 | Test | `v0.01.0000` |
| BLE-FR-100 | The driver shall read a command and response test from a markdown document: a heading per test, and a table of step number, command and expected response. The document that specifies the command set is then the test of it, rather than a second copy of it that can disagree. | STK-12, STK-15 | Test | `v0.01.0000` |
| BLE-FR-101 | A step with an expected response shall pass when the reply equals it after trimming, and fail otherwise. An expected response written `/…/` shall be matched as a regular expression, for a reply carrying a value that varies. | STK-12, STK-15 | Test | `v0.01.0000` |
| BLE-FR-102 | A step whose reply does not arrive within its timeout shall be an **error** where the document expected a reply - the system failed to deliver one - and **skipped** where it expected none, so a command that does not answer can still be sent. | STK-12, STK-15 | Test | `v0.01.0000` |
| BLE-FR-103 | A step written `delay <milliseconds>` shall wait and be recorded as **skipped**: waiting is not a claim about the sensor. | STK-12, STK-15 | Test | `v0.01.0000` |
| BLE-FR-104 | A command with no expected response shall be sent, anything arriving within a bounded listening window recorded, and the step recorded as **skipped** - the document made no claim to check, and what the board said is worth seeing anyway. | STK-12, STK-15 | Test | `v0.01.0000` |
| BLE-FR-105 | Each step's result shall record the test, the step number, the command, the expected response, the actual response, the time from the end of the command to the start of the response - or to the disconnection, for a step expecting one - at 10 ms resolution together with the clock that measured it, the outcome, and a note: why the outcome is what it is, and the document's own note for the step. The measured figure shall be retained beside the quoted one. | STK-12, STK-15, STK-17 | Test | `v0.01.0000` |
| BLE-FR-106 | A run shall be **error** when any step errored, else **fail** when any step failed, else **pass**, and shall report how many steps passed, failed, errored and were skipped - so that a document which checked nothing cannot read as a document that checked everything. | STK-12, STK-15 | Test | `v0.01.0000` |
| BLE-FR-107 | A document that cannot be read shall be refused naming the document and the line: a row that cannot be parsed, a step number used twice within a test, a missing column, a delay that is not a positive duration, a delay, connect or disconnect carrying an expected response, a table of steps before any heading, a variable used but not declared, declared twice, badly named, declared after the first step or left without a value, a value given for a variable the document does not declare, a timeout out of range or on a step that does not wait, and a connect naming no sensor. A table that names none of the step columns is prose and is left alone. A row skipped quietly would be a command nobody tested and nobody missed. | STK-12 | Test | `v0.01.0000` |
| BLE-FR-108 | The run shall be reportable as a markdown file, and every command shall be sent through the ordinary command path so that the session log carries the whole exchange with both clocks, marked with the test each command belonged to. | STK-12, STK-17 | Test | `v0.01.0000` |
| BLE-FR-109 | Each step shall have exactly one result, the first of these that applies: **error** when the system returned a failure code - the dongle refused the command, a connect or disconnect failed, the link or transport failed, or no reply came where one was expected; **skip** when the expected response is empty; **fail** when the actual response differs from the expected one; **pass** when it matches. | STK-12, STK-15 | Test | `v0.01.0000` |
| BLE-FR-110 | A document shall be able to declare variables, with or without defaults, and use them as `${NAME}` in any command, expected response, timeout or delay - Robot Framework's syntax - with values supplied when it is run overriding the defaults, so one document tests whichever sensor it is given. | STK-12 | Test | `v0.01.0000` |
| BLE-FR-111 | A document shall be able to open its own link with a `connect <sensor>` step - selecting by address, or by a fragment of the advertised name ignoring case - and to close it with `disconnect`. A link the document opened shall be closed when the run ends, pass or fail; a document that connects before its first command shall need no link opened for it. | STK-12, STK-14 | Test | `v0.01.0000` |
| BLE-FR-112 | A step shall be able to carry its own timeout, in milliseconds - for the reply, the listening window, the disconnection, or the connection - with an empty cell meaning the document's timeout for the command's prefix (BLE-FR-119), else the run's configurable default. | STK-12, STK-14 | Test | `v0.01.0000` |
| BLE-FR-113 | An expected response of `<disconnect>` shall mean the sensor drops the link after the command: **pass** if it does within the step's timeout, **fail** if it does not, the time being measured per BLE-FR-048. | STK-12, STK-14 | Test | `v0.01.0000` |
| BLE-FR-114 | A document shall be able to carry a note per step, which the report shows beside the step's result. | STK-12 | Test | `v0.01.0000` |
| BLE-FR-115 | A run shall be able to write an event log: one line per event, with the time it happened, the event - TX, RX, DELAY, CONNECT, DISCONNECT or ERROR - the step, the data and the result; each RX line shall carry the dongle's own measurement of the exchange at full resolution. | STK-12, STK-17 | Test | `v0.01.0000` |
| BLE-FR-116 | A document shall be runnable on its own from the command line, with variable values, a report and an event log, emitting the run as JSON and exiting 0 only when it passed. | STK-12, STK-15 | Test | `v0.01.0000` |
| BLE-FR-117 | The driver shall send one command a given number of times at a given interval, take a number from each reply by a pattern and scale it, and refuse, naming the reply, one that carries no number. | STK-12 | Test | `v0.01.0000` |
| BLE-FR-118 | A command's result shall give the value its reply reports - the text after the reply's first ` = `, trimmed, or nothing when there is none - so that it can be compared with the same value from another source, where the rest of the reply is not carried. | STK-12 | Test | `v0.01.0000` |
| BLE-FR-119 | A document shall be able to declare a timeout, in milliseconds, for every command that starts with a given prefix, in a table before its first step. A prefix shall match the start of a command sent to the sensor ignoring case, the longest matching prefix winning; it shall be the reply timeout of a command with an expected response, the listening window of one with none, and the timeout of a `<disconnect>`. A step's own timeout shall win over it, and it over the run's default. A value may be a variable; a run shall be able to override or add to the table per prefix; a prefix given twice, an empty prefix or a value out of range shall be refused naming the line. Each step's result shall state the timeout that applied and why. | STK-12, STK-14 | Test | `v0.02.0000` |
| BLE-FR-120 | The simulated bench shall include the Kepler sensor 5C1712 at `D1:8D:3B:4C:19:96`, answering `RD VERSION`, `RD SHA`, `RD ID`, `RD BATTERY`, `RD BATTERY-LOADED`, `RD TEMPERATURE`, `WR ALIVE-PERIOD`, `WR PREAMBLE-LENGTH` and `ECURESET HARD` in the sensor's own reply formats, with each format's source recorded and any assumed one marked as an open item. Its battery shall read the simulated supply's channel 2, a reset shall drop the link, and the simulated probe, when the bench wires it to the sensor, shall read its RTT `MCU Temperature` line once a second, so that one simulated sensor is behind every simulated instrument that touches it. | STK-08, STK-15 | Test | `v0.02.0000` |
| BLE-FR-121 | The dongle shall send a Nordic Secure DFU package (the zip `nrfutil pkg generate` writes) to a sensor in its bootloader, found by address or by the start of its advertised name: for each image, a link of its own, then the init packet and the firmware, each object created, written, checked against the target's CRC and executed. The bootloader's verdict on the step that ended the transfer shall be the result - `Success`, or the result code and any extended error as text, e.g. `InvalidObject`, `ExtendedError`/`HwVersionFailure` - so that a refusal can be expected by a test; a target that stops answering or answers out of turn shall be an error. An image whose Packet Receipt Notifications or an object's final CRC show that the target did not receive it as sent shall be sent again from its init packet, a bounded number of times, waiting longer after each data object's create on each retry, each retry logged; only an image still not received after the last retry shall be an error. A link to the bootloader that fails to establish (HCI 0x3E) shall be tried again as BLE-FR-049 tries a UART link, each failed attempt logged. The result and its event-log record shall say what each link allowed: the effective ATT MTU the dongle reports when the link's DFU service is found, and the piece size it split the Packet writes into, per image and as the smallest over the transfer; a dongle that does not report them shall still carry the transfer, with both recorded as unknown. | STK-08, STK-12 | Test | `v0.02.0000` |
| BLE-FR-122 | The driver shall send one command at an interval for a duration and return the states its replies go through, in order, each kept once while it repeats, with the time it was first seen and the states joined as one `sequence` text for a text limit; a pattern may take the state from each reply, a reply it does not match being counted and not a state. The polls are due at every interval up to and including the duration; one whose time passed while a reply was slow is skipped, not sent late; a command that fails is counted and the states seen are kept; an interval or duration that is not a finite number of seconds is refused. | STK-14 | Test | `v0.03.0000` |
| BLE-FR-123 | Every dongle event shall carry its arrival time on the host clock the S2-LP driver stamps its packets with (S2LP-FR-088). `link_times` shall give when the last link became ready and when the latest `+disc` since arrived - the host's close, a drop, or a sensor reset a command caused, reading what the dongle has already sent first - or none while it is open, so that a specification can time a radio frame from a link event. | STK-19 | Test | `v0.03.0000` |
| BLE-FR-090 | The firmware shall build as a SEGGER Embedded Studio project against nRF5 SDK 17 for the PCA10059 dongle, and shall be packageable as a DFU image for the dongle's factory bootloader. | STK-16 | Inspection | `v0.01.0000` |

### 11.7 BLE non-functional

| ID | Requirement | Verification | Release |
|---|---|---|---|
| BLE-NFR-001 | The firmware shall allocate no memory dynamically, shall not recurse, and shall bound every buffer at compile time. | Test, Inspection | `v0.01.0000` |
| BLE-NFR-006 | The firmware shall be verifiable without a dongle: its units shall be testable on a host, and its build shall be reproducible headlessly. | Test | `v0.01.0000` |
| BLE-NFR-002 | The firmware shall not block a radio event handler on USB, so that reporting cannot distort the timing being reported. | Inspection | `v0.01.0000` |
| BLE-NFR-003 | The command set, events, error codes and size limits shall be defined once and checked automatically for agreement between firmware and host driver. | Test | `v0.01.0000` |
| BLE-NFR-004 | The host driver shall add no mandatory third-party dependency; the serial library shall be an optional extra. | Test, Inspection | `v0.01.0000` |
| BLE-NFR-005 | A measurement shall never be reported without the clock that produced it and that clock's resolution. | Test | `v0.01.0000` |

---

## 12. PSU — GW Instek GPD-3303D bench supply

A linear supply with two programmable 30 V / 3 A channels, reached over RS-232
or its USB-serial port. It is the sensor supply of STK-13.

The supply also has a **third** output: a fixed 2.5 / 3.3 / 5 V, 3 A rail
selected by a front-panel switch. It is outside this element, deliberately. No
command reaches it, so nothing the driver could report about it would be a
measurement - it would be a repetition of whatever the bench file had been told
about a switch position. A rail may be taken from CH3 if that suits the bench;
which position the switch is in is then recorded by hand, like any other piece
of wiring.

The requirements below are shaped by four properties of this particular
instrument, each of which is a way a test can record a number that is not true:
it **rejects** a setting it cannot deliver without replying, keeping the
previous one and reporting it only through `ERR?`, it leaves
**constant-current** operation visible only in a status word, it has **one
output switch for two channels**, and in **series or parallel tracking** it
accepts and discards anything sent to channel 2.

### 12.1 Setting and reading

| ID | Requirement | Source | Verification | Release |
|---|---|---|---|---|
| PSU-FR-001 | The driver shall set and read back each channel's output voltage and current limit, in volts and amps. | STK-13 | Test | `v0.01.0000` |
| PSU-FR-002 | A setting outside what the supply can deliver shall be refused before it is sent. The supply rejects it without replying and keeps its previous setting, reporting the rejection only through `ERR?`, so a test that asked for 35 V would otherwise run at a setting it never asked for. | STK-13 | Test | `v0.01.0000` |
| PSU-FR-003 | A setpoint shall be rounded to the supply's programming resolution before it is sent, so that the value the driver returns is the value the supply applies. A value read back agrees with it to the supply's read-back resolution (0.1 V, 0.01 A on firmware V1.09), not exactly. | STK-13 | Test | `v0.01.0000` |
| PSU-FR-004 | A channel number the supply does not have shall be refused, naming the channels it does have. | STK-13 | Test | `v0.01.0000` |
| PSU-FR-005 | Setting a channel's voltage and current limit together shall set the limit first, so that a channel is never briefly protected by a previous setting. | STK-13 | Test | `v0.01.0000` |
| PSU-FR-006 | A setpoint or per-channel output change addressed to a channel the supply is slaving to another shall be refused, naming the tracking mode and what to do instead. In series and parallel tracking the supply accepts such a command and discards it, reporting nothing; the driver shall not be the component that turns that silence into a setpoint a test believes in. A tracking mode the status word does not decode shall be warned about and allowed, so that one unconfirmed status bit cannot disable setting altogether. The supply's own output switch and the safe state shall remain operable in every mode. | STK-13, STK-17 | Test | `v0.01.0000` |
| PSU-FR-010 | The driver shall measure each channel's output voltage and output current. A reply carrying its unit shall be read as a number. | STK-13 | Test | `v0.01.0000` |
| PSU-FR-011 | Output power shall be available, and shall be identified as derived from the two readings rather than measured. | STK-13 | Test | `v0.01.0000` |
| PSU-FR-012 | A single call shall return a channel's measurements, its setpoints and its regulation mode together, so that the mode qualifying a reading comes from the same moment as the reading. | STK-13 | Test | `v0.01.0000` |

### 12.2 Regulation and status

| ID | Requirement | Source | Verification | Release |
|---|---|---|---|---|
| PSU-FR-020 | The driver shall report whether each channel is in constant voltage or constant current. A channel in constant current is not delivering the voltage that was set, and no voltage reading alone says so. | STK-13, STK-17 | Test | `v0.01.0000` |
| PSU-FR-021 | The driver shall decode the supply's status word - per-channel mode, tracking, beeper and output state - in the form the supply sends it (ETB-IF-001 §7), and shall retain the raw reply beside the decoded values. The supply does not report its line rate. | STK-13 | Test | `v0.01.0000` |
| PSU-FR-022 | A status reply that does not carry eight bits shall be reported as such, naming the line rate as the likely cause, rather than decoded. | STK-13 | Test | `v0.01.0000` |
| PSU-FR-023 | The driver shall report whether a channel is *regulated*: energised, in constant voltage, and at its setpoint. | STK-13, STK-17 | Test | `v0.01.0000` |
| PSU-FR-024 | The driver shall be able to read and clear whatever the supply reports about a rejected command, carrying its text verbatim. | STK-13 | Test | `v0.01.0000` |

### 12.3 Output switching

| ID | Requirement | Source | Verification | Release |
|---|---|---|---|---|
| PSU-FR-030 | The driver shall switch each channel on and off individually. The supply has one output switch for both channels, so a single channel is switched off by programming it to zero volts; the interface shall state that this is not an isolator and not a safety interlock. | STK-13 | Test, Inspection | `v0.01.0000` |
| PSU-FR-031 | A channel switched off shall retain the setpoint it was switched off at, and shall return to it when switched on. | STK-13 | Test | `v0.01.0000` |
| PSU-FR-032 | Setting a voltage on a channel that is switched off shall not energise it; the new value shall apply when it is next switched on. | STK-13 | Test | `v0.01.0000` |
| PSU-FR-033 | A channel's current limit shall remain in force whether or not the channel is switched on. | STK-13 | Test | `v0.01.0000` |
| PSU-FR-034 | When every channel has been switched off, the supply's own output switch shall be opened, so that "all off" is not two rails at zero volts. | STK-13 | Test | `v0.01.0000` |
| PSU-FR-035 | The supply's output switch shall be operable directly, on and off, without reference to individual channels. | STK-13 | Test | `v0.01.0000` |

### 12.4 Link and bench use

| ID | Requirement | Source | Verification | Release |
|---|---|---|---|---|
| PSU-FR-040 | Connecting shall identify the supply and read its state, and shall change nothing: a supply powering a board must not be disturbed by a driver attaching to it. | STK-13, STK-17 | Test | `v0.01.0000` |
| PSU-FR-041 | Commands shall be paced on a real link. The supply has a small input buffer and no flow control, and a command it drops is silent. | STK-13 | Test | `v0.01.0000` |
| PSU-FR-042 | A bare port name shall be taken as a serial port rather than a network host. | STK-13 | Test | `v0.01.0000` |
| PSU-FR-043 | The driver shall provide a safe state - outputs off and rails at zero - without altering current limits, which are the protection set for whatever is connected. | STK-13, STK-17 | Test | `v0.01.0000` |
| PSU-FR-044 | Each measured output voltage and current shall be logged as a `reading` record (CORE-FR-065) with its channel. | STK-13, STK-23 | Test | `v0.01.0000` |
| PSU-FR-050 | The supply shall be registered as a bench driver, and a simulated supply shall answer the same command set with a load model, so that constant-current operation is verifiable without hardware. | STK-08, STK-13 | Test | `v0.01.0000` |
| PSU-FR-060 | A command-line interface shall expose identification, status, measurement, setting and output switching, emitting JSON, and shall warn when a channel it read is in current limit or is being slaved to another by the supply's tracking mode. | STK-13 | Test | `v0.01.0000` |

### 12.5 PSU non-functional

| ID | Requirement | Verification | Release |
|---|---|---|---|
| PSU-NFR-001 | The driver shall add no mandatory third-party dependency; the serial library shall be an optional extra. | Test, Inspection | `v0.01.0000` |
| PSU-NFR-002 | No operation shall energise an output that the caller did not ask to be energised. | Test, Inspection | `v0.01.0000` |
| PSU-NFR-003 | Every value the supply reports shall be presented in SI units, with the regulation mode that qualifies it. | Test | `v0.01.0000` |

---

## 13. S2LP — ST S2-LP development kit

A sub-1 GHz transceiver on an evaluation board, reached over USB. The board runs
**ST's own CLI firmware** - the firmware ST's S2-LP DK GUI drives - and this
element is the host half only: no firmware of this project's runs on the kit
(STK-20, AD-20).

Three properties of that firmware shape the requirements below, and each is a
way a capture can be believed when it should not be. Reception is **polled**:
the firmware arms the radio when asked and hears nothing between one call and
the next. Timestamps are the **board's millisecond timer**, not a radio
timestamp. And the radio will accept a frequency the board cannot radiate.

### 13.1 The link to the firmware

| ID | Requirement | Source | Verification | Release |
|---|---|---|---|---|
| S2LP-FR-001 | The driver shall communicate with ST's CLI firmware over the kit's USB serial port, as ST's GUI does, without replacing or modifying that firmware. | STK-19, STK-20 | Test, Inspection | `v0.01.0000` |
| S2LP-FR-002 | A command shall be checked against the firmware's declared argument types before it is sent, and a command or value the firmware would reject shall be reported naming the command and the argument. | STK-19 | Test | `v0.01.0000` |
| S2LP-FR-003 | A reply shall be read until the firmware's braces balance, rather than as a fixed number of lines, because the firmware answers some commands on one line and others over several. | STK-19 | Test | `v0.01.0000` |
| S2LP-FR-004 | A value the firmware writes in hexadecimal without a prefix shall be read as hexadecimal. A line the driver did not understand shall be kept, not discarded. | STK-19 | Test | `v0.01.0000` |
| S2LP-FR-005 | A long-running command shall be stoppable by the means the firmware provides, without resetting the board. | STK-19 | Test | `v0.01.0000` |

### 13.2 Registers

| ID | Requirement | Source | Verification | Release |
|---|---|---|---|---|
| S2LP-FR-010 | The driver shall read and write any register of the transceiver, by name or by address, singly or as a block. | STK-19 | Test | `v0.01.0000` |
| S2LP-FR-011 | The driver shall hold the device's register map - every documented register by name and address, with its reset value, its access and its named bit fields - and shall decode a reading against it. | STK-19 | Test | `v0.01.0000` |
| S2LP-FR-012 | A named bit field shall be writable without disturbing the other fields of its register, and a value too wide for a field shall be refused rather than truncated. | STK-19 | Test | `v0.01.0000` |
| S2LP-FR-013 | A write to a register the device treats as read-only shall be refused, rather than sent and silently discarded. | STK-19 | Test | `v0.01.0000` |
| S2LP-FR-014 | The driver shall dump every register in one operation, reading consecutive addresses in blocks, and shall be able to report which registers differ from their reset values. | STK-19 | Test | `v0.01.0000` |
| S2LP-FR-015 | A reply whose register addresses do not match those asked for shall be reported as an error, not read as values. | STK-19 | Test | `v0.01.0000` |
| S2LP-FR-016 | The driver shall send any command strobe, by name or opcode. | STK-19 | Test | `v0.01.0000` |
| S2LP-FR-017 | The driver shall read the register values a test requires from a file of register names and values. The file shall tolerate the punctuation such files are written with - a space, `=`, `:` or `,` between name and value, comments, and an address in place of a name - and values shall be hexadecimal. | STK-19 | Test | `v0.01.0000` |
| S2LP-FR-018 | A register file that cannot be applied shall be refused, naming the file and the line: an unknown register, a value that does not fit a register, a read-only register, a register set twice, or a line that is not a setting. An empty file shall be refused rather than applied silently. | STK-19 | Test | `v0.01.0000` |
| S2LP-FR-019 | The driver shall apply a register file to the radio and confirm by read-back that it took, and shall check the radio against a file without writing to it. The check shall be available in two forms: the registers the file names, or additionally that every register it does not name is at its reset value. | STK-19 | Test | `v0.01.0000` |
| S2LP-FR-021 | Applying a register file shall be able to put the radio at its register defaults first, either by writing them or by a power-on reset, so that a file naming some registers produces a known state rather than one that depends on what ran before. The reset shall be confirmed by read-back before the file is written. The device's reset **strobe** shall not be offered for this: it resets the digital section and leaves the registers as they were. | STK-19 | Test | `v0.01.0000` |
| S2LP-FR-020 | The driver shall write the radio's current register values out as a file of the same form, so a radio configured by hand or by the vendor's GUI can be captured and replayed. Registers that cannot be written shall be omitted from it. | STK-19 | Test | `v0.01.0000` |

### 13.3 Radio configuration

| ID | Requirement | Source | Verification | Release |
|---|---|---|---|---|
| S2LP-FR-030 | The driver shall set and read the carrier frequency, modulation, data rate, frequency deviation, channel filter bandwidth and output power. | STK-19 | Test | `v0.01.0000` |
| S2LP-FR-031 | A configuration operation shall report what the radio says it is set to afterwards, not what it was asked for. | STK-19 | Test | `v0.01.0000` |
| S2LP-FR-032 | A frequency outside the band the attached board is built for shall be refused, because the radio would accept it and transmit into a filter and matching network that do not pass it. | STK-19 | Test | `v0.01.0000` |
| S2LP-FR-033 | The firmware, the radio and its crystal shall be identified at connection. The board, which the firmware does not report, shall be taken from the caller and never assumed; without it only the synthesiser's range is checked. Connecting shall change no radio setting. | STK-19 | Test | `v0.01.0000` |
| S2LP-FR-035 | The board's band shall be read from the RF board's identification EEPROM at connection, read-only. It shall bound frequency settings when the caller names no board, and a named board whose band disagrees with the EEPROM shall be refused. A blank or unreadable EEPROM shall leave the band unknown. | STK-19 | Test | `v0.01.0000` |
| S2LP-FR-034 | Signal strength shall be reported in dBm, converted by the device's documented scale. | STK-19 | Test | `v0.01.0000` |

### 13.4 Transmitting, receiving and logging

| ID | Requirement | Source | Verification | Release |
|---|---|---|---|---|
| S2LP-FR-040 | The driver shall transmit a payload given as bytes or as text, and shall transmit one repeatedly at an interval timed by the board rather than by the host. | STK-19 | Test | `v0.01.0000` |
| S2LP-FR-041 | The driver shall receive a packet, reporting its payload, its signal strength and the board's timestamp. Receiving nothing shall be reported as nothing received, and shall be distinguishable from receiving an empty packet. | STK-19 | Test | `v0.01.0000` |
| S2LP-FR-042 | The driver shall capture a number of packets, letting the firmware's own loop re-arm the radio where it can, so that no host round trip falls in a gap. | STK-19 | Test | `v0.01.0000` |
| S2LP-FR-043 | A capture shall record how many times the radio was re-armed during it, so that a capture with gaps cannot be quoted as a complete record of the air. | STK-19 | Test | `v0.01.0000` |
| S2LP-FR-044 | A capture that is cut short, by time or by the host, shall say so in its result rather than raise. | STK-19 | Test | `v0.01.0000` |
| S2LP-FR-045 | Every line exchanged with the board shall be loggable to a text file, host-timestamped and flushed per line, including lines the driver did not understand. | STK-19 | Test | `v0.01.0000` |
| S2LP-FR-047 | The driver shall stream received frames until a count, a time or the caller ends it, and shall stop the board when the stream ends however it ends. By default it shall receive through the firmware's own receive loop, so that no host round trip falls between frames; on request it shall instead receive one frame at a time and read a caller-chosen set of radio registers straight after each (by default AFC correction, PQI, SQI with carrier sense, and RSSI). | STK-19 | Test | `v0.01.0000` |
| S2LP-FR-048 | Before the first send or receive, the driver shall route the radio's interrupt to the board and confirm the board reads it; a send shall be refused while the radio's TX source is not its FIFO. | STK-19 | Test | `v0.01.0000` |
| S2LP-FR-049 | Whenever PQI is read, the driver shall have the radio's PQI check enabled, and shall restore the setting afterwards. It shall measure a transmitter's preamble length from the best frame's PQI and check it against a configured length in bit-pairs (expected PQI 2 x pairs - 1), allowing a stated shortfall. A check at or beyond PQI's ceiling of 255, or with no frame heard, shall be reported as unmeasurable, never as a pass. | STK-19 | Test | `v0.01.0000` |
| S2LP-FR-046 | Every packet, sent and received, shall be loggable as one structured record per line, readable after an interrupted capture. Both logs shall be available at once, and a note shall be writable into both. | STK-19 | Test | `v0.01.0000` |

### 13.5 Bench use

| ID | Requirement | Source | Verification | Release |
|---|---|---|---|---|
| S2LP-FR-050 | The kit shall be registered as a bench driver, and a simulated kit shall answer the same firmware command set with a register file and a modelled air interface, so that every operation is verifiable without hardware. | STK-08, STK-19 | Test | `v0.01.0000` |
| S2LP-FR-070 | Received frames shall be decodable as the Kepler sensor's frames, by the layouts in its firmware, through the Kepler plugin (`plugins/kepler`, CORE-FR-066). A payload that cannot be decoded shall keep its raw bytes and state why. | STK-19 | Test | `v0.01.0000` |
| S2LP-FR-071 | A frame's raw payload, the registers read after it and its decode shall be logged together, as one record. | STK-19 | Test | `v0.01.0000` |
| S2LP-FR-072 | The driver shall take a decoded field from the next N transmissions from a given sensor and of a given frame type, decoded by a plugin's decoder (CORE-FR-067), counting each transmission once however many copies of it are received. | STK-19 | Test | `v0.01.0000` |
| S2LP-FR-073 | The driver shall return the whole decode of the next frame of a given type from a given sensor, decoded by a plugin's decoder (CORE-FR-067), with its raw payload, and shall raise, naming the type and sensor, when none arrives in time. | STK-19 | Test | `v0.01.0000` |
| S2LP-FR-085 | Frames reported while a receive is being stopped, after its caller has what it asked for, shall be kept as well as logged. `kepler_frame` shall, when asked, look at those frames first, so that consecutive calls return the frames that arrived while the board stopped; and when not asked, a timeout shall say how many matching frames were set aside, rather than imply that the sensor sent none. Any command sent to the board since shall discard them. A frame that arrives after the stop and before the next receive starts is not covered. | STK-19 | Test | `v0.03.0000` |
| S2LP-FR-086 | Between two receives of a stream in batch mode (`stream`, `dut_frame`, `dut_samples`, `kepler_frame`, `kepler_samples`; not `stream(mode="polled")`) the driver shall send the board only what re-arming needs. `S2LPGetNBytesReportAll` shall be sent once per connection. Straight after its own acknowledged stop, with no command sent since, the driver shall read IRQ_STATUS, which clears the interrupts the stop left pending, and shall check the interrupt line only if more is pending than a clean stop leaves. On every other path the line shall be checked as before. | STK-19 | Test | `v0.03.0000` |
| S2LP-FR-087 | When the simulated bench wires the simulated S2-LP kit to the simulated Kepler sensor 5C1712 (BLE-FR-120), the kit shall receive the sensor's frames, three copies of each, as the Kepler plugin's decoder reads them: a VERSION frame after `ECURESET HARD`, carrying reset reason 4 and what `RD VERSION`, `RD SHA` and `RD BATTERY-LOADED` report, and ALIVE frames at the period `WR ALIVE-PERIOD` set, carrying the battery and temperature the sensor reports over BLE. The preamble shall be the length `WR PREAMBLE-LENGTH` stored, from the next reset, and shall read back as PQI. A frame shall be received only when the kit's registers match the sensor's 433 MHz transmitter - frequency, data rate, modulation, packet format and sync word - so that a wrongly configured receiver hears nothing. The source of each frame field shall be recorded, and any assumed one marked as an open item. | STK-08, STK-15 | Test | `v0.03.0000` |
| S2LP-FR-088 | Every packet shall carry the time the host read it on one monotonic clock, kept in the packet log, and `dut_frame` shall return it. `dut_frame` and `dut_samples` shall take a `where` filter of dotted paths into the decode (`mux`, `status.phase`, `values.2`), each with a value or a list of values any of which will do, text matching ignoring case; `dut_samples` shall take a dotted field, and keep each reading's host time. | STK-19 | Test | `v0.03.0000` |
| S2LP-FR-089 | `dut_intervals` shall give the time between the transmissions of one frame type from one source with `where`, each timed by its first copy heard, over a receive window or a packet log: count, minimum, maximum and mean, how many intervals are above or below a bound, and with a burst gap the intervals between bursts, a burst being a chain of transmissions each closer than the gap to the one before. Times shall be the host's arrival times by default, the clock the BLE dongle's events share, or the receiver board's own timer when asked. No interval shall be measured across the boundary between two runs of one packet log, which every record shall mark, and the result shall say how many runs there were. A frame with no time on the clock chosen, or times that go backwards within one run, shall be an error. | STK-19 | Test | `v0.03.0000` |
| S2LP-FR-090 | `dut_census` shall count every frame heard over a window or in a packet log by type, with each type's transmissions, lengths and, apart from them, the distinct values of named fields, and the receptions rejected and those the decoder could not read with its reasons; given the expected types, every other type and every undecodable frame shall be counted as unexpected. | STK-19 | Test | `v0.03.0000` |
| S2LP-FR-091 | `dut_transmissions` shall keep every copy of each transmission, grouped by repeat number per source and type, a copy more than a set time after the last starting a new transmission (a time above 0 s each measure takes, anything else refused), and report how many transmissions have copies identical outside given byte offsets, how many have a named field differing between copies, and how many break an ascending field, which a stated value may restart. Frames shall be split into sequences by named fields, each with its own order and positions; a transmission without those fields shall be counted and left out. With a plugin's `frame_positions` hook it shall place each copy's values in its sequence and report whether the copies of a transmission carry distinct blocks, the positions they share, the positions of the whole nobody carried and the positions given two values; without the hook, asking for it shall be refused. Live, a count shall end the receive once the transmission after the last counted begins. | STK-19 | Test | `v0.03.0000` |
| S2LP-FR-092 | `dut_distinct` shall group consecutive transmissions by a field and report, per group, whether another field's value differs between its items - each transmission, or each combination of named fields - with items whose transmissions disagree, groups repeating the set of the group before, and groups whose value is not one more than the one before, allowing a stated wrap. | STK-19 | Test | `v0.03.0000` |
| S2LP-FR-093 | The ETB S2-LP kit firmware (`firmware/s2lp_kit`) shall build from this repository alone with arm-none-eabi-gcc for the kit's NUCLEO-L053R8, and shall contain no source licensed under ST's SLA0072. | STK-19 | Test (build), Inspection | `v0.03.0000` |
| S2LP-FR-094 | The kit firmware shall answer the host over the ST-LINK virtual COM port, one line per command: `id` (name, version, protocol and the radio's silicon version), `rd` and `wr` of radio registers and the FIFO, `cmd` (a command strobe, with the radio's status), `sdn`, `tx` (from line protocol 2, S2LP-FR-101), `rx start`, `rx stop` and `stat`; and shall answer `err` to a command it cannot carry out, changing nothing. | STK-19 | Test | `v0.03.0000` |
| S2LP-FR-095 | While receiving, the kit firmware shall take each reception on the radio's nIRQ interrupt (S2-LP GPIO3), queue the frame with the board's microsecond time of the interrupt and up to eight registers the host named, read after the frame, or queue a rejection with the radio's interrupt status, and arm the radio again before anything is sent to the host. | STK-19 | Test | `v0.03.0000` |
| S2LP-FR-096 | The kit firmware shall number every record from 0 at `rx start`, including any it could not queue, and shall count frames, rejections and records it could not queue, so that a capture states whether anything was dropped on the board. | STK-19 | Test | `v0.03.0000` |
| S2LP-FR-097 | The kit firmware shall report the longest time, in microseconds, from a reception's interrupt to the radio being armed again since `rx start`. | STK-19 | Test | `v0.03.0000` |
| S2LP-FR-098 | On connecting, the driver shall ask whether the kit runs the ETB kit firmware (`id`) or ST's CLI firmware, unless the caller names the firmware, and shall drive it through that firmware's protocol, with one raw session log throughout. A board the kit firmware left receiving shall be stopped. A firmware that does not answer as the caller named, or that speaks a line protocol version the driver does not (it speaks 1 and 2), shall be an error; on the kit firmware, an operation that needs ST's firmware, and a transmit on line protocol 1, shall be refused with a message naming the firmware the kit runs. | STK-19 | Test | `v0.03.0000` |
| S2LP-FR-099 | On the kit firmware, the driver shall read and write radio registers (in transfers the firmware accepts), send command strobes, take the radio through shutdown, and identify the radio from DEVICE_INFO1/0, refusing a part that is not an S2-LP. | STK-19 | Test | `v0.03.0000` |
| S2LP-FR-100 | On the kit firmware, `stream` (S2LP-FR-047) shall keep its interface, with the board re-arming the radio and up to eight caller-chosen registers read after each frame (by default as in polled mode) in either mode. Each packet shall carry the record's sequence number and the board's time; a gap in the numbers shall be marked on the next packet with the number lost; a rejection shall carry the radio's interrupt status. However the stream ends, the board shall be stopped, the firmware's counters kept, the PQI check restored, and records not taken set aside as for a batch stream (S2LP-FR-085). | STK-19 | Test | `v0.03.0000` |
| S2LP-FR-101 | From line protocol 2, the kit firmware shall send one packet of 1 to 128 bytes on `tx`: it shall set the packet length to the payload's for the send and restore it afterwards, whatever the outcome, answer `ok` only once the radio reports the packet sent, and, if the radio does not within 3 s or reports a TX FIFO error, abort the radio to READY, flush its TX FIFO and answer `err tx timeout` or `err tx fifo error`. It shall refuse `tx`, sending nothing, while receiving (`err receiving`), with the radio held in shutdown (`err shutdown`, at once) and with the radio in any state but READY (`err not ready`), and shall leave the interrupt routing and the receive path as they were. On that firmware the driver's `transmit` (S2LP-FR-040) shall send with `tx`, keeping its TX source check and its packet record, shall leave the packet handler's configured length, and its own record of it, as they were, shall wait for the answer for at least the firmware's 3 s and 1 s more whatever its caller asks, shall resynchronise on `id` before the next command if no answer came, shall raise each refusal as an `InstrumentError` saying what happened, and shall report whether the kit can transmit (#463). Unlike ST's firmware, whose `transmit` sets the packet handler's length to the payload's and keeps it, the configured length is not changed. | STK-19 | Test | `v0.05.0000` |
| S2LP-FR-080 | Every packet the driver sends or receives shall be written to the event log as a structured `rf_packet` record (CORE-FR-064) carrying the packet's direction, payload in hex, length, RSSI, board time, error, extra fields, registers and decode, with the name of the plugin decoder that made the decode when a plugin's decoder made it, so a reader of the log has every frame without the driver's packet log. | STK-19, STK-23 | Test | `v0.01.0000` |
| S2LP-FR-081 | A decoded CONFIG frame shall name each of its five values - parameter number, name, unit, and the value as its enumeration names it - by the sensor firmware's parameter order and the frame's permutation method: none, distance, or the polynomial with the frame's repeat number as its version. | STK-19, STK-23 | Test | `v0.01.0000` |
| S2LP-FR-082 | The waveform sample a TWF slot carries shall be computable under each permutation method, and a TWF frame's frequency code shall be decoded to its output data rate (a code with bit 15 set is a tenth of the rate). | STK-19, STK-23 | Test | `v0.01.0000` |
| S2LP-FR-083 | Frames shall be decoded as the sensor firmware builds them: a RESPONSE frame's parameter as 16 bits at 12-13, followed by a 32-bit timer (ms for LORES, us for HIRES) and a slot, or up to ten {id, value} pairs, from a minimum of 14 bytes; a VERSION frame's reset reason as the names of its bits and its PCB code by name; an ALIVE frame's phase by name; the product by name. | STK-19, STK-23 | Test | `v0.01.0000` |
| S2LP-FR-084 | `read_setup` shall read the kit's RF setup - the radio's settings, every register, the output power and the board's EEPROM - return it, and log it as one `rf_setup` record, so a reader of the event log has it without the kit's port. | STK-19, STK-23 | Test | `v0.01.0000` |
| S2LP-FR-060 | A command-line interface shall expose identification, register dump and access, radio configuration, transmit, receive, capture and strobes, emitting JSON, and shall warn when a capture was not continuous. | STK-19 | Test | `v0.01.0000` |

### 13.6 S2LP non-functional

| ID | Requirement | Verification | Release |
|---|---|---|---|
| S2LP-NFR-001 | The driver shall add no mandatory third-party dependency; the serial library shall be an optional extra. | Test, Inspection | `v0.01.0000` |
| S2LP-NFR-002 | No vendor source shall be redistributed in this repository. The register map shall hold facts about the device, not vendor prose. | Inspection | `v0.01.0000` |
| S2LP-NFR-003 | A measurement shall never be reported without the clock that produced it and that clock's resolution. | Test, Inspection | `v0.01.0000` |
| S2LP-NFR-004 | No operation shall transmit unless the caller asked for a transmission. | Test, Inspection | `v0.01.0000` |
| S2LP-NFR-005 | The kit firmware's sources shall compile with `-Wall -Wextra -Wconversion -Wshadow -Wstrict-prototypes` as errors, for the target and for the host tests, and shall pass CStyleCheck with no finding at any severity. | Test | `v0.03.0000` |

---

## 14. DMM — TTi 1604 bench multimeter

A 4-3/4 digit (40 000 count) true-RMS bench meter on an opto-isolated RS-232
link. It has **no command language**: the link carries single ASCII characters
standing for front-panel key presses, and in remote mode the meter streams a
ten-byte binary frame after every measurement. There is no query, no `*IDN?`
and no error queue.

Four properties shape the requirements below, and each is a way a reading can
be believed when it should not be. The **host powers the interface** through
the handshake lines. The **stream has no gaps**, so a reader can land
mid-frame and decode a plausible wrong number. The **digits are a
seven-segment bitmap**, so the display can carry letters where a number is
expected. And the **display can be frozen** by Hold, Touch-Hold or a Min-Max
review, in which case the reading is real but is not now.

### 14.1 The link

| ID | Requirement | Source | Verification | Release |
|---|---|---|---|---|
| DMM-FR-001 | The driver shall open the port at 9600 baud, 8 data bits, no parity, one stop bit, which is the meter's only configuration. | STK-18 | Test | `v0.01.0000` |
| DMM-FR-002 | The driver shall assert DTR and shall not assert RTS. The opto-isolated interface draws its power from these lines; left at a serial library's defaults the meter is mute, and the obvious diagnoses — wrong rate, bad cable, dead meter — are all wrong. | STK-18 | Test | `v0.01.0000` |
| DMM-FR-003 | The driver shall not use DTR/DSR flow control, because those lines are carrying interface power rather than flow state. | STK-18 | Test | `v0.01.0000` |
| DMM-FR-004 | A bare port name shall be taken as a serial port rather than as a host name. | STK-18 | Test | `v0.01.0000` |
| DMM-FR-005 | The driver shall report an identity of its own, stating that the meter answers no identification query, and shall not present a serial number or firmware revision the instrument does not supply. | STK-18, STK-17 | Test | `v0.01.0000` |

### 14.2 Remote and local

| ID | Requirement | Source | Verification | Release |
|---|---|---|---|---|
| DMM-FR-006 | The driver shall put the meter into remote mode on connecting, unless asked not to. Before that the meter streams nothing whatsoever. | STK-18 | Test | `v0.01.0000` |
| DMM-FR-007 | The driver shall be able to return the meter to local control. | STK-18 | Test | `v0.01.0000` |
| DMM-FR-008 | Connecting shall not press the Operate key. That key toggles the measurement circuits, so pressing it to ensure the meter is on switches off a meter that already was — and because the interface stays powered either way, the mistake does not present as one. | STK-18, STK-17 | Test | `v0.01.0000` |
| DMM-FR-009 | Where no measurement arrives, the driver shall name both states in which a healthy meter is silent — not in remote mode, and switched off at Operate — and shall say which of them it has ruled out. | STK-18 | Test | `v0.01.0000` |

### 14.3 Frames and decoding

| ID | Requirement | Source | Verification | Release |
|---|---|---|---|---|
| DMM-FR-010 | The driver shall locate each ten-byte frame by its leading carriage return rather than by taking the next ten bytes. A frame read from the wrong offset decodes the display digits against the wrong columns and yields a plausible wrong number rather than an error. | STK-18 | Test | `v0.01.0000` |
| DMM-FR-011 | A frame of the wrong length, or one not beginning at a frame start, shall be refused rather than decoded. | STK-18 | Test | `v0.01.0000` |
| DMM-FR-012 | The driver shall decode the five display digits from their seven-segment patterns, with bit 0 as the decimal point. | STK-18 | Test | `v0.01.0000` |
| DMM-FR-013 | A segment pattern the driver does not recognise shall be marked in the decoded text rather than dropped. Dropping it turns 1.234 into 1234. | STK-18 | Test | `v0.01.0000` |
| DMM-FR-014 | The driver shall decode the measurement type, AC or DC, and the range from the range byte. | STK-18 | Test | `v0.01.0000` |
| DMM-FR-015 | The driver shall report every value in SI units — volts, amps, ohms or hertz — whatever the display shows. | STK-18 | Test | `v0.01.0000` |
| DMM-FR-016 | Resistance shall be scaled by a multiplier derived from the range's resolution in the instruction manual and the position of the displayed decimal point, since the frame does not carry the k or M annunciator. A display that fits no multiplier of 1, 1 000 or 1 000 000 shall carry no value and shall say why. (Revised by #115: the multiplier was assumed to be 1 000 on every range above 400 ohm.) | STK-18 | Test | `v0.01.0000` |
| DMM-FR-017 | With Hz selected the reading shall be reported as a frequency, whichever input the measurement type names. | STK-18 | Test | `v0.01.0000` |
| DMM-FR-018 | An overrange display shall be reported as an overrange and shall not carry a numeric value. | STK-18 | Test | `v0.01.0000` |
| DMM-FR-019 | The displayed text shall be reported alongside the value, as the evidence for it. | STK-18, STK-17 | Test | `v0.01.0000` |
| DMM-FR-020 | A reading taken while the display is frozen — Hold, Touch-Hold, or a Min-Max review — shall be marked as held. The value is a real measurement but is not the present one, and a test that records it as live is measuring the past. | STK-18, STK-17 | Test | `v0.01.0000` |
| DMM-FR-021 | The function and status annunciators shall be decoded and reported, at the bit positions the manufacturer's remote-control note gives: Touch-Hold is bit 1 of the function byte and auto-range-set bit 1 of the status byte. (Revised by #115, which corrected both from bits 0 and 2.) | STK-18 | Test | `v0.01.0000` |
| DMM-FR-027 | The driver shall read whatever bytes the meter has sent, as they arrive, and shall not wait for an end-of-message the link never signals. Until #115 it did, and on a real serial port every read timed out with the received bytes left unread, so connecting always failed. | STK-18 | Test | `v0.01.0000` |
| DMM-FR-028 | A frame shall be accepted only if every display byte is a pattern the meter draws, its units field names a measurement and it carries at most one decimal point. A carriage return that does not begin such a frame shall be passed over and the search resumed, so that a stream joined part-way through a frame resynchronises instead of decoding garbage. | STK-18 | Test | `v0.01.0000` |
| DMM-FR-022 | The raw frame shall be retained with the decoded reading. | STK-18 | Test | `v0.01.0000` |

### 14.4 Key presses

| ID | Requirement | Source | Verification | Release |
|---|---|---|---|---|
| DMM-FR-023 | The driver shall send front-panel key presses by name, and shall refuse a name the meter has no key for, listing the keys it has. | STK-18 | Test | `v0.01.0000` |
| DMM-FR-024 | The driver shall confirm each key press against the meter's echo and shall resend a command that was not echoed. At 9600 baud with no flow control on the data path a lost keystroke is silent, and the meter is then measuring something other than what the test asked for. | STK-18 | Test | `v0.01.0000` |
| DMM-FR-025 | A command that is never echoed shall be reported with the handshake lines named as the likely cause. | STK-18 | Test | `v0.01.0000` |
| DMM-FR-029 | Selecting a function or a coupling shall be confirmed from the readings, which carry the meter's state, and not from the echo: some keys toggle, a resend after a lost echo undoes the first press, and a refused key is echoed all the same. A change the readings do not show within the confirmation time shall be reported, naming what the readings show. AC or DC shall be refused on resistance before any key is sent. | STK-18 | Test | `v0.01.0000` |
| DMM-FR-030 | The driver shall lock a range named by its full scale in SI units, stepping one range at a time and confirming each step from the readings, and shall turn auto-ranging on without toggling it. A full scale the function does not have shall be refused, naming the ones it has. | STK-18 | Test | `v0.01.0000` |
| DMM-FR-031 | A measurement taken on request shall have been measured wholly after the request: everything already received, the operating system's buffer included, shall be discarded, and then the next complete frame. | STK-18, STK-17 | Test | `v0.01.0000` |
| DMM-FR-032 | Every wait for a reading shall allow for the meter's reading rate in the state it is in: 0.4 s per reading on most functions, one gate time - 1 s, or 10 s on the 4 kHz range - when measuring frequency. | STK-18 | Test | `v0.01.0000` |
| DMM-FR-033 | Frequency shall be selectable only from an AC voltage or current function, which is the only state in which the meter accepts the Hz key, and its range shall be selectable by full scale. | STK-18 | Test | `v0.01.0000` |
| DMM-FR-034 | Each measurement read shall be logged as a `reading` record (CORE-FR-065): its measurement, value and unit, AC or DC, the display's text and whether it was over range. | STK-18, STK-23 | Test | `v0.01.0000` |
| DMM-FR-035 | A measurement taken on request shall not be a blank display. While it auto-ranges the meter sends frames with no digit lit - on an open input on ohms, six of them over 2.8 s before OFL (#181) - and the measurement shall wait past them, for up to the meter's ranging time; a display still blank by then shall be returned as it is, with no value and not as an overrange. | STK-18 | Test | `v0.03.0000` |
| DMM-FR-036 | When the meter takes the Hz key and then sends no reading, the driver shall say that a 1604 measuring frequency with no signal sends nothing and ignores every key over the link until its front panel is used, and how to recover; every later call shall say the same within about a second, after listening for readings, until readings resume, rather than wait out its timeout or blame the handshake lines. Readings that go on showing another function are a refused key, not this state. A key that brings no reading at all shall be reported as that, not with the reading from before the key. | STK-18 | Test | `v0.03.0000` |
| DMM-FR-026 | The echo shall be identified as the bytes left over once complete frames have been removed from the stream, not by searching the stream for the echoed character. Seven-segment digit patterns collide with the key characters exactly: `0x61` is both the Up key and the pattern for a `1` with its decimal point, so a scan for the character finds one inside an ordinary reading. | STK-18 | Test | `v0.01.0000` |

### 14.5 Simulation

| ID | Requirement | Source | Verification | Release |
|---|---|---|---|---|
| DMM-FR-045 | The bench configuration shall be able to state what the simulated meter reads, so that a specification carrying real limits can be exercised with no hardware. The limits shall remain the specification's and the value the bench's. | STK-18, STK-16 | Test | `v0.01.0000` |
| DMM-FR-046 | The simulated meter shall draw its display at each range's resolution, auto-range after a change of function, show OFL beyond a range, refuse Hz on DC and AC/DC on resistance, and send readings at the meter's rate - one per gate measuring frequency - on a virtual clock, so that a driver wait shorter than the meter's is a failure in the tests and not first on the bench. | STK-18 | Test | `v0.01.0000` |

### 14.6 Command line and bench use

| ID | Requirement | Source | Verification | Release |
|---|---|---|---|---|
| DMM-FR-070 | A command-line interface shall identify the meter, report readings with their display text and annunciators as JSON, press keys by name and list them. | STK-18 | Test | `v0.01.0000` |
| DMM-FR-080 | An opt-in bench test shall exercise the driver against a real meter named by the operator - link, stream, reading rate, functions, ranges, frequency gate, local and remote, and, where the operator names a wired reference, measurement against it - selecting a current function only when a current reference is named. It shall write a record of what the meter did for the bench confirmation items and shall be excluded from the default test run. | STK-18 | Test | `v0.01.0000` |
| DMM-FR-081 | An interactive front-panel check shall change the meter through the driver step by step and ask the operator to confirm each change on the front panel - annunciators, range and displayed value - recording the driver's read-back, each answer, and what the panel showed instead, in a log; and shall leave the meter on DC volts, auto-ranging, in local mode however the run ends. | STK-18 | Test | `v0.01.0000` |

### 14.7 DMM non-functional

| ID | Requirement | Verification | Release |
|---|---|---|---|
| DMM-NFR-001 | The driver shall add no mandatory third-party dependency; the serial library shall be an optional extra. | Test, Inspection | `v0.01.0000` |
| DMM-NFR-002 | No operation shall press the Operate key on the caller's behalf. | Test, Inspection | `v0.01.0000` |
| DMM-NFR-003 | The protocol facts the driver encodes shall be traceable to a cited source, and anything not confirmed against a physical meter shall be recorded as unconfirmed. | Inspection | `v0.01.0000` |
| DMM-NFR-004 | No third-party source shall be redistributed in this repository. Where another implementation was consulted, the protocol facts it demonstrates shall be recorded in this project's own form and its licence and authorship cited. | Inspection | `v0.01.0000` |

---

## 15. PICO — the PICO2 Test Board (Pico 2 bench thermometer, LEDs and frequency generator) and its firmware

A Raspberry Pi Pico 2 (RP2350) reads a Sensirion SHT30-DIS, carried on a
DollaTek SHT30-D breakout module, over I2C, and reports the temperature to the
host over USB CDC. It is the local-temperature measurement of STK-21; STK-22
asks that the firmware say what it is, which it does through the `rd` command
set (#131). Three indicator LEDs on the Pico, set by `wr` and read back by
`rd`, give the bench a visible signal (#328).

The board and its firmware were named the Pico 2 SHT30 Temperature Sensor
until #330 (2026-11-13), which renamed them the **PICO2 Test Board** and reset
the firmware version to `V1.00.0000`. Its use is described in the PICO2 Test
Board User Manual (ETB-PICO-002,
`docs/pico2_test_board/PICO2_Test_Board_User_Manual.md`).

The requirements are shaped by one property of the measurement: **a failed
reading must never look like a reading**. The sensor can be absent, a frame can
be corrupted on the bus, and the bus can hang; in each case the firmware says
so and reports no value, and the host driver raises rather than returning the
last good one. Reference documents and wiring: `docs/pico2_test_board/`.

No requirement here is renumbered when it changes. One that no longer applies
stays in its table, marked **Withdrawn** with the issue that withdrew it, so
that its identifier is never reused for something else.

### 15.1 Firmware: host link and identity

| ID | Requirement | Source | Verification | Release |
|---|---|---|---|---|
| PICO-FR-001 | The firmware shall accept one command per LF-terminated line over USB CDC ACM, ignoring CR, and shall send exactly one reply per command: for `rd` and `wr`, a line beginning `ACK` or `NAK` (PICO-FR-006 … -009, -027); for every other command, a line beginning `ok` or `err <code> <text>`. *(Revised by #328: `wr`.)* *(Revised by #202: `routine` also answers `ACK` or `NAK` (PICO-FR-084), and `routine freq results` with no channel answers one such line for each channel.)* | STK-21 | Test | `v0.01.0000` |
| PICO-FR-002 | The product name, copyright notice and firmware version shall be defined once, in `firmware_version.h`. The version shall have the form `V<major>.<minor>.<patch>`, the minor number as two digits and the patch number as four (baseline `V1.00.0000`), and shall follow semantic versioning: it shall be bumped with every change to the firmware or its host driver - major for a breaking protocol change, minor for an added command or feature, patch for a fix. The build shall inject the short (7-character) SHA of the commit the image is built from; a build that does not shall report `unknown`. *(Revised by #131: this requirement was the `ver` reply, which is withdrawn.)* *(Revised by #330, 2026-11-13: the product name is `PICO2 Test Board`, was `Pico 2 SHT30 Temperature Sensor`, and with the new name the version was reset to the baseline `V1.00.0000`, from `V1.02.0000`; the protocol is unchanged at 2.2.)* | STK-22 | Test, Inspection | `v0.01.0000` |
| PICO-FR-003 | An unknown command, or a command with the wrong number of arguments, shall be refused with an `err` reply and shall have no effect: `err 1` for an unknown command - `ver`, `temp` and `reset` included since #131 - and `err 2` for the wrong number of arguments, including `rd` with no option or more than one, and `wr` with anything other than an option and a value. *(Revised by #328: `wr`.)* *(Revised by #202: `rd` now takes one or two tokens and `wr` two or three, the extra token being a generator channel (PICO-FR-081, -083). `err 2` is therefore `rd` with no option or more than two tokens, `rd` of an option that is not a generator setting with more than one token, `wr` with fewer than two tokens or more than three, `wr` of an LED with anything other than an option and a value - `wr led-red 2 on` included - and `routine` with fewer than two tokens or more than three.)* | STK-21 | Test | `v0.01.0000` |
| PICO-FR-004 | A command line longer than the line buffer shall be discarded whole and refused; it shall never be executed in part. | STK-21 | Test | `v0.01.0000` |
| PICO-FR-005 | `rd name`, `rd copyright`, `rd version` and `rd sha` shall answer whether or not the sensor is present, and shall not touch the sensor, so that "no sensor" is distinguishable from "no Pico". | STK-21, STK-22 | Test | `v0.01.0000` |
| PICO-FR-006 | `rd name`, `rd copyright`, `rd version` and `rd sha` shall each answer `ACK rd <option> = <value>`, the value being, respectively, `PICO2 Test Board`, `(c) 2026 Dermot Murphy`, the firmware version and the commit SHA of PICO-FR-002. The value may contain spaces and runs to the end of the line (#131). *(Revised by #330, 2026-11-13: the name, was `Pico 2 SHT30 Temperature Sensor`.)* | STK-22 | Test | `v0.01.0000` |
| PICO-FR-007 | `rd` with any other option shall answer `NAK rd <option> = Error`, echoing the option as received, and shall have no other effect. Options shall be matched exactly, case included (#131). *(Revised by #328: the LED options of PICO-FR-009 are now known options as well.)* *(Revised by #202: so are the generator settings of PICO-FR-083.)* | STK-21, STK-22 | Test | `v0.01.0000` |
| PICO-FR-008 | `wr <option> <value>` shall write one named value. The options shall be `led-red`, `led-yellow` and `led-green` (PICO-FR-011), and the values `on` and `off`, each matched exactly, case included. A write that is accepted shall answer `ACK wr <option> = on` or `ACK wr <option> = off`, the state being read back from the pin after the write rather than repeated from the command. An unknown option, or a value other than exactly `on` or `off`, shall answer `NAK wr <option> = Error`, echoing the option as received, and shall change nothing. `wr` with anything other than an option and a value shall be refused with `err 2` (PICO-FR-003) (#328). *(Revised by #202: the same `wr` also writes the frequency generator's settings (PICO-FR-081), so the options are the three LED options and the generator settings. An LED takes no channel: `wr` of an LED with anything other than an option and a value is refused with `err 2`. An option that is neither an LED nor a generator setting answers `NAK wr <option> = Error`, for example `NAK wr led-blue = Error`.)* | STK-21 | Test | `v0.03.0000` |
| PICO-FR-009 | `rd led-red`, `rd led-yellow` and `rd led-green` shall answer `ACK rd <option> = on` or `ACK rd <option> = off`, the state being read from the output latch of the LED's pin. They shall not touch the sensor (#328). | STK-21 | Test | `v0.03.0000` |

### 15.2 Firmware: the sensor

| ID | Requirement | Source | Verification | Release |
|---|---|---|---|---|
| PICO-FR-010 | The firmware shall reach the SHT30 on I2C0 at 100 kHz, SDA on GP4 and SCL on GP5, at address 0x44, each overridable at build time without a source edit. | STK-21 | Inspection, Test (build) | `v0.01.0000` |
| PICO-FR-011 | The firmware shall drive three indicator LEDs, red on GP18 (pin 24), yellow on GP19 (pin 25) and green on GP20 (pin 26), each lit by driving its pin high. The three pins shall be made outputs, all off, when the firmware starts, so that the LEDs are off from boot and again after `ecureset`. Each pin shall be overridable at build time without a source edit (#328). | STK-21 | Test, Inspection (bench) | `v0.03.0000` |
| PICO-FR-020 | Each `rd temperature` shall take one new single-shot, high-repeatability measurement with clock stretching disabled, waiting at least the datasheet's maximum conversion time before reading the result. | STK-21 | Test | `v0.01.0000` |
| PICO-FR-021 | Every word received from the sensor shall be checked against its CRC-8 (polynomial 0x31, initial value 0xFF). A mismatch shall be reported - by `rd temperature` as `Error` (PICO-FR-027), by `status` as `err 5` - and no value shall be reported. | STK-21 | Test | `v0.01.0000` |
| PICO-FR-022 | The temperature shall be converted from its raw word with the datasheet formula in integer arithmetic, rounded to the nearest thousandth of a degree Celsius, before it is formatted for reporting (PICO-FR-027). *(Revised by #131: humidity and the raw words are no longer reported.)* | STK-21 | Test | `v0.01.0000` |
| PICO-FR-023 | A sensor that does not acknowledge, and a bus transfer that does not complete within its timeout, shall be reported - by `rd temperature` as `Error` (PICO-FR-027), by `status` and `sreset` as `err 4` and `err 6` respectively. In neither case shall a value be reported. | STK-21 | Test | `v0.01.0000` |
| PICO-FR-024 | `status` shall report the sensor's status register, CRC-checked. | STK-21 | Test | `v0.01.0000` |
| PICO-FR-025 | The firmware shall soft-reset the sensor at start-up, and on `sreset`. | STK-21 | Test, Inspection | `v0.01.0000` |
| PICO-FR-026 | A failed check shall leave no partially updated reading behind for a caller to report. | STK-21 | Test | `v0.01.0000` |
| PICO-FR-027 | `rd temperature` shall answer `ACK rd temperature = <value>`, the value in degrees Celsius to exactly two decimal places, rounded half away from zero from the thousandths of PICO-FR-022 (`22.848` → `22.85`, `-1.235` → `-1.24`), and never written `-0.00`. When no reading can be made - the sensor is absent, a frame fails its CRC, or the bus times out - the value shall be `Error`, never a previous reading (#131). | STK-21 | Test | `v0.01.0000` |

### 15.3 Firmware: maintenance and build

| ID | Requirement | Source | Verification | Release |
|---|---|---|---|---|
| PICO-FR-030 | `ecureset` (named `reset` before #131) shall reboot the Pico, and `bootsel` shall reboot it into the ROM's USB bootloader ready for a UF2 image. In both cases the `ok` reply shall be sent before the reboot, and a refused command shall not reboot. | STK-21 | Test | `v0.01.0000` |
| PICO-FR-031 | The firmware shall build with the Raspberry Pi Pico C SDK for the Pico 2 (RP2350, Arm Cortex-M33) into a UF2 image that can be copied onto the board. | STK-21 | Test (build) | `v0.01.0000` |

### 15.4 Host driver and bench use

| ID | Requirement | Source | Verification | Release |
|---|---|---|---|---|
| PICO-FR-040 | Connecting shall identify the thermometer with `rd name`, `rd copyright`, `rd version` and `rd sha`, and shall refuse a device whose `rd name` is not `PICO2 Test Board`. It shall send nothing the firmware does not define. *(Revised by #131: the firmware no longer reports a protocol revision for the driver to compare.)* *(Revised by #330, 2026-11-13: the name, was `Pico 2 SHT30 Temperature Sensor`.)* | STK-21, STK-22 | Test | `v0.01.0000` |
| PICO-FR-041 | The driver shall expose the name, copyright, version and commit SHA as typed values, and shall report the version as the firmware gives it rather than refuse one it does not expect. | STK-22 | Test | `v0.01.0000` |
| PICO-FR-042 | The driver shall return the temperature as a number, together with the text the firmware sent and a host timestamp; each reading shall be a new measurement. *(Revised by #131: no humidity and no raw words.)* | STK-21 | Test | `v0.01.0000` |
| PICO-FR-043 | An `err` reply shall raise an error carrying the firmware's code; no reading shall be returned. | STK-21 | Test | `v0.01.0000` |
| PICO-FR-044 | **Withdrawn** (#131). Was: the driver shall recompute each value from its raw word with the firmware's arithmetic, and shall refuse a reply in which they disagree. `rd temperature` carries no raw word; the check that replaces it is the format check of PICO-FR-047. | STK-21 | — | `v0.01.0000` |
| PICO-FR-045 | A bare port name shall be taken as a serial port rather than a network host. | STK-21 | Test | `v0.01.0000` |
| PICO-FR-046 | The driver shall decode the sensor status register, and shall provide sensor soft reset, Pico reboot (`ecureset`) and bootloader entry. | STK-21 | Test | `v0.01.0000` |
| PICO-FR-047 | The driver shall send `rd <option>` and return the value of its `ACK`. A `NAK` shall raise `RdRefusedError`, an `err` reply `SensorError`, and a reply for another option, or one that is neither `ACK` nor `NAK`, `ProtocolError`. A temperature of `Error` shall raise `NoReadingError` - never a stale value - and a temperature that is not a number to exactly two decimal places shall be refused with `ProtocolError` (#131). | STK-21 | Test | `v0.01.0000` |
| PICO-FR-048 | Each temperature read shall be logged as a `reading` record (CORE-FR-065) in degC, with the text the firmware sent. | STK-21, STK-23 | Test | `v0.01.0000` |
| PICO-FR-049 | The driver shall send `wr <option> <value>` and return the value of its `ACK`. A `NAK` shall raise `WrRefusedError`, an `err` reply `SensorError`, and a reply for another option, or one that is neither `ACK` nor `NAK`, `ProtocolError`. The driver shall also read an LED's state by its colour (`led`) and set it (`set_led`); setting it shall raise `ProtocolError` if the state read back is not the one written, a state other than `on` or `off` shall raise `ProtocolError`, and an unknown colour shall raise `ValueError` before anything is sent (#328). *(Revised by #202: `wr` is one method for the LEDs and the generator's settings. An LED option is sent as `wr <option> <value>`, and a channel given with it shall raise `ValueError` before anything is sent; a generator setting is sent as `wr <setting> <channel> <value>`, channel 1 if none is given (PICO-FR-085); any other option is sent as given, for the firmware to refuse. `WrRefusedError`, like `RdRefusedError`, is a `CommandRefusedError`.)* *(Revised by #330, 2026-11-13: `set_led(colour, lit)`; the argument was `on`, which a test sequence cannot name because YAML reads a bare `on` key as true.)* | STK-21 | Test | `v0.03.0000` |
| PICO-FR-050 | The thermometer shall be registered as a bench driver, and a simulated thermometer shall answer the same command set with the same reply text, `rd` and `wr` included, with injectable faults - sensor absent, CRC failure and bus timeout - each of which makes `rd temperature` answer `Error`. The simulated thermometer shall model the three LEDs, off at start and after `ecureset`. *(Revised by #328: `wr` and the LEDs.)* *(Revised by #330, 2026-11-13: the driver is registered as `pico2-test-board` and `pico2`; the names before #330, `pico-sht30` and `thermometer`, are still registered.)* | STK-08, STK-21 | Test | `v0.01.0000` |
| PICO-FR-060 | A command-line interface shall expose `temp` (one reading or a series, each by `rd temperature`), `status`, `sreset` and `bootsel`, emitting JSON. *(Revised by #131: `ver` is replaced by PICO-FR-061.)* *(Revised by #330, 2026-11-13: the command is `benchtools pico2`, was `benchtools thermo`; `pico2-test-board`, `thermo`, `pico-sht30` and `sht30` still reach it.)* | STK-21, STK-22 | Test | `v0.01.0000` |
| PICO-FR-061 | The command-line interface shall also expose `info` (name, copyright, version and commit SHA), `rd <option>` for exactly the five options of PICO-FR-006 and -027 and the three LED options of PICO-FR-009, refusing any other before anything is sent, and `ecureset`, emitting JSON (#131). *(Revised by #328: the LED options.)* *(Revised by #202: and the generator settings, each with an optional channel (PICO-FR-087).)* | STK-21, STK-22 | Test | `v0.01.0000` |
| PICO-FR-062 | The command-line interface shall expose `wr <option> <value>` for exactly the options `led-red`, `led-yellow` and `led-green` and the values `on` and `off`, refusing anything else before anything is sent. It shall print the option and the value read back as JSON, and exit 0 only if the value read back is the one written (#328). *(Revised by #202: one command, `benchtools pico2 wr <setting> [channel] value`, serves the LEDs and the generator's settings (PICO-FR-087); its options are the three LED options and the generator settings. For an LED, exactly one value, `on` or `off`, is still required and anything else is refused before anything is sent; for a generator setting it prints the setting, the channel and the value stored.)* | STK-21 | Test | `v0.03.0000` |

### 15.5 Host: reflashing without BOOTSEL

Reflashing used to take three manual steps: send `bootsel`, wait for the
`RP2350` drive, and copy the UF2 onto it. Nothing checked afterwards that the
build now running was the one copied. These requirements make it one command
that ends by confirming the result (#127).

What they cannot do is reach a Pico whose firmware has crashed or never appears
on USB: that still needs the BOOTSEL button or an SWD probe. They have been
verified against a simulated board, and on a real Pico 2 on Windows on
2026-10-03 by all three routes into the bootloader (PICO-OPEN-05, closed).
The same day, with the `rd` firmware of #131, `flash` reflashed the board by
`bootsel` and confirmed its name, version `V1.00.0000` and commit SHA.
Drive discovery on Linux and macOS has not been tried on hardware.

| ID | Requirement | Source | Verification | Release |
|---|---|---|---|---|
| PICO-FR-070 | The host shall bring the Pico into its USB bootloader without a button press. If an `RP2350` bootloader drive is already mounted - a blank board, or one already in its bootloader - that drive shall be used as it is. Otherwise the running thermometer shall be sent `bootsel`; if the port does not answer the protocol, the host shall open and close it at 1200 baud, the Pico SDK's USB-stdio request to reboot into the bootloader. A drive shall be recognised as the bootloader by its `INFO_UF2.TXT` naming `Board-ID: RP2350`, searched for on Windows (drive letters C: to Z:), Linux (`/media`, `/run/media`, `/mnt`) and macOS (`/Volumes`); a drive may also be named explicitly. | STK-21 | Test | `v0.01.0000` |
| PICO-FR-071 | Before anything is sent to the Pico, the image shall be checked: every 512-byte block shall carry the UF2 magic numbers and a payload that fits; every block shall be for the RP2350 (the Arm secure, Arm non-secure and RISC-V families, and the absolute and data families an SDK 2.x build may add); an RP2040 image shall be refused. An image that does not carry the thermometer firmware's name (`PICO2 Test Board`, NUL-terminated) shall be refused unless the user says it is intended. *(Revised by #131: was the title `Pico2-SHT30-Thermometer`.)* | STK-21 | Test | `v0.01.0000` |
| PICO-FR-072 | The image shall be written to the bootloader drive, and the copy shall be complete only when the drive has gone away, i.e. the Pico has rebooted into the new image. An error on closing the file shall be ignored if the drive has already gone, since the Pico reboots as the last block lands; while the drive remains, it shall be a failure. | STK-21 | Test | `v0.01.0000` |
| PICO-FR-073 | After the copy, the host shall find the thermometer's port again (the one given, or the only serial port with the Raspberry Pi USB vendor ID 0x2E8A), wait until it answers the `rd` command set, and compare `rd name` with the thermometer's name, `rd version` with the version expected if one was given and otherwise with the single version (`V<major>.<minor>.<patch>`, PICO-FR-002) stored in the image, and `rd sha` with the single 7-character commit SHA stored in the image. A mismatch shall be reported in the result, not raised, and an image with no single version or no single commit SHA shall be noted as not compared on that point. *(Revised by #131: was `ver`, the title and the ISO 8601 build date.)* Verification may be switched off, and is not attempted for an image that is not the thermometer firmware. | STK-21, STK-22 | Test | `v0.01.0000` |
| PICO-FR-074 | Every wait - for the bootloader drive, for the drive to go after the copy, and for the port and the thermometer to come back - shall be bounded by a timeout, and shall end in an error that names what was being waited for. It shall also be an error, naming the remedy, to find more than one bootloader drive or Raspberry Pi port, to have neither a drive nor a port to start from, or to need drive discovery on an operating system it does not support. | STK-21 | Test | `v0.01.0000` |
| PICO-FR-075 | `benchtools pico2 -r <port> flash <uf2>` shall perform PICO-FR-070 to -074, with `--expect-version`, `--drive`, `--any-image`, `--no-verify`, `--bootloader-timeout` and `--port-timeout`. It shall print the result as JSON - the image, the drive, how the bootloader was reached, the firmware before and after, each check and any notes - and exit 0 only if every check passed; a mismatch or an error shall exit 1. | STK-21, STK-22 | Test | `v0.01.0000` |
| PICO-FR-076 | With `-r sim://`, `flash` shall run against a simulated Pico 2 that presents a bootloader drive on `bootsel` or a 1200-baud reset, takes a copied image, reboots, and then reports the image's version and commit SHA through `rd` (and, for an image that is not the thermometer, a different name), so that every path can be exercised with no Pico attached. | STK-08, STK-21 | Test | `v0.01.0000` |

### 15.5a PICO frequency generator (#202)

The Pico 2 also generates test signals. Channels 1 and 2 are the left and right
outputs of an Adafruit UDA1334A board (NXP UDA1334A I2S DAC); channel 3 is a 3.3 V GPIO.
It is controlled in the style of UDS: `wr` stores a setting, `rd` reads it and
`routine` runs it. The command set was run on the bench Pico 2 on 2026-11-12,
and a sine was seen by scope on channels 1 and 2 on 2026-11-13; the rest is not
yet confirmed on hardware (PICO-OPEN-07).

| ID | Requirement | Source | Verification | Release |
|---|---|---|---|---|
| PICO-FR-080 | The firmware shall generate, on channels 1 and 2, a square, sine, triangle or sawtooth wave, or the sum of two sines (`sine2`), from 10 Hz to 12 kHz, and on channel 3 a square wave over the same range. | #202 | Unit test (`test_fgen.c`); hardware PICO-OPEN-07 | `v0.03.0000` |
| PICO-FR-081 | `wr <setting> [<channel>] <value>` shall store `freq`, `freq2`, `wave`, `duty`, `amp`, `ratio` or `cycles`, and answer `ACK wr <setting> <channel> = <value>`. A frequency may carry a `k` suffix. An omitted channel shall mean channel 1. | #202 | Unit test | `v0.03.0000` |
| PICO-FR-082 | A value out of range, malformed, or that the channel cannot generate shall be refused with `NAK ... = Error` and not clamped or stored. | #202 | Unit test | `v0.03.0000` |
| PICO-FR-083 | `rd <setting> [<channel>]` shall report a setting. A `wr` shall change nothing being generated: it takes effect at the next start. | #202 | Unit test | `v0.03.0000` |
| PICO-FR-084 | `routine freq start`, `abort` and `results`, each with an optional channel, and `routine all abort`, shall behave as `protocol.h` states, with the statuses `Not Started`, `Running`, `Aborted` and `Complete`. A finite run may be restarted; a continuous one shall be refused until aborted. `results` shall give the waveform and the frequency actually generated, to two places, once the channel has run. | #202 | Unit test | `v0.03.0000` |
| PICO-FR-085 | The host driver shall provide `wr`, `rd` with a channel, `freq_start`, `start_freq`, `abort_freq`, `abort_all` and `freq_status`, and shall raise `CommandRefusedError` for a `NAK`. *(Revised by #202, on merging #328: a `NAK` to `wr` raises `WrRefusedError` and one to `rd` `RdRefusedError`, each a subclass of `CommandRefusedError`; `wr` of an LED is PICO-FR-049.)* | #202 | Unit test (`test_freq_generator.py`) | `v0.03.0000` |
| PICO-FR-086 | The simulated Pico shall implement the same settings, limits, statuses and restart rule, and report `Complete` after the time the cycles take. | #202 | Unit test | `v0.03.0000` |
| PICO-FR-087 | `benchtools pico2 wr`, `rd` and `routine` shall send those commands and print the result as JSON. | #202 | Unit test | `v0.03.0000` |
| PICO-FR-088 | The DAC shall be driven at 48 828.125 Hz, an integer division of the system clock inside the UDA1334A's 16 to 50 kHz sample-rate range. Non-sine waveforms shall contain only harmonics up to 0.45 fs, and shall be scaled so that they do not clip. *(Revised by #202, 2026-11-13: the rate was 97 656.25 Hz, outside the range the board's `SCLK` selects, and the outputs were silent.)* | #202 | Unit test; hardware PICO-OPEN-07 | `v0.03.0000` |
| PICO-FR-089 | Every output shall be off at power-up and after `ecureset`. Off is mid-scale with `MUTE` high on channels 1 and 2, and low on channel 3. `routine all abort` shall leave every output off. *(Revised by #202, on merging #328: `MUTE` is not connected on the bench (PICO-OPEN-07), so off on channels 1 and 2 is mid-scale with no mute; `MUTE` is driven high only in a build for a board that wires it. On the bench, `MUTE` does not keep the DAC silent before the firmware runs.)* | #202 | Unit test; hardware PICO-OPEN-07 | `v0.03.0000` |

### 15.6 PICO non-functional

| ID | Requirement | Verification | Release |
|---|---|---|---|
| PICO-NFR-001 | The firmware's logic shall be separated from the hardware by a single HAL seam, so that it is unit tested on the host unchanged. | Inspection, Test | `v0.01.0000` |
| PICO-NFR-002 | The firmware shall be written to MISRA C:2012: no `<stdio.h>` formatting, no dynamic memory, no recursion, fixed-width types, and every deviation recorded where it occurs and in `docs/pico2_test_board/PICO2_Test_Board_Notes.md`. | Inspection, Test | `v0.01.0000` |
| PICO-NFR-003 | The firmware's own sources shall compile with `-Wall -Wextra -Wconversion -Wshadow -Wstrict-prototypes` as errors, in both the target and the host test builds; the host tests shall run under AddressSanitizer and UndefinedBehaviorSanitizer. | Test | `v0.01.0000` |
| PICO-NFR-004 | The protocol shall be defined once, in `firmware/pico2_test_board/include/protocol.h`, and the host driver's constants shall be checked against it by a test. | Test | `v0.01.0000` |
| PICO-NFR-005 | The host driver shall add no mandatory third-party dependency; the serial library shall be an optional extra. | Inspection, Test | `v0.01.0000` |
| PICO-NFR-006 | All of the firmware's C code - sources, headers and host unit tests - shall conform to ETB-STD-002 and ETB-STY-001 as checked by CStyleCheck, with no baseline: any finding at any severity fails the build. Module aliases and rule exclusions shall be confined to the Pico step and justified where they are declared. | Test | `v0.01.0000` |

---

## 16. SER — serial capture instrument

A host-side instrument that records the lines a device prints on its serial
port: a console, or a test UART such as the Kepler sensor's end-of-line output
(KEP-STP-BT-003 OT-E-31, Jira TX-1083). It has no hardware of its own beyond a
USB serial adapter, and it **only listens**: nothing is written to the device.

It is controlled with a command set in the form of the Kepler sensor's BLE
console, as the owner decided for #247 (2026-10-28): `RD`, `WR` and `ROUTINE`
commands, one ASCII line each, each answered with one line. The routine verbs
and statuses follow the owner's UDS-style routine design (#202). A refusal is
spelled `NACK`, as the Kepler console spells it, not `NAK` as #202 and the Pico
firmware spell it.

### 16.1 The link and the command set

| ID | Requirement | Source | Verification | Release |
|---|---|---|---|---|
| SER-FR-001 | The instrument shall open a device's serial port with a given line rate (default 115200) and character format (default `8N1`). A bare port name shall be taken as a serial port rather than a network host, and `sim://` shall select the simulated device. Nothing shall be written to the device's port. | STK-24 | Test | `v0.03.0000` |
| SER-FR-002 | The instrument shall take one ASCII command per line and answer each with one reply line. The command words shall not be case sensitive, a run of spaces shall count as one, and the reply shall echo the command as it was sent: `ACK <command> = <value>` for a value, `ACK <command>` or `ACK <command> <unit>` for a setting, and `NACK <command> <REASON>` for a refusal - the form of the Kepler sensor's BLE console. | STK-24 | Test | `v0.03.0000` |
| SER-FR-003 | `RD PORT`, `RD BAUD`, `RD FORMAT`, `RD WINDOW` (ms), `RD PATTERN` (`OFF` when none), `RD LINES` (`ON` or `OFF`), `RD COUNT`, `RD LINE <n>`, `RD MATCH` and `RD VALUE` shall report the setting or the last capture's result. A line that was not captured, no match and no value shall be refused `NOT FOUND`. | STK-24 | Test | `v0.03.0000` |
| SER-FR-004 | `WR BAUD <rate>` (50 to 4 000 000, answered with `Baud`), `WR FORMAT <bits><parity><stop>` (data bits 5 to 8, parity `N`, `E`, `O`, `M` or `S`, stop bits 1 or 2), `WR WINDOW <ms>` (1 to 3 600 000, answered with `ms`), `WR PATTERN <regular expression>` (`WR PATTERN OFF` clears it; the pattern is taken as sent, its spaces included) and `WR LINES ON` or `OFF` shall change the setting. A value that is not a number, a format or a regular expression shall be refused `INVALID VALUE`, a number outside its range `OUT OF RANGE`, and a change of line rate or format while a capture runs `BUSY`. A new line rate or format shall reopen the port; one the port refuses shall leave the old settings in force. | STK-24 | Test | `v0.03.0000` |
| SER-FR-005 | `ROUTINE START CAPTURE` shall start a capture and answer `= Running`; started again while it runs, or while the last capture's reader has not yet stopped, it shall be refused `BUSY`. `ROUTINE ABORT CAPTURE` and `ROUTINE ABORT ALL` shall stop a running capture and answer with the status after it. `ROUTINE RESULTS CAPTURE` shall answer exactly one status - `Not Started`, `Running`, `Aborted` or `Complete` - followed, once a capture has started, by the number of lines and, when a pattern was set and the capture has ended, `Matched` or `Not Matched`, and then, when there are any, the number of live lines not shown (`12 unshown`). | STK-24 | Test | `v0.03.0000` |

### 16.2 Capturing

| ID | Requirement | Source | Verification | Release |
|---|---|---|---|---|
| SER-FR-006 | A capture shall discard what the device printed before it started and the previous capture's lines, then record each line in order, with its number and its time from the start, until the window ends or a line matches the pattern, whichever is first. A line shall end at CR, LF, CRLF or LFCR, a pair split between two reads counting as one ending, and a byte that is not ASCII shall be kept as `\xNN`. A line that arrives after the window has closed shall not be in the capture. A line's time shall be when the read of the port that completed it returned, which is within one read (50 ms) of its arrival and is shared by the lines that read completed; showing live lines shall not delay reading the port. No line shall be kept once the capture has ended. An error from the port, other than nothing arriving, shall end the capture `Aborted`, with the error in its result. A stopped capture's reader shall have finished before the abort returns, and shall take no line from a later capture. The pattern shall be searched for in each line; the value shall be its first group in the matching line, when it has one. A capture that hears nothing shall complete with no lines rather than fail. | STK-24 | Test | `v0.03.0000` |
| SER-FR-007 | `WR LINES ON` shall switch on a live copy of each captured line, `LINE <n> = <text>`, and `WR LINES OFF` shall switch it off. It shall be off until switched on, and no other command or action shall switch it. A live copy that cannot be shown shall be logged as a warning, and the capture shall go on. Every live line of a capture that ends shall have been shown before its result is returned. Closing the instrument shall wait up to 5 s for the live lines still to be shown, or not at all when the caller holds the live output's lock, and shall then drop the rest; an abort of a running capture shall drop them at once, and an abort of an ended capture shall leave them to be shown. At most 100 000 live lines shall wait to be shown. Every live line dropped - beyond that bound, by an abort, by closing, by a new start, or overtaken by a stop while it waited to be shown - shall be counted as `unshown`; it is still captured and logged. A start while the caller holds the live output's lock shall not wait for the last capture's live lines. A capture started while the last one's live lines are still being shown shall drop them, and shall be refused `BUSY` if the live output does not then stop; a live output still running when a capture's result is returned shall be warned of. `WR PATTERN OFF` with white space around `OFF` shall clear the pattern. | STK-24 | Test | `v0.03.0000` |
| SER-FR-008 | Every captured line shall be logged to the event log as a `line` record under the instrument's name, with its number, text and time, whether or not the live copy is on. | STK-23, STK-24 | Test | `v0.03.0000` |
| SER-FR-009 | The driver shall offer, as specification actions, `command` (one command; its reply with `text`, `ok` and `value`), `capture` (one capture run to its end), `start_capture`, `wait_capture`, `abort_capture` and `results`, the result giving `status`, `count`, `lines`, `match`, `match_number`, `matched`, `value`, `error` and `unshown`. A capture shall keep at most 100 000 lines and still count every line. | STK-24 | Test | `v0.03.0000` |
| SER-FR-013 | A command that is not in the command set, or has the wrong number of words, shall be answered `NACK Invalid Command`. | STK-24 | Test | `v0.03.0000` |

### 16.3 Simulation, bench use and command line

| ID | Requirement | Source | Verification | Release |
|---|---|---|---|---|
| SER-FR-010 | With `sim://`, a simulated device shall print a script of lines, one every interval, starting when a capture starts, as a device powered on just after the capture started would. A bench shall be able to give the script and the interval (`simulated_lines`, `simulated_interval`). | STK-08, STK-24 | Test | `v0.03.0000` |
| SER-FR-011 | The instrument shall be registered as the bench drivers `serial` and `serial-capture`, with the default event-log name `SERIAL`. | STK-24 | Test | `v0.03.0000` |
| SER-FR-012 | `benchtools serial` shall run each argument as one command and print its reply, or read commands from standard input when given none. A capture still running when the commands end shall be waited for, its live lines shown if switched on, and its result printed; Ctrl-C shall abort it, and Ctrl-C while the instrument closes shall drop the live lines still waiting and close the port at once; no wait shall be one that Ctrl-C cannot interrupt. The exit status shall be 1 if any reply was `NACK`, or after Ctrl-C. | STK-24 | Test | `v0.03.0000` |

### 16.4 SER non-functional

| ID | Requirement | Verification | Release |
|---|---|---|---|
| SER-NFR-001 | The instrument shall add no mandatory third-party dependency; the serial library shall be the optional `serial` extra. | Inspection, Test | `v0.03.0000` |

---

## 17. PSCOPE — PicoScope 3000D series MSO

A driver for a Pico Technology PicoScope 3000D series mixed-signal oscilloscope
(#200): four analogue channels, sixteen digital inputs in two ports, and a
built-in signal generator, the analogue and digital channels captured in one
block on one time base. The bench's unit is a **PicoScope 3405D MSO**, serial
HT415/0202, on USB. It is not a message-based instrument: there is no command
text on a wire, only calls into Pico Technology's `ps3000a` C library, which the
driver reaches with `ctypes` (PSCOPE-NFR-001). The interface note is
`docs/picoscope3000/PicoScope3000_Notes.md`.

Each number below has one of two sources, and `constants.py` marks which:
**measured** on the bench's 3405D through `ps3000a` on 2026-11-13, or the
**spec page**, Pico Technology's 3000 series specifications
(<https://www.picotech.com/oscilloscope/3000/picoscope-3000-oscilloscope-specifications>:
100 MHz, 1 GS/s, 256 MS, 8 bits, 16 digital inputs in 2 ports with a ±5 V
threshold, a function generator from DC to 1 MHz within ±2 V into 600 Ω, an
AWG of 20 MS/s and 32 kS). A few SDK enumeration values could be checked
neither way; they are marked unverified in the code (ETB-RISK-004,
PSCOPE-OPEN-05).

**No digital outputs.** #200 asked for digital output "if the model has it". The
specification page lists no digital or pattern outputs for the 3000D MSO; its
only output is the signal generator. Digital output is therefore **not a
requirement**, and the model's limits record none (PSCOPE-FR-018).

**Hardware status, 2026-11-13** (CON-11). Confirmed on the bench unit: open,
close and identity; the ranges, offset limits, timebases and memory below; four
analogue channels and both digital ports captured in one block at 8 ns
(timebase 3), with no signal connected to the inputs; a 1 kHz sine of about
1.94 V peak-to-peak captured on channel A; and 32 settings of the PICO2 Test
Board's generator on channel A, every frequency within ±40 ppm of the board's
and every duty within 0.5 points (ETB-PICO-002 §5.3). Not yet confirmed on hardware: the
digital bits against a real logic signal (PSCOPE-OPEN-01), the digital trigger
(PSCOPE-OPEN-02) and the signal generator (PSCOPE-OPEN-03). The acceptance of
#200 - four analogue channels and the digital channels captured in one block on
hardware, against a known signal - is therefore met only in part
(PSCOPE-OPEN-04).

### 17.1 The unit and its identity

| ID | Requirement | Source | Verification | Release |
|---|---|---|---|---|
| PSCOPE-FR-001 | The driver shall open a unit from the resource `pico://` (the first unit found), `pico://<serial>` (that unit, for example `pico://HT415/0202`) or `sim://` (the simulated unit, PSCOPE-FR-020), and shall refuse any other resource, naming the forms it takes. A unit that will not open shall be a connection failure naming the SDK's status, with no unit left open; a unit that opens asking for its power source to be confirmed shall have it confirmed. Closing shall stop any acquisition, close the unit, and not raise. | STK-07 | Test | `v0.03.0000` |
| PSCOPE-FR-002 | The driver shall identify the unit - manufacturer `Pico Technology`, model `PicoScope <variant>` (`PicoScope 3405DMSO` on the bench), serial number, and the version of the driver library - and shall report what the unit says about itself by name: driver, USB, hardware version, variant, serial number and calibration date. A call the SDK refuses shall raise an error naming the call and its status, the status worded where its meaning was seen on the bench (0x03 no unit found, 0x0E timebase not available, 0x0F range not available) and given by number otherwise. | STK-07 | Test | `v0.03.0000` |

### 17.2 Analogue channels, digital inputs and timebase

| ID | Requirement | Source | Verification | Release |
|---|---|---|---|---|
| PSCOPE-FR-003 | Each analogue channel, named by its letter A to D in any case or by its number 1 to 4, shall have its full scale set in volts, rounded up to the next of the ten ranges the unit accepts: ±20 mV, 50 mV, 100 mV, 200 mV, 500 mV, 1 V, 2 V, 5 V, 10 V and 20 V (SDK range index 1 to 10; the unit refused 0 and 11 with status 0x0F, measured). A full scale above ±20 V, or a channel the model does not have, shall be refused. | STK-02, STK-03 | Test | `v0.03.0000` |
| PSCOPE-FR-004 | Each analogue channel shall have its coupling (DC or AC) and its analogue offset set, and shall be switchable on and off keeping its settings; a setting not named shall keep its value, and the set-up as sent shall be readable. The offset shall be within the limit the unit reports for the range - measured ±0.25 V on the 20 mV to 200 mV ranges, ±2.5 V on 0.5 V to 2 V, and ±20 V on 5 V to 20 V - and a setting outside it shall be refused and change nothing. | STK-02, STK-03 | Test | `v0.03.0000` |
| PSCOPE-FR-005 | The timebase shall be settable by the SDK's timebase number or by a sample interval in seconds. Timebase *n* shall have an interval of 2^*n* ns for *n* below 3 and (*n* − 2) × 8 ns from 3 on (measured for *n* = 0 to 5, 10, 127 and 252). A sample interval asked for shall give the timebase with the longest interval not above it, and one below 1 ns timebase 0. | STK-04 | Test | `v0.03.0000` |
| PSCOPE-FR-006 | A capture shall take a record length of at least 2 samples, a fraction of them from 0 to 1 (by default 0.2) before the trigger. Before each capture the driver shall ask the unit whether the timebase and length are available with the channels and ports that are on, and a refusal shall be an error naming the timebase. On the bench unit timebase 0 was refused with two channels on, 1 with four, and 2 with four channels and a digital port (status 0x0E); the memory was 268 435 200 samples with one channel, half that with two and a quarter with four, and 33 554 400 with four channels and a digital port (measured). | STK-04 | Test | `v0.03.0000` |
| PSCOPE-FR-007 | Each digital port - port 0 for D0 to D7, port 1 for D8 to D15 - shall be switchable on and off with a logic threshold in volts within ±5 V (spec page). A threshold beyond it, or any other port, shall be refused. | STK-02 | Test | `v0.03.0000` |

### 17.3 Triggering

| ID | Requirement | Source | Verification | Release |
|---|---|---|---|---|
| PSCOPE-FR-008 | An analogue edge trigger shall be settable on a channel, with a level in volts, a direction (`RISE`, `FALL`, `EITHER`, `ABOVE` or `BELOW`), a delay in samples and an auto-trigger time in milliseconds. A level outside the channel's range, its offset taken into account, shall be refused. `RISE` was confirmed on the bench unit; the SDK values of the other directions are unverified (PSCOPE-OPEN-05). | STK-04 | Test | `v0.03.0000` |
| PSCOPE-FR-009 | A digital trigger shall be settable on one or more of the bits D0 to D15, each with a condition (`RISE`, `FALL`, `EITHER`, `HIGH` or `LOW`), firing when all of them hold at once, with an auto-trigger time; it shall replace any analogue trigger. A bit outside 0 to 15, a bit whose port is off, or no bit at all, shall be refused. Not yet confirmed on hardware (PSCOPE-OPEN-02). | STK-04 | Test | `v0.03.0000` |
| PSCOPE-FR-010 | The trigger shall be able to be switched off, so that a capture starts at once. A capture whose trigger does not come shall wait at most its timeout - by default 10 s, set for the connection or for one capture - then stop the acquisition and raise an acquisition timeout that points at the trigger and the auto-trigger time. With an auto-trigger time set, the unit shall capture anyway when it runs out. | STK-04 | Test | `v0.03.0000` |

### 17.4 Capture and results

| ID | Requirement | Source | Verification | Release |
|---|---|---|---|---|
| PSCOPE-FR-011 | One capture shall take a single block of every analogue channel and every digital port that is on - up to four analogue channels and sixteen digital bits - on one time base, and shall refuse to start with nothing on. Each analogue record shall be a `Waveform` in seconds and volts, keyed by channel number (A is 1) with the channel's letter as its source, time 0 at the trigger and the pre-trigger samples before it, scaled by the range over the unit's full-scale code (32 512, measured) and corrected for the offset, so that it reads the voltage at the input. | STK-02, STK-04 | Test | `v0.03.0000` |
| PSCOPE-FR-012 | Each bit of a digital port that is on shall be a `Waveform` of 0 and 1 with the unit `bit`, keyed by bit number (D0 is 0, D15 is 15) with `D<n>` as its source, on the same times as the analogue records; a bit shall also be readable as a list of 0 and 1. Not yet confirmed against a real logic signal (PSCOPE-OPEN-01). | STK-02, STK-04 | Test | `v0.03.0000` |
| PSCOPE-FR-013 | An analogue channel that went beyond its range during a capture shall be reported by number in the capture's `overrange`, its record shall be marked clipped, and a warning shall be logged. | STK-05 | Test | `v0.03.0000` |
| PSCOPE-FR-014 | The driver shall offer the TDS3014B driver's capture and timing steps in the same form - `capture_single`, returning the analogue records keyed by channel number, `measure_channel_spread` and `save_csv` - so that a specification and the analysis helpers run on either oscilloscope. A channel asked for that is not on shall be refused. | STK-05, STK-07 | Test | `v0.03.0000` |
| PSCOPE-FR-015 | A capture shall be writable to one CSV file: a `time_s` column, then `<channel>_volts` for each analogue record and `D<n>` (0 or 1) for each digital bit. | STK-04 | Test | `v0.03.0000` |

### 17.5 Signal generator

| ID | Requirement | Source | Verification | Release |
|---|---|---|---|---|
| PSCOPE-FR-016 | The signal generator shall run a built-in waveform continuously - `SINE`, `SQUARE`, `TRIANGLE`, `RAMP_UP`, `RAMP_DOWN`, `SINC`, `GAUSSIAN`, `HALF_SINE` or `DC_VOLTAGE` - at a frequency from 0 to 1 MHz, with a peak-to-peak amplitude and an offset that together stay within ±2 V (spec page). A setting outside these limits, or an unknown waveform, shall be refused before anything is sent to the unit. Not yet confirmed on hardware (PSCOPE-OPEN-03). | STK-07 | Test | `v0.03.0000` |
| PSCOPE-FR-017 | The signal generator shall be able to be switched off, its output driven to 0 V DC. | STK-07 | Test | `v0.03.0000` |

### 17.6 Envelope, simulation, bench use and command line

| ID | Requirement | Source | Verification | Release |
|---|---|---|---|---|
| PSCOPE-FR-018 | The model's capability envelope - channel count, bandwidth, sample rate, memory, digital ports and threshold range, full-scale code, the signal generator's frequency and voltage limits, and the number of digital outputs (none) - shall be data, defaulting to the PicoScope 3405D MSO, so that another model of the series is supported by constructing the driver with its limits (INST-FR-003). | STK-07 | Test | `v0.03.0000` |
| PSCOPE-FR-019 | The driver shall be registered as the bench drivers `picoscope3000` and `picoscope`, with the default event-log name `PSCOPE`, and shall take from a bench the options `timeout`, `sdk_path` and, for `sim://`, `simulated_signals`. | STK-08 | Test | `v0.03.0000` |
| PSCOPE-FR-020 | With `sim://`, a simulated PicoScope 3405D MSO shall stand in for the SDK behind the same calls, so that the driver runs unchanged. It shall digitise a signal on each channel - by default a 1 kHz sine of 2 V peak-to-peak on A, a 1 kHz square from 0 to 3.3 V on B, a 2 kHz triangle of 1 V peak-to-peak on C and 1.2 V DC on D, each replaceable - with the range, offset and full-scale code set, clipping at full scale and reporting the overflow; wire the signal generator's output to channel A; drive the digital inputs from a 16-bit counter, so that D0 is a 1 kHz square wave and each higher bit runs at half the rate of the one below; find analogue and digital trigger edges in those signals, never completing without one unless an auto-trigger time is set; and refuse the ranges, offsets and fastest timebases the bench unit refused. | STK-08 | Test | `v0.03.0000` |
| PSCOPE-FR-030 | `benchtools pscope` (also `picoscope` and `picoscope3000`) shall identify the unit (`info`), capture one block (`capture`: analogue channels, range, coupling and offset, digital ports and threshold, sample interval, length, pre-trigger fraction, an analogue or digital trigger, auto-trigger time, CSV file and plot) and drive the signal generator (`siggen`, and `siggen --off`), against `sim://` unless a resource is given. It shall print its result as JSON and optionally write it to a file. The exit status shall be 0 on success, 1 when the unit cannot be opened or a setting or capture fails, and 2 for a malformed digital trigger. | STK-04, STK-07 | Test | `v0.03.0000` |

### 17.7 PSCOPE non-functional

| ID | Requirement | Verification | Release |
|---|---|---|---|
| PSCOPE-NFR-001 | The driver shall need no Pico Python package and add no mandatory third-party dependency. It shall call Pico Technology's `ps3000a` C library through `ctypes`, looked for in the bench's `sdk_path` folder, then the folder named by `PICOSDK_PATH` (each with its `lib` subfolder), then where the PicoSDK and PicoScope 7 install it (`/opt/picoscope/lib` and the like off Windows), then on the system's library search path. The library shall be loaded only when a unit is opened, so that a bare install imports the driver and runs the simulator, and its absence shall be reported as a missing optional dependency naming PicoScope 7 or the PicoSDK and how to point at it. | Inspection, Test | `v0.03.0000` |

---

## 18. PPK — Nordic Power Profiler Kit II

A driver for Nordic Semiconductor's Power Profiler Kit II (#342, the PPK2 half
of Jira TX-1079): the current a device draws, 100 000 samples a second, from
under a microamp to about 1 A, with eight logic inputs (D0 to D7) sampled
alongside. The kit is the device's supply in **source** mode, at 0.8 V to
5.0 V, or sits in an outside supply's line in **ammeter** mode. It is a USB CDC
device; the driver speaks its serial protocol as Nordic's Power Profiler app
does (`NordicSemiconductor/pc-nrfconnect-ppk`, read on 2026-11-14), with no
Nordic package. The bench's kit is on COM5, USB serial number D527E1DA8DBA.
The interface note is `docs/ppk2/PPK2_Notes.md`.

**Hardware status, 2026-11-14** (CON-12). With nothing wired to the kit, as
the owner stated: the metadata, the calibration and a stream of 100 000 samples
a second with none lost; the mode and the voltage, each read back from the
kit's metadata after reopening it; a voltage above the bench's limit refused;
and the DUT power switched on and off in both modes. Not confirmed on
hardware: a current through a real load, the pulse figures on a real
device's current, and the logic inputs driven by a signal (PPK-OPEN-01 …
-03).

### 18.1 The kit and its settings

| ID | Requirement | Source | Verification | Release |
|---|---|---|---|---|
| PPK-FR-001 | The driver shall open a kit from the resource `ppk2://` (the only kit on the PC), `ppk2://<USB serial number>` (that kit, in any case), a serial port (`COM5`, `serial://COM5`) or `sim://` (the simulated kit, PPK-FR-010), found by its USB identity (vendor 0x1915, product 0xC00A). No kit, or two kits for `ppk2://`, shall be refused naming the kits seen. Because closing the port takes the kit off USB for under a second while it enumerates again, a kit or port not found shall be waited for up to 3 s before it is reported missing. Closing shall stop sampling and not raise. | STK-25 | Test | `v0.03.0000` |
| PPK-FR-002 | On opening, the driver shall stop any sampling left running and drop what it sent, then ask the kit once for its metadata, and take from it the hardware number, the mode, the regulator voltage and the calibration. The metadata shall be asked for only on opening, because the kit answers only the first request after its port opens. Metadata that does not end with `END` within 3 s shall be an error. Opening shall change nothing else on the kit: not its mode, its voltage or its DUT power. The identity shall be manufacturer `Nordic Semiconductor`, model `Power Profiler Kit II` and the hardware number. | STK-25 | Test | `v0.03.0000` |
| PPK-FR-003 | Each streamed sample, a 32-bit little-endian word, shall be read as Nordic's app reads it - the ADC reading in bits 0 to 13 (counts of 4), the current range in bits 14 to 16 (capped at range 4), a sample counter in bits 18 to 23 and the logic inputs in bits 24 to 31 - and turned into amps with the kit's calibration for that range: shunt `R`, gain slope `GS` and intercept `GI`, offset `O`, supply slope `S` and intercept `I` against the regulator voltage, and user gain `UG`. A calibration value the metadata does not give, or gives as zero or `-nan`, shall keep Nordic's default. A sample the counter says never arrived shall be counted as lost; the count is a lower bound, because the counter is six bits and a gap of 64 samples reads as none. A calibration value that is not a number shall keep the default. | STK-25 | Test | `v0.03.0000` |
| PPK-FR-004 | After the kit changes current range, the next three samples shall be smoothed as Nordic's app smooths them - a rolling average of weight 0.18, 0.06 in the top range, which holds its previous average for its first two samples - unless the spike filter is switched off. | STK-25 | Test | `v0.03.0000` |
| PPK-FR-005 | The driver shall select `source` or `ammeter` mode, switching the DUT power off first and leaving it off; set the regulator to a voltage from 0.8 V to 5.0 V in whole millivolts; and switch the DUT power on and off. A voltage above the bench's `voltage_limit` (0.8 V to 5.0 V, by default 5.0 V) shall be refused with nothing sent, and the DUT power shall not be switched on while the mode is not known, nor in source mode while the voltage is not known or is above the limit; switching it off shall never be refused. The kit cannot report its DUT power, so the driver shall report the state it last set, and none before. | STK-25 | Test | `v0.03.0000` |

### 18.2 Measuring

| ID | Requirement | Source | Verification | Release |
|---|---|---|---|---|
| PPK-FR-006 | A measurement shall record a stated duration, above 0 s and at most 120 s, of every sample: start the stream, read exactly the samples the duration holds, stop the stream and drop what follows. Its result shall give the current and logic inputs sample by sample, and the `samples`, `duration`, `average`, `peak`, `minimum` and `charge` (coulombs, the current summed over the samples times 10 µs), the mode and voltage, and the samples `lost`. | STK-25 | Test | `v0.03.0000` |
| PPK-FR-007 | A kit that sends nothing for 0.5 s while sampling, or that has not sent the duration's samples by the duration plus the timeout, shall be an error saying how many samples arrived, and the stream shall be stopped. | STK-25 | Test | `v0.03.0000` |
| PPK-FR-008 | A measurement asked for pulses shall find them where the current rises to a threshold or more, until it falls below a release level (the threshold when none is given), or where a logic input is high; not both. A pulse shall run from its rising edge to the falling edge after it, with its start, width, charge, average and peak. Only whole pulses shall count; one cut by the start or end of the measurement shall be counted as incomplete. The result shall give their count, widths and charges, the narrowest, widest and mean width, the total and mean charge, and the mean interval from one rising edge to the next. | STK-25 | Test | `v0.03.0000` |
| PPK-FR-009 | Each measurement shall be logged as a `ppk_measurement` record with its figures, and its average as a `reading` of current in amps; each change of mode, voltage or DUT power shall be logged as a `ppk_mode`, `ppk_voltage` or `ppk_power` record. | STK-23, STK-25 | Test | `v0.03.0000` |

### 18.3 Simulation, bench use and command line

| ID | Requirement | Source | Verification | Release |
|---|---|---|---|---|
| PPK-FR-010 | With `sim://`, a simulated kit shall answer the same commands and stream samples on a virtual clock, 100 000 per second of it, encoded with Nordic's default calibration and the most sensitive range that holds the current. While its DUT power is on, the device it powers shall draw 20 µA with a 5 mA pulse of 5 ms every 100 ms and D0 high during each pulse; while it is off, nothing. It shall be able to leave samples out of the stream, the counter running on. | STK-08, STK-25 | Test | `v0.03.0000` |
| PPK-FR-011 | `benchtools ppk2` (also `ppk`) shall list the kits on the PC (`list`), identify a kit and show its settings and metadata (`info`), measure (`measure`: duration, threshold and release or a logic input, every pulse listed, every sample to a CSV of seconds, amps and logic) and set the mode, the voltage and the DUT power (`mode`, `voltage`, `power`), against `sim://` unless a resource is given, with a voltage limit and the spike filter as options. It shall print its result as JSON and optionally write it to a file. `voltage` and `power on` shall need `--voltage-limit`, because the command line reads no bench file; without it they shall exit 2 having opened nothing. The exit status shall be 0 on success, 1 when the kit cannot be opened or a setting or measurement fails, and 2 for a missing voltage limit. | STK-25 | Test | `v0.03.0000` |
| PPK-FR-012 | The driver shall be registered as the bench driver `ppk2`, with the default event-log name `PPK`, and shall take from a bench the options `timeout`, `voltage_limit` and `spike_filter`. Its public methods shall be specification steps whose results a `measure` path reads (`average`, `charge`, `pulses.count`, `pulses.mean_width`). | STK-08, STK-25 | Test | `v0.03.0000` |

### 18.4 PPK non-functional

| ID | Requirement | Verification | Release |
|---|---|---|---|
| PPK-NFR-001 | The driver shall need no Nordic package and add no mandatory third-party dependency: it shall speak the kit's serial protocol itself, through the optional `serial` extra, and import and run its simulator on a bare install. | Inspection, Test | `v0.03.0000` |

---

## 18A. SHAKER — the shaker

A shaker for vibration tests (#246, the Embedded Test Bench part of Jira
TX-1082): a small electrodynamic exciter driven from one channel of the PICO2
Test Board's frequency generator (§15.5a; channel 2 on the bench PC). The bench
has no exciter driver of its own make and no amplifier under its control: the
generator's `amp` setting is the only control.

The exciter holds one sensor (the owner, 2026-12-09), so the shaker has two
modes. In the **calibration** mode a reference accelerometer is mounted and the
velocity is measured against the setting and saved as a calibration. In the
**use** mode the device under test is mounted in its place, there is no
reference, and the setting for a velocity comes from the calibration, open
loop. The reference comes from a device plugin (CORE-FR-066); the Kepler
plugin provides a Kepler sensor read with its screen routine. The interface
note is `docs/shaker/Shaker_Notes.md`.

**Hardware status, 2026-12-09:** CON-13, and
`docs/aspice/qualification/2026-12-09/246_shaker/`.

### 18A.1 The instrument, its limits and its safety

| ID | Requirement | Source | Verification | Release |
|---|---|---|---|---|
| SHAKER-FR-001 | The driver shall open the generator from the resource - the PICO2 Test Board's port (`COM14`, `serial://COM14`) or `sim://` - and drive one of its channels, 2 unless the bench names another, in the mode the bench names (`calibration` or `use`; `calibration` when a reference is named or on `sim://`, `use` otherwise), and shall identify as manufacturer `Embedded Test Bench`, model `Shaker`, with the board's firmware and serial number, the mode, and a description of the reference or the check. A bench option the shaker does not have shall be refused. Closing shall close the reference or the check and the generator, and not raise. | STK-26 | Test | `v0.05.0000` |
| SHAKER-FR-002 | The bench file shall bound the shaker with `amp_max_pct` (above 0 % and at most 100 % of the generator's full scale; 50 % when not given) and `freq_range_hz` (`[low, high]` within the generator's 10 Hz to 12 kHz; 10 Hz to 200 Hz when not given). A frequency or amplitude outside them shall be refused with nothing sent to the generator, and limits that are not numbers or do not make sense shall be refused when the shaker is opened. | STK-26 | Test | `v0.05.0000` |
| SHAKER-FR-003 | Switching the shaker on shall write the channel's waveform (`sine`), frequency, amplitude and a number of cycles, and start it; a channel already running shall be stopped first. The frequency and the amplitude shall each be settable alone, taking effect at once while the shaker is on, and the shaker shall report its state: on or off, the frequency and the amplitude last set. | STK-26 | Test | `v0.05.0000` |
| SHAKER-FR-004 | The shaker shall stop the channel when it is opened, when it is closed, and on any error while it drives, measures, regulates or calibrates, before the error is raised. Because the generator does not stop when its host goes away, every start shall be a finite run of `ceil(frequency × on_limit_s)` cycles, `on_limit_s` from the bench (1 s to 3600 s; 600 s when not given), so that a lost host leaves the exciter running for that long at most. | STK-26 | Test | `v0.05.0000` |
| SHAKER-FR-005 | A specification that drives the shaker on real hardware shall carry a safety `warning` (RUN-FR-056), as the example specification `specs/shaker.yaml` does. | STK-26 | Test, Inspection | `v0.05.0000` |

### 18A.2 Measuring, calibrating and the open loop

| ID | Requirement | Source | Verification | Release |
|---|---|---|---|---|
| SHAKER-FR-006 | A measurement shall record the reference (in the use mode, the check, SHAKER-FR-007; with neither it shall be refused) at the drive frequency and report: the tone - a sine fitted by least squares at 21 frequencies within ±0.5 % of the drive frequency, the strongest refined by a parabola, after the capture's mean is removed - as its frequency, peak acceleration in g and velocity RMS in mm/s (`A × 9.80665 / (2π f) / √2`); the velocity RMS of the band from 2 Hz to half the sample rate, from a Hann-windowed spectrum with each bin divided by `2π f` and its energy summed; the acceleration RMS; the sample rate and count; the setting; and what the reference reported besides. It shall be logged as a `shaker_measurement` record and its regulated velocity as a `reading` in mm/s. | STK-26 | Test | `v0.05.0000` |
| SHAKER-FR-007 | In the use mode the shaker shall have no reference, and a reference named for it shall be refused. Setting a velocity shall take the `amp` setting for a target velocity RMS at a frequency from the calibration (SHAKER-FR-009), open loop, as SHAKER-FR-013 expects it, at any frequency within the bench's `freq_range_hz` (the owner's decision, 2026-12-09): at a calibrated frequency (within 0.1 %) from its fit, between two calibrated frequencies interpolated, and beyond them extrapolated; and for a velocity beyond those measured there, extrapolated. Only a frequency outside the bench's limits, or a velocity the bench's `amp_max_pct` cannot reach or that needs less than the least setting, shall be refused, with nothing sent. A warning, in the result and logged at WARNING, shall be given when the expected deviation is above `max_uncertainty_pct` (10 % when not given), giving the frequency's pass-to-pass scatter, within 2 Hz of a multiple of `mains_hz` (50 when not given; 0 for none), and for an extrapolated frequency or velocity. The use mode shall need `shaker_id`. It shall be refused with no calibration, and with one that is not valid: of another format version, made on another generator channel, board (serial) or exciter (`shaker_id`), naming no exciter, of the other measure, with no readable date, dated in the future or older than `calibration_max_age_days` (90 when not given; 0 for no limit), or with a frequency of fewer than two settings. The shaker shall be left on. The result shall give the setting, its expected deviation (the expanded uncertainty, about 95 %, and its coverage factor), how the response was found (calibrated, interpolated or extrapolated, and from which frequencies) and the notes, the tone frequency's measured deviation where the calibration has it, what the calibration was made against and whether that reference is traceable to a national standard (a calibration against a product sensor shall be described as calibrated against that sensor, not as calibrated), and the calibration used: its file, SHA-256 of its bytes, date, age, reference, exciter, mounted mass and mounting; and a warning when the mounted mass (`mounted_mass_g`) or the calibration's is not known, when they differ by more than `mass_tolerance_pct` (20 % when not given), or when the board's serial is missing on either side. The calibration's state (valid, why not, file, hash, date, age, what it was made against, mounting, frequencies, and at each the range, the velocity at `amp_max_pct`, the expected deviation and whether it is within `max_uncertainty_pct`) shall be reportable. If the device under test reports acceleration and a plugin provides it, the bench may name it as `check`; asked to verify, with nothing to read it shall be refused before anything is sent, and otherwise the setting shall read the check (in the calibration mode, the reference) after the settling time and report the velocity read, its error and whether it is within the uncertainty, without changing the setting. It shall be logged as a `shaker_setting` record. | STK-26 | Test | `v0.05.0000` |
| SHAKER-FR-008 | In the calibration mode only, as an aid to calibrating, the closed loop shall drive the reference to a target velocity RMS at a frequency: start from the calibration's setting for it or, with none, a quarter of the amplitude limit; measure after a settling time (`settle_s`, 2 s when not given); and correct by the secant through the last two measurements, or in proportion after the first, each step at most doubling or halving the setting, never below 0.5 % or above the limit. It shall stop when a measurement is within the tolerance (`tolerance_pct`, above 0 % and at most 50 %, 5 % when not given), leaving the shaker on; when a measurement at the limit is still below the target; or after `max_iterations` measurements (1 to 20, 8 when not given), switching the shaker off when not reached. Its result shall say whether it reached the target, the last velocity, its error, the setting, each step, where it started from and, when not reached, why, logged as a `shaker_regulation` record. Holding shall measure again and again at the present setting for a stated time, at least twice, and report the count, the lowest, highest and mean velocity, the worst error from the target and whether every measurement was within the tolerance; it shall be refused while the shaker is off or there is no target, and logged as a `shaker_hold` record. In the use mode the loop and holding shall be refused, naming the calibration mode. | STK-26 | Test | `v0.05.0000` |
| SHAKER-FR-009 | In the calibration mode a calibration shall need `shaker_id`, shall warn of and note each frequency within 2 Hz of a multiple of `mains_hz` (and measure it), and shall measure the velocity at each of a list of frequencies and amplitudes, the whole grid `repeats` times (1 to 10, 2 when not given), every setting checked against the limits before the shaker starts, the shaker switched off after each frequency and at the end, and be saved as a JSON file (`etb-shaker-calibration`, version 2): its date (UTC), the measure, the passes, the generator's model, firmware, serial and channel, the exciter (`shaker_id`), the reference's description, including whether it is traceable (`false` unless the reference says it is), the mounted mass (`mounted_mass_g`, or the reference's `mass_g`), the reference's uncertainty (`reference_uncertainty_pct`, or the reference's `uncertainty_pct`) when known, how the reference is mounted (`mounting`) when given, each point's frequency, setting, pass, velocity, peak acceleration, band velocity and the tone's fitted frequency, and each frequency's fit; a file without the mounting or the tone frequencies shall still load. The fit shall be the mean velocity at each setting, made non-decreasing in the setting; its combined standard uncertainty the root sum of squares of the repeatability (the relative standard deviation between passes, pooled over the settings with `sum(n - 1)` degrees of freedom, times `sqrt(1 + 1/n)`), the interpolation error (the largest relative error of an inner setting predicted linearly from the settings either side, leaving out settings below 0.2 mm/s) and the reference's uncertainty when known; expanded for about 95 % coverage by Student's t for the Welch-Satterthwaite effective degrees of freedom, each fit recording its degrees of freedom and coverage factor, with notes saying what it leaves out. A file of another version shall be refused, asking for a new calibration. The bench option `calibration` shall name the file the use mode sets from and a calibration is saved to when given no other; a file not there yet shall not be an error when the shaker is opened, a file that is not a calibration shall. For the closed loop's start the setting shall be read piecewise linearly from zero, in proportion beyond the last point, and between two calibrated frequencies on a logarithmic frequency scale. | STK-26 | Test | `v0.05.0000` |

### 18A.3 Simulation, bench use and command line

| ID | Requirement | Source | Verification | Release |
|---|---|---|---|---|
| SHAKER-FR-010 | With `sim://`, the generator shall be the simulated PICO2 Test Board, and the reference a simulated accelerometer that reads, from that board, what the channel is generating, and returns an exciter's acceleration: the board's measured `amp` bend, a resonance near 20 Hz (Q 3) that falls by up to 8 % as the drive rises, so the gain at one frequency depends on the amplitude, a second harmonic of 3 %, white noise of 4 mg RMS, the quantisation of a ±16 g 16-bit accelerometer and a clock 50 ppm fast; nothing when the channel is not running a sine. | STK-08, STK-26 | Test | `v0.05.0000` |
| SHAKER-FR-011 | `benchtools shaker` shall identify the shaker (`info`), switch it on and leave it running until `off` or its on-limit (`on`, `off`), measure at a setting (`measure`), report the calibration's state (`status`), set a velocity from the calibration and optionally verify it and leave it on for a time (`set`), give the expected setting and deviation without moving anything (`expect`, SHAKER-FR-013), regulate to a velocity and optionally hold (`regulate`), and calibrate and save (`calibrate`), against `sim://` unless a resource is given, with the mode, the channel, the limits, a calibration file and its age limit, the exciter's identity, the mounted mass, the mounting, the warning thresholds (`--max-uncertainty`, `--mains`), the measure, plugins to load and the reference's or the check's options as options. Every command but `on` shall stop the shaker before it exits. It shall print its result as JSON and optionally write it to a file. The exit status shall be 0 on success, 1 when the shaker cannot be opened or a command fails, and 2 for a malformed reference or check option. | STK-26 | Test | `v0.05.0000` |
| SHAKER-FR-012 | The driver shall be registered as the bench driver `shaker`, with the default event-log name `SHAKER`, and shall take from a bench the options of SHAKER-FR-001 to -009, `reference` (calibration mode) and `check` (use mode): each a mapping naming the `plugin` that provides the accelerometer and that plugin's own options. The plugin's hook `reference_accelerometer` shall be called with those options and return a reference meeting the reference accelerometer interface, version 1 - an object with `interface_version` `"1"`, an `axis`, `capture(frequency_hz)` returning acceleration samples in g with their sample rate, axis and range, `describe()` and `close()`, and optionally `restore_settings()` - found by the plugin's name; a reference missing a member, or of another interface version, shall be refused naming what is wrong, and closed; a plugin not loaded, or without the hook, shall be refused naming what is loaded. Its public methods shall be specification steps whose results a `measure` path reads (`valid`, `amplitude_pct`, `uncertainty_pct`, `within_uncertainty`, `measured_mm_s`, `reached`, `velocity_mm_s`, `held`, `worst_error_pct`). The Kepler plugin shall provide a reference that reads a Kepler sensor over a Nordic dongle with `ROUTINE SCREEN START`, `ROUTINE SCREEN RESULTS`, `RD LIVEDATA-SAMP-SCALE`, `RD LIVEDATA-<axis>` and `RD SCREEN-VEL-RMS`, sends only `RD` and `ROUTINE SCREEN` requests, and can record once more with the screen settings it found. | STK-08, STK-26 | Test | `v0.05.0000` |
| SHAKER-FR-013 | Asked for a frequency within the bench's limits and, optionally, a target velocity RMS, the shaker shall say, from a valid calibration and without sending anything, the `amp` setting for the velocity (without one, the velocity at each setting up to `amp_max_pct`) and its **expected deviation**: the expanded uncertainty of the velocity, about 95 %, with its coverage factor and degrees of freedom; and its basis - calibrated, interpolated or extrapolated, from which calibrated frequencies - and the calibration (file, SHA-256, date, what it was made against and whether that is traceable). Between two calibrated frequencies the velocity at each setting shall be interpolated log-log in frequency, from the nearest calibrated frequency either side whose own expanded uncertainty is at most `max_uncertainty_pct`, or that is within 2 Hz of the frequency asked (its own band), passing over others and naming them; beyond them the nearest frequency's fit shall be used, with a warning. The expected deviation shall combine in quadrature the fit's combined standard uncertainty (the larger of two), an across-frequency term measured on the calibration by predicting each inner calibrated frequency from its nearest neighbours whose own expanded uncertainty is at most `max_uncertainty_pct` (the larger such error of the two frequencies either side; with no inner frequency, the largest difference between the two fits; beyond the span, the difference from the next frequency scaled by the log-frequency distance, at least once), and, for a velocity beyond those measured, the difference between a proportional and a slope extrapolation; Type B terms at infinite degrees of freedom, Welch-Satterthwaite and Student's t as SHAKER-FR-009. Without a velocity, each setting beyond those measured shall carry its own velocity-extrapolation term and deviation. The expected deviation shall be stated as the deviation within one mounting of the reference, excluding the reproducibility between calibrations (remount, mounting, day to day), and every result shall carry that note (the owner, 2026-12-09). Where the calibration records the tone's fitted frequency, the tone frequency's mean, spread and largest deviation from the frequency set shall be given, stated as measured by the reference's own clock; otherwise it shall say it is not measured. The warnings and refusals shall be those of SHAKER-FR-007. It shall be a driver method (`expect`), a specification step and a command, and be logged as a `shaker_expectation` record. | STK-26 | Test | `v0.05.0000` |

### 18A.4 SHAKER non-functional

| ID | Requirement | Verification | Release |
|---|---|---|---|
| SHAKER-NFR-001 | The shaker shall add no mandatory third-party dependency and no device-specific code under `benchtools/`: it shall run its simulator on a bare install, and reach a device's reference only through a plugin. | Inspection, Test | `v0.05.0000` |

---

## 19. RUN — bench test runner

### 19.1 Bench configuration

| ID | Requirement | Source | Verification | Release |
|---|---|---|---|---|
| RUN-FR-001 | The bench configuration shall be separate from the test specification, so the same suite runs on a different rig by pointing at a different configuration. | STK-08 | Test | `v0.01.0000` |
| RUN-FR-002 | A bench shall name each instrument by alias, driver and resource, and shall be loadable from JSON or YAML. | STK-08 | Test | `v0.01.0000` |
| RUN-FR-003 | Instrument drivers shall be selected by registered name, so a specification cannot name arbitrary code. | STK-08 | Test | `v0.01.0000` |
| RUN-FR-004 | Instruments shall connect on first use, and whatever was opened shall be closed on exit, including after a failure. | STK-08 | Test | `v0.01.0000` |
| RUN-FR-005 | The runner shall support replacing every instrument with its simulator, so a specification can be exercised without hardware. | STK-08 | Test | `v0.01.0000` |
| RUN-FR-006 | A run shall be recorded as simulated whenever no instrument on the bench is real hardware, so simulated results cannot be mistaken for measurements. | STK-08 | Test | `v0.01.0000` |
| RUN-FR-007 | A bench option that a driver declares as an input file, given as a relative path, shall be looked for in the bench file's directory, then the working directory, then the EmbeddedTestBench checkout, and the first that exists used. One found in none shall be passed to the driver unchanged and the locations searched logged, since a simulator may not read it. The runner is normally started in the repository of the firmware under test, not in this one (#116). | STK-08 | Test | `v0.01.0000` |
| RUN-FR-008 | A specification shall be able to allocate an event-log name to each instrument it uses, and a bench to attach one to each actual instrument. The specification's name shall win, the bench's apply where the specification gives none, and the driver's default where neither does. An invalid name, or two instruments given one name in a specification or a bench, shall be refused at load; two instruments a run uses that would share a name, defaults included, shall be refused before any instrument connects. Each instrument's name shall appear in the run record and the report (#126). | STK-08, STK-19 | Test | `v0.01.0000` |

### 19.2 Test specification

| ID | Requirement | Source | Verification | Release |
|---|---|---|---|---|
| RUN-FR-010 | A test specification shall be data, not code, and shall be loadable from JSON (requiring no third-party package) or YAML. | STK-08 | Test | `v0.01.0000` |
| RUN-FR-011 | A specification shall declare a suite name, optional setup and teardown steps, and one or more named tests, each with steps. | STK-08 | Test | `v0.01.0000` |
| RUN-FR-012 | Each test shall be able to name the requirement it verifies. | STK-08 | Test | `v0.01.0000` |
| RUN-FR-013 | A step shall name an instrument method and its arguments, and shall be able to address values inside the returned result by path. | STK-08 | Test | `v0.01.0000` |
| RUN-FR-014 | A malformed specification shall be rejected with a message identifying what to fix. | STK-08 | Test | `v0.01.0000` |
| RUN-FR-015 | A test shall be markable as skipped, with a reason. | STK-08 | Test | `v0.01.0000` |
| RUN-FR-016 | A step shall be able to save its result under a name, and any later step shall be able to use that saved value - or a value addressed inside it - as an argument or as a limit, optionally rendered through a format template. A reference to a name nothing has saved shall be refused, naming what has been saved. Without this a chained test would have to write down what an earlier step established, which makes the test assert its own input. | STK-08, STK-16 | Test | `v0.01.0000` |
| RUN-FR-017 | A step argument that the driver declares as an input file, given as a relative path, shall be looked for in the specification's directory, then the working directory, then the EmbeddedTestBench checkout, and the first that exists used. One found in none shall be an execution error naming the argument and every location searched. An output path shall be written relative to the working directory, as before. A specification shall mean the same thing wherever the runner is started from (#116). | STK-08 | Test | `v0.01.0000` |

### 19.3 Limits

| ID | Requirement | Source | Verification | Release |
|---|---|---|---|---|
| RUN-FR-020 | A limit shall support a lower bound, an upper bound, or both. | STK-08 | Test | `v0.01.0000` |
| RUN-FR-021 | A limit shall support a nominal value with an absolute or percentage tolerance. | STK-08 | Test | `v0.01.0000` |
| RUN-FR-022 | A measured value shall be scalable before the limit is checked, so a limit can be stated in convenient units. | STK-08 | Test | `v0.01.0000` |
| RUN-FR-023 | A limit shall render as human-readable text for the report, and a failure shall state by how much the value missed. | STK-08 | Test | `v0.01.0000` |
| RUN-FR-025 | A measurement shall be reportable through a format template, so a value whose meaning is not decimal - an identifier, an address, a mask - reads in the record as it reads on the part. The template shall not affect the check, which remains against the number; the number shall be retained in the result record; and the limit's own bounds shall be rendered the same way, since a hexadecimal value beside decimal bounds is less legible than either alone. A template that cannot be applied shall be an error, not a silent fall back to the number. | STK-08, STK-16 | Test | `v0.01.0000` |
| RUN-FR-024 | A limit shall support exact comparison against text - a version, a device name - reported as the text itself rather than as a number. Matching shall be exact on the stripped value unless the limit asks otherwise (RUN-FR-067, RUN-FR-068): a looser rule would pass 1.4.20 for 1.4.2, which is the failure such a limit exists to catch. | STK-08, STK-16 | Test | `v0.01.0000` |

### 19.4 Execution

| ID | Requirement | Source | Verification | Release |
|---|---|---|---|---|
| RUN-FR-030 | The runner shall execute each specification's setup, tests and teardown, and shall record per-measurement, per-step, per-test and per-run outcomes. | STK-08 | Test | `v0.01.0000` |
| RUN-FR-031 | A measurement outside its limit shall be reported as a **failure**; a step that could not be executed shall be reported as an **error**. These shall be distinguished throughout. | STK-08 | Test | `v0.01.0000` |
| RUN-FR-032 | A setup failure shall abort the suite, because no measurement taken afterwards would be meaningful. Teardown shall run regardless of outcome. | STK-08 | Test | `v0.01.0000` |
| RUN-FR-033 | A test failure shall not stop later tests. Stopping after an error shall be selectable. | STK-08 | Test | `v0.01.0000` |
| RUN-FR-034 | A specification shall not be able to invoke private driver methods. | STK-08 | Test | `v0.01.0000` |
| RUN-FR-035 | The runner shall verify the bench provides every instrument the specification uses before executing anything. | STK-08 | Test | `v0.01.0000` |
| RUN-FR-036 | A step shall be able to name a driver property as well as a method. A property shall be read when the step executes and shall take no arguments. | STK-08 | Test | `v0.01.0000` |
| RUN-FR-037 | The run record and every report shall identify each instrument the run used - driver, model, serial number, resource and, where the instrument reports one, the firmware build - recorded after the run rather than before. An instrument that would not identify shall be recorded as such rather than omitted. | STK-08, STK-16, STK-17 | Test | `v0.01.0000` |

### 19.5 Reporting

| ID | Requirement | Source | Verification | Release |
|---|---|---|---|---|
| RUN-FR-040 | The runner shall report the worst outcome per requirement, as the trace from requirement to result. | STK-08 | Test | `v0.01.0000` |
| RUN-FR-041 | The runner shall write a lossless JSON result record. | STK-08 | Test | `v0.01.0000` |
| RUN-FR-042 | The runner shall write a markdown report leading with the verdict, then requirements, then problems, then all measurements. | STK-08 | Test | `v0.01.0000` |
| RUN-FR-043 | The runner shall write a JUnit XML report in which a limit failure and an execution error are distinct elements. | STK-08 | Test | `v0.01.0000` |
| RUN-FR-050 | The runner shall provide a command-line interface accepting one or more specifications, a bench configuration or ``--simulate``, and report destinations. | STK-08 | Test | `v0.01.0000` |
| RUN-FR-051 | The command line shall exit 0 when everything passed, 1 on a failure or error, and 2 on a usage or specification error. | STK-08 | Test | `v0.01.0000` |
| RUN-FR-052 | Running several specifications shall write per-specification reports without overwriting each other. | STK-08 | Test | `v0.01.0000` |
| RUN-FR-053 | A single top-level command shall dispatch to each tool's own command line. | STK-07, STK-08 | Test | `v0.01.0000` |
| RUN-FR-054 | A specification shall be able to carry a safety warning, and the runner shall print it before the bench is opened and before any setup step runs. A hazard disclosed in the report has been disclosed after the event. | STK-08, STK-17 | Test | `v0.01.0000` |
| RUN-FR-055 | The warning shall be written to the error stream, so that a run whose output is redirected still puts it in front of the operator. | STK-08 | Test | `v0.01.0000` |
| RUN-FR-056 | On a bench that is not simulated, a warned specification shall not start until the operator acknowledges the warning, either by an explicit option or by answering a prompt at a terminal. Confirmation shall be exact: nothing but the full word shall count. A warning a script can step over by not reading it is not a control, and what it protects cannot be recovered afterwards. | STK-08, STK-17 | Test | `v0.01.0000` |
| RUN-FR-057 | A simulated run shall not be gated, because nothing is energised and an unattended run has nobody to ask. Refusal to start shall be reported with its own exit status, distinct from a test failure. | STK-08 | Test | `v0.01.0000` |
| RUN-FR-058 | A specification shall be able to name values once, in a `parameters` block at its top, and use them anywhere below - an argument, a bound, a tolerance, or rendered into text. An undefined name shall be refused, and the values a run used shall appear in its record and report. | STK-08 | Test | `v0.01.0000` |
| RUN-FR-059 | A run shall be able to execute a chosen subset of a specification's test cases, named on the command line. A test case not chosen shall be recorded as skipped with the rationale "not selected", setup and teardown shall still run, the selection shall appear in the run record and every report, and a name matching no test case shall be refused before the bench is opened. (ASPICE 4.0: verification measure selection set, 08-58; verification measure not executed with a rationale, 13-25.) | STK-08 | Test | `v0.01.0000` |
| RUN-FR-060 | The runner shall write structured records to the event log: `run_start` carrying the whole plan (setup, every test case with its steps and whether it is selected, teardown), `case_start` and `case_end`, `step_start` and `step_end` (phase, test case and step index, action, resolved arguments, result, saved value, status, error, measurements, duration), and `run_end` carrying the verdict and totals, so that the tree of a run and every result can be rebuilt from the log alone, including by a reader that starts part-way through. | STK-19 | Test | `v0.01.0000` |
| RUN-FR-061 | `benchtools run --control PORT` shall serve a control channel - one JSON request per line, one JSON reply per line - on 127.0.0.1 only, never on another address, because a run drives the bench's supply. Port 0 shall pick a free port, and the port used shall be printed and written to the event log. Without the option no port shall be opened. | STK-08, STK-19 | Test | `v0.01.0000` |
| RUN-FR-062 | Control requests shall take effect between steps only, never during one. `pause` shall hold the run before its next step until `resume`, `abort` or a restart; `status` shall report whether the run is running, paused or idle, and its phase, test case and step. | STK-08, STK-19 | Test | `v0.01.0000` |
| RUN-FR-063 | `abort` shall stop the run after the current step. Teardown shall still run. The interrupted test case shall be recorded as an error, "aborted by operator", with the steps it ran, and every test case after it as not executed with the same rationale (one not selected stays "not selected"). An abort during setup shall be recorded as the setup error. | STK-08, STK-19 | Test | `v0.01.0000` |
| RUN-FR-064 | `restart_test` shall run the current test case again from its first step, and `restart_from` from a given test case and step, continuing in order from there. Values saved earlier in the run shall be kept; a restart shall be refused, naming the value, if a step from the target on needs a value no step has saved and none from the target on will save. Instrument state shall not be reset. Records of what runs again shall be replaced; steps before the target step keep their earlier records; test cases jumped over going forward shall be recorded as not executed, "skipped by operator". A target that does not exist, is not selected or is marked skip shall be refused. | STK-08, STK-19 | Test | `v0.01.0000` |
| RUN-FR-065 | Teardown shall not be interruptible: abort and restart during it, and any request during setup but pause, resume and abort, shall be refused with the reason. Every request, accepted or refused, and every action the runner takes on one, shall be written to the event log, so the evidence shows the operator's intervention. | STK-08, STK-19 | Test | `v0.01.0000` |
| RUN-FR-066 | The control channel shall take `read_setup`: at the next step every open instrument that can read its setup shall, without interrupting the run - the step runs as it would have, and a reader's failure is logged, never a step's error. It shall be refused in teardown and with no run. | STK-23 | Test | `v0.01.0000` |
| RUN-FR-067 | A text limit shall also take `one_of`, a list of texts and numbers any of which passes - a number in it compared with a plainly written number only, and a true, false, null or list item refused at load - and `ignore_case`, which makes `equals`, `one_of` and `matches` compare without regard to case, also when `equals` is taken from an earlier step. Exact, case-sensitive comparison shall stay the default. A bound written as a number that is not finite shall be a load error. | STK-08 | Test | `v0.03.0000` |
| RUN-FR-068 | A text limit shall take `matches`, a regular expression the whole stripped value must match, only with a `reason` saying why the exact text cannot be stated; the report shall show the expression and the reason. A malformed expression or a missing reason shall be a load error. | STK-08 | Test | `v0.03.0000` |
| RUN-FR-069 | A limit's `min` and `max`, and the items of `one_of`, shall each be able to take a value an earlier step saved (`{from: name}`), beside bounds stated in the specification; the limit is built when that step has run, and a saved bound that is not a finite number shall be an error naming it. A malformed limit shall still be a load error. | STK-08 | Test | `v0.03.0000` |
| RUN-FR-070 | A built-in `compute` step shall make one number from two - `difference`, `absolute_difference`, `sum`, `product`, `ratio` - usually values earlier steps saved, for its own limits and for later steps. An unknown operation or a value that is not a finite number shall be a specification error, and a ratio to zero or a result that is not finite a measurement error. | STK-08 | Test | `v0.03.0000` |
| RUN-FR-071 | A specification and a bench file shall each be able to state the `benchtools` versions they accept, as `requires: {benchtools: "<requirement>"}`: one or more clauses separated by commas, each `==`, `>=` or `<` and a version written `0.05.0000` or `v0.05.0000`, compared part by part as numbers. Any other operator (`<=`, `>`, `!=`) shall be refused as a malformed clause. A run whose installed `benchtools` does not satisfy every clause shall be refused when the file is loaded, before any instrument is opened and before anything else in the file is parsed, with a configuration error naming the file, the requirement and the installed version. A malformed requirement, or a key in `requires` other than `benchtools`, shall be a specification or bench error. No third-party package shall be needed to compare versions. The installed version is the last release's in a development checkout, so `requires` can name only released versions; the documentation shall say so. | STK-08 | Test | `v0.05.0000` |
| RUN-FR-072 | Every run's record, its `run_start` event, its Markdown report and its JUnit properties shall name the `benchtools` version that made the run and, when the package is a git checkout, the commit it is at and whether it had uncommitted changes, found as a plugin's are (CORE-FR-070) and describing the `benchtools` package folder rather than the whole checkout, or that it is not a checkout; and the `requires` the specification and the bench file stated. The viewer's HTML report shall name them from the run's `run_start`, or say they were not recorded. A reader of a record written before they were recorded shall be unaffected. | STK-08 | Test | `v0.05.0000` |

---

### 19.6 VIEW — test run viewer

A browser page onto a bench run (#130, #137), served by `benchtools view`. It is a client of the runner: it reads the event log (RUN-FR-060) and drives the control channel (RUN-FR-061 … -065).

| ID | Requirement | Source | Verification | Release |
|---|---|---|---|---|
| VIEW-FR-001 | `benchtools view` shall serve a page and a JSON API on 127.0.0.1 only, built on the standard library with no new dependency. The page shall be plain HTML, JavaScript and CSS served by the viewer, loading nothing from another site, so it works on a bench PC with no internet connection. | STK-23 | Test | `v0.01.0000` |
| VIEW-FR-002 | A request that changes anything - start, attach, control - shall carry the header `X-Benchtools: 1`, and every request's `Host` shall name this machine (`127.0.0.1`, `localhost`, `::1`); anything else shall be refused. A page from another site open in the same browser shall not be able to start, steer or abort a run. | STK-23 | Test | `v0.01.0000` |
| VIEW-FR-003 | The viewer shall follow a run's event log and rebuild the run from its structured records alone (RUN-FR-060): the same picture whether the viewer started the run, attached part-way through, or opened the log after it finished. A log holding several runs shall show the latest. | STK-23 | Test | `v0.01.0000` |
| VIEW-FR-004 | The Run page shall show the test specification, then setup, each test case and teardown, each with its steps; each step in words ("PSU set voltage: channel 2, volts 3.3", or the specification's own description), with its live status, duration, result or saved value, measurements against their limits, and error. Test cases not selected shall be shown as such, and the verdict when the run ends. | STK-23 | Test | `v0.01.0000` |
| VIEW-FR-005 | Changes shall reach the page as they happen, as Server-Sent Events: the event-log records and the run's state. A page that connects later shall be sent what it missed, and no record shall be lost between two reads. | STK-23 | Test | `v0.01.0000` |
| VIEW-FR-006 | The Run page shall offer pause, resume, abort (asking for confirmation, and saying that teardown still runs), restart of the current test case, and restart from any step, passed to the runner's control channel (RUN-FR-061 … -065). A button that does not apply shall be disabled, a refusal shall be shown with its reason, and a run without a control channel shall say so. | STK-23 | Test | `v0.01.0000` |
| VIEW-FR-007 | The viewer shall start a run: a test specification chosen from the directories it was given, a bench from its bench directories or a simulated bench, and the test cases ticked (RUN-FR-059). It shall run `benchtools run` as a separate process with an event log, a control channel, and JSON and markdown reports written to its runs directory, and follow it. Anything not offered shall be refused, and only one run started from the viewer shall be in progress at a time. | STK-23 | Test | `v0.01.0000` |
| VIEW-FR-008 | A test specification carrying a safety warning shall show it before a run is started; on a bench that is not simulated the run shall be refused unless the operator acknowledges it on the page, which is then passed as `--acknowledge` (RUN-FR-056). | STK-23 | Test | `v0.01.0000` |
| VIEW-FR-009 | The viewer shall attach to a run given its event log, taking the control port from the log (`control_listening`) unless one is given. An Event log page shall list every record - time, source, text - with each source shown or hidden by a checkbox. | STK-23 | Test | `v0.01.0000` |
| VIEW-FR-010 | An Instruments page shall show each instrument's traffic, per event-log source: each command paired with the replies that followed it and the milliseconds to the first, lines an instrument sends unasked (a BLE scan report, the probe stopping, an RTT line) as events that do not end the command whose reply is still to come, a reply with no command before it as unasked, and the driver's other lines as notes. | STK-23 | Test | `v0.01.0000` |
| VIEW-FR-011 | The Instruments page shall show the GPD-3303D's front panel - identity, each channel's readings, set voltage, current limit and CV or CC, the output and tracking - and the J-Link's state - probe, target, firmware, core running or halted and where, last flash and verify, breakpoints, RTT - rebuilt from their traffic; a value the log has not given shall show as a dash. | STK-23 | Test | `v0.01.0000` |
| VIEW-FR-012 | Selecting a step on the Run page shall show every instrument's traffic sent between that step's start and end, in time order, naming each instrument. | STK-23 | Test | `v0.01.0000` |
| VIEW-FR-013 | An RF page shall list the Kepler frames received - time, sensor, frame type, length, RSSI and what the frame says - decoding with the Kepler decoder any frame the driver did not, and stating why a frame could not be decoded or was rejected by the radio. Selecting a frame shall show its payload and whole decode. | STK-23 | Test | `v0.01.0000` |
| VIEW-FR-014 | The RF page shall show, per sensor, the frames heard, when last heard, the RSSI and the latest frame of each type, and shall be filterable to one sensor or all. | STK-23 | Test | `v0.01.0000` |
| VIEW-FR-015 | A BLE page shall show the devices the dongle has heard - address, name, advertising reports counted, mean advertising interval from the dongle's own clock, latest and mean RSSI, when last heard - the dongle's other events (scan, sensor, connection), and its commands paired with their replies. | STK-23 | Test | `v0.01.0000` |
| VIEW-FR-016 | A Graphs page shall plot every instrument's readings (CORE-FR-065) against time - supply current and voltage per channel, the thermometer's temperature, the multimeter's readings - one chart per unit, so no chart has two y-axes, each instrument, quantity and channel a series of its own. | STK-23 | Test | `v0.01.0000` |
| VIEW-FR-017 | For a chosen BLE device - by default the one heard most - the Graphs page shall plot, on the dongle's own clock, the interval between consecutive adverts, each interval's difference from the expected period the operator gives or else the median interval, and each advert's RSSI. | STK-23 | Test | `v0.01.0000` |
| VIEW-FR-018 | The charts of readings shall mark when each step started, naming it, so a change can be tied to the step that caused it; hovering a chart shall give the time and each series' nearest value. | STK-23 | Test | `v0.01.0000` |
| VIEW-FR-019 | The Event log page shall pause and resume its list: while paused, records that arrive are held and counted, not added, and resuming adds every one of them. This is the display only; the run's own pause is the Run page's (VIEW-FR-006). | STK-23 | Test | `v0.01.0000` |
| VIEW-FR-020 | The Event log page shall filter by instrument - each event-log source shown or hidden - and to chosen kinds of event that cut across instruments: RF frames received, RF frames sent, BLE adverts, readings, the runner's records and control. | STK-23 | Test | `v0.01.0000` |
| VIEW-FR-021 | The Event log page shall filter to one sensor, or none - a record matching when it names that sensor (a frame's Kepler sensor ID, the ID in a BLE device's name) or its text contains it - and, when the log holds more than one test, to one run and test case, each record tagged with the run and test case in progress when it was logged. | STK-23 | Test | `v0.01.0000` |
| VIEW-FR-022 | A status bar shall be visible on every page of the viewer, at any width, showing the run's state - running, paused, its verdict, or waiting - and each instrument by its event-log name: open or closed, the time since it last sent or received, and whether its last record was a warning or an error, each state named in words as well as by colour, the instrument's last line given on hovering. | STK-23 | Test | `v0.01.0000` |
| VIEW-FR-023 | The status bar shall show the test case running - its number of the test cases, name and requirement - or setup or teardown, and the steps run of the steps the run will execute: setup, teardown and the steps of selected test cases not marked skip, less those a test case that ended early will not run, counting again any a restart returns to pending. | STK-23 | Test | `v0.01.0000` |
| VIEW-FR-024 | The status bar shall estimate the time left, stated as an estimate: each remaining step expected to take what the same step with the same arguments last took, else its action's mean, else the mean of all steps run; unknown until three steps have run; built from step durations so that a pause does not inflate it. | STK-23 | Test | `v0.01.0000` |
| VIEW-FR-025 | `benchtools view --bind ADDRESS` shall listen on an address other than this machine's own only with an access token, generated at start and printed with the address to open: every request without it - page, files and API alike - shall be refused. Opening the printed address shall keep the token as an HttpOnly, SameSite cookie; a program may send it as `Authorization: Bearer`. Without `--bind` nothing shall be reachable from another machine. | STK-23 | Test | `v0.01.0000` |
| VIEW-FR-026 | `--read-only` shall refuse every request that changes anything - start, attach, control - so a run can be watched from another PC without being steered. | STK-23 | Test | `v0.01.0000` |
| VIEW-FR-027 | `--tls-cert` and `--tls-key` shall serve the viewer over HTTPS, the cookie then marked Secure; served over plain HTTP to another machine, the viewer shall say that the token crosses the network in clear. The runner's control channel shall stay on 127.0.0.1 whatever the viewer listens on. | STK-23 | Test | `v0.01.0000` |
| VIEW-FR-028 | The RF page shall show rf_monitor's Latest Data: each received frame, newest first, of one sensor or all - its time, sensor, type and RSSI; its raw bytes coloured by role (header, type, permute control, frame counter, payload); its packet header (sensor, product, capabilities, permute control, frame counter n of m); and its payload, each field with its unit and CONFIG values by parameter name - with a pause. | STK-23 | Test | `v0.01.0000` |
| VIEW-FR-029 | The RF page shall show rf_monitor's Config: for a sensor, each of the 60 configuration parameters - block, number, name, latest value as its enumeration names it, unit, when last received - disabled parameters and parameters not yet received shown as such, and rf_monitor's summary groups (operation timings, trigger settings, sampling, sync, FFT, other). | STK-23 | Test | `v0.01.0000` |
| VIEW-FR-030 | The RF page shall show rf_monitor's Identification: from a sensor's last VERSION frame, when it was received, the sensor and product, firmware version and SHA, capabilities and PCB, temperature and loaded battery, ticks and the reset reason by name, or that no VERSION frame has arrived. | STK-23 | Test | `v0.01.0000` |
| VIEW-FR-031 | The RF page shall plot rf_monitor's Environment for a sensor: temperature (°C) and battery (V) against time, from its ALIVE, TWF and VERSION frames, each frame once however many copies the sensor sent. | STK-23 | Test | `v0.01.0000` |
| VIEW-FR-032 | The RF page shall plot rf_monitor's Short Interval for a sensor and a chosen axis: acceleration RMS and peak to peak in mg and velocity RMS in mm/s, from ALIVE frames and TWF frames by their SI type, at the sensor's full scale (8 << si_scale g, 32767 counts), the raw count given on hovering, one y-axis per chart; and the magnetometer's frequency and amplitude in counts. | STK-23 | Test | `v0.01.0000` |
| VIEW-FR-033 | The RF page shall plot rf_monitor's Ticks for a sensor: the tick counter from its ALIVE frames and the change from one frame to the next, a fall shown as 0; and its graphs shall zoom in and out about the time last hovered, and reset. | STK-23 | Test | `v0.01.0000` |
| VIEW-FR-034 | The RF page shall reassemble a sensor's time waveforms from its TWF frames, per buffer (TWFA or TWFB, as the frame's param says) and axis: every sample placed where the frame's permutation (S2LP-FR-082) says, each polynomial repeat contributing its own samples, scaled to mg by the TWF scale (8 << twf_scale g), timed by the decoded ODR; a sample no frame carried left as a gap. A packet 0 after a complete waveform, or a change of packet count or permutation, starts the next. | STK-23 | Test | `v0.01.0000` |
| VIEW-FR-035 | The RF page shall show rf_monitor's TWF screen: the waveform (mg against ms) with gaps where samples are missing; its spectrum - gaps filled by straight lines, a Hann window, \|X(k)\| * 2 / N in mg at k * ODR / N Hz - the same with or without NumPy; a status line (receiving, or complete with ODR, scale, samples, duration, permutation); and the packets received and missed, as a percentage and a signal grade. | STK-23 | Test | `v0.01.0000` |
| VIEW-FR-036 | The TWF screen shall select buffer and axis, show the other buffer when the one chosen has nothing, and zoom the waveform in and out about the time last hovered within the capture, and reset. | STK-23 | Test | `v0.01.0000` |
| VIEW-FR-037 | The RF page shall show rf_monitor's Diagnostics for a sensor, per frame type: frames (each once), packets (every copy), copies expected and dropped and the success percentage - a burst of copies ending at the next frame's first copy, when all its copies are in, or after 1 s with none - and the period between frames: mean, population standard deviation, shortest and longest with the frames either side; the overall success; and a reset. | STK-23 | Test | `v0.01.0000` |
| VIEW-FR-038 | Diagnostics shall show the last ten frames of a type, newest first, with the time since the one before - following the type last received, or held on a type chosen. A frame of an unknown type shall be counted, not an error. | STK-23 | Test | `v0.01.0000` |
| VIEW-FR-039 | The RF page shall show rf_monitor's Sync for every sensor, unfiltered: from CMD and RESPONSE frames, the phase, retry, slot, and the LORES and HIRES countdowns - timed from the frames' own times, so a replayed log counts down as it did live - a NACK, a HIRES countdown and a fired HIRES each marked, and a sensor idle for 20 minutes dropped. | STK-23 | Test | `v0.01.0000` |
| VIEW-FR-040 | The viewer shall keep rf_monitor's Fault Description and Findings notes for a run, saved beside its event log so they outlive the viewer, refused while no event log is followed and in a read-only viewer. | STK-23 | Test | `v0.01.0000` |
| VIEW-FR-041 | The viewer shall export the run as one self-contained HTML report - no script, nothing fetched - holding the notes, the run and its test cases, and for a sensor its identification, Environment, Short Interval, Ticks and TWF graphs as inline SVG, its configuration, its Diagnostics period statistics and its latest frames. | STK-23 | Test | `v0.01.0000` |
| VIEW-FR-042 | The report shall be printable to PDF from the browser, laid out so that a chart or table is not split across pages, needing no PDF library. | STK-23 | Test | `v0.01.0000` |
| VIEW-FR-043 | The RF page shall show the Embedded Test Bench monitor's ST GUI page from the latest `rf_setup` record: the RF setup - board band and crystal; frequency, modulation, data rate, deviation, channel filter, output power; and the packet settings decoded from the registers - and when it was read. | STK-23 | Test | `v0.01.0000` |
| VIEW-FR-044 | The ST GUI page shall list every register - address, name, value, reset default - a writable register changed from its default marked, each expanding to its fields, with expand and collapse all, and export them as a register file the driver's `--setup` applies. | STK-23 | Test | `v0.01.0000` |
| VIEW-FR-045 | The ST GUI page shall list the frames received as ST's GUI does - timestamp, bytes, RSSI, data, a CRC failure as "Packet lost" - with a count, pause, follow and clear; and Refresh shall ask the runner to read the setup (RUN-FR-066), never opening the kit's port from the viewer. | STK-23 | Test | `v0.01.0000` |
| VIEW-FR-046 | The viewer's server shall log a client that disconnects before its reply is complete - connection aborted, reset, a broken pipe, or a TLS connection ended early - as one warning line naming the client, without a traceback, and shall report any other error in handling a request as before. | STK-23 | Test | `v0.03.0000` |
| VIEW-FR-047 | The viewer shall decode a logged frame that carries no decode with the decoders of the plugins loaded, in load order; feed each received frame to every panel a plugin provides; serve a panel's view by name and its static files under `/plugin/<plugin>/` and nowhere outside its folder; list the plugins for the page, which loads their panels' scripts; load the plugins of a run it starts; and, for a followed run that used plugins it has not loaded, name them and the `--plugin` that would load them, rather than load them. Everything the viewer shows of one device - its tabs on the RF page, a frame's one-line summary, the fields its sensor table keeps, and its sections of the report - shall come from the plugins loaded: a panel lists its tabs, takes its own view options, offers its actions and gives its report sections as data. With no plugin loaded the RF page shall offer only Frames and ST GUI, and the report only the notes and the run. | STK-23 | Test | `v0.03.0000` |
| VIEW-FR-048 | Selecting a step on the Run page, of a run followed live or of a finished run's event log, shall show every record the event log holds after that step's start record and before its end record, in log order - instrument commands and replies, frames, readings, warnings and errors - each with its source, what it is and its time from the step's start; and, beside them, each measurement that decided the step's verdict, its value next to the limit it was checked against. A step still running shall show its records as they arrive; a step that has run again shall show its latest run's only, and a step marked to run again and not yet run, none. | STK-23 | Test | `v0.03.0000` |

## 20. Assumptions and constraints

| ID | Statement |
|---|---|
| ASM-01 | The instrument's Ethernet interface is enabled and has a reachable IPv4 address. |
| ASM-02 | The host can reach the instrument's portmapper on port 111 and the dynamically assigned core channel port; no intervening firewall blocks them. |
| ASM-03 | The TDS3014B supports a limited number of simultaneous VXI-11 links (in practice one). |
| CON-01 | Verification is against protocol simulators and loopback servers, and since 2026-10-04 also against the bench's physical instruments for the elements named in CON-04, CON-09 to CON-12 and ETB-SYS5-002. What is still unconfirmed on hardware is listed in each element's notes; for the TDS3014B it is in the VISA determination report §5.1, since the oscilloscope has not been on the bench (ETB-SYS5-002 §3.3). |
| CON-02 | TDS3000 SCPI command spellings were not transcribed from the programmer manual during development (the manual host was unreachable from the build environment) and require spot-checking on first bench use. |
| ASM-04 | The J-Link GDB Server and a GDB for the target architecture are installed on the host that has the probe attached, and the server's ports (2331 GDB, 2332 SWO, 19021 RTT) are reachable from the host running the driver. |
| ASM-05 | The target is a Cortex-M part whose DWT unit is present and not locked by the vendor, for the cycle-counter timing method. Targets without it are served by the other three methods. |
| ASM-06 | Target firmware built with debug information (`-g`) and, for the RTT and SWO methods, linked against SEGGER RTT and with SWO enabled by the firmware or the server. |
| ASM-07 | The dongle is an nRF52840 USB dongle (PCA10059) with its factory bootloader and S140 SoftDevice, enumerating as a USB CDC serial port on the host. |
| ASM-08 | The sensor under test exposes Nordic's UART Service and answers a text console over it. A sensor with a different service needs a firmware change, not a driver change. |
| ASM-09 | Advertising is on the primary channels (37, 38, 39) at 1 Mbit/s; extended advertising and coded PHY are not scanned for in this revision. |
| CON-07 | The dongle firmware targets nRF5 SDK 17.1.0. It **builds, links, fits and packages** against that SDK in CI (`.github/workflows/firmware.yml`), and also compiles against SDK 15.2.0 headers in the `canembed/canembed-arm` image. It has been flashed and run on the bench dongle (PCA10059, COM10) since 2026-10-04: QS-01 over BLE (ETB-SYS5-002 §6.1), and the bench runs in ETB-SWE4-002 §10.5 to §10.8. See `docs/ble/BLE_Dongle_Notes.md` §5. |
| CON-08 | Only RTT-free, connection-oriented UART is supported; the dongle connects to one sensor at a time. |
| CON-03 | Instrument families named for future work - loads, signal sources, logic and protocol analysers - have no requirements in this revision. The core is designed for them but not validated against them. STK-13 (the GPD-3303D supply) and STK-18 (the TTi 1604 multimeter) are specified in §12 and §14. The PicoScope 3000D MSO's sixteen logic inputs and its signal generator are specified in §17 (#200); stand-alone logic and protocol analysers, loads and other signal sources still are not. |
| CON-10 | The TTi 1604 driver is verified against a simulated meter and over a serial loopback. Against the physical meter (ETB-SYS5-002 §6.10, 2026-10-04) the link, key echo, reading rate, frame format and local/remote were confirmed; frequency selection and open-input overrange failed (#181). #181 is closed: PR #317 (merged 2026-10-28) makes `measure()` wait past the blank frames the meter sends while it auto-ranges, and makes `select_hertz` report a meter that takes the Hz key and then sends nothing; the meter's bench test then passed 9, skipped 5 and failed none. Frequency with a real signal is still unconfirmed, since the bench has no signal source (DMM-OPEN-06). The remaining bench confirmation items are in `docs/dmm/TTi1604_Notes.md` (DMM-OPEN-01 … -08). |
| CON-04 | The J-Link driver is verified against a simulated probe and target, and since 2026-10-04 against a physical J-Link on an nRF52840 (ETB-SYS5-002 §6.1, §6.2): erase, flash and verify, memory, RTT, breakpoints, stepping, variables, the call stack and cycle-counter timing. Two defects found there are closed: #177 (`reset(halt=False)` left the core halted), fixed by PR #212, and #178 (registers stale just after a reset), fixed by PR #213; both were merged on 2026-10-05 and confirmed on the probe and sensor 5C1712. The backup and the restore from a backup (JLINK-FR-025, JLINK-FR-026) were run on the same probe on 2026-12-09, on sensor 5C168B, the J-Link sensor since 2026-12-04, on both backends (JLINK-OPEN-06, closed; `docs/aspice/qualification/2026-12-09/239_jlink_backup_restore/`). The remaining bench confirmation item is JLINK-OPEN-03 in `docs/jlink/JLink_Integration_Notes.md` §4. |
| CON-05 | The scaling of SWO/ITM local timestamps to core cycles depends on the trace prescaler configured by the GDB server and the firmware. It is implemented from the ARMv7-M architecture reference manual and requires confirmation against a part before SWO timing figures are quoted (JLINK-OPEN-03). |
| CON-09 | The Pico 2 thermometer firmware **builds** (Pico SDK 2.1.1, Arm GNU 14.2.1, UF2 produced) and its portable logic passes its host unit tests. On 2026-10-03 it **ran on a real Pico 2** (Windows 10 bench PC): it enumerated on USB and reported the expected identity (PICO-OPEN-01, closed), and the `flash` command (PICO-FR-070 … -076) reflashed it by all three routes into the bootloader (PICO-OPEN-05, closed). The `rd` command set (#131) was cross-compiled on the bench PC and run on the same Pico 2 the same day, with no SHT30-D module connected: identity, `NAK`, the `err` replies, `Error` for the missing sensor and `ecureset` all behaved as specified, and `flash` installed it and confirmed its name, version and commit SHA by `rd`. It has **not** yet been run with a sensor attached, so a real temperature value is unconfirmed (PICO-OPEN-02, -03, -06). Drive discovery on Linux and macOS is untested on hardware. Bench confirmation items are in `docs/pico2_test_board/PICO2_Test_Board_Notes.md` §7 (PICO-OPEN-01 … -06). *Note, 2026-11-12 (#328):* the SHT30-D module is now connected (SDA on GP4, SCL on GP5) and the thermometer read about 23 °C on the same Pico 2; firmware V1.01.0000, with the three LEDs, was flashed by `flash` and its `wr` and `rd` LED commands confirmed over the serial link, the owner watching each LED light. |
| CON-11 | The PicoScope 3000D driver is verified against a simulated unit and, for its `ctypes` seam, a fake library. On the bench's PicoScope 3405D MSO (serial HT415/0202, 2026-11-13) the following were confirmed through `ps3000a`: open, close and identity; the ranges, offset limits, timebases and memory of §17; four analogue channels and both digital ports captured in one block at 8 ns (timebase 3), with no signal connected; and a 1 kHz sine of about 1.94 V peak-to-peak captured on channel A. **Not yet confirmed on hardware:** digital bits against a real logic signal, the digital trigger, the signal generator, and the SDK enumeration values marked unverified in `constants.py`. The bench confirmation items are PSCOPE-OPEN-01 … -05, listed in ETB-RTM-001 §19 and `docs/picoscope3000/PicoScope3000_Notes.md`. |
| CON-12 | The PPK2 driver is verified against a simulated kit. On the bench's PPK2 (USB serial number D527E1DA8DBA, 2026-11-14), with nothing wired to it, the following were confirmed: opening by serial number, the metadata and calibration, 100 000 samples a second with none lost over 5 s, the mode and voltage read back from the kit after reopening it, a voltage above the limit refused, the DUT power switched in both modes, and the kit going off USB for about 0.7 s each time its port closes, its settings kept. **Not yet confirmed on hardware:** a current through a real load against a reference, the pulse figures on a real device's current, and the logic inputs driven by a signal. The bench confirmation items are PPK-OPEN-01 … -03 in `docs/ppk2/PPK2_Notes.md`. |
| CON-13 | The shaker driver is verified against a simulated board, exciter and reference. On the bench PC on 2026-12-09 it drove the PICO2 Test Board's generator channel 2 (COM14) and the exciter on it, with Kepler sensor 5C314E on the exciter, read through the dongle (COM10) with `RD` and `ROUTINE SCREEN` requests only. In the calibration mode, with 5C314E as the reference: a calibration against 5C314E at 10 Hz, 50 Hz and 159.2 Hz, two passes, with an expanded uncertainty (95 %, Student's t) of 8.7 % at 10 Hz, 3.5 % at 159.2 Hz and 97 % at 50 Hz, recomputed from the stored points after the first review (first stated with k = 2 as 6.1 %, 3.0 % and 67.7 %); at 48 and 52 Hz the response repeated within 1.3 %, at 50 Hz not (mains). In the use mode, with 5C314E as a check only: 5 mm/s at 10 Hz set open loop at 61.5 %, read 5.067 mm/s and 4.90 to 5.10 mm/s over 65 s; 1 mm/s at 159.2 Hz read within 1.3 %; targets outside the calibration refused (the first form of the use mode). After the owner's approval with changes (2026-12-09) a calibration sweep, the bench calibration since (`246_shaker_sweep/`, SHA-256 `a12d2956…`), 15 frequencies from 10 Hz to 200 Hz, 20 % to 80 %, two passes, 5C314E held by a strong industrial magnet (recorded as `mounting`): U (95 %) 2.7 % to 7.0 % at 12 frequencies, 21 % at 100 Hz, 82 % at 50 Hz and 181 % at 25 Hz; the across-frequency (leave-one-out) error 1.2 % to 45 %, giving an expected deviation between calibrated frequencies of about 7 % to 85 %; the velocity at 80 % from 26 mm/s (20 Hz) to 0.94 mm/s (200 Hz); the tone frequency within 0.09 % of the frequency set. The 159.2 Hz curve moved +4.3 % to +6.9 % between the morning and afternoon calibrations, beyond either U: U is within one mounting and excludes reproducibility between calibrations, noted in every result (SHAKER-OPEN-06). **Acceptance of #246, as the owner worded it:** the shaker is calibrated open loop and holds the velocity within its stated uncertainty; shown at 10 Hz and 159.2 Hz by the check. The closed loop of the first design reached and held 5 mm/s at 10 Hz within -3.6 %. The channel stopped after every measurement, and the sensor's screen settings restored (`docs/aspice/qualification/2026-12-09/246_shaker_modes/`, `246_shaker/`). **Not confirmed:** the reference is a Kepler sensor, a device of the kind the shaker is for, of unknown mass and uncertainty, not traceable; no traceable reference accelerometer will be bought (SHAKER-OPEN-01, closed as not planned: the owner, 2026-12-09, too expensive), so the shaker stays calibrated against 5C314E, not traceable; this exciter reaches about 1.2 mm/s at 159.2 Hz and 6.6 mm/s at 10 Hz at 80 %, so V10-D's 5 and 10 mm/s at 159.2 Hz and 10 mm/s at 10 Hz are out of reach (SHAKER-OPEN-02); the shaker has not run in a runner specification on real instruments, whose warning needs the engineer's acknowledgement (SHAKER-OPEN-03); at 25, 50 and 100 Hz its response does not repeat, likely mains beating, and the use mode sets them with warnings; whether the magnet mount adds to it is a hypothesis, not tested (SHAKER-OPEN-04); the reproducibility between calibrations is not measured (SHAKER-OPEN-06); a 24/26 Hz repeat is due before any half-mains rule (SHAKER-OPEN-07); the calibration has not been tried on a device of another mass or mounting (SHAKER-OPEN-05). The bench confirmation items are in `docs/shaker/Shaker_Notes.md`. |
| ASM-10 | The SHT30-D module is powered from the Pico's 3V3(OUT) and carries its own I2C pull-ups; its ADDR pin is tied low (0x44). |
| CON-06 | Markdown-to-Robot-Framework translation (STK-12) is not implemented in this revision. The driver's return types are constrained by JLINK-FR-081 so that it can be added without changing the driver. |

---

## 21. Requirements Traceability

The consolidated trace - stakeholder requirement to software requirement to
architecture element to design unit to source to test - is maintained as a
single work product, **ETB-RTM-001**
(`docs/aspice/EmbeddedTestBench_Traceability_Matrix.md`), rather than being restated in
each document.

That matrix is checked mechanically by `tests/test_traceability.py`, which fails
the build if a requirement declared here is absent from it, if a requirement
cited in source or tests is not declared here, or if a design unit or test group
is cited without being declared. Traceability in this project is therefore a
property the suite enforces rather than a table someone maintains by hand.

Upward, each software requirement traces to the system requirements of
ETB-SYS2-001 it refines, and each non-functional requirement to its stakeholder
source. ETB-RTM-001 section "Software Requirements to System Requirements" records
both, and section "System Requirements to Elements and Software Requirements"
gives the reverse. The suite fails if a software requirement has no valid system
parent, or a system requirement no software child (#364).

---

## 22. Requirements Analysis

### 22.1 Correctness, Feasibility and Verifiability (SWE.1.BP3)

Analysed 2026-11-17 (#366), element by element. An element is analysed again
when one of its requirements changes, and the change's pull request says so.

| Element | Correct | Feasible | Verifiable | Findings |
|---|---|---|---|---|
| CORE | Consistent with ETB-SYS2-001 to -016 and -094; no requirement conflicts with another | Implemented; standard library only (CORE-NFR-001) | Every requirement by test | None |
| ANA | Consistent with ETB-SYS2-062 to -064 | Implemented | By test against synthetic records of known values | None |
| INST | Consistent with ETB-SYS2-011 to -016 | Implemented in every driver | By test | None |
| SCOPE | Consistent with STK-01 to -05 | Implemented; never run on the instrument (CON-02) | By test against the simulator; command spellings need a bench check (CON-02) | The hardware gap is the TDS3014B's, carried by ETB-DEV-004 (#363 closed on 2026-11-17 with that deviation; the bench work is #421) |
| JLINK | Consistent with STK-09, -10 | Shown on hardware (CON-04) | By test; SWO scaling needs a part (CON-05) | None new |
| BLE | Consistent with STK-14 to -17 | Shown on hardware (CON-07) | By test, on both halves (host and firmware) | None |
| S2LP | Consistent with STK-19, -20 and ETB-SYS2-046, -047 | Shown on hardware with both firmwares (#84) | By test | STK-20 prefers ST's firmware; the own firmware is justified by #293 and SD-05 |
| PSU | Consistent with STK-13; -023 and -024 are safety rules | Shown on hardware (QS-02, QS-03, QS-06) | By test | None |
| DMM | Consistent with STK-18 | Shown on hardware (CON-10) | By test; frequency with no signal is the meter's limit, handled (#181) | STK-18 still says *(future)*, which is stale; §4 notes it |
| PICO | Consistent with STK-21, -22 and ETB-SYS2-017 | Shown on hardware (CON-09) | By test | None |
| SER | Consistent with STK-24 and ETB-SYS2-037 | Implemented; run on the bench (#247) | By test | None |
| PSCOPE | Consistent with ETB-SYS2-065 | Shown on hardware (CON-11) | By test; some enumeration values unmeasured (PSCOPE-OPEN-05) | None new |
| PPK | Consistent with STK-25 and ETB-SYS2-026 | Shown on hardware with nothing wired (CON-12) | By test; current against a known load is open (#344) | None new |
| SHAKER | Consistent with STK-26 and ETB-SYS2-066. Analysed 2026-12-09 (#246), and again for the owner's two-mode design the same day | Shown on hardware: the calibration and the open-loop use on the bench PC (CON-13) | By test against the simulated exciter; the loop on hardware by the bench check of CON-13 | The bench's reference is a Kepler sensor, the same kind of device the shaker is for, not an independent reference accelerometer (CON-13). The targets at 159.2 Hz are beyond this exciter (CON-13) |
| RUN | Consistent with STK-08, -12 and ETB-SYS2-070 to -084 | Implemented | By test | STK-12 (Robot Framework) is not implemented (CON-06), by decision |
| VIEW | Consistent with STK-23 | Implemented | By test; security behaviour by test and inspection (ETB-RISK-013) | None |
| Non-functional (`-NFR-`) | Each states a property of its element: dependencies, portability, safety, timing | Shown by the CI legs and the bench runs | By test, inspection or analysis, as each row states | None |

Re-analyses after a change to a requirement:

| Requirement | Change | Correct | Feasible | Verifiable | Findings |
|---|---|---|---|---|---|
| S2LP-FR-094, S2LP-FR-098, S2LP-FR-101 | #463: the kit firmware sends single packets (`tx`, line protocol 2, firmware V1.01.0000); the driver speaks protocols 1 and 2 and sends with `tx` on 2, and refuses a transmit on 1 naming the firmware. S2LP-FR-101 added; -094 gains `tx`; -098 names the protocols spoken and the refusal on protocol 1. A single packet only, up to the TX FIFO's 128 bytes, as the owner decided on 2026-12-08 | Consistent with STK-19, ETB-SYS2-047 and S2LP-FR-040: the same `transmit` on either firmware. `transmit_batch`, `receive` and `capture` stay ST-only, as -098 says | Implemented; the send is polled from IRQ_STATUS, so the receive interrupt and the nIRQ routing are not touched. On the kit on 2026-12-09, partly verified: the radio reported each packet sent; reception of a kit packet not shown: `tx` of 1, 20 and 128 bytes, the driver's `transmit`, `tx` refused while receiving, in shutdown and out of READY, the packet length restored, and a receive after the transmits (`docs/aspice/qualification/2026-12-09/463_kit_tx/`) | By test: `SWE4-UT-S2LPKITFW` (`test_tx.c`, the `tx` cases of `test_cmd.c`) and `SWE4-UT-S2LPKITHOST` (`TestTransmit`, `test_protocol_1_is_still_spoken`); QS-07b on hardware | QS-07b's hardware run, which also needs the sensor and the dongle, is not recorded yet. Reception of a packet the kit sent is not shown: it needs a second receiver, or the Kepler sensor or the dongle hearing a kit packet |
| BLE-FR-001 | #415, PR #416 (merged 2026-11-24): an advertised name should hold no space; the host keeps the whole name of a `+sensor` line, joins the parts of a spaced name back together in other lines, and reports each sensor whose name holds a space | Consistent with STK-14 and STK-15; the firmware is unchanged, and `cmd_parser.c` already puts `name=` last in `+sensor` | Implemented on the host only, with no firmware or protocol version change | By test: the `test_protocol.py` and `test_dongle.py` cases added by PR #416 for `+sensor`, `+adv` and a `select` reply, and the unrecoverable case | None. PR #416 recorded the impact (host parsing only) but not this analysis, which is added here by #380 |
| BLE-FR-003 | #396, PR #405 (merged 2026-11-18): the firmware reports the lines it could not send in a `+drop` event, each counting those lost since the previous one | Consistent with STK-15 and with the `+drop` event already in the protocol table; the host's simulator now counts in the same way, so the notes, the simulator and the firmware agree | Implemented in dongle firmware 1.9.0; shown on hardware on 2026-11-17 (`docs/aspice/qualification/2026-11-17/396_dongle_drop/`) | By test: the firmware unit test `test_cdc_acm` and the host test `test_drop_notices_add_up_to_the_dongle_s_own_count` | None. This re-analysis was not recorded in PR #405 and is added here by #380 |
| BLE-FR-003, BLE-FR-005 | #427: the `+drop` report that #396 added to BLE-FR-003 after `v0.03.0000` is moved to its own requirement, BLE-FR-005. BLE-FR-003 is back to its `v0.03.0000` text: queue, and count the lines not sent (the running total in `ver` and `adv stats`, which the host reads). The post-baseline clause is reworded, not changed | Consistent with STK-15 and with each other: BLE-FR-003 queues and keeps the running total, BLE-FR-005 reports the lines lost since the previous report | Implemented, as in the row above | By test: BLE-FR-003 by the queue tests, BLE-FR-005 by the `+drop` tests, as ETB-RTM-001 names them | None |
| BLE-FR-003, BLE-FR-005 | #429: no change to either requirement; their verification is extended (#405 review F5, F7) | Unchanged | Unchanged; the host's simulator now reports a run of lost lines in one `+drop` once there is room, as the firmware does, so a host test sees what the firmware sends | By test: BLE-FR-003 also by `test_a_refused_write_is_counted_and_reported_as_a_drop` (a write the endpoint refuses is counted); BLE-FR-005 also by that test, by `test_a_report_losing_its_slot_is_counted_and_reported_next` (a report that loses its slot is counted and carried by the next) and by the host test `test_drop_notices_of_whole_runs_add_up_too`. All run on the host; none needs the bench | None |
| JLINK-FR-031, JLINK-FR-032 | #428: no change to either requirement; two defects against them fixed (#405 review F3, F4) | Unchanged | Implemented in the driver: `halt()` on a core that stopped at a breakpoint since `run()` now reports that stop, with its breakpoint number (JLINK-FR-032), and `monitor()` refuses `go`, after which `is_halted` would have reported a running core as halted (JLINK-FR-031) | By test: JLINK-FR-032 by `test_a_halt_after_a_buffered_breakpoint_stop_reports_the_breakpoint`, `test_a_buffered_stop_is_reported_once` and `test_a_monitor_command_discards_a_buffered_stop`; JLINK-FR-031 by `test_monitor_go_is_refused` | None |
| RUN-FR-071, RUN-FR-072 | #239 (first of its four pull requests): new. A specification or bench file states the `benchtools` versions it accepts, and a run under any other is refused; every record and report names the version that made it | Consistent with STK-08, ETB-SYS2-001 (a record from which a run can be reproduced), ETB-SYS2-070 and ETB-SYS2-078, and with CORE-FR-070, which records the plugins the same way; neither conflicts with another requirement | Implemented in the runner (`spec.py`, `bench.py`, `results.py`, `report.py`) and the viewer's report; standard library only, so CORE-NFR-001 holds | By test (`runner/test_requires.py`) | None |
| JLINK-FR-025, JLINK-FR-026, JLINK-FR-100 | #239 (change request, the owner's approval of 2026-12-08 quoted on the issue): JLINK-FR-026 added - a backup of the flash and UICR to Intel HEX files and a manifest of SHA-256 values; JLINK-FR-025 also takes such a backup; JLINK-FR-100 lists backup and restore | Consistent with STK-08 and STK-09, and with ETB-SYS2-030 and ETB-SYS2-048 (the sensor's identity survives programming); JLINK-FR-025 is extended, not changed, for a list of images | Implemented on both backends, from the memory read, erase and flash already shown on 5C1712 (JLink_Integration_Notes §4.1, §4.8, §4.9). Not yet run on hardware: the first backup and restore of 5C1712 waits for the owner at the bench | By test against the simulated probe on both backends (SWE4-UT-JLINKBACKUP, SWE4-UT-JLINKCLI) and on the simulated bench (`specs/kepler_backup_restore.yaml`, SWE4-UT-KEPLERSIM) | The whole flash is backed up by default, not only the application: a reference image can bring another SoftDevice and bootloader (V10 has s140 6.1.0), and the sensor is restored only when those come back. Whether J-Link programmes the whole 1 MB in the time the 180 s default allows on 5C1712 is unverified |

### 22.2 Impact on the Operating Environment (SWE.1.BP4)

Each element's demands on the host, the target and the bench. A change to a
requirement records here, and in its change request (ETB-SUP10-001 §5, step 2),
any change to these demands.

| Element | Host | Target | Bench |
|---|---|---|---|
| CORE, ANA, INST, RUN | Python 3.8 or later, Windows or Linux; standard library only for the core | None | None |
| SCOPE | Network route to the oscilloscope | Probes on its signals | Ethernet to the instrument |
| JLINK | SEGGER J-Link software, GDB from the Arm GNU toolchain | Flash erased and rewritten; halted and resumed; UICR written back | One USB port; SWD to the target |
| BLE | A USB CDC port | Connected to over BLE; firmware can be updated over BLE (DFU) | The nRF52840 dongle with this project's firmware |
| S2LP | A USB serial port | Radio traffic received and, on request, transmitted | The kit, with ST's firmware or this project's |
| PSU | A USB serial port | Powered at a set voltage and current limit | The supply; wiring sets the safe limits (ETB-SYS2-024) |
| DMM | A USB serial adapter with DTR and RTS | Measured | The meter |
| PICO | A USB CDC port | None | The PICO2 Test Board |
| SER | A USB serial adapter | Listened to only | Wiring to the target's UART |
| PSCOPE | Pico Technology's `ps3000a` library installed | Probes and logic leads; a stimulus can be driven into it | The PicoScope |
| PPK | A USB CDC port | Powered by it, or measured in its supply line, within the bench's voltage limit | The PPK2 |
| SHAKER | The generator's USB CDC port; the reference's own link (for the Kepler reference, the dongle's port, which a specification then cannot also use) | Shaken, within the bench's amplitude and frequency limits | An exciter wired to a PICO2 Test Board generator channel, and a reference accelerometer on it |
| VIEW | A local port; with `--bind`, a network the bench trusts (ETB-RISK-013) | None | None |

Changes to these demands since the analysis of 2026-11-17:

| Requirement | Change | Host | Target | Bench |
|---|---|---|---|---|
| BLE-FR-001 | #415, PR #416 | Parses a spaced advertised name and reports it; a name without a space parses as before | No change | No change. PR #416 recorded this as "host parsing only" |
| BLE-FR-003 | #396, PR #405 | No change | No change | The `+drop` report needs dongle firmware 1.9.0 or later. The protocol stays at 1.8, so a host works with either build. This impact was not recorded in PR #405 and is added here by #380 |
| BLE-FR-003, BLE-FR-005 | #427 | No change | No change | No change: BLE-FR-003 is back to its baselined text, and BLE-FR-005 holds the clause #396 added after the baseline |
| RUN-FR-071, RUN-FR-072 | #239 | A specification or bench file with `requires` loads only under a `benchtools` that satisfies it; one without `requires` is unaffected | No change | No change |
| JLINK-FR-025, JLINK-FR-026 | #239 | Disk space for a backup: a few MB of Intel HEX for an nRF52840 at most, erased flash left out | A backup halts the core, which stops a SoftDevice's radio until the reset that ends the step; a restore from a backup chip-erases the target, UICR included, and programmes it again | No change: the J-Link on SWD |
| S2LP-FR-094, S2LP-FR-098, S2LP-FR-101 | #463 | No change: the same USB serial port | The radio also transmits on the project's firmware, on the band and at the power the host's register setup gives, as on ST's firmware | Transmit on the project's firmware needs kit firmware V1.01.0000 or later (line protocol 2). The driver speaks protocols 1 and 2, so a kit on V1.00 still works, without transmit; a driver older than this change refuses protocol 2 at `id` |

## 23. Review & Approval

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
