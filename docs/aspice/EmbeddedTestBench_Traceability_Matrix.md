<img src="../../assets/brand/svg/logos/embeddedtestbench-logo-compact.svg" alt="Embedded Test Bench" width="240">

# Requirements Traceability Matrix

*Automotive SPICE® PAM v4.0 | Bidirectional traceability across SWE.1 to SWE.4*

---

## 1. Document Identification & Control

| Field | Value | Field | Value |
|---|---|---|---|
| **Document ID** | ETB-RTM-001 | **Version** | [latest, §2](#2-revision-history) |
| **Project** | Embedded Test Bench | **Date** | [latest, §2](#2-revision-history) |
| **Status** | [by location, ETB-SUP1-001 §6.3](EmbeddedTestBench_SUP1_Quality_Assurance_Plan.md#63-document-status) | **Classification** | Internal |
| **Author** | Claude | **Reviewer** | Dermot Murphy |
| **Approver** | Dermot Murphy | **Related Process** | SWE.1 / SWE.2 / SWE.3 / SWE.4 |

> **Note — Reviewer independence (ETB-DEV-002):** The Reviewer and Approver are the same person (Dermot Murphy). This is accepted under deviation record **ETB-DEV-002** (`docs/aspice/EmbeddedTestBench_DEV002_Independent_Review_Deviation.md`) on the basis that Embedded Test Bench has a single human team member.

---

## 2. Revision History

| Version | Date | Author | Description of Change |
|---|---|---|---|
| 0.1 | 2026-09-19 | Claude | Initial |
| 0.2 | 2026-09-23 | Claude | Section 12 added: DMM requirements to design, code and test. STK-18 decomposed. OPEN-03 narrowed to the instrument families still unwritten. Sections 13 to 17 renumbered. |
| 0.3 | 2026-09-23 | Claude | Rows added for BLE-FR-025 and DMM-FR-045. |
| 0.4 | 2026-09-24 | Claude | Rows added for RUN-FR-054…057. |
| 0.5 | 2026-09-25 | Claude | Rows added for BLE-FR-026, -046…049 and -109…116; BLE-FR-102, -106 and -107 re-traced to the revised requirements and the split into BLE-DD-SCRIPT and BLE-DD-SCRIPTRUN (#46, #48). |
| 0.6 | 2026-09-26 | Claude | PSU-FR-002 and -003 rows name the renamed tests (#64). OPEN-08 now points to TB-IF-001 §12. TB-IF-001 and TB-SWE3-002 added to the referenced documents (#63). Header version brought into line with this history. |
| 0.7 | 2026-09-30 | Claude | Section 13 added: PICO requirements to design, code and test. STK-21 and STK-22 decomposed; PICO-ARC-001 rows; AD-24 traced; OPEN-09 added. Sections 14 to 18 renumbered (#104). |
| 0.8 | 2026-10-02 | Claude | #115: rows for CORE-FR-061, -062 and DMM-FR-027 … -033, -046, -070, -080, -081; DMM-FR-016 and -021 rows name their new tests. AD-25 and AD-26 traced. STK-18 row and OPEN-03 extended; OPEN-10 added. The `DMM-` prefix is now checked by `tests/test_traceability.py`, which it was not before. Requirement count corrected to 356. |
| 0.9 | 2026-10-02 | Claude | #116: rows for RUN-FR-007 and RUN-FR-017; AD-27 traced. |
| 1.0 | 2026-10-02 | Claude | #120: RUN-FR-035 row names `test_the_simulated_bench_provides_every_shipped_specification`. |
| 1.1 | 2026-10-02 | Claude | #124: row for BLE-FR-071. |
| 1.2 | 2026-10-02 | Claude | #126: CORE-FR-060 row updated; rows for CORE-FR-063 and RUN-FR-008; AD-28 traced. |
| 1.3 | 2026-10-03 | Claude | #127: rows for PICO-FR-070 … -076 (reflashing with no BOOTSEL press); STK-21 and STK-22 rows extended; PICO-DD-FLASH added to the PICO architecture row; OPEN-09 extended to PICO-OPEN-05, then updated for PICO-OPEN-01 and -05 closed on a real Pico 2; PICO-FR-070 row gains the two `touch_1200` note tests. Requirement count corrected to 368 functional. |
| 1.4 | 2026-10-03 | Claude | #131: rows for PICO-FR-006, -007, -027, -047 and -061; PICO-FR-001 … -005, -020 … -025, -030, -040 … -043, -046, -050 and -060 re-traced to the `rd` command set and its tests; PICO-FR-044 marked withdrawn. STK-21 and STK-22 rows updated. AD-24's verifying tests corrected: the raw-word tests no longer exist; AD-24 recorded as superseded in TB-SWE2-001 0.8. OPEN-09 extended to the `rd` command set and the target build, then narrowed after the first run on a real Pico 2 (2026-10-03): PICO-FR-031 carries the #131 target-build figures. §16 requirement count corrected to the number SWE.1 declares (366 functional, one of them withdrawn; it had read 356 since #116). With #127 merged: STK-21 and STK-22 rows carry both changes; PICO-FR-071, -073 and -076 re-traced to `flash` confirming the build by `rd` (the image's name, version and commit SHA; the ambiguous-SHA and missing-version tests); OPEN-09 restated for PICO-OPEN-01 … -06; §16 requirement count recomputed from SWE.1 as 373 functional declared, 372 in force. |
| 1.5 | 2026-10-03 | Claude | #134: row for RUN-FR-059 (running a selected subset of test cases); §16 requirement count 374 functional declared, 373 in force. |
| 1.6 | 2026-10-03 | Claude | #135: rows for CORE-FR-064 and RUN-FR-060 (structured event-log records); §16 requirement count 376 functional declared, 375 in force. |
| 1.7 | 2026-10-03 | Claude | #136: rows for RUN-FR-061 … -065 (the run control channel); RUN-DD-CONTROL added to RUN-ARC-001; §16 requirement count 381 functional declared, 380 in force. |
| 1.8 | 2026-10-03 | Claude | #137: STK-23 row; rows for VIEW-FR-001 … -009 (the test run viewer); VIEW-ARC-001 row; §16 requirement count 390 functional declared, 389 in force. |
| 1.9 | 2026-10-03 | Claude | #138: rows for VIEW-FR-010 … -012 (instrument traffic, front panels, a step's traffic); VIEW-DD-TRAFFIC in VIEW-ARC-001; §16 count 393 declared, 392 in force. |
| 1.10 | 2026-10-03 | Claude | #139: rows for S2LP-FR-080 and VIEW-FR-013 … -015 (RF and BLE pages); VIEW-DD-RADIO in VIEW-ARC-001; §16 count 397 declared, 396 in force. |
| 1.11 | 2026-10-03 | Claude | #140: rows for CORE-FR-065, PSU-FR-044, PICO-FR-048, DMM-FR-034 and VIEW-FR-016 … -018 (readings and graphs); VIEW-DD-GRAPHS in VIEW-ARC-001; §16 count 404 declared, 403 in force. |
| 1.12 | 2026-10-03 | Claude | #148: rows for VIEW-FR-019 … -021 (Event log pause and filters); VIEW-DD-TAGS in VIEW-ARC-001; §16 count 407 declared, 406 in force. |
| 1.13 | 2026-10-03 | Claude | #149: rows for VIEW-FR-022 … -024 (the status bar); VIEW-DD-STATUS in VIEW-ARC-001; §16 count 410 declared, 409 in force. |
| 1.14 | 2026-10-03 | Claude | #141: rows for VIEW-FR-025 … -027 (the viewer from another PC); §16 count 413 declared, 412 in force. |
| 1.15 | 2026-10-03 | Claude | #151: rows for S2LP-FR-081 … -083; S2LP-FR-070's test count 26 → 29; §16 count 416 declared, 415 in force. |
| 1.16 | 2026-10-03 | Claude | #152: rows for VIEW-FR-028 … -030 (rf_monitor's Latest Data, Config and Identification); VIEW-DD-KEPLER in VIEW-ARC-001; §16 count 419 declared, 418 in force. |
| 1.17 | 2026-10-03 | Claude | #153: rows for VIEW-FR-031 … -033 (rf_monitor's sensor graphs); VIEW-DD-SENSOR in VIEW-ARC-001; §16 count 422 declared, 421 in force. |
| 1.18 | 2026-10-03 | Claude | #154: rows for VIEW-FR-034 … -036 (the TWF screen); VIEW-DD-TWF in VIEW-ARC-001; §16 count 425 declared, 424 in force. |
| 1.19 | 2026-10-03 | Claude | #155: rows for VIEW-FR-037 … -039 (Diagnostics and Sync); VIEW-DD-DIAG in VIEW-ARC-001; §16 count 428 declared, 427 in force. |
| 1.20 | 2026-10-03 | Claude | #156: rows for VIEW-FR-040 … -042 (notes and report); VIEW-DD-REPORT in VIEW-ARC-001; §16 count 431 declared, 430 in force. |
| 1.21 | 2026-10-03 | Claude | #157: rows for S2LP-FR-084, RUN-FR-066 and VIEW-FR-043 … -045 (the ST GUI page); VIEW-DD-STGUI in VIEW-ARC-001; §16 count 436 declared, 435 in force. |
| 1.22 | 2026-10-04 | Claude | #183: product renamed to Embedded Test Bench - document file name prefix `EmbeddedTestBench_`, identifier prefix `ETB-` (was `TB-`), product name in prose. Earlier revision rows keep the names in use when they were written. |
| 1.23 | 2026-10-05 | Claude | #204: Review & Approval table points to the merge of the pull request that last changed the document, which is the review and approval (ETB-SUP8-001 §5.7); no per-change signatures or dates. |
| 1.24 | 2026-10-05 | Claude | #177: JLINK-FR-030 row cites `test_a_reset_without_halting_resumes_the_core` and `test_every_reset_type_leaves_the_core_halted`; JLINK-FR-090 count 23 → 25. |
| 1.25 | 2026-10-05 | Claude | #178: JLINK-FR-031 row cites `test_registers_read_after_a_reset_are_the_reset_s`, `test_a_reset_flushes_gdb_s_register_cache` and `test_gdb_s_registers_are_stale_after_a_monitor_reset`; JLINK-FR-090 count 25 → 27. |
| 1.26 | 2026-10-05 | Claude | #194: the compact brand logo added above the title, the same line in every controlled document (ETB-SUP8-001 §6.3). |
| 1.27 | 2026-10-05 | Claude | #214: BLE-FR-117 count 4 → 5. |
| 1.28 | 2026-10-05 | Claude | #180: BLE-FR-049 row cites `_open_link_once`, `LinkLostError`, `_run_connect` and `TestLinkNotEstablished` (7) and the two `connect` step tests; BLE-FR-115 `TestTheEventLog` count 2 → 4. |
| 1.29 | 2026-10-06 | Claude | #60: row added for BLE-FR-119 (timeouts by command prefix); STK-12 and OPEN-04 cite it. |
| 1.30 | 2026-10-22 | Claude | #121: row added for BLE-FR-120 (simulated Kepler sensor). |
| 1.31 | 2026-10-23 | Claude | #264: row added for JLINK-FR-025 (restore an image set, keeping UICR). |
| 1.32 | 2026-10-23 | Claude | #244: row added for BLE-FR-121 (Secure DFU client). |
| 1.33 | 2026-10-23 | Claude | #271: BLE-FR-121 - `SWE4-UT-BLEDFU` now 36 tests (lost data sent again). |
| 1.34 | 2026-10-23 | Claude | #275: BLE-FR-121 - `SWE4-UT-BLEDFU` now 40 tests (a bootloader link that fails to establish). |
| 1.35 | 2026-10-24 | Claude | #255: S2LP-FR-070 - `SWE4-UT-S2LPKEPLER` now 39 tests (FFT2 type version 2). |
| 1.36 | 2026-10-24 | Claude | #287: S2LP-FR-070 - `SWE4-UT-S2LPKEPLER` now 63 tests (type version per frame type). |
| 1.37 | 2026-10-24 | Claude | #286: BLE-NFR-006 - `SWE4-UT-FWUNIT` is 189 cases (was 131), the count run for ETB-SWE4-002 1.32 and the `RUN_TEST` count in the sources. |
| 1.38 | 2026-10-24 | Claude | #294: row for VIEW-FR-046 (a client that went away is one log line); §16 count corrected to 440 in force, 441 declared (it still said 435 and 436 from 1.21). |
| 1.39 | 2026-10-25 | Claude | #292: SWE4-UT-SELFCHECK and SWE4-UT-FIVEINST cited for the requirements they verify. The RUN-FR-054 row, broken by the merge in f890c9d (2026-09-30), is repaired: its cells after the ID were PICO-ARC-001's (Python side), and its own cells sat two rows below as a row of their own beginning RUN-ARC-001. The two PICO-ARC-001 rows and the VIEW-ARC-001 row, which belong to §15 and were missing there, are moved to §15. |
| 1.40 | 2026-10-25 | Claude | #293: row for S2LP-FR-085 (frames set aside while a receive stops, void once a command goes to the board), tracing S2LP-DD-SESSION `commands_sent` too; CORE-FR-004 also cites the mock's two `keep_buffer` tests; S2LP-FR-073 cites SWE4-UT-S2LPFRAME (10); §16 count 441 in force, 442 declared. |
| 1.41 | 2026-10-25 | Claude | #210: Version and Date in the identification table are links to the last revision history row, which holds them (ETB-SUP8-001 §6.2). |
| 1.42 | 2026-10-25 | Claude | #238: rows for CORE-FR-066 .. CORE-FR-070 and VIEW-FR-047 (device plugins); AD-29 traced; §16 count 447 in force, 448 declared. |
| 1.43 | 2026-10-26 | Claude | #242: rows for RUN-FR-067 .. RUN-FR-070 and BLE-FR-122; §16 count 452 in force, 453 declared. |
| 1.44 | 2026-10-27 | Claude | #299: row for S2LP-FR-086 (only what re-arming needs between two batch-stream receives); §16 count 453 in force, 454 declared. |
| 1.45 | 2026-10-27 | Claude | #122: row for S2LP-FR-087 (the simulated S2-LP kit receives the simulated Kepler sensor's frames); §16 count 454 in force, 455 declared. |
| 1.46 | 2026-10-28 | Claude | #243: rows for S2LP-FR-088 .. S2LP-FR-092 (frame filters, intervals, census, copies, distinct values per group) and BLE-FR-123 (link times); §16 count 460 in force, 461 declared. |
| 1.47 | 2026-10-28 | Claude | #274: BLE-FR-121 - `SWE4-UT-BLEDFU` now 47 tests, `SWE4-UT-BLESIM` `TestDfuPieces` (5) added, `test_dfu_client` 19 and `test_cmd_dfu` 8 (the ATT MTU and piece size each link allowed); BLE-NFR-006 - `SWE4-UT-FWUNIT` 192 cases. |
| 1.48 | 2026-10-28 | Claude | #181: rows for DMM-FR-035 (blank frames while ranging) and DMM-FR-036 (frequency with no signal); STK-18 gains them; section 16 count 462 in force, 463 declared. |
| 1.49 | 2026-10-28 | Claude | #247: STK-24 and section 14, SER (SER-FR-001 .. SER-FR-013, SER-NFR-001), the serial capture instrument; SER-ARC-001 in section 16; STK-23 gains SER-FR-008; sections 14 to 18 renumbered 15 to 19; section 17 count 475 in force, 476 declared, 37 non-functional. |
| 1.50 | 2026-10-29 | Claude | #247, review of #318: the SER rows name the tests added for the socket port, a refused rate, the pattern's spaces, line endings, port failures, stopping, the line bound and the exit status after a `NACK`. |
| 1.51 | 2026-10-29 | Claude | #247, review of #318 round 2: SER-FR-006 names `_read_lines`, `split_lines` and the reader's stop and join, and the added line-ending, port and stopping tests; SER-FR-004 drops the renamed pattern test and names the port that cannot open. |
| 1.52 | 2026-10-29 | Claude | #247, review of #318 round 3: SER-FR-005 names `CaptureBusyError` and the start tests; SER-FR-006 and SER-FR-007 name the slow-live-output, abort and `WR PATTERN OFF` tests. |
| 1.53 | 2026-10-29 | Claude | #247, review of #318 round 4: SER-FR-007 names `TestLiveOutput` and the CLI test of a capture that ends before the commands. |
| 1.54 | 2026-10-29 | Claude | #247, review of #318 round 5: SER-FR-007 names `TestLiveOutputEnds` and `TestOutputLock`; SER-FR-012 the Ctrl-C test. |
| 1.55 | 2026-10-29 | Claude | #247, review of #318 round 6: SER-FR-007 names `TestLiveOutputUnderTheLock` and `join_thread`'s test; SER-FR-012 the second Ctrl-C test. |
| 1.56 | 2026-11-12 | Claude | #328: rows for PICO-FR-008, -009, -011, -049 and -062 (the Pico thermometer's indicator LEDs, `wr` and the LED options of `rd`); PICO-FR-001, -003, -050 and -061 re-traced; STK-21 gains them; OPEN-09 notes the SHT30-D connected and the LEDs confirmed on 2026-11-12; section 17 count 480 in force, 481 declared, 37 non-functional. |
| 1.57 | 2026-11-08 | Claude | #202: rows for PICO-FR-080 … -089, the frequency generator. |
| 1.58 | 2026-11-12 | Claude | #202: merged with #328 (LEDs). PICO-FR-003, -008, -049, -081, -083, -085 and -089 re-traced to the one `wr` for the LEDs and the generator (`cmd_fgen_wr`, `cmd_fgen_rd`, `_acknowledged`, `WrRefusedError` a `CommandRefusedError`, `hal_dac_mute`); OPEN-09 notes PICO-OPEN-07 and the bench wiring of 2026-11-12; section 17 count 490 in force, 491 declared, 37 non-functional. |
| 1.59 | 2026-11-13 | Claude | #202: OPEN-09 notes the bench of 2026-11-13: the Adafruit UDA1334A board on GP6, GP7 and GP8, the DAC at 48 828.125 Hz, and a sine observed on channels 1 and 2. |
| 1.60 | 2026-11-13 | Claude | #330: SWE4-UT-PICOSPEC (the PICO2 Test Board test sequence on the simulated bench) traced to PICO-FR-008, -009 and -040; PICO-FR-050 names the bench drivers `pico2-test-board` and `pico2`, the names before #330 kept. |
| 1.61 | 2026-11-13 | Claude | #200: section 15, PSCOPE (PSCOPE-FR-001 … PSCOPE-FR-020, PSCOPE-FR-030, PSCOPE-NFR-001), the PicoScope 3000D MSO; STK-02, -03, -04, -05, -07 and -08 gain them; PSCOPE-ARC-001 in section 17; OPEN-11, the PicoScope's bench confirmation items (PSCOPE-OPEN-01 … -05); sections 15 to 19 renumbered 16 to 20, and the AD-24 note points at section 18, coverage analysis; section 18 count 511 in force, 512 declared, 38 non-functional. |
| 1.62 | 2026-11-13 | Claude | #313: S2LP-FR-070 - `SWE4-UT-S2LPKEPLER` now 75 tests (the V10.00 firmware's TWF layout, type version 0); VIEW-FR-028 - `TestLatestData` now 6. |
| 1.63 | 2026-11-13 | Claude | #201: row for VIEW-FR-048 (a step's events on the Run page); VIEW-FR-012 traced to `toggleStep`, which replaced `toggleTraffic`; VIEW-DD-STEPEVENTS in VIEW-ARC-001; section 18 count 512 in force, 513 declared, 38 non-functional. |
| 1.64 | 2026-11-14 | Claude | #201, review of #334: VIEW-FR-048 names `TestRunBound` (the run-wide bound on a step's events) and `TestFollowRebuilds`. |
| 1.65 | 2026-11-13 | Claude | #71: rows for JLINK-FR-007, -008, -009 and -091, the `segger` J-Link backend, traced to JLINK-DD-SEGGER, -COMMANDER, -SIMCOMMANDER and -IMAGE and to SWE4-UT-JLINKSEGGER and -JLINKIMAGE; AD-30 traced. |
| 1.66 | 2026-11-14 | Claude | #71 review round 1: JLINK-FR-008 row cites the round-1 tests; AD-30 count 87 → 107. |
| 1.67 | 2026-11-14 | Claude | #71 review round 3: JLINK-FR-008 and -009 rows cite the round-3 tests; AD-30 count 107 → 118. |
| 1.68 | 2026-11-14 | Claude | #303: VIEW-FR-047 traced to the panel interface (tabs, options, actions, report sections, the summary hooks) and `TestPanelInterface`; VIEW-FR-028, -035, -037 and -041 name the code where it now is (`KeplerPanel`, `benchtools.analysis.spectrum`). No requirement added; counts unchanged. |
| 1.69 | 2026-11-14 | Claude | #303 review round 1: VIEW-FR-047 traced to `decode_with_plugin` and `TestRoundOneOfReview303`. |
| 1.70 | 2026-11-14 | Claude | #342: STK-25 and section 15A, PPK (PPK-FR-001 … PPK-FR-012, PPK-NFR-001), the Nordic Power Profiler Kit II; STK-08 and STK-23 gain them; PPK-ARC-001 in section 17; AD-31 → SWE4-UT-PPKPROTO; OPEN-12; section 18 count 524 in force, 525 declared, 39 non-functional. |
| 1.71 | 2026-11-14 | Claude | #342 review round 1: PPK-FR-003, -005, -010 and -011 rows cite the round-1 tests; AD-31 count 22 → 23. |
| 1.72 | 2026-11-14 | Claude | #340: S2LP-FR-080 traced to `Packet.decoder`; VIEW-FR-047 to `plugin_of_decoder` and `TestTheRecordNamesItsDecoder`. No requirement added; counts unchanged. |
| 1.73 | 2026-11-14 | Claude | #335: S2LP-FR-070 - `SWE4-UT-S2LPKEPLER` now 84 tests (V10.01.x's 99-byte TWF). |
| 1.74 | 2026-11-14 | Claude | #335 (2): S2LP-FR-070 - `SWE4-UT-S2LPKEPLER` now 90 tests (V10's 20-byte CONFIG, real V10 frames). |
| 1.75 | 2026-11-14 | Claude | #335 (3): S2LP-FR-070 - `SWE4-UT-S2LPKEPLER` now 91 tests (a V10.01 TWF frame from the air). |
| 1.76 | 2026-11-14 | Claude | #84: rows for S2LP-FR-093 .. S2LP-FR-097, S2LP-NFR-005 and AD-32 (the S2-LP kit firmware); §16 count 529 in force, 530 declared, 40 non-functional. |
| 1.77 | 2026-11-14 | Claude | #84 review round 1: AD-32 listed after AD-31; S2LP-FR-093 cites the review's inspection; S2LP-FR-094 and -095 the new tests and the bench check. |
| 1.78 | 2026-11-14 | Claude | #84 (driver): rows for S2LP-FR-098 .. S2LP-FR-100 (the host driver on the kit firmware); AD-32 also traces to SWE4-UT-S2LPKITHOST (31) and `84_kit_driver/`; §16 count 532 in force, 533 declared. |
| 1.79 | 2026-11-14 | Claude | #84 review round 3: S2LP-FR-100 cites `TestStream` (13); AD-32 SWE4-UT-S2LPKITHOST (35). |
| 1.80 | 2026-11-15 | Claude | #349: JLINK-FR-004 row cites `JLinkProbe.attach`, the three `test_attach.py` tests and the bench check. |
| 1.81 | 2026-11-15 | Claude | #352: JLINK-FR-041 row cites `TestAVariableAtAddressZero` and the bench check. |
| 1.82 | 2026-11-15 | Claude | #352 review round 1: JLINK-FR-041 row: `TestAVariableAtAddressZero` (9). |
| 1.83 | 2026-11-15 | Claude | #352 review round 2: JLINK-FR-041 row: `TestAVariableAtAddressZero` (11). |
| 1.84 | 2026-11-17 | Claude | #371: the Status cell links to the status rule, ETB-SUP1-001 §6.3. A document's status follows from where it is in the repository (Released, Agreed, In review, In work) and is not written in by hand. Blank lines that split this table removed. |
| 1.85 | 2026-11-17 | Claude | #377: Referenced Documents cite each controlled document at the version of its last numbered revision row, kept by `scripts/doc_versions.py` (ETB-SUP8-001 §6.2). |
| 1.86 | 2026-11-17 | Claude | #374: PICO-NFR-006 names the style.yml step by its new name, "Run CStyleCheck (PICO2 Test Board)". |
| 1.87 | 2026-11-17 | Claude | #379: BLE-FR-004, -012, -013, -021, -022, -024, -030, -044 and -047 name the dongle firmware's functions by their module-prefixed names. |
| 1.88 | 2026-11-17 | Claude | #368: §18 - the design-unit answers say how they are checked, and that until #368 the check missed units with no code, `Traces to` lines with no unit, and the S2-LP kit firmware. |
| 1.89 | 2026-11-17 | Claude | #367: §17 adds the DMM-ARC-001 and SER-ARC-001 rows, and the S2-LP kit firmware units. |
| 1.90 | 2026-11-17 | Claude | #362: §20 traces each system requirement to the integration cases of ETB-SYS4-001 §5. Review & Approval is now §21. |
| 1.91 | 2026-11-17 | Claude | #363: §21 traces each system requirement to the qualification scenarios that name it. Review & Approval is now §22. |
| 1.92 | 2026-11-17 | Claude | #370: §22 traces the integration and qualification cases to their tests, checked by a test, and each qualification case to the requirements it qualifies. Review & Approval is now §23. |
| 1.93 | 2026-11-17 | Claude | #364: §23 to §26 added: stakeholder needs to system requirements; each system requirement to its stakeholder parents, elements and software requirements; each software requirement to its system requirements, with the source of each non-functional one; each software architecture element to its system elements. All checked by `tests/test_traceability.py`. §18 counts 536 functional requirements in force (537 declared), not 532 (533). Review & Approval is now §27. §20 and §21 gain rows for ETB-SYS2-018, -054, -055, -085 and -086. |
| 1.94 | 2026-11-17 | Claude | #364, review round 1 (PR #401): BLE-FR-003 (lines queued, unsent ones counted) refines ETB-SYS2-044, not -043. |
| 1.95 | 2026-11-17 | Claude | #396: BLE-FR-003 row gains the `+drop` tests, host and firmware. |
| 1.96 | 2026-11-23 | Claude | #415: BLE-FR-001 row gains BLE-DD-DONGLE, `dongle.py` and the spaced-name tests; `SWE4-UT-BLEPROTO` counts 46, not 34. |
| 1.97 | 2026-11-23 | Claude | #415, review round 1 (PR #416): BLE-FR-001 row counts 52 protocol tests and 3 spaced-name driver tests. |
| 1.98 | 2026-12-02 | Claude | #380: §18 - the dongle firmware has run on the bench dongle since 2026-10-04, and STK-18 has run against the physical meter (CON-07, CON-10); §19 - OPEN-05 and OPEN-06 narrowed to what is still open, since the probe and the dongle firmware have been used on the bench (CON-04, CON-07). §24 - ETB-SYS2-002 is also allocated to SE-TARGET, so that §24 and ETB-SYS3-001 §7 give the same elements for every system requirement, which a test now checks. §22 - each integration case traces to its stage in ETB-SWE5-001 §4 and to the architecture elements it joins, in a table, with ETB-IT-16 (stage I8, the dongle's host driver and firmware protocol) added. §13 - a duplicate SER-ARC-001 row removed from the PICO table; §25 - the VIEW-FR-035 note about a split cell removed, since ETB-SWE1-001 no longer splits it. |
| 1.99 | 2026-12-03 | Claude | #430: BLE-FR-001 row gains BLE-DD-SESSION, `session.py` and `SWE4-UT-BLESESSION` (2); `SWE4-UT-BLEPROTO` counts 67, not 52; `SWE4-UT-BLE` counts 5, not 3. |
| 1.100 | 2026-12-04 | Claude | #427: BLE-NFR-006 - `SWE4-UT-FWUNIT` 192 → 195 cases (#405 review F2). BLE-FR-005, the `+drop` clause moved out of BLE-FR-003, in §9, §24 and §25. §18 - AD-33 and AD-34 traced to their tests. |
| 1.101 | 2026-12-04 | Claude | #427, review round 1 (PR #440): BLE-FR-005 cites only tests in groups that trace it; `test_a_dropping_dongle_says_so` and `test_drop_notices_are_counted` removed from it. |
| 1.102 | 2026-12-04 | Claude | #429: BLE-FR-003 and BLE-FR-005 gain the firmware send-fail tests (a refused write, a report that loses its slot) and the host test of a `+drop` counting a run (#405 review F5, F7). BLE-FR-080 - `SWE4-UT-BLESIM` 27 → 37 cases, the number collected. BLE-NFR-006 - `SWE4-UT-FWUNIT` 195 → 197 cases. |
| 1.103 | 2026-12-04 | Claude | #428: JLINK-FR-031 gains `test_monitor_go_is_refused`; JLINK-FR-032 gains the buffered-stop tests of `halt()` (#405 review F3, F4). |
| 1.104 | 2026-12-04 | Claude | #445: §18 - 537 functional requirements in force, 538 declared, since BLE-FR-005 (#427); CORE-NFR-007 coverage is the `v0.03.0000` figure. §19 - the OPEN-12 row is back inside its table. ETB-SWE4-002 is cited by its ID and current section numbers (§4.0, §4.1, §6, §7.5, §7.6, §12.1), not BENCHTOOLS-SWE4-002 and the old ones. |
| 1.105 | 2026-12-07 | Claude | #380: re-audit of v0.04.0000, AUD-v0.04-08 - §19: the OPEN rows put in numeric order, OPEN-01 to OPEN-12; their content is unchanged. |
| 1.106 | 2026-12-09 | Claude | #239: rows for RUN-FR-071 (`requires`, the `benchtools` versions a specification or bench file accepts) and RUN-FR-072 (the `benchtools` version in every record and report); §4 STK-08, §24 ETB-SYS2-001, -070 and -078, and §25 gain them; §18 - 539 functional requirements in force, 540 declared. |
| 1.107 | 2026-12-09 | Claude | #239, review round 1 (pre-push): RUN-FR-072 also traces to CORE-DD-PLUGINS (`source_ref`), `benchtools_source`, `benchtools_text` and `requires_text`, and to `TestTheCommitBesideTheVersion` and `TestTheRequirementIsRecorded`. |
| 1.108 | 2026-12-09 | Claude | #239: row added for JLINK-FR-026 (back up the flash and UICR), traced to JLINK-DD-PROBE, -SEGGER, -BACKUP and -IMAGE and to SWE4-UT-JLINKBACKUP; the JLINK-FR-025 row cites the restore from a backup; JLINK-FR-100 count 30 → 35. §4 STK-08 lists JLINK-FR-025 and -026. §18 - 540 functional requirements in force, 541 declared, with RUN-FR-071 and -072 from #466. §24 and §25 - JLINK-FR-026 under ETB-SYS2-030 and ETB-SYS2-048. |
| 1.109 | 2026-12-09 | Claude | #239, review round 1 (pre-push): JLINK-FR-025 and -026 rows cite the review's tests and `not_held`, `_erase_for`, `_save_before_restore`; counts SWE4-UT-JLINKBACKUP 68, `TestRestoreFromABackup` 29, `TestLoadingABackup` 8, SWE4-UT-JLINKCLI 37. |
| 1.110 | 2026-12-09 | Claude | #239, review round 2 (pre-push): SWE4-UT-JLINKBACKUP 68 → 70 (a host error while programming reported as the probe's is). Also fixed: the JLINK-FR-090 row cited `SWE4-UT-JLINKSIM (27)`, stale before #239; now 33. |
| 1.111 | 2026-12-09 | Claude | #463: row for S2LP-FR-101 (the kit firmware's `tx` and the driver's `transmit` on it) in §10, §24 and §25; S2LP-FR-094 and -098 cite the new tests; §18 count 541 in force, 542 declared, with RUN-FR-071 and -072 from #466 and JLINK-FR-026 from #467; AD-32 SWE4-UT-S2LPKITFW (33), SWE4-UT-S2LPKITHOST (48) and `463_kit_tx/`. |
| 1.112 | 2026-12-09 | Claude | #463, review round 1 (pre-push): S2LP-FR-101 cites the new tests (`test_tx.c` (10), `TestTransmit` (21)) and its bench evidence as partly verified (sent reported, reception not shown); AD-32 SWE4-UT-S2LPKITFW (37), SWE4-UT-S2LPKITHOST (58). |
| 1.113 | 2026-12-09 | Claude | #246: STK-26 and section 15B, SHAKER (SHAKER-FR-001 … SHAKER-FR-012, SHAKER-NFR-001), the shaker; STK-08 gains SHAKER-FR-010 and -012; SHAKER-ARC-001 in sections 17 and 26; AD-35 in section 18; OPEN-13; ETB-SYS2-066 in sections 20, 21, 23, 24 and its software requirements in 25; SHAKER-NFR-001 under ETB-SYS2-090; section 18 count 553 in force, 554 declared, 41 non-functional (on develop's 541, 542 and 40 after #466 to #469). Revised the same day for the owner's two-mode design (the shaker holds one sensor): STK-26 restated; section 15B rows for SHAKER-FR-007 to -011 (the open-loop setting, the calibration aid, the fit and uncertainty, the counts 95, 40, 14); AD-36 in section 18. Review round 1 (pre-push): SHAKER-FR-007, -009 and -012 rows - the units and tests of the first review (Student's t, `max_uncertainty_pct`, mains, traceability, the exciter required, the reference interface version); OPEN-13 - the recomputed uncertainty, the mains check, a traceable reference planned. Owner's approval with changes (2026-12-09), with review round 2: SHAKER-FR-013 (the expectation, `expect`) traced to SHAKER-DD-CALIBRATION, -DRIVER, -CLI and to ETB-SYS2-066 and STK-26; SHAKER-FR-007, -009 and -011 rows for every frequency, warnings, `mounting`; SWE4 counts 117, 81, 18; OPEN-13 - the sweep, SHAKER-OPEN-01 closed as not planned. §18 - 554 functional requirements in force, 555 declared, and 41 non-functional, with SHAKER-FR-001 to SHAKER-FR-013 and SHAKER-NFR-001 on develop's 541, 542 and 40 (#466 to #469). Review round 3 (pre-push): SHAKER-FR-013 row (`predictors`, the table's extrapolation term, the reproducibility note); SWE4-UT-SHAKERCAL 85; OPEN-13 - SHAKER-OPEN-06 and -07. Review round 4 (pre-push): SHAKER-FR-013 row (`brackets`); SWE4-UT-SHAKERCAL 89. |
| 1.114 | 2026-12-09 | Claude | #239: the JLINK-FR-025 and -026 rows cite the hardware run of the backup and the restore from it on 5C168B, both backends, 2026-12-09 (ETB-SWE4-002 §9.5). No requirement added or removed; counts unchanged. |
| 1.115 | 2026-12-10 | Claude | #465: S2LP-FR-098 cites `TestChoosingTheFirmware` (16), with the probe's banner and leading-garbage cases, and the bench run `qualification/2026-12-10/465_kit_probe/`; AD-32 `SWE4-UT-S2LPKITHOST` (65). |
| 1.116 | 2026-12-11 | Claude | #483: S2LP-FR-098 cites `TestChoosingTheFirmware` (20) with the probe's loop-left-running, partial-line and silent-board cases, `TestMatchingAnErrorToItsCommand` (6) and `483_st_first_command/`. |
| 1.117 | 2026-12-11 | Claude | #483, local review (pre-push): S2LP-FR-098 cites `TestMatchingAnErrorToItsCommand` (9). |
| 1.118 | 2026-12-11 | Claude | #483, local review round 2 (pre-push): S2LP-FR-098 cites `TestMatchingAnErrorToItsCommand` (11). |

---

## 3. Purpose & Scope

### 3.1 Purpose

This matrix carries the trace in both directions: stakeholder requirement to software requirement to architecture element to design unit to source to test, and back. It is one work product rather than a section repeated in five, because a trace split across documents is a trace that can disagree with itself.

It is checked mechanically by `tests/test_traceability.py` on every run of the suite: a requirement declared in ETB-SWE1-001 and absent here fails the build, as does a requirement, design unit or test group cited in source or tests without being declared.

### 3.2 Referenced Documents

| Document ID | Title | Version |
|---|---|---|
| ETB-SYS2-001 | Embedded Test Bench System Requirements Specification | 0.22 |
| ETB-SWE1-001 | Embedded Test Bench Software Requirements Specification | 1.96 |
| ETB-SWE2-001 | Embedded Test Bench Software Architecture Description | 0.49 |
| ETB-SWE3-001 | Embedded Test Bench Software Detailed Design | 1.127 |
| ETB-SWE3-002 | GPD-3303D Driver Design and Lessons Learned | 0.6 |
| ETB-IF-001 | GPD-3303D Remote Control Interface Specification | 0.6 |
| ETB-RTM-001 | Embedded Test Bench Requirements Traceability Matrix | 1.118 |

---

## 4. Stakeholder requirements to software requirements

| Stakeholder req | Software requirements |
|---|---|
| STK-01 — interface over Ethernet | CORE-FR-001, -002, -003, -005, -007, -008, -011, -026; SCOPE-FR-101 |
| STK-02 — enable up to four channels | SCOPE-FR-010, -011; PSCOPE-FR-003, -004, -007, -011, -012 |
| STK-03 — screen position and volts per channel | SCOPE-FR-012 … -016; CORE-FR-031; PSCOPE-FR-003, -004 |
| STK-04 — trigger and capture a plot | SCOPE-FR-020 … -022, -030, -031, -040 … -043, -050 … -052, -080, -081, -100; ANA-FR-001 … -005, -020; CORE-FR-027; PSCOPE-FR-005, -006, -008 … -012, -015, -030 |
| STK-05 — measurements: period, spread of channels going high | SCOPE-FR-053, -060 … -062; ANA-FR-004, -010 … -017, -021; PSCOPE-FR-013, -014 |
| STK-06 — determine whether VISA must be used | CORE-FR-001, -006; SCOPE-FR-090; BENCHTOOLS-VISA-001 |
| STK-07 — host further tools sharing common code | CORE-FR-004, -010, -020 … -031, -040, -041; CORE-NFR-008, -009; INST-FR-001 … -003; PSCOPE-FR-001, -002, -014, -016 … -018, -030; PSCOPE-NFR-001. The PicoScope 3000D MSO (#200) has no stakeholder requirement of its own: its analogue capture serves STK-02 to STK-05, and its logic inputs and signal generator are traced here, as further bench tools |
| STK-08 — overall bench test runner | JLINK-FR-025, -026; PSCOPE-FR-019, -020; PPK-FR-010, -012; SHAKER-FR-010, -012; RUN-FR-001 … -006, -010 … -015, -020 … -023, -030 … -035, -040 … -043, -050 … -053, -071, -072 |
| STK-09 — J-Link: flash, verify, run/stop, breakpoints, RAM, variables, RTT, timing, call stack | JLINK-FR-001 … -006, -010, -011, -020 … -023, -030 … -036, -040 … -045, -050 … -055, -060 … -067, -090; CORE-FR-009, -012 … -016; JLINK-NFR-001, -004 |
| STK-10 — use the probe from the test bench | JLINK-FR-080, -081, -053; RUN-FR-001, -010; CORE-FR-012 … -014 |
| STK-11 — Windows first, Docker eventually | CORE-FR-009; JLINK-FR-003, -004, -005; JLINK-NFR-002, -003 |
| STK-12 — Markdown to Robot Framework | BLE-FR-100 … -116, -119, AD-23 — a command set specified in markdown is read and run as the test of itself. JLINK-FR-081, -100 — return types constrained for a keyword layer (AD-15). Robot Framework itself undecided: CON-06, OPEN-04. |
| STK-14 — BLE UART command/response and response time | BLE-FR-040 … -045, -050 … -054; CORE-FR-017; BLE-NFR-005 |
| STK-15 — scan, select and advertising profile | BLE-FR-020 … -024, -030 … -036, -080 |
| STK-16 — dongle firmware, SES and SDK 17 | BLE-FR-090, -001, -003, -010; BLE-NFR-001 … -003, -006 |
| STK-17 — log the session to a text file | BLE-FR-060 … -062, -004 |
| STK-13 — programmable supply for the sensor | PSU-FR-001 … -060; PSU-NFR-001 … -003; CORE-FR-017 |
| STK-19 — S2-LP kit: registers, transmit, receive, log | S2LP-FR-001 … -060; S2LP-NFR-001 … -004; CORE-FR-017 |
| STK-20 — use ST's firmware if it is fit for purpose | AD-20; S2LP-FR-001, -002; S2LP-NFR-002. The firmware was examined before any was written: ETB-SWE4-002 §12.1, `docs/s2lp/S2LP_Devkit_Notes.md` §1 |
| STK-21 — local temperature with a Pico 2 and a DollaTek SHT30-D | PICO-FR-001, -003 … -005, -007 … -011, -020 … -027, -030, -031, -040, -042, -043, -045 … -047, -049, -050, -060 … -062, -070 … -076; PICO-NFR-001 … -006; AD-24 (superseded by #131, see §18). PICO-FR-044 withdrawn (#131). The indicator LEDs, `wr` and the LED options of `rd` (PICO-FR-008, -009, -011, -049, -062) were added by #328. |
| STK-22 — firmware reports its title and version | PICO-FR-002, -005 … -007, -040, -041, -060, -061, -073, -075. Since #131 the "title" is the name reported by `rd name`, beside `rd copyright`, `rd version` and `rd sha`; `flash` checks the name, version and commit SHA of the image it installed (PICO-FR-073). |
| STK-23 — watch and control a run (#130) | VIEW-FR-001 … -045; RUN-FR-066; S2LP-FR-080 … -084; CORE-FR-065; PSU-FR-044; PICO-FR-048; DMM-FR-034; RUN-FR-059 … -065; CORE-FR-064; SER-FR-008; PPK-FR-009 |
| STK-24 — capture a device's serial output and check its lines (#247) | SER-FR-001 … -013, SER-NFR-001 |
| STK-25 — measure a device's current with a Nordic PPK2: average, charge, pulses (#342) | PPK-FR-001 … -012, PPK-NFR-001 |
| STK-26 — shake a device at a known vibration, set from a calibration made on a reference accelerometer (#246) | SHAKER-FR-001 … -013, SHAKER-NFR-001 |
| STK-18 — RS-232 multimeter | DMM-FR-001 … -033, -035, -036, -045, -046, -070, -080, -081; DMM-NFR-001 … -004; CORE-FR-017, -061, -062. Implemented for the TTi 1604. Confirmed against the bench meter: the link, stream and key echo, DC volts and its ranges (ETB-SYS5-002 §6.10), and OFL on open ohms and frequency with no signal (#181, 2026-10-28). Frequency with a signal and the gate times are not yet: `docs/dmm/TTi1604_Notes.md` §5. |

## 5. CORE requirements to design, code and test

| Requirement | Architecture | Design unit | Source | Verifying test(s) |
|---|---|---|---|---|
| CORE-FR-001 | ARC-003 | CORE-DD-VXI11 | `core/transport/vxi11.py` | `TestXdrCodec` (4), `test_identity_query`, `test_full_driver_over_the_socket` |
| CORE-FR-002 | ARC-003 | CORE-DD-VXI11 | `vxi11.query_portmapper` | `test_getport_returns_the_mapped_port`, `test_unreachable_portmapper_is_reported_clearly` |
| CORE-FR-003 | ARC-003 | CORE-DD-SOCKET | `core/transport/socket_raw.py` | `TestSocketTransport` (12) |
| CORE-FR-004 | ARC-004 | CORE-DD-MOCK | `core/transport/mock.py` | `test_transport_alone_falls_back_to_the_plain_simulator`, `test_an_explicit_responder_wins`, `test_the_mock_keeps_undelivered_output_on_such_a_write`, `test_an_ordinary_write_to_the_mock_drops_undelivered_output` |
| CORE-FR-005 | ARC-002 | CORE-DD-TRANSPORT | `core/transport/base.py` | `TestFraming` (9) |
| CORE-FR-006 | ARC-003 | CORE-DD-VISA | `core/transport/visa_backend.py` | `TestVisaTransport` (6), `test_visa_backend_is_opt_in` |
| CORE-FR-007 | ARC-002, ARC-003 | CORE-DD-TRANSPORT, -VXI11 | `base.py`, `Vxi11Transport._send` | `test_large_transfer_is_reassembled`, `test_write_is_chunked_to_max_recv_size` |
| CORE-FR-008 | ARC-003 | CORE-DD-VXI11 | `Vxi11Transport._open_link` | `test_device_names_are_probed_in_order`, `test_link_reports_the_accepted_device_name`, `test_unknown_device_name_raises` |
| CORE-FR-009 | ARC-003 | CORE-DD-PROCESS | `core/transport/process.py` | `TestRoundTrip` (5), `TestFailures` (6), `TestLifecycle` (4), `TestBackendRegistration` (2); notably `test_a_program_that_exits_at_once_reports_its_stderr`, `test_stderr_is_drained_so_the_child_cannot_block` |
| CORE-FR-017 | ARC-003 | CORE-DD-SERIAL | `core/transport/serial_port.py` | `TestResourceParsing` (13), `TestLoopback` (6), `test_a_write_the_far_end_will_not_take_is_a_timeout` |
| CORE-FR-010 | ARC-003 | CORE-DD-FACTORY | `core/transport/factory.py` | `TestDriverRegistry.test_a_new_driver_can_be_registered`, `test_backends_listing` |
| CORE-FR-011 | ARC-003 | CORE-DD-FACTORY | `parse_resource` | `TestParseResource` (17), `TestOpenTransport` (2) |
| CORE-FR-012 | ARC-006 | CORE-DD-INSTRUMENT | `core/instrument.py` | `test_initialise_opens_then_runs_the_hook`, `test_context_manager_initialises_once`, `test_context_manager_closes_on_an_exception`, `test_close_releases` |
| CORE-FR-013 | ARC-006 | CORE-DD-INSTRUMENT | `InstrumentIdentity`, `Instrument.identify` | `test_fields_can_be_given_directly`, `test_from_idn_parses_four_fields`, `test_from_idn_tolerates_missing_fields`, `test_identity_is_cached`, `test_refresh_re_reads`, `test_convenience_properties` |
| CORE-FR-014 | ARC-006, ARC-004 | CORE-DD-INSTRUMENT | `Instrument.SIMULATOR_CLASS` | `test_unknown_model_falls_back`, `test_the_probe_is_an_instrument_but_not_scpi`, `test_bare_sim_resource_uses_the_driver_simulator` |
| CORE-FR-015 | ARC-006 | CORE-DD-INSTRUMENT | `read_event_queue`, `check_errors` | `test_no_error_queue_by_default`, `test_reported_events_raise`, `test_after_configuration_respects_the_flag` |
| CORE-FR-016 | ARC-006 | CORE-DD-INSTRUMENT | `Instrument.close` | `test_close_never_raises`, `test_closing_is_idempotent` |
| CORE-FR-020 | ARC-001, ARC-006 | CORE-DD-SCPI, CORE-DD-INSTRUMENT | `ScpiInstrument.connect/initialise/close` | `test_context_manager_closes`, `test_reset_reinitialises`, `TestGenericInstrument` |
| CORE-FR-021 | ARC-001 | CORE-DD-SCPI | `_query_float`, `_query_int`, `_query_fields` | `test_unparsable_number_is_reported`, `test_compound_query_field_count_is_checked` |
| CORE-FR-022 | ARC-001 | CORE-DD-SCPI | `InstrumentIdentity` | `TestInstrumentIdentity` (3), `test_identity_is_cached_then_refreshable` |
| CORE-FR-023 | ARC-001 | CORE-DD-SCPI | `reset`, `clear_status`, `operation_complete`, `event_status` | `test_mandated_queries` |
| CORE-FR-024 | ARC-001 | CORE-DD-SCPI | `read_event_queue`, `check_errors` | `test_scpi_standard_error_queue_is_drained`, `test_check_errors_raises_with_detail`, `test_model_name_appears_in_error_messages` |
| CORE-FR-025 | ARC-001 | CORE-DD-SCPI | `read_event_queue` bound | `test_error_queue_poll_is_bounded` |
| CORE-FR-026 | ARC-001 | CORE-DD-SCPI | `initialise` | `test_reset_restores_defaults_and_response_format` |
| CORE-FR-027 | ARC-001 | CORE-DD-SCPI | `parse_ieee_block`, `format_ieee_block` | `TestIeee488Blocks` (7) |
| CORE-FR-028 | ARC-001 | CORE-DD-SCPI | `write_raw`, `query_raw` | `test_raw_access` |
| CORE-FR-030 | ARC-005 | CORE-DD-ENUMS | `core/enums.py` | `TestScpiEnum` (6) |
| CORE-FR-031 | ARC-005 | CORE-DD-VALIDATE | `core/validation.py` | `TestValidateRange` (6), `TestValidateChannels` (6), `TestValidateChoice` (2) |
| CORE-FR-040 | ARC-004 | CORE-DD-SIM | `core/simulator.py` | `TestBaseSimulator` (12), `TestSubclassing` (3) |
| CORE-FR-050 | ARC-004 | CORE-DD-FIRMWARE | `FirmwareBuild.from_path`, `load`, `built_at`; the `hint` each caller supplies | `TestReading` (6), `TestDiagnostics` (4), `TestBuildDates` (3), `test_a_missing_manifest_says_how_to_produce_one` |
| CORE-FR-061 | ARC-002, ARC-003 | CORE-DD-TRANSPORT, CORE-DD-SERIAL, CORE-DD-MOCK | `Transport.read_available`, `Transport.discard_input`, `SerialTransport.discard_input`, `MockTransport.discard_input` | `TestStreamReading` (7), notably `test_read_raw_never_returns_on_a_link_without_end_of_message`; `TestStreaming` (2) in `test_serial.py`; `test_connecting_over_a_serial_port_sees_the_echo` |
| CORE-FR-062 | ARC-004 | CORE-DD-SIM, CORE-DD-MOCK | `MockTransport._poll_responder`, `SimulatedTti1604.poll_within` | `test_a_virtual_clock_simulator_is_given_the_read_timeout`, `test_a_read_shorter_than_the_measurement_times_out` |
| CORE-FR-063 | ARC-004, AD-28 | CORE-DD-EVENTS, CORE-DD-INSTRUMENT | `EventSource`, `SourceLogger`, `connecting_as`, `validate_source_name`; `Instrument.EVENT_SOURCE`, `event_source`, `_adopt`; `Transport._logger`; each driver's `self._logger` | `TestSourceNames` (18), `TestPerInstrumentNames` (15), `SWE4-UT-EVENTNAMES` (21) |
| CORE-FR-060 | ARC-004, AD-28 | CORE-DD-EVENTS | `EventLogHandler`, `start_event_log`, `EventTail`, `source_of`; `benchtools run --event-log`; `ScpiInstrument._io_log`; the monitor's `source_key`, `style_of` | `SWE4-UT-EVENTS` (54), `SWE4-UT-TESTBENCH` (32) |
| CORE-FR-064 | ARC-004 | CORE-DD-EVENTS | `log_event`, `jsonable`, `MAX_ITEMS`; `EventLogHandler.emit` (`kind`, `data`) | `SWE4-UT-RUNEVENTS` (21) |
| CORE-FR-065 | ARC-004 | CORE-DD-EVENTS | `log_reading` | `test_log_reading_is_ordinary_text_on_a_console`, `TestDriversLogReadings` (5) |
| CORE-FR-066 | AD-29 | CORE-DD-PLUGINS | `Registry.load`, `Plugin.add_*`; `plugins/kepler/__init__.py` | `SWE4-UT-PLUGINS`: `TestLoading` (11), `TestRoundOneOfReview`, `test_no_benchtools_module_imports_a_plugin_or_a_kepler_module` |
| CORE-FR-067 | AD-29 | CORE-DD-PLUGINS, S2LP-DD-TRAFFIC | `Registry.decoder`, `ensure_legacy_kepler`; `TrafficMixin.dut_samples`, `dut_frame`, `kepler_samples`, `kepler_frame` | `SWE4-UT-PLUGINS`: `TestLookups`, `TestActions`, `TestDeprecatedKeplerNames`, `TestRoundTwoOfReview` |
| CORE-FR-068 | AD-29 | CORE-DD-PLUGINS, CORE-DD-PATHS | `Registry.resolve_path`, `resolve_input_path` | `SWE4-UT-PLUGINS`: `TestPluginPaths` |
| CORE-FR-069 | AD-29 | CORE-DD-PLUGINS, RUN-DD-BENCH, RUN-DD-SPEC, RUN-DD-CLI | `plugin_folders`; `BenchConfig.plugins`, `TestSpec.plugins`; `--plugin` | `SWE4-UT-PLUGINS`: `test_a_bench_file_and_a_specification_name_plugins`, `test_the_run_command_takes_plugin`, `TestS2lpCommand` |
| CORE-FR-070 | AD-29 | CORE-DD-PLUGINS, RUN-DD-RESULTS, RUN-DD-REPORT | `Plugin.describe`, `RunRecord.plugins`, `plugin_text` | `SWE4-UT-PLUGINS`: `TestRunRecords` |
| CORE-FR-041 | ARC-004 | CORE-DD-SIM | `_unknown_command` | `test_unknown_header_is_recorded_not_ignored`, `test_unknown_query_still_answers` |

### CORE non-functional

| Requirement | Realised by | Verified by |
|---|---|---|
| CORE-NFR-001 | AD-01; `pyproject.toml` `dependencies = []`; `vxi11.py` and the whole J-Link driver import only stdlib | `test_no_mandatory_third_party_imports` (every module parsed); plus the extras-blocked suite run, ETB-SWE4-002 §4.1 |
| CORE-NFR-002 | `requires-python = ">=3.8"`; no newer syntax or library | Inspection |
| CORE-NFR-003 | Lazy imports in `plotting.py`, `visa_backend.py`, `spec.load_mapping` | `test_clear_error_when_matplotlib_is_absent`; the module skips in `test_plotting.py`, `test_visa.py`, `runner/test_cli.py` |
| CORE-NFR-004 | AD-06; `core/validation.py` | `test_nothing_is_sent_when_validation_fails`, plus every `ConfigurationError` test |
| CORE-NFR-005 | CORE-DD-ERR | `TestErrorHandling`, `test_refused_connection_mentions_the_tds3014b_limitation`, `test_unknown_device_name_raises`, `test_unparsable_stb_is_reported` |
| CORE-NFR-006 | `Transport.timeout`, `wait_for_acquisition` deadline, socket timeouts | `test_timeout_must_be_positive`, `test_starved_link_times_out`, `test_silent_instrument_times_out`, `test_timeout_is_restored_after_the_transfer` |
| CORE-NFR-007 | — | 95.25 % to 95.31 % measured at `v0.03.0000`; ETB-SWE4-002 §4.0, §6 |
| CORE-NFR-008 | AD-02 | `test_core_never_references_an_instrument`, `test_core_is_importable_on_its_own` |
| CORE-NFR-009 | AD-02 | `test_layer_dependencies_point_one_way` (over 50 sources), `test_analysis_is_importable_without_instruments` |

## 6. ANA requirements to design, code and test

| Requirement | Architecture | Design unit | Source | Verifying test(s) |
|---|---|---|---|---|
| ANA-FR-001 | ARC-001 | ANA-DD-WAVEFORM | `decode_curve` | `TestCurveDecoding` (5) |
| ANA-FR-002 | ARC-001 | ANA-DD-WAVEFORM | `WaveformPreamble.time_at`, `.volts_at` | `TestScaling` (7) |
| ANA-FR-003 | ARC-001 | ANA-DD-WAVEFORM | `start_index` | `test_start_index_offsets_the_time_axis`, `test_partial_record_keeps_absolute_times` |
| ANA-FR-004 | ARC-001, ARC-002 | ANA-DD-WAVEFORM, -MEASURE | `clipped_sample_count` | `test_clipping_detection`, `test_clipping_threshold_follows_the_transfer_width`, `test_capture_reports_clipping` |
| ANA-FR-005 | ARC-001 | ANA-DD-WAVEFORM | `to_csv`, `waveforms_to_csv` | `TestExport` (4), `test_csv_export` |
| ANA-FR-010 | ARC-002 | ANA-DD-MEASURE | `estimate_levels` | `TestLevelEstimation` (6) |
| ANA-FR-011 | ARC-002 | ANA-DD-MEASURE | `find_crossings` | `test_rising_edges_are_found_at_the_expected_times`, `test_falling_edges_are_found` |
| ANA-FR-012 | ARC-002 | ANA-DD-MEASURE | interpolation in `find_crossings` | `test_interpolation_beats_the_sample_interval` |
| ANA-FR-013 | ARC-002 | ANA-DD-MEASURE | hysteresis in `find_crossings` | `test_hysteresis_suppresses_noise_retriggering`, `test_negative_hysteresis_is_rejected` |
| ANA-FR-014 | ARC-002 | ANA-DD-MEASURE | `threshold_for` | `test_absolute_threshold_overrides_percent`, `test_absolute_threshold_is_applied_to_every_channel` |
| ANA-FR-015 | ARC-002 | ANA-DD-MEASURE | `measure_period`, `PeriodResult` | `TestPeriod` (5) |
| ANA-FR-016 | ARC-002 | ANA-DD-MEASURE | `measure_channel_spread`, `SpreadResult` | `TestChannelSpread` (12), `TestHostSideMeasurements` (6) |
| ANA-FR-017 | ARC-002 | ANA-DD-MEASURE | `measure_pulse_width`, `measure_rise_time` | `TestPulseWidthAndRiseTime` (5) |
| ANA-FR-020 | ARC-002 | ANA-DD-PLOT | `plot_waveforms` | `TestPlotting` (8) |
| ANA-FR-021 | ARC-002 | ANA-DD-PLOT | `plot_waveforms(spread=)` | `test_spread_annotation` |
| ANA-FR-022 | ARC-002 | ANA-DD-SAMPLES | `SampleSet`, `extract_number` | `SWE4-UT-SAMPLES` (9) |

## 7. INST and SCOPE requirements to design, code and test

| Requirement | Architecture | Design unit | Source | Verifying test(s) |
|---|---|---|---|---|
| INST-FR-001 | INST-ARC-001 | INST-DD-GENERIC | `instruments/generic.py` | `TestGenericInstrument` (13) |
| INST-FR-002 | CORE-ARC-001 | CORE-DD-SCPI | `SIMULATOR_CLASS` | `test_bare_sim_resource_uses_the_driver_simulator` |
| INST-FR-003 | SCOPE-ARC-001 | SCOPE-DD-CONST | `ModelLimits` | `test_unsupported_bandwidth_is_rejected`; a 2-channel envelope is exercised in `test_scpi.py` |
| SCOPE-FR-010 | SCOPE-ARC-001 | SCOPE-DD-SCOPE | `enable_channel` | `test_enable_and_disable`, `test_all_four_channels_are_supported` |
| SCOPE-FR-011 | SCOPE-ARC-001 | SCOPE-DD-SCOPE | `enabled_channels` | `test_enabled_channels_lists_only_displayed` |
| SCOPE-FR-012 | SCOPE-ARC-001 | SCOPE-DD-SCOPE, -CONST | `set_volts_per_div`, `configure_channel` | `test_volts_per_div_round_trip`, `test_out_of_range_sensitivity_is_rejected` (3) |
| SCOPE-FR-013 | SCOPE-ARC-001 | SCOPE-DD-SCOPE | `set_position` | `test_position_round_trip`, `test_out_of_range_position_is_rejected` (2) |
| SCOPE-FR-014 | SCOPE-ARC-001 | SCOPE-DD-SCOPE | `configure_channel` | `test_configure_channel_sets_every_field` |
| SCOPE-FR-015 | SCOPE-ARC-001 | SCOPE-DD-SCOPE | `get_channel_setup` | `test_read_back_setup` |
| SCOPE-FR-016 | SCOPE-ARC-001 | SCOPE-DD-SCOPE | `configure_channel`, `apply_setup` | `test_configure_channel_sends_one_message`, `test_unset_fields_are_not_sent` |
| SCOPE-FR-020 | SCOPE-ARC-001 | SCOPE-DD-SCOPE | `set_time_per_div` | `test_time_base`, `test_out_of_range_time_base_is_rejected` (2) |
| SCOPE-FR-021 | SCOPE-ARC-001 | SCOPE-DD-SCOPE | `set_horizontal_delay` | `test_horizontal_delay_is_applied`, `test_horizontal_delay_shifts_the_captured_time_axis` |
| SCOPE-FR-022 | SCOPE-ARC-001 | SCOPE-DD-SCOPE | `set_record_length` | `test_record_length`, `test_unsupported_record_length_is_rejected` |
| SCOPE-FR-030 | SCOPE-ARC-001 | SCOPE-DD-SCOPE | `configure_edge_trigger` | `test_edge_trigger_configuration` (4) |
| SCOPE-FR-031 | SCOPE-ARC-001 | SCOPE-DD-SCOPE | `trigger_state`, `force_trigger` | `test_trigger_state_is_typed`, `test_force_trigger_completes_a_pending_acquisition` |
| SCOPE-FR-040 | SCOPE-ARC-001 | SCOPE-DD-SCOPE | `single`, `wait_for_acquisition` | `test_single_completes`, `test_busy_is_polled_until_clear` |
| SCOPE-FR-041 | SCOPE-ARC-001 | SCOPE-DD-SCOPE | `run`, `stop` | `test_run_and_stop` |
| SCOPE-FR-042 | SCOPE-ARC-001 | SCOPE-DD-SCOPE | `set_acquisition_mode` | `test_acquisition_mode_with_averaging`, `test_invalid_average_count_is_rejected` |
| SCOPE-FR-043 | SCOPE-ARC-001 | SCOPE-DD-SCOPE | `wait_for_acquisition` | `test_no_trigger_times_out_with_a_useful_message` |
| SCOPE-FR-050 | SCOPE-ARC-001 | SCOPE-DD-SCOPE | `capture`, `capture_single` | `test_all_four_channels_from_one_acquisition`, `test_record_length_and_scaling` |
| SCOPE-FR-051 | SCOPE-ARC-001 | SCOPE-DD-SCOPE | `capture(encoding, width)` | `test_two_byte_transfer`, `test_ascii_encoding_matches_binary`, `test_payload_containing_a_hash_byte_is_not_re_parsed` |
| SCOPE-FR-052 | SCOPE-ARC-001 | SCOPE-DD-SCOPE | `capture(start, stop)` | `test_partial_record_keeps_absolute_times`, `test_stop_before_start_is_rejected` |
| SCOPE-FR-053 | SCOPE-ARC-001 | SCOPE-DD-SCOPE | clipping warning in `capture` | `test_capture_reports_clipping` |
| SCOPE-FR-060 | SCOPE-ARC-001 | SCOPE-DD-SCOPE | `measure`, `measure_delay` | `TestInstrumentMeasurements` (7) |
| SCOPE-FR-061 | SCOPE-ARC-001 | SCOPE-DD-SCOPE | sentinel check in `measure` | `test_undisplayed_channel_raises` |
| SCOPE-FR-062 | SCOPE-ARC-001, ANA-ARC-002 | SCOPE-DD-SCOPE | `measure_channel_spread`, `measure_period_host` | `TestHostSideMeasurements` (6) |
| SCOPE-FR-080 | SCOPE-ARC-001 | SCOPE-DD-SCOPE | `screenshot` | `TestScreenshot` (5) |
| SCOPE-FR-081 | SCOPE-ARC-001 | SCOPE-DD-SCOPE | `screenshot(verify_format)` | `test_unsupported_format_falls_back` |
| SCOPE-FR-090 | CORE-ARC-004 | SCOPE-DD-SIM | `instruments/tek3014b/simulator.py` | `instruments/tek3014b/test_simulator.py` (19) |
| SCOPE-FR-100 | SCOPE-ARC-001 | SCOPE-DD-CLI | `instruments/tek3014b/cli.py` | `instruments/tek3014b/test_cli.py` (20) |
| SCOPE-FR-101 | SCOPE-ARC-001 | SCOPE-DD-SCOPE | `read_event_queue` override | `TestErrorHandling` (6) |

## 8. JLINK requirements to design, code and test

| Requirement | Architecture | Design unit | Source | Verifying test(s) |
|---|---|---|---|---|
| JLINK-FR-001 | JLINK-ARC-001 | JLINK-DD-GDBMI | `jlink/gdbmi.py` | `SWE4-UT-GDBMI` (37), notably `test_repeated_key_yields_every_entry`, `test_mixed_names_keep_their_keys`, `test_nested_structures`, `test_text_is_unescaped`, `test_non_mi_lines_are_ignored` |
| JLINK-FR-002 | JLINK-ARC-001 | JLINK-DD-SESSION | `jlink/session.py` | `TestCommands` (7), `TestAsyncRecords` (6), `TestDiagnostics` (3) |
| JLINK-FR-003 | JLINK-ARC-001 | JLINK-DD-SERVER | `jlink/server.py` | `TestDiscovery` (13), `TestCommandLine` (11), `TestServerOutput` (3); notably `test_windows_names_are_searched_first`, `test_install_directories_are_searched_after_path`, `test_a_host_gdb_that_cannot_debug_arm_is_refused`, `test_unattended_flags_are_present`, `test_the_server_is_not_single_run`, `test_a_missing_tool_is_reported_with_what_to_do` |
| JLINK-FR-004 | JLINK-ARC-001 | JLINK-DD-SERVER, JLINK-DD-PROBE | `GdbServer.start`, `JLinkProbe._parse_target`, `JLinkProbe.attach` | `test_an_already_listening_port_is_used`, `test_a_remote_server_is_never_spawned`, `test_a_server_that_exits_reports_its_own_output`, `test_resource_parsing`, `test_a_core_left_running_by_the_server_is_halted_on_attach`, `test_without_the_halt_the_registers_were_unreadable`, `test_halting_a_halted_core_reports_where_it_is`; bench: `qualification/2026-11-15/349_attach_halt/` |
| JLINK-FR-005 | JLINK-ARC-001 | JLINK-DD-SERVER | `GdbServer.stop`, `was_spawned` | `test_only_a_spawned_server_is_stopped`, `test_closing_is_idempotent` |
| JLINK-FR-006 | JLINK-ARC-001 | JLINK-DD-PROBE, JLINK-DD-CLI | `JLinkProbe._close`, `leave_halted` | `test_closing_leaves_the_target_running`, `test_closing_can_leave_the_target_halted`, `test_the_target_is_left_running_unless_asked` (7) |
| JLINK-FR-007 | JLINK-ARC-001 | JLINK-DD-PROBE, JLINK-DD-SEGGER, JLINK-DD-SERVER, JLINK-DD-CLI | `JLinkProbe.connect(backend=...)`, `backend_opener`, `find_jlink_commander`, `find_rtt_logger`, `--backend` | `TestSelection` (10), `TestDiscovery` (3), `TestCommandLine` (4); notably `test_gdb_is_the_default`, `test_an_unknown_backend_is_refused`, `test_the_bench_option_selects_it`, `test_the_newest_segger_release_wins`, `test_an_unknown_backend_is_a_usage_error` |
| JLINK-FR-008 | JLINK-ARC-001 | JLINK-DD-SEGGER, JLINK-DD-COMMANDER, JLINK-DD-IMAGE | `SeggerJLinkProbe`, `JLinkCommander`, `RttLoggerBackend`, `read_image` | `SWE4-UT-JLINKSEGGER` (`TestRunning`, `TestRefusals`, `TestFlashAndVerify`, `TestErase`, `TestMemory`, `TestRunControlAndClose`, `TestRtt`), `SWE4-UT-JLINKIMAGE` (15); notably `test_a_gdb_only_operation_is_refused_by_name_before_the_probe_is_used`, `test_a_range_that_does_not_read_back_fails_naming_it`, `test_an_erase_that_erased_nothing_is_caught`, `test_a_write_that_did_not_stick_raises`, `test_a_register_write_is_not_read_back`, `test_a_write_reaching_a_register_region_is_not_read_back`, `test_an_old_file_that_cannot_be_removed_is_reported_clearly`, `test_run_always_sends_go`, `test_a_halt_that_commander_s_exit_undid_raises`, `test_a_second_session_starts_on_a_fresh_file`, `test_the_logger_is_asked_to_quit_and_its_last_bytes_are_read`, `test_an_interrupted_start_stops_the_logger`, `test_closing_lets_the_core_run` |
| JLINK-FR-009 | JLINK-ARC-001 | JLINK-DD-PROBE, JLINK-DD-SEGGER, JLINK-DD-CLI | `FlashResult.backend`, `VerifyResult.backend`, `RestoreResult.backend`, `JLinkProbe.backend` | `test_gdb_results_say_gdb`, `test_segger_results_say_segger`, `test_restore_records_the_backend`, `test_info_names_the_backend`, `test_erase_names_the_backend`, `test_no_read_back_is_refused_on_gdb` |
| JLINK-FR-010 | JLINK-ARC-001 | JLINK-DD-CONST | `jlink/constants.py` | `test_limits_are_data_driven`, `test_hardware_breakpoint_limit_is_enforced`, `test_channel_beyond_the_limit_is_rejected` |
| JLINK-FR-011 | JLINK-ARC-001 | JLINK-DD-PROBE | `JLinkProbe.load_symbols` | `test_symbols_are_loaded`, `test_missing_elf_is_reported`, `test_missing_symbols_are_mentioned_in_the_error` |
| JLINK-FR-020 | JLINK-ARC-001 | JLINK-DD-PROBE | `JLinkProbe.flash` | `test_flash_reports_what_was_written`, `test_flash_resets_first_by_default`, `test_a_named_image_is_loaded_before_it_is_read`, `test_preserved_ranges_survive_the_flash`, `test_a_preserved_range_that_will_not_stick_raises`, `test_flash_result_serialises` |
| JLINK-FR-021 | JLINK-ARC-001 | JLINK-DD-PROBE | `JLinkProbe.verify`, `SectionVerdict` | `test_verify_alone_reports_mismatched_sections`, `test_verify_result_serialises` |
| JLINK-FR-022 | JLINK-ARC-001 | JLINK-DD-PROBE | `VerifyResult.matched` | `test_verification_failure_raises`, `test_an_empty_comparison_is_not_a_pass`, `test_flash_without_an_image_is_rejected` |
| JLINK-FR-023 | JLINK-ARC-001 | JLINK-DD-PROBE | `JLinkProbe.erase` | `test_erase_resets_first_and_leaves_flash_blank`, `test_an_erase_that_did_not_happen_raises`, `test_the_blank_check_can_be_skipped`, `test_erase` (CLI), `test_monitor_passthrough`, `TestExecutionModel` |
| JLINK-FR-024 | JLINK-ARC-001 | JLINK-DD-PROBE | `JLinkProbe.image_build`, over CORE-DD-FIRMWARE | `TestWhatWasFlashed` (5), `test_the_reported_version_is_recorded_as_text` |
| JLINK-FR-025 | JLINK-ARC-001 | JLINK-DD-PROBE, JLINK-DD-BACKUP | `JLinkProbe.restore`, `RestoreResult`, `NRF52_UICR`, `resolve_arguments` (lists), `load_backup`, `covered`, `not_held`, `JLinkProbe._erase_for`, `JLinkProbe._save_before_restore` | `TestRestore` (7), `test_a_list_of_images_beside_the_specification_is_found`, `test_a_list_of_files_is_resolved_item_by_item`; from a backup (#239), `TestRestoreFromABackup` (31, both backends) and `TestLoadingABackup` (8) in `SWE4-UT-JLINKBACKUP`; notably `test_a_partial_backup_is_not_erased_unless_asked`, `test_the_part_is_backed_up_first`, `test_a_failure_after_the_erase_says_how_to_recover`; on hardware, the restore from a backup on 5C168B, both backends, 2026-12-09 (SWE4-002 §9.5, JLINK-OPEN-06) |
| JLINK-FR-026 | JLINK-ARC-001 | JLINK-DD-PROBE, JLINK-DD-SEGGER, JLINK-DD-BACKUP, JLINK-DD-IMAGE, JLINK-DD-SIM | `JLinkProbe.backup`, `JLinkProbe.restore(backup=...)`, `SeggerJLinkProbe._read_twice`, `BackupResult`, `load_backup`, `write_intel_hex`, `specs/kepler_backup_restore.yaml` | `SWE4-UT-JLINKBACKUP` (70); notably `test_two_reads_that_differ_leave_no_manifest`, `test_the_part_comes_back_as_backed_up`, `test_a_tampered_file_is_refused_before_the_part_is_touched`, `test_a_region_that_does_not_come_back_is_an_error`; `test_backup_then_restore_from_it` (CLI); `TestBackupAndRestore` (4) in `SWE4-UT-KEPLERSIM`; on hardware, a copy of `specs/kepler_backup_restore.yaml` with 5C168B's parameters PASS 4/4 on both backends, 2026-12-09 (SWE4-002 §9.5, JLINK-OPEN-06) |
| JLINK-FR-030 | JLINK-ARC-001 | JLINK-DD-PROBE | `reset`, `run`, `halt`, `step` | `test_reset_halts_by_default`, `test_reset_can_leave_it_running`, `test_a_reset_without_halting_resumes_the_core`, `test_every_reset_type_leaves_the_core_halted` (2), `test_step`, `test_run_to_a_location` |
| JLINK-FR-031 | JLINK-ARC-001 | JLINK-DD-PROBE | `is_halted`, `program_counter`, `registers` | `test_program_counter_and_registers`, `test_registers_read_after_a_reset_are_the_reset_s`, `test_a_reset_flushes_gdb_s_register_cache`, `test_gdb_s_registers_are_stale_after_a_monitor_reset`, `test_halt_reports_where`, `test_monitor_go_is_refused` |
| JLINK-FR-032 | JLINK-ARC-001 | JLINK-DD-PROBE, JLINK-DD-CONST | `wait_for_halt`, `HaltReason` | `test_never_reaching_a_breakpoint_times_out`, `test_unknown_halt_reason_does_not_break_the_driver`, `test_a_halt_after_a_buffered_breakpoint_stop_reports_the_breakpoint`, `test_a_buffered_stop_is_reported_once`, `test_a_monitor_command_discards_a_buffered_stop` |
| JLINK-FR-033 | JLINK-ARC-001 | JLINK-DD-PROBE | `set_breakpoint`, `list_breakpoints`, `delete_breakpoint`, `clear_breakpoints` | `TestBreakpoints` (8), notably `test_conditional_breakpoint`, `test_temporary_breakpoint_is_marked` |
| JLINK-FR-034 | JLINK-ARC-001 | JLINK-DD-PROBE, JLINK-DD-CONST | `set_breakpoint(hardware=True)` | `test_hardware_breakpoint_limit_is_enforced` |
| JLINK-FR-035 | JLINK-ARC-001 | JLINK-DD-PROBE | `set_watchpoint` | `test_watchpoints` |
| JLINK-FR-036 | JLINK-ARC-001 | JLINK-DD-PROBE | `run_to` | `test_run_to_a_location`, `test_unreachable_location_is_reported` |
| JLINK-FR-040 | JLINK-ARC-001 | JLINK-DD-PROBE | `read_memory`, `write_memory`, `read_word`, `read_u8`, `read_u16` | `TestMemory` (7), notably `test_large_transfers_are_split`, `test_negative_size_is_rejected` |
| JLINK-FR-041 | JLINK-ARC-001 | JLINK-DD-PROBE | `read_variable`, `write_variable`, `variable_address`, `variable_size`, `_refuse_address_zero` | `TestVariables` (19), notably `test_a_structure_holding_a_string_is_a_structure`, `test_read_string`, `test_memory_agrees_with_the_variable`, `test_value_parsing`; `TestAVariableAtAddressZero` (11); bench: `qualification/2026-11-15/352_var_address_zero/` |
| JLINK-FR-042 | JLINK-ARC-001 | JLINK-DD-PROBE | `evaluate` | `test_evaluate_expression`, `test_unknown_variable_is_reported` |
| JLINK-FR-043 | JLINK-ARC-001 | JLINK-DD-PROBE | `read_integer` | `TestByteOrderedReads` (6), `test_the_identifier_comes_from_the_part` |
| JLINK-FR-045 | JLINK-ARC-001 | JLINK-DD-PROBE, JLINK-DD-GDBMI | `call_stack`, `StackFrame` | `TestCallStack` (6), notably `test_frames_innermost_first`, `test_frames_carry_source_positions` |
| JLINK-FR-050 | JLINK-ARC-001 | JLINK-DD-RTT | `jlink/rtt.py`, `RttClient.read`, `write`, `SocketRttBackend` | `test_lines_arrive_when_the_target_runs`, `test_read_returns_text`, `test_write_reaches_the_target`, `test_probe_rtt_helpers`; over a real socket: `TestRttOverASocket` (8) |
| JLINK-FR-051 | JLINK-ARC-001 | JLINK-DD-RTT | `read_lines`, `read_line`, `pending_count` | `test_reads_consume`, `test_read_line_waits`, `test_read_line_returns_none_on_timeout`, `test_pending_count`, `test_a_fragmented_line_is_assembled_by_the_client` |
| JLINK-FR-052 | JLINK-ARC-001 | JLINK-DD-RTT | `expect`, `RttTimeout` | `test_expect_finds_a_pattern`, `test_expect_timeout_reports_what_arrived`, `test_rtt_expect_through_the_probe` |
| JLINK-FR-053 | JLINK-ARC-001 | JLINK-DD-RTT | `command` | `test_command_and_reply`, `test_command_discards_older_lines` |
| JLINK-FR-054 | JLINK-ARC-001 | JLINK-DD-PROBE | `JLinkProbe.rtt_lines_within` | `TestIsItRunning` (3), `test_a_board_that_says_nothing_on_rtt` |
| JLINK-FR-055 | JLINK-ARC-001 | JLINK-DD-RTT | `start(log_path=…)`, `_history` | `test_log_file_is_written_and_flushed`, `test_log_path_is_reported`, `test_history_survives_consuming_reads`, `test_probe_rtt_log` |
| JLINK-FR-060 | JLINK-ARC-001 | JLINK-DD-TIMING, JLINK-DD-PROBE | `measure_time_between`, `TimingResult` | `test_recovers_the_exact_interval`, `test_result_records_the_method_and_clock`, `test_method_accepts_a_string` |
| JLINK-FR-061 | JLINK-ARC-001 | JLINK-DD-PROBE, JLINK-DD-CONST | `enable_cycle_counter`, `read_cycle_counter`, `_counter_delta` | `TestCycleCounter` (6), notably `test_dwt_is_enabled_first`, `test_counter_wrap_is_handled` |
| JLINK-FR-062 | JLINK-ARC-001 | JLINK-DD-TIMING | `TimingMethod.HOST_CLOCK` | `test_produces_a_figure`, `test_a_short_interval_is_flagged_untrustworthy` |
| JLINK-FR-063 | JLINK-ARC-001 | JLINK-DD-PROBE | `_measure_target_variables` | `test_from_two_variables_filled_in_by_the_firmware`, `test_reading_one_timer_at_both_points`, `test_without_any_variable_is_rejected` |
| JLINK-FR-064 | JLINK-ARC-001 | JLINK-DD-SWO, JLINK-DD-PROBE | `jlink/swo.py`, `SwoStream`, `_measure_swo` | `SWE4-UT-SWO` (20), `test_recovers_the_interval_without_halting`, `test_a_port_with_no_instrumentation_is_reported`; over a real socket: `TestSwoOverASocket` (8) |
| JLINK-FR-065 | JLINK-ARC-001 | JLINK-DD-TIMING | `resolution_seconds`, `is_trustworthy`, `halts_target` | `test_a_short_interval_is_flagged_untrustworthy`, `test_recovers_the_interval_without_halting`, `test_serialises_for_a_report` |
| JLINK-FR-066 | JLINK-ARC-001 | JLINK-DD-TIMING | `TimingResult` statistics | `test_repeat_gives_statistics`, `test_statistics_over_varying_samples`, `test_repeat_must_be_positive` |
| JLINK-FR-067 | JLINK-ARC-001 | JLINK-DD-TIMING | `TimingResult.seconds` | `test_no_samples_is_an_error_not_a_zero`, `test_repr_survives_no_samples` |
| JLINK-FR-080 | JLINK-ARC-001, RUN-ARC-001 | JLINK-DD-PROBE, RUN-DD-BENCH | `register_driver("jlink", JLinkProbe)` | `test_declared_drivers_are_checked`, `test_the_wrong_kind_of_instrument_is_reported`, `test_simulated_from_a_mapping_uses_the_right_driver` |
| JLINK-FR-081 | JLINK-ARC-001 | JLINK-DD-TIMING, JLINK-DD-PROBE | `as_dict` on every result type | `test_serialises_for_a_report`, `test_verify_result_serialises`, `test_flash_result_serialises`, `test_shipped_specifications_are_valid[firmware_timing.yaml]` |
| JLINK-FR-090 | JLINK-ARC-001 | JLINK-DD-SIM | `jlink/simulator.py` | `SWE4-UT-JLINKSIM` (33) |
| JLINK-FR-091 | JLINK-ARC-001 | JLINK-DD-SIMCOMMANDER | `SimulatedCommander` | `SWE4-UT-JLINKSEGGER` (every probe test runs its command files on it); notably `test_flash_resets_halts_loads_and_reads_every_range_back`, `test_exit_resumes_the_core_in_the_model` |
| JLINK-FR-100 | JLINK-ARC-001 | JLINK-DD-CLI | `jlink/cli.py` | `SWE4-UT-JLINKCLI` (37) |
| JLINK-FR-101 | JLINK-ARC-001 | JLINK-DD-PROBE, RUN-DD-BENCH | `JLinkProbe.connect(attach=False)`, `JLinkRttReader`, driver `jlink-rtt` | `SWE4-UT-JLINKRTTONLY` (`TestRttOnly`, 3) |
| JLINK-FR-102 | JLINK-ARC-001 | JLINK-DD-PROBE | `JLinkProbe.rtt_samples` | `SWE4-UT-JLINKRTTONLY` (`TestRttSamples`, 3) |

### JLINK non-functional

| Requirement | Evidence |
|---|---|
| JLINK-NFR-001 | `test_no_mandatory_third_party_imports` parses every module and fails on a third-party import at module level; `pyproject.toml` declares no new dependency for the driver. |
| JLINK-NFR-002 | `CORE-DD-PROCESS` uses reader threads rather than `select` (which rejects pipe handles on Windows); `select` is used only on sockets, where Windows supports it; `JLINK-DD-SERVER` searches Windows executable names first. Verified by `SWE4-UT-PROCESS`, `SWE4-UT-JLINKSOCKETS` and `test_windows_names_are_searched_first`; confirmation on a Windows host is JLINK-OPEN-01. |
| JLINK-NFR-003 | `test_resource_parsing`, `test_a_remote_server_is_never_spawned`, `test_the_host_is_an_argument`; both links are TCP by construction (AD-13). |
| JLINK-NFR-004 | `test_result_records_the_method_and_clock`, `test_serialises_for_a_report`, `test_methods_without_cycles_omit_them`, and the CLI's `warning` key (`SWE4-UT-JLINKCLI`). |

## 9. BLE requirements to design, code and test

The element spans two languages, so the *Source* column names the firmware file
where the firmware implements the requirement.

| Requirement | Architecture | Design unit | Source | Verifying test(s) |
|---|---|---|---|---|
| BLE-FR-001 | BLE-ARC-001 | BLE-DD-PROTOCOL, BLE-DD-SESSION, BLE-DD-DONGLE | `firmware/include/protocol.h`, `protocol.py`, `session.py`, `dongle.py` | `SWE4-UT-BLEPROTO` (67), `SWE4-UT-BLEFW` (17), `SWE4-UT-BLESESSION` (2: the repeated key and the trailing space), `SWE4-UT-BLE` (5: the spaced-name cases of `TestNameAndManufacturer`) |
| BLE-FR-002 | BLE-ARC-001 | BLE-DD-CMD, BLE-DD-SESSION, BLE-DD-TEST | `firmware/src/cmd_parser.c`, `session.py` | `TestCommands` (6), `test_every_command_has_a_handler_in_the_firmware`; firmware side: `SWE4-UT-FWUNIT` `test_cmd_parser` (47) |
| BLE-FR-003 | BLE-ARC-001 | BLE-DD-CDC, BLE-DD-TEST | `firmware/src/cdc_acm.c` | firmware side: `test_a_full_queue_drops_whole_lines_and_counts_them`, `test_writes_are_serialised_one_at_a_time`, `test_the_tail_of_an_over_long_command_is_not_a_command`, `test_a_refused_write_is_counted_and_reported_as_a_drop` |
| BLE-FR-004 | BLE-ARC-001 | BLE-DD-PROFILE, BLE-DD-SCANNER | `AdvertisingProfile.is_complete`, `ble_scanner_report_advertising` | `test_a_lossy_capture_is_declared`, `test_a_lossy_link_is_declared_rather_than_averaged`; firmware side: `test_a_dropped_line_is_counted_as_not_reported`, `test_the_counters_reconcile_what_was_seen_and_sent` |
| BLE-FR-005 | BLE-ARC-001, AD-33 | BLE-DD-CDC, BLE-DD-TEST | `firmware/src/cdc_acm.c` | `test_drop_notices_add_up_to_the_dongle_s_own_count`, `test_drop_notices_of_whole_runs_add_up_too`; firmware side: `test_dropped_lines_are_reported_once_the_queue_has_room`, `test_each_report_counts_only_the_lines_since_the_last`, `test_a_refused_write_is_counted_and_reported_as_a_drop`, `test_a_report_losing_its_slot_is_counted_and_reported_next` |
| BLE-FR-010 | BLE-ARC-001 | BLE-DD-TIMESTAMP, BLE-DD-TEST | `firmware/src/timestamp.c` | `test_events_arrive_on_the_nominal_interval`, `test_the_clock_advances_monotonically`; firmware side: `test_timestamp` (11), notably `test_the_counter_is_extended_past_thirty_two_bits` |
| BLE-FR-011 | BLE-ARC-001 | BLE-DD-SESSION, BLE-DD-LATENCY | `Event.host_time`, `LatencySource` | `test_host_time_is_recorded_on_every_event`, `test_both_clocks_are_recorded` |
| BLE-FR-012 | BLE-ARC-001 | BLE-DD-VERSION, BLE-DD-CMD, BLE-DD-FIRMWARE | `firmware_version.h`, `Makefile` (`manifest`), `cmd_parser_command_ver` | `TestTheDongleReportsItsBuild` (3); `firmware_version.c`'s local fallback: `test_firmware_version` (3); firmware side: `test_ver_reports_which_build_is_on_the_dongle`, `test_the_build_date_carries_no_spaces` |
| BLE-FR-013 | BLE-ARC-001 | BLE-DD-BOOTLOADER, BLE-DD-CMD | `bootloader.c`, `cmd_parser_command_dfu`, `NordicDongle.enter_dfu` | `test_the_dongle_is_asked_into_its_bootloader_first`; firmware side: `test_dfu_answers_before_it_resets` |
| BLE-FR-014 | BLE-ARC-001 | BLE-DD-FIRMWARE, BLE-DD-DONGLE, BLE-DD-CLI | `FirmwareBuild`, `FirmwareStatus`, `check_firmware`, `update_firmware`, `ensure_firmware`, `ble firmware` | `TestStatus` (8), `TestChecking` (7), `TestUpdating` (8), `TestFirmwareCommand` (5), notably `test_the_same_version_rebuilt_is_a_mismatch` and `test_a_flash_that_does_not_take_is_reported` |
| BLE-FR-020 | BLE-ARC-001 | BLE-DD-SCANNER | `firmware/src/ble_scanner.c`, `NordicDongle.scan` | `test_scan_finds_the_sensors`, `test_scanning_finds_sensors` |
| BLE-FR-021 | BLE-ARC-001 | BLE-DD-SCANNER | `ble_scanner_get`, `_sensor_from_event` | `test_a_sensor_with_no_name_is_still_listed` |
| BLE-FR-022 | BLE-ARC-001 | BLE-DD-SCANNER, BLE-DD-CONST | `ble_scanner_passes_filter`, `ScanFilter` | `test_filtering_by_name`, `test_filtering_by_signal_strength`, `test_filtering_by_address`, `test_a_name_filter_is_applied` |
| BLE-FR-023 | BLE-ARC-001 | BLE-DD-DONGLE | `NordicDongle.select` | `TestSelection` (8), notably `test_the_address_type_travels_with_the_address` |
| BLE-FR-024 | BLE-ARC-001 | BLE-DD-DONGLE | `cmd_parser_command_select` (firmware), `select` | `test_selecting_an_unknown_address_is_allowed` |
| BLE-FR-030 | BLE-ARC-001 | BLE-DD-SCANNER | `ble_scanner_report_advertising` | `test_the_events_carry_what_was_advertised`, `test_the_advertising_payload_carries_the_name` |
| BLE-FR-031 | BLE-ARC-001 | BLE-DD-PROFILE | `AdvertisingProfile` | `TestIntervals` (5), `test_the_nominal_interval_is_recovered` |
| BLE-FR-032 | BLE-ARC-001 | BLE-DD-PROFILE | `advertising_events` | `TestCoalescing` (3), `test_channels_rotate` |
| BLE-FR-033 | BLE-ARC-001 | BLE-DD-PROFILE | `expected_jitter_s`, `within_specification` | `TestJitter` (4) |
| BLE-FR-034 | BLE-ARC-001 | BLE-DD-PROFILE | `gaps`, `missed_events` | `TestMissedEvents` (5), `test_a_sensor_that_skips_beacons_is_caught` |
| BLE-FR-035 | BLE-ARC-001 | BLE-DD-PROFILE | `duty_cycle`, `reception_ratio` | `TestDutyCycleAndCounts` (4) |
| BLE-FR-036 | BLE-ARC-001 | BLE-DD-PROFILE | `as_dict`, `_require_intervals` | `test_as_dict_survives_too_few_events`, `test_a_silent_sensor_gives_no_statistics_rather_than_zero` |
| BLE-FR-025 | BLE-ARC-001 | BLE-DD-DONGLE | `strongest` | `TestStrongest` (4); `SWE4-UT-FIVEINST` (8) |
| BLE-FR-026 | BLE-ARC-001 | BLE-DD-DONGLE | `NordicDongle.select_by_name` | `test_a_name_fragment_selects_the_strongest_match`, `test_a_name_fragment_ignores_case_by_default`, `test_case_can_be_made_to_matter`, `test_a_fragment_nothing_matches_names_what_was_heard`, `test_an_empty_fragment_is_refused` |
| BLE-FR-040 | BLE-ARC-001 | BLE-DD-NUS | `firmware/src/nus_client.c`, `open_link` | `test_connect_and_disconnect`, `test_connecting_emits_the_ready_event` |
| BLE-FR-041 | BLE-ARC-001 | BLE-DD-NUS, BLE-DD-DONGLE | `nus_client_interval_us` | `test_the_connection_interval_is_recorded` |
| BLE-FR-042 | BLE-ARC-001 | BLE-DD-NUS | `nus_client_write`, `NordicDongle.write` | `test_a_write_reports_what_it_sent`, `test_binary_payloads` |
| BLE-FR-043 | BLE-ARC-001 | BLE-DD-NUS | `nus_client_command`, `NordicDongle.command` | `test_a_command_and_its_reply`, `test_a_command_reports_both_timestamps` |
| BLE-FR-044 | BLE-ARC-001 | BLE-DD-CMD | `cmd_parser_command_cmd` (firmware) | firmware `test_a_sensor_that_does_not_reply_is_a_timeout_not_a_measurement`; host side `test_an_unknown_command_still_answers` |
| BLE-FR-045 | BLE-ARC-001 | BLE-DD-DONGLE, BLE-DD-CONST | `NordicDongle._encode` | `test_an_over_long_payload_is_refused_before_sending` |
| BLE-FR-046 | BLE-ARC-001 | BLE-DD-NUS, BLE-DD-CMDARGS, BLE-DD-DONGLE | `nus_client_connect`, `cmd_args_connect`, `NordicDongle._start_connect` | `test_the_connect_window_is_sent_to_the_dongle`, `test_an_out_of_range_connect_window_is_refused_before_sending`, `test_an_older_dongle_is_sent_no_window`; firmware `test_connecting_listens_continuously_for_the_time_asked`, `test_connect_refuses_a_bad_timeout` |
| BLE-FR-047 | BLE-ARC-001 | BLE-DD-CMD, BLE-DD-CMDARGS, BLE-DD-DONGLE | `cmd_parser_command_cmd`, `cmd_args_timeout`, `NordicDongle.command` | `TestCommandTimeout` (4); firmware `test_cmd_takes_a_timeout_for_a_slow_command`, `test_cmd_refuses_a_bad_timeout` |
| BLE-FR-048 | BLE-ARC-001 | BLE-DD-DONGLE | `NordicDongle.command_expecting_disconnect`, `DisconnectSample` | `TestExpectingADisconnect` (2, `test_dongle.py`) |
| BLE-FR-049 | BLE-ARC-001 | BLE-DD-DONGLE, BLE-DD-SCRIPTRUN | `NordicDongle.open_link`, `_open_link_once`, `LinkLostError`, `_disconnect`, `_run_connect` | `test_a_sensor_that_never_links_is_reported_as_not_connected`, `test_a_link_that_never_becomes_ready_is_reported_as_linked`, `test_a_failed_link_is_closed_so_the_next_attempt_is_not_refused`, `TestLinkNotEstablished` (7), `test_each_failed_connect_attempt_is_logged`, `test_a_connect_step_makes_no_more_attempts_than_it_is_allowed` |
| BLE-FR-050 | BLE-ARC-001 | BLE-DD-NUS, BLE-DD-LATENCY | `nus_client_command`, `ResponseSample` | `test_a_command_reports_both_timestamps`, `test_a_slow_command_takes_longer` |
| BLE-FR-051 | BLE-ARC-001 | BLE-DD-LATENCY | `LatencySource.HOST` | `test_the_host_clock_can_be_asked_for`, `test_the_host_clock_resolves_a_millisecond` |
| BLE-FR-052 | BLE-ARC-001 | BLE-DD-LATENCY | `ResponseTiming` | `TestStatistics` (5), `test_a_measurable_latency` |
| BLE-FR-053 | BLE-ARC-001 | BLE-DD-LATENCY | `is_trustworthy`, `quantisation_s` | `TestTrustworthiness` (6), `test_a_latency_inside_the_connection_interval_is_flagged`, `test_cmd_warns_when_the_figure_is_not_resolvable` |
| BLE-FR-054 | BLE-ARC-001 | BLE-DD-LATENCY | `ResponseTiming._values` | `test_no_samples_is_an_error_not_a_zero` |
| BLE-FR-060 | BLE-ARC-001 | BLE-DD-SESSION | `DongleSession.log_to` | `TestLogging` (6 in the session, 4 in the driver) |
| BLE-FR-061 | BLE-ARC-001 | BLE-DD-SESSION | `_read_line`, `_write_log` | `test_non_protocol_lines_are_ignored`, `test_events_reach_the_log_too` |
| BLE-FR-062 | BLE-ARC-001 | BLE-DD-SESSION | `note`, `log_note` | `test_a_note_can_be_written`, `test_a_note_lands_in_the_log` |
| BLE-FR-070 | BLE-ARC-001 | BLE-DD-CLI | `nordic_dongle/cli.py` | `SWE4-UT-BLECLI` (18) |
| BLE-FR-071 | BLE-ARC-001 | BLE-DD-CLI | `_choose`, `_select`, `_cmd_cmd`, the `--addr`/`--select` exclusive groups in `nordic_dongle/cli.py` | `TestChoosingASensor` (16) |
| BLE-FR-080 | BLE-ARC-001, RUN-ARC-001 | BLE-DD-SIM, RUN-DD-BENCH | `simulator.py`, `register_driver("ble-dongle", …)` | `SWE4-UT-BLESIM` (37), `test_the_top_level_command_dispatches` |
| BLE-FR-100 | BLE-ARC-001, AD-23 | BLE-DD-SCRIPT | `parse_script`, `load_script`, `CommandScript` | `TestReadingTheDocument` (11), `TestTheShippedDocument` (2) |
| BLE-FR-101 | BLE-ARC-001, AD-23 | BLE-DD-SCRIPT | `ScriptStep.matches`, `ScriptStep.pattern` | `TestMatching` (6), `test_a_matching_reply_passes`, `test_a_reply_that_does_not_match_fails_and_shows_both` |
| BLE-FR-102 | BLE-ARC-001, AD-23 | BLE-DD-SCRIPTRUN | `_run_step`, `_is_no_reply` | `test_a_step_that_expected_a_reply_is_an_error`, `test_a_step_that_expected_none_is_still_only_skipped`, `test_nothing_is_recorded_as_a_response` |
| BLE-FR-103 | BLE-ARC-001, AD-23 | BLE-DD-SCRIPT | `_parse_delay`, `_run_step` delay branch | `test_a_delay_waits_and_is_skipped`, `test_the_ways_a_delay_is_written` (4) |
| BLE-FR-104 | BLE-ARC-001, AD-23 | BLE-DD-SCRIPT | `_run_step` listen branch | `test_a_command_with_nothing_promised_is_skipped_but_recorded`, `test_a_step_that_expected_none_is_still_only_skipped`, `test_the_listening_window_is_the_one_given_not_the_timeout` |
| BLE-FR-105 | BLE-ARC-001, AD-23 | BLE-DD-SCRIPT | `StepResult`, `reported_s`, `_elapsed` | `test_the_time_is_the_dongle_clock_at_ten_millisecond_resolution`, `test_the_measured_time_is_kept_beside_the_quoted_one`, `test_the_record_carries_every_column` |
| BLE-FR-106 | BLE-ARC-001, AD-23 | BLE-DD-SCRIPTRUN | `ScriptRun.result`, `passed`, `failed`, `errors`, `skipped`, `CommandScript.checks` | `test_one_failure_fails_the_run`, `test_an_error_outranks_a_failure_in_the_verdict`, `test_a_skipped_step_does_not_make_a_run_pass_on_its_own`, `test_how_many_steps_actually_check_something` |
| BLE-FR-107 | BLE-ARC-001, AD-23 | BLE-DD-SCRIPT | the refusals in `parse_script` and `_Reader` | `TestTheDocumentIsRefused` (11), `TestVariables` (9), `TestTheTimeoutColumn` (5 refusals), `test_connect_names_a_sensor`, `test_connect_has_no_expected_response` |
| BLE-FR-108 | BLE-ARC-001, AD-23 | BLE-DD-SCRIPT, BLE-DD-SESSION | `ScriptRun.markdown`, `write`; `NordicDongle.run_script`, `_note` | `TestTheReport` (7), `TestThroughTheDriver` (2), `test_the_session_log_carries_the_exchange_and_names_the_test` |
| BLE-FR-109 | BLE-ARC-001, AD-23 | BLE-DD-SCRIPTRUN | `_run_step`, `_run_connect`, `_run_disconnect`, `_result` | `TestResultsInPriorityOrder` (5), `TestASensorThatDoesNotAnswer` (4) |
| BLE-FR-110 | BLE-ARC-001, AD-23 | BLE-DD-SCRIPT | `_Reader`, `_substitute`, `parse_script(variables=)` | `TestVariables` (9), `TestTheTemplate` (2) |
| BLE-FR-111 | BLE-ARC-001, AD-23 | BLE-DD-SCRIPT, BLE-DD-SCRIPTRUN | `_interpret`, `_run_connect`, `_run_disconnect`, `CommandScript.connects` | `TestConnectAndDisconnect` (8) |
| BLE-FR-112 | BLE-ARC-001, AD-23 | BLE-DD-SCRIPT, BLE-DD-SCRIPTRUN | `_parse_timeout`, `ScriptStep.timeout_s` | `TestTheTimeoutColumn` (7) |
| BLE-FR-113 | BLE-ARC-001, AD-23 | BLE-DD-SCRIPTRUN | `ScriptStep.expects_disconnect`, `_run_expect_disconnect` | `TestExpectingADisconnect` (3, `test_script.py`) |
| BLE-FR-114 | BLE-ARC-001, AD-23 | BLE-DD-SCRIPT, BLE-DD-SCRIPTRUN | `ScriptStep.note`, `StepResult.notes` | `test_the_note_column_is_carried_to_the_result`, `test_the_report_has_response_time_result_and_note_columns` |
| BLE-FR-115 | BLE-ARC-001, AD-23 | BLE-DD-SCRIPTRUN | `EventLog` | `TestTheEventLog` (4), `test_the_event_log_is_written_where_asked` |
| BLE-FR-116 | BLE-ARC-001, AD-23 | BLE-DD-CLI | `_cmd_script` | `TestScript` (5, `test_cli.py`) |
| BLE-FR-117 | BLE-ARC-001 | BLE-DD-DONGLE | `NordicDongle.sample_command` | `SWE4-UT-BLESAMPLE` (5) |
| BLE-FR-118 | BLE-ARC-001 | BLE-DD-LATENCY | `ResponseSample.value` | `test_the_value_a_reply_reports` (4) |
| BLE-FR-119 | BLE-ARC-001, AD-23 | BLE-DD-SCRIPT, BLE-DD-SCRIPTRUN, BLE-DD-CLI | `PrefixTimeout`, `longest_prefix`, `_Reader.resolve_timeouts`, `_Reader.apply_prefix_timeout`, `_timeout_for`, `StepResult.timeout`, `_parse_timeouts` | `TestReadingTheTable` (21), `TestRunningWithIt` (8, `test_script_timeouts.py`), `test_timeout_sets_a_prefix_timeout_for_the_run`, `test_a_timeout_that_is_not_prefix_equals_ms_is_an_error` (3, `test_cli.py`) |
| BLE-FR-120 | BLE-ARC-001, RUN-ARC-001 | BLE-DD-KEPLERSIM, BLE-DD-SIMWORLD, BLE-DD-SIM | `simulated/kepler.py`, `simulated/world.py`, `KeplerResponder`, `SimulatedGpd.terminal_volts`, `SimulatedJLink.periodic_rtt`, `simulated_target` | `SWE4-UT-KEPLERSIM` (11, `test_kepler_simulated.py`) |
| BLE-FR-121 | BLE-ARC-001 | BLE-DD-DFU, BLE-DD-DFUHOST, BLE-DD-DFUSIM | `dfu_client.c`, `cmd_dfu.c`, `dfu.py` (`SecureDfu`, `load_package`), `NordicDongle.send_package`, `SimulatedBootloader` | `SWE4-UT-BLEDFU` (47, `test_dfu.py`), `SWE4-UT-BLESIM`: `TestDfuPieces` (5), `test_dfu_client` (19), `test_cmd_dfu` (8) |
| BLE-FR-122 | BLE-ARC-001 | BLE-DD-DONGLE | `NordicDongle.poll_states`, `_state_of`, `_sleep_until`, `_poll_slots`, `_next_slot`, `_poll_once` | `SWE4-UT-BLESAMPLE`: `TestPollStates` (12), `TestPollStatesSchedule` (4) |
| BLE-FR-123 | BLE-ARC-001 | BLE-DD-SESSION, BLE-DD-DONGLE | `Event.monotonic_s`, `DongleSession.last_disconnect_s`, `NordicDongle.link_times` | `SWE4-UT-BLE`: `TestLinkTimes` (5); `SWE4-UT-KEPLERSIM`: a frame timed from the link closing (1) |
| BLE-FR-090 | BLE-ARC-001 | BLE-DD-BUILD | `firmware/ses/*.emProject`, `firmware/Makefile`, `firmware/gcc/*.ld`, `firmware/scripts/{package_dfu,compile_check}.*`, `.github/workflows/firmware.yml` | `compile_check.sh` compiles every unit against real SDK headers (ETB-SWE4-002 §7.5); the workflow builds, links, sizes and packages against SDK 17.1.0 (§7.6, BLE-OPEN-01 discharged); flashing remains a bench confirmation item (CON-07) |

### BLE non-functional

| Requirement | Evidence |
|---|---|
| BLE-NFR-001 | `test_no_dynamic_allocation` parses every firmware source; buffers are `PROTO_MAX_*` sized; no recursion by inspection; `compile_check.sh` compiles the whole firmware with `-Wall -Wextra` and no warnings; `SWE4-UT-FWUNIT` exercises the bounded buffers at their limits. |
| BLE-NFR-006 | `SWE4-UT-FWUNIT`: 197 cases run the firmware's own sources on a host, with no dongle, SDK or toolchain; `firmware/nordic_dongle/Makefile` builds it headlessly, and `.github/workflows/firmware.yml` does both on every push touching `firmware/**`. |
| BLE-NFR-002 | `BLE-DD-CDC`: the radio event handler queues and returns. `test_cdc_acm` proves the queue never blocks and that every path leaves its critical region; behaviour under load on the part is a bench confirmation item (BLE-OPEN-02). |
| BLE-NFR-003 | `SWE4-UT-BLEFW`: the header is parsed and compared with the driver's constants - commands, argument bounds, handlers, events, error codes, limits, version. |
| BLE-NFR-004 | `test_no_mandatory_third_party_imports`; pyserial is the `serial` extra, imported inside `_open_link`. |
| BLE-NFR-005 | `test_the_dongle_clock_is_the_default`, `test_as_dict_carries_the_figure_and_its_caveats`, and the CLI's `warning` key. |

## 10. S2LP requirements to design, code and test

| Requirement | Architecture | Design unit | Source | Verifying test(s) |
|---|---|---|---|---|
| S2LP-FR-001 | S2LP-ARC-001, AD-20 | S2LP-DD-SESSION, -CONST | `session.py`, `constants.COMMANDS` | `TestConnection` (9), `TestFraming` (5) |
| S2LP-FR-002 | S2LP-ARC-001 | S2LP-DD-PROTOCOL | `format_command` | `TestFormattingCommands` (12) |
| S2LP-FR-003 | S2LP-ARC-001 | S2LP-DD-SESSION | `read_reply` brace depth | `test_a_reply_spread_over_several_lines`, `test_a_reply_that_never_closes_is_a_timeout_that_says_what_arrived`, `test_nested_braces_do_not_end_the_reply_early` |
| S2LP-FR-004 | S2LP-ARC-001 | S2LP-DD-PROTOCOL | `Reply.hex_number`, `_NUMBER` | `test_a_hex_tag_has_no_0x_in_front_of_it`, `test_every_line_is_kept_verbatim`, `test_output_before_the_reply_is_kept_not_swallowed` |
| S2LP-FR-005 | S2LP-ARC-001 | S2LP-DD-SESSION | `S2lpSession.stop` | `TestStopping` (2), `test_the_stop_character_is_not_a_command` |
| S2LP-FR-010 | S2LP-ARC-001 | S2LP-DD-S2LP, -REGS | `read_register(s)`, `write_register(s)` | `TestRegisters` (12) |
| S2LP-FR-011 | S2LP-ARC-001 | S2LP-DD-REGS | `registers.py` | `SWE4-UT-S2LPREG` (34), notably `TestTheTableItself` (9) |
| S2LP-FR-012 | S2LP-ARC-001 | S2LP-DD-REGS, -S2LP | `Field.insert`, `write_field` | `TestFields` (4 driver, 7 map), notably `test_writing_a_field_leaves_the_rest_of_the_register_alone` |
| S2LP-FR-013 | S2LP-ARC-001 | S2LP-DD-S2LP | `write_registers` access check | `test_a_read_only_register_is_refused_rather_than_ignored`, `test_a_write_to_a_read_only_register_is_ignored` |
| S2LP-FR-014 | S2LP-ARC-001 | S2LP-DD-S2LP, -REGS | `read_all_registers`, `dump_registers`, `contiguous_runs` | `test_read_all_registers_is_not_123_round_trips`, `test_the_dump_names_registers_and_decodes_fields`, `test_what_has_been_changed_is_the_short_answer` |
| S2LP-FR-015 | S2LP-ARC-001 | S2LP-DD-S2LP | address check in `read_registers` | `test_a_mis_framed_reply_is_caught_not_believed`, `test_a_short_reply_is_caught` |
| S2LP-FR-016 | S2LP-ARC-001 | S2LP-DD-S2LP, -CONST | `strobe`, `Strobe` | `TestStrobes` (5) |
| S2LP-FR-017 | S2LP-ARC-001 | S2LP-DD-CONFIG | `parse_register_file`, `load_register_file` | `TestParsingWhatPeopleWrite` (11), `TestLoadingFromDisk` (3) |
| S2LP-FR-018 | S2LP-ARC-001 | S2LP-DD-CONFIG | the refusals in `parse_register_file` | `TestRefusingWhatIsWrong` (8), `test_an_empty_file_is_refused` |
| S2LP-FR-019 | S2LP-ARC-001 | S2LP-DD-CONFIG, -S2LP | `apply_configuration`, `verify_configuration`, `ConfigurationCheck` | `TestApplyingToARadio` (5), `TestVerifyingAgainstARadio` (8), notably `test_a_loose_check_ignores_what_the_file_does_not_name` and `test_a_strict_check_does_not` |
| S2LP-FR-021 | S2LP-ARC-001 | S2LP-DD-CONFIG, -S2LP | `_reset_mode`, `_reset_before_configuring`, `power_cycle` | `TestStartingFromAKnownState` (9), notably `test_a_reset_that_did_not_take_stops_before_writing`; `test_the_reset_strobe_does_not_restore_register_defaults`, `test_the_reset_strobe_leaves_the_register_file_alone` |
| S2LP-FR-020 | S2LP-ARC-001 | S2LP-DD-CONFIG, -S2LP | `format_register_file`, `save_configuration` | `TestWritingAFileBack` (4), `TestCapturingFromARadio` (3) |
| S2LP-FR-030 | S2LP-ARC-001 | S2LP-DD-S2LP | `configure_radio` and the radio properties | `TestRadioConfiguration` (12) |
| S2LP-FR-031 | S2LP-ARC-001 | S2LP-DD-S2LP | `configure_radio` returns `radio_info()` | `test_configure_returns_what_the_radio_says_afterwards` |
| S2LP-FR-032 | S2LP-ARC-001 | S2LP-DD-S2LP, -CONST | `_check_frequency`, `BOARDS`, `SYNTH_BANDS` | `test_a_frequency_outside_the_board_s_band_is_refused` (3), `test_a_frequency_no_s2lp_can_tune_is_refused` (3) |
| S2LP-FR-033 | S2LP-ARC-001 | S2LP-DD-S2LP | `_post_open`, `_read_identity`, `board`, `band` | `test_connecting_configures_nothing`, `test_the_board_is_not_invented`, `test_a_named_board_brings_its_band`, `test_the_band_comes_from_the_named_board` |
| S2LP-FR-035 | S2LP-ARC-001 | S2LP-DD-EEPROM, -S2LP | `eeprom.py`, `_read_eeprom`, `_check_board_against_eeprom`, `band` | `SWE4-UT-S2LPEEPROM` (13) |
| S2LP-FR-034 | S2LP-ARC-001 | S2LP-DD-S2LP | `rssi_dbm_from_register` | `TestRssiConversion` (3), `test_the_rssi_is_encoded_as_the_register_encodes_it` |
| S2LP-FR-040 | S2LP-ARC-001 | S2LP-DD-TRAFFIC, -PACKETS | `transmit`, `transmit_batch` | `TestTransmit` (5) |
| S2LP-FR-041 | S2LP-ARC-001 | S2LP-DD-TRAFFIC, -PACKETS | `receive`, `Packet` | `TestReceive` (4), notably `test_nothing_on_the_air_returns_none_not_an_empty_packet` |
| S2LP-FR-042 | S2LP-ARC-001 | S2LP-DD-TRAFFIC | `capture(continuous=True)`, `_capture_batch` | `test_a_batch_capture_is_not_gap_free`, `test_a_batch_capture_asks_for_the_early_re_arm` |
| S2LP-FR-043 | S2LP-ARC-001, AD-20 | S2LP-DD-PACKETS | `Capture.gaps`, `rearm`, `is_continuous` | `test_a_polled_capture_reports_its_gaps`, `test_a_single_reception_is_continuous` |
| S2LP-FR-044 | S2LP-ARC-001 | S2LP-DD-PACKETS | `Capture.stopped_early` | `test_a_capture_that_gets_nothing_says_so_rather_than_failing` |
| S2LP-FR-045 | S2LP-ARC-001 | S2LP-DD-SESSION | `S2lpSession.log_to` | `TestLogging` (5 session), `test_the_session_log_carries_both_directions` |
| S2LP-FR-046 | S2LP-ARC-001 | S2LP-DD-PACKETS | `PacketLog` | `TestLogs` (6), notably `test_a_truncated_packet_log_still_reads` |
| S2LP-FR-047 | S2LP-ARC-001 | S2LP-DD-TRAFFIC | `stream`, `_stream_batch`, `_stream_polled`, `_annotate`, `FRAME_REGISTERS` | `TestBatchStream` (9), notably `test_it_is_the_default_and_starts_the_loop_once` and `test_a_caller_that_stops_iterating_stops_the_board`; `TestStream` (9), notably `test_each_frame_carries_the_registers_read_after_it` |
| S2LP-FR-048 | S2LP-ARC-001 | S2LP-DD-TRAFFIC | `prepare_traffic`, `_check_tx_source` | `TestTheInterrupt` (8) |
| S2LP-FR-049 | S2LP-ARC-001 | S2LP-DD-PREAMBLE, -TRAFFIC | `preamble.py`, `_enable_pqi`, `measure_preamble`, `check_preamble`; `specs/kepler_preamble.yaml` | `SWE4-UT-S2LPPREAMBLE` (15), `TestPreamble` (7), `TestPreambleCommand` (3) |
| S2LP-FR-070 | S2LP-ARC-001 | S2LP-DD-KEPLER | `decode_kepler_frame` | `SWE4-UT-S2LPKEPLER` (91) |
| S2LP-FR-071 | S2LP-ARC-001 | S2LP-DD-PACKETS, -TRAFFIC | `Packet.registers`, `decoded`, `decode_error` | `test_raw_and_decoded_are_one_record`, `test_a_frame_that_will_not_decode_keeps_its_bytes` |
| S2LP-FR-072 | S2LP-ARC-001 | S2LP-DD-TRAFFIC | `S2lpDevkit.kepler_samples` | `SWE4-UT-S2LPSAMPLES` (6) |
| S2LP-FR-073 | S2LP-ARC-001 | S2LP-DD-TRAFFIC | `S2lpDevkit.kepler_frame` | `SWE4-UT-S2LPFRAME` (10) |
| S2LP-FR-085 | S2LP-ARC-001 | S2LP-DD-TRAFFIC, S2LP-DD-SESSION, CORE-DD-MOCK | `_put_aside`, `_take_set_aside`, `kepler_frame(since_last=...)`, `S2lpSession.commands_sent`, `MockTransport.write` | `TestConsecutiveCalls` (7), `test_the_mock_keeps_undelivered_output_on_such_a_write`, `test_an_ordinary_write_to_the_mock_drops_undelivered_output` |
| S2LP-FR-086 | S2LP-ARC-001 | S2LP-DD-TRAFFIC, S2LP-DD-SESSION | `_turn_report_all_on`, `_own_stop_at`, `CLEAN_STOP_IRQS`, `_ready_for_receive`, `S2lpSession.last_stop_acknowledged` | `TestRearmBetweenReceives` (7) |
| S2LP-FR-087 | S2LP-ARC-001, BLE-ARC-001 | S2LP-DD-SIM, BLE-DD-KEPLERSIM, BLE-DD-SIMWORLD | `SimulatedS2lp._listen`, `SimulatedS2lp._hears`, `S2lpDevkit.connect(simulated_targets=...)`, `KeplerSensorModel.transmit`, `version_frame`, `alive_frame`, `KEPLER_433_TRANSMITTER`, `Air`, `air` | `test_every_step_passes` (4), `TestBrokenRadioFactsAreNoticed` (15), `test_a_shipped_specification_runs_the_same_from_outside_the_checkout` (Kepler cases), `test_simulated_air.py`: `TestHearing` (87), `TestAir` (4), `TestSensorRadio` (2), `TestBenchOption` (4) |
| S2LP-FR-088 | S2LP-ARC-001 | S2LP-DD-PACKETS, S2LP-DD-TRAFFIC, ANA-DD-FRAMES, ANA-DD-SAMPLES | `Packet.monotonic_s`, `S2lpDevkit.dut_frame(where=...)`, `dut_samples(where=...)`, `SampleSet.instants`, `field_value`, `matches`, `check_where` | `SWE4-UT-S2LPMEASURES`: `TestFieldsAndFilters` (7), `TestActions` (5) |
| S2LP-FR-089 | S2LP-ARC-001 | S2LP-DD-MEASURES, ANA-DD-FRAMES | `S2lpDevkit.dut_intervals`, `_frames_for`, `intervals`, `transmissions`, `frames_from_log` | `SWE4-UT-S2LPMEASURES`: `TestIntervals` (20), `TestPacketLog` (10), `TestActions` (2) |
| S2LP-FR-090 | S2LP-ARC-001 | S2LP-DD-MEASURES, ANA-DD-FRAMES | `S2lpDevkit.dut_census`, `census` | `SWE4-UT-S2LPMEASURES`: `TestCensus` (5), `TestActions` (1) |
| S2LP-FR-091 | S2LP-ARC-001 | S2LP-DD-MEASURES, ANA-DD-FRAMES, S2LP-DD-KEPLER | `S2lpDevkit.dut_transmissions`, `compare_copies`, Kepler `frame_positions` | `SWE4-UT-S2LPMEASURES`: `TestCopies` (16), `TestFramePositionsHook` (3), `TestActions` (2), the specification case (1) |
| S2LP-FR-092 | S2LP-ARC-001 | S2LP-DD-MEASURES, ANA-DD-FRAMES | `S2lpDevkit.dut_distinct`, `distinct_per_group` | `SWE4-UT-S2LPMEASURES`: `TestDistinctPerGroup` (5) |
| S2LP-FR-093 | S2LP-ARC-001, AD-32 | S2LP-DD-KITFW | `firmware/s2lp_kit/Makefile`, `src/startup.c`, `stm32l053r8.ld`, `src/l053.h` | `firmware.yml` job `s2lp-kit-firmware` (build); inspection: no ST source in `firmware/s2lp_kit`, recorded in the round-1 review of PR #348 |
| S2LP-FR-094 | S2LP-ARC-001, AD-32 | S2LP-DD-KITFW | `cmd_handle_line`, `s2lp_read`, `s2lp_write`, `s2lp_command` | `SWE4-UT-S2LPKITFW`: `test_id_names_firmware_protocol_and_silicon`, `test_wr_then_rd`, `test_bad_arguments_are_refused`, `test_cmd_strobes_and_reports_status`, `test_sdn`, `test_receiving_refuses_register_access_but_answers_stat`, `test_rx_stop_sends_what_is_queued_before_its_answer`, `test_a_line_too_long_is_refused`, `test_tx_sends_and_answers_ok`; bench: `84_kit_firmware/r1_check/` |
| S2LP-FR-095 | S2LP-ARC-001, AD-32 | S2LP-DD-KITFW | `rx_start`, `rx_on_irq`, `hal_exti0_1_isr`, `cmd_format_record` | `SWE4-UT-S2LPKITFW`: `test_start_routes_nirq_masks_irqs_and_arms`, `test_a_frame_is_queued_with_time_and_registers_then_rearmed`, `test_a_full_fifo_is_read_whole`, `test_a_count_beyond_the_fifo_is_held_to_it`, `test_a_discarded_reception_is_queued_as_a_rejection`, `test_an_interrupt_with_nothing_asked_for_changes_nothing`, `test_record_lines`; bench: `qualification/2026-11-14/84_kit_firmware/` |
| S2LP-FR-096 | S2LP-ARC-001, AD-32 | S2LP-DD-KITFW | `ring_claim`, `rx_frames`, `rx_rejects`, `ring_overflows` | `SWE4-UT-S2LPKITFW`: `test_a_full_queue_counts_overflows_and_keeps_numbering`, `test_restart_resets_counters_and_numbering` |
| S2LP-FR-097 | S2LP-ARC-001, AD-32 | S2LP-DD-KITFW | `rx_deaf_max_us` | `SWE4-UT-S2LPKITFW`: `test_the_longest_deaf_time_is_kept`; bench: 393 µs in `rx_run2` |
| S2LP-FR-098 | S2LP-ARC-001, AD-32 | S2LP-DD-KITHOST, S2LP-DD-SESSION | `probe`, `KitFirmwareMixin._choose_session`, `KitSession` (`execute`, `send`, `read_reply` refused), `S2lpSession.adopt_log`, `FIRMWARES` | `SWE4-UT-S2LPKITHOST`: `TestChoosingTheFirmware` (20), `test_st_commands_are_refused_naming_the_firmware`, `test_protocol_1_refuses_it_naming_the_firmware`; `SWE4-UT-S2LPSESSION`: `TestMatchingAnErrorToItsCommand` (11); bench: `qualification/2026-11-14/84_kit_driver/` (`st_probe/`, `run1/`, `after_restore_info.json`), `qualification/2026-12-10/465_kit_probe/` (the first connection after flashing), `qualification/2026-12-11/483_st_first_command/` (a board left inside ST's receive loop, a partial command line) |
| S2LP-FR-099 | S2LP-ARC-001, AD-32 | S2LP-DD-KITHOST | `KitSession.read`, `.write`, `.command`, `.shutdown`, `_read_kit_identity`, `_shutdown` | `SWE4-UT-S2LPKITHOST`: `test_registers_read_and_write`, `test_a_long_read_is_split_to_the_firmware_limit`, `test_a_strobe_and_a_power_cycle`, `test_an_err_answer_is_a_protocol_error`, `test_the_kit_firmware_is_found_by_asking`; bench: `qualification/2026-11-14/84_kit_driver/` (94 registers written and read back) |
| S2LP-FR-100 | S2LP-ARC-001, AD-32 | S2LP-DD-KITHOST, S2LP-DD-TRAFFIC | `stream`, `_stream_kit`, `_stop_kit`, `_kit_packet`, `_interpret_registers`, `kit_counters` | `SWE4-UT-S2LPKITHOST`: `TestStream` (13), `TestLines` (9); bench: `qualification/2026-11-14/84_kit_driver/` (`run1/`: 115 records, no gap, 24 frames decoded with their registers) |
| S2LP-FR-101 | S2LP-ARC-001, AD-32 | S2LP-DD-KITFW, S2LP-DD-KITHOST, S2LP-DD-TRAFFIC | `tx_send`, `cmd_handle_line` (`tx`), `KitSession.transmit`, `KitSession.can_transmit`, `TrafficMixin.transmit`, `_transmit_kit`, `KitFirmwareMixin.can_transmit`, `SimulatedKitFirmware` (`tx`) | `SWE4-UT-S2LPKITFW`: `test_tx.c` (10), `test_tx_takes_128_bytes_and_no_more`, `test_tx_timeout_and_fifo_error_are_answered`, `test_tx_refused_while_receiving_then_receiving_works`, `test_tx_in_shutdown_is_answered_at_once`, `test_tx_with_the_radio_not_ready_is_refused`; `SWE4-UT-S2LPKITHOST`: `TestTransmit` (21), `test_an_err_answer_carries_the_firmware_text`; bench, partly verified: the radio reported each packet sent; reception of a kit packet not shown: `qualification/2026-12-09/463_kit_tx/` (`tx` of 1, 20 and 128 bytes, the driver's `transmit`, `tx` refused while receiving, a receive after the transmits) |
| S2LP-FR-080 | S2LP-ARC-001 | S2LP-DD-S2LP, S2LP-DD-PACKETS | `S2lpDevkit._record`, `log_event`, `Packet.decoder`, `Registry.decoder_name` | `TestDriverRecords` (2); `SWE4-UT-PLUGINS`: `test_the_driver_records_the_decoder_s_name` |
| S2LP-FR-081 | S2LP-ARC-001 | S2LP-DD-KEPLER | `CONFIG_PARAMETERS`, `config_parameter`, `name_config`, `permute_poly_any_size` | `TestParameters` (10), `test_a_config_frame_names_its_parameters` |
| S2LP-FR-082 | S2LP-ARC-001 | S2LP-DD-KEPLER | `twf_sample`, `permute_poly`, `odr_hz` | `TestPolynomial` (2), `TestWaveform` (2), `test_odr_codes` |
| S2LP-FR-083 | S2LP-ARC-001 | S2LP-DD-KEPLER | `_response`, `reset_reasons`, `PCB_VERSIONS`, `SENSOR_PHASES`, `PRODUCTS` | `test_response`, `test_a_hires_response_times_in_microseconds`, `test_a_config_response_carries_id_value_pairs`, `test_an_empty_config_response_is_fourteen_bytes`, `test_reset_reasons`, `test_version_names_its_reset_reason_and_pcb`, `test_alive_names_its_phase` |
| S2LP-FR-084 | S2LP-ARC-001 | S2LP-DD-S2LP | `S2lpDevkit.read_setup` | `TestDriver` (2) |
| S2LP-FR-050 | S2LP-ARC-001 | S2LP-DD-SIM | `simulator.py`, `register_driver("s2lp", …)` | `SWE4-UT-S2LPSIM` (25), `test_correct_driver_per_alias` |
| S2LP-FR-060 | S2LP-ARC-001 | S2LP-DD-CLI | `cli.py` | `SWE4-UT-S2LPCLI` (25) |

### S2LP non-functional

| Requirement | Evidence |
|---|---|
| S2LP-NFR-001 | `test_no_mandatory_third_party_imports`; the kit reaches its port through CORE-DD-SERIAL, whose pyserial import is inside `_open_link`. |
| S2LP-NFR-002 | No file in this repository is derived from ST source by copying: the register map holds addresses, reset values, field names and bit positions, and no vendor prose. `docs/s2lp/S2LP_Devkit_Notes.md` §6 records how it was cross-checked and under what terms. |
| S2LP-NFR-003 | `Packet.board_time_us` is named for its unit and its clock, measured on a kit as microseconds (#76); `Capture.gaps` and `rearm` state how a capture was taken. The timer's resolution and its 71.6-minute wrap are stated in `packets.py`, in SWE.3 and in the notes. |
| S2LP-NFR-004 | `test_connecting_configures_nothing`; transmission is only `transmit`/`transmit_batch`, each an explicit call. |
| S2LP-NFR-005 | `firmware/s2lp_kit/Makefile` and `test/CMakeLists.txt` compile with the warnings as errors; `style.yml` step "Run CStyleCheck (S2-LP kit firmware)" with `fail-on: info`. |

## 11. PSU requirements to design, code and test

| Requirement | Architecture | Design unit | Source | Verifying test(s) |
|---|---|---|---|---|
| PSU-FR-001 | PSU-ARC-001 | PSU-DD-PSU | `set_voltage`, `set_current_limit`, `voltage_setpoint`, `current_limit` | `TestSetting` (8) |
| PSU-FR-002 | PSU-ARC-001 | PSU-DD-PSU, PSU-DD-CONST | `_check_range` | `test_an_impossible_voltage_is_refused_before_it_is_sent` (3), `test_an_impossible_current_limit_is_refused` (2), `test_an_out_of_range_setting_is_rejected_and_the_setpoint_kept` |
| PSU-FR-003 | PSU-ARC-001 | PSU-DD-PSU | `_quantise` | `test_the_setpoint_read_back_agrees_to_the_read_back_resolution`, `test_a_value_between_steps_is_rounded_as_the_supply_rounds_it` |
| PSU-FR-004 | PSU-ARC-001 | PSU-DD-PSU | `_check_channel` | `test_a_channel_that_does_not_exist_is_named` (4), `test_a_channel_that_does_not_exist_is_refused` |
| PSU-FR-005 | PSU-ARC-001 | PSU-DD-PSU | `configure_channel` | `test_configure_sets_the_limit_before_the_voltage` |
| PSU-FR-006 | PSU-ARC-001, AD-21 | PSU-DD-PSU | `_check_tracking`, called from `set_voltage`, `set_current_limit`, `output_on`, `output_off`; `SimulatedGpd._set` and `_follow` model the supply's silence | `TestTracking` (14 in `test_psu.py`), `TestTracking` (10 in `test_simulator.py`) |
| PSU-FR-010 | PSU-ARC-001 | PSU-DD-PSU | `measure_voltage`, `measure_current`, `_parse_reading` | `TestMeasuring` (8) |
| PSU-FR-011 | PSU-ARC-001 | PSU-DD-PSU | `ChannelReading.power`, `measure_power` | `test_power_is_derived_from_both_readings` |
| PSU-FR-012 | PSU-ARC-001 | PSU-DD-PSU | `read_channel`, `read_all` | `test_read_channel_gathers_everything_at_once`, `test_read_all_covers_every_channel` |
| PSU-FR-020 | PSU-ARC-001 | PSU-DD-PSU, PSU-DD-SIM | `ChannelReading.mode`, `channel_mode` | `TestCurrentLimit` (5), notably `test_the_rail_is_below_its_setpoint_there` |
| PSU-FR-021 | PSU-ARC-001 | PSU-DD-PSU, PSU-DD-CONST | `status`, `SupplyStatus` | `TestStatus` (6) |
| PSU-FR-022 | PSU-ARC-001 | PSU-DD-PSU | `status` length check | `test_a_short_reply_blames_the_line_rate` |
| PSU-FR-023 | PSU-ARC-001 | PSU-DD-PSU | `ChannelReading.regulated` | `test_regulated_is_the_question_a_test_actually_means` |
| PSU-FR-024 | PSU-ARC-001 | PSU-DD-PSU | `read_event_queue` | `TestErrors` (6) |
| PSU-FR-030 | PSU-ARC-001, AD-19 | PSU-DD-PSU | `output_on`, `output_off`, `set_output`, `is_output_on` | `TestOutputSwitching` (11), notably `test_switching_a_channel_off_parks_it_at_zero_volts` |
| PSU-FR-031 | PSU-ARC-001, AD-19 | PSU-DD-PSU | `_parked` | `test_the_setpoint_survives_being_switched_off` |
| PSU-FR-032 | PSU-ARC-001, AD-19 | PSU-DD-PSU | `set_voltage` parked branch | `test_setting_a_voltage_on_a_parked_channel_does_not_energise_it`, `test_and_that_new_setpoint_is_what_comes_up` |
| PSU-FR-033 | PSU-ARC-001 | PSU-DD-PSU | `set_current_limit` | `test_the_current_limit_is_not_parked` |
| PSU-FR-034 | PSU-ARC-001, AD-19 | PSU-DD-PSU | `output_off` | `test_the_last_channel_off_opens_the_real_switch` |
| PSU-FR-035 | PSU-ARC-001 | PSU-DD-PSU | `all_outputs_on`, `all_outputs_off` | `test_all_outputs_off_really_switches_off`, `test_all_outputs_on_restores_every_parked_channel` |
| PSU-FR-040 | PSU-ARC-001 | PSU-DD-PSU | `_post_open`, `_read_identity` | `test_connecting_changes_nothing`, `test_it_knows_the_output_was_already_on`, `TestConnection` (7) |
| PSU-FR-041 | PSU-ARC-001 | PSU-DD-PSU, PSU-DD-CONST | `_pace`, `_default_command_interval` | `TestPacing` (7) |
| PSU-FR-042 | PSU-ARC-001 | PSU-DD-PSU | `_normalise_resource` | `test_a_bare_port_name_is_a_serial_port`, `test_resource_forms` (5) |
| PSU-FR-043 | PSU-ARC-001 | PSU-DD-PSU | `reset` | `TestReset` (3) |
| PSU-FR-044 | PSU-ARC-001 | PSU-DD-PSU | `measure_voltage`, `measure_current` | `test_the_supply_s_voltage_and_current`, `test_a_channel_reading_logs_both` |
| PSU-FR-050 | PSU-ARC-001 | PSU-DD-SIM | `simulator.py`, `register_driver("gpd3303d", …)` | `SWE4-UT-PSUSIM` (20), `test_correct_driver_per_alias` |
| PSU-FR-060 | PSU-ARC-001 | PSU-DD-CLI | `cli.py`, including the current-limit and tracking notes in `_cmd_read` | `SWE4-UT-PSUCLI` (23), notably `TestTrackingIsVisibleWhenReading` (3) |

### PSU non-functional

| Requirement | Evidence |
|---|---|
| PSU-NFR-001 | `test_no_mandatory_third_party_imports`; the supply reaches its port through CORE-DD-SERIAL, whose pyserial import is inside `_open_link`. |
| PSU-NFR-002 | `test_set_does_not_switch_the_output_on`, `test_setting_a_voltage_on_a_parked_channel_does_not_energise_it`, `test_connecting_changes_nothing`. Energising is always an explicit call. |
| PSU-NFR-003 | Volts, amps and watts throughout; `ChannelReading` carries `mode`, and `read` on the command line warns when a channel is in current limit. |

## 12. DMM requirements to design, code and test

| Requirement | Architecture | Design unit | Source | Verifying test(s) |
|---|---|---|---|---|
| DMM-FR-001 | DMM-ARC-001 | DMM-DD-CONST, DMM-DD-DMM | `connect`, `DEFAULT_BAUDRATE`, `BYTESIZE`, `PARITY`, `STOPBITS` | `test_the_handshake_lines_are_driven_for_a_serial_port` |
| DMM-FR-002 | DMM-ARC-001, CORE-ARC-002 | DMM-DD-DMM, `transport.serial_port` | `connect`, `SerialTransport._open_link` | `test_the_handshake_lines_are_driven_for_a_serial_port`, `test_requested_states_are_applied_after_opening` |
| DMM-FR-003 | DMM-ARC-001 | DMM-DD-DMM | `connect` (`dsrdtr=False`) | `test_the_handshake_lines_are_driven_for_a_serial_port` |
| DMM-FR-004 | DMM-ARC-001 | DMM-DD-DMM | `_normalise_resource` | `test_a_bare_port_name_is_a_port_not_a_host` |
| DMM-FR-005 | DMM-ARC-001 | DMM-DD-DMM | `_read_identity` | `test_identity_comes_from_the_driver`, `test_info_says_the_identity_is_the_driver_s_own` |
| DMM-FR-006 | DMM-ARC-001 | DMM-DD-DMM | `_post_open`, `remote` | `test_connecting_enters_remote_mode`, `test_remote_mode_can_be_declined` |
| DMM-FR-007 | DMM-ARC-001 | DMM-DD-DMM | `local` | `test_going_local_stops_the_stream` |
| DMM-FR-008 | DMM-ARC-001 | DMM-DD-DMM | `_post_open` | `test_connecting_does_not_touch_the_operate_key`, `test_operate_toggles_rather_than_switching_on` |
| DMM-FR-009 | DMM-ARC-001 | DMM-DD-DMM | `read` | `test_a_silent_meter_names_both_states_that_cause_it` |
| DMM-FR-010 | DMM-ARC-001 | DMM-DD-PROTO | `find_frame_start`, `FrameAssembler.frames` | `test_complete_frames_are_recovered_from_a_stream`, `test_a_partial_frame_is_held_until_the_rest_arrives` |
| DMM-FR-011 | DMM-ARC-001 | DMM-DD-PROTO | `decode` | `test_decoding_from_the_wrong_offset_is_refused`, `test_a_short_frame_is_refused` |
| DMM-FR-012 | DMM-ARC-001 | DMM-DD-PROTO, DMM-DD-CONST | `digits_text`, `SEGMENT_PATTERNS` | `TestSegmentDecoding` (13) |
| DMM-FR-013 | DMM-ARC-001 | DMM-DD-PROTO | `digits_text` | `test_an_unknown_pattern_is_marked_not_dropped` |
| DMM-FR-014 | DMM-ARC-001 | DMM-DD-PROTO | `decode` | `test_ac_is_reported`, `TestScaling` (9) |
| DMM-FR-015 | DMM-ARC-001 | DMM-DD-PROTO | `unit_and_scale` | `TestScaling` (9) |
| DMM-FR-016 | DMM-ARC-001 | DMM-DD-PROTO | `unit_and_scale` | `test_the_four_hundred_ohm_range_is_not_scaled`, `test_every_other_ohms_range_displays_kilohms` (3) |
| DMM-FR-017 | DMM-ARC-001 | DMM-DD-PROTO | `unit_and_scale` | `test_hertz_wins_over_the_measurement_type` |
| DMM-FR-018 | DMM-ARC-001 | DMM-DD-PROTO | `decode`, `OVERRANGE_TEXT` | `test_overrange_is_not_a_number`, `test_a_value_too_large_for_the_display_becomes_overrange` |
| DMM-FR-019 | DMM-ARC-001 | DMM-DD-PROTO, DMM-DD-CLI | `Reading.text`, `_as_dict` | `test_the_display_text_is_reported_beside_the_value` |
| DMM-FR-020 | DMM-ARC-001 | DMM-DD-PROTO | `Reading.held` | `test_a_held_display_is_flagged`, `test_a_reviewed_minimum_is_also_held`, `test_a_live_reading_is_not_held`, `test_a_held_reading_is_flagged_rather_than_hidden` |
| DMM-FR-021 | DMM-ARC-001 | DMM-DD-PROTO | `decode` | `test_the_function_flags_reach_the_frame`, `test_the_status_flags_reach_the_frame` |
| DMM-FR-022 | DMM-ARC-001 | DMM-DD-PROTO | `Reading.raw` | `test_the_raw_frame_is_kept_as_evidence` |
| DMM-FR-023 | DMM-ARC-001 | DMM-DD-DMM, DMM-DD-CONST | `press`, `KEYS` | `test_an_unknown_key_is_refused_by_name`, `test_an_unknown_key_fails_without_a_traceback` |
| DMM-FR-024 | DMM-ARC-001 | DMM-DD-DMM | `_send_character`, `_await_echo` | `test_a_dropped_keystroke_is_resent`, `test_every_command_is_echoed` |
| DMM-FR-025 | DMM-ARC-001 | DMM-DD-DMM | `_send_character` | `test_a_meter_that_never_echoes_is_reported_with_the_likely_cause` |
| DMM-FR-026 | DMM-ARC-001 | DMM-DD-PROTO | `FrameAssembler.residue`, `_drain` | `test_an_echo_is_recovered_as_residue`, `test_a_digit_byte_equal_to_a_key_character_is_not_mistaken_for_an_echo` |
| DMM-FR-027 | DMM-ARC-001 | DMM-DD-DMM | `_receive`, `_drain` (via `Transport.read_available`) | `TestTheSerialLink` (2): the #115 regression over pyserial's `loop://` |
| DMM-FR-028 | DMM-ARC-001 | DMM-DD-PROTO | `frame_problem`, `FrameAssembler.frames` | `TestFrameValidation` (6), `test_a_stream_joined_part_way_through_a_frame_resynchronises` |
| DMM-FR-029 | DMM-ARC-001 | DMM-DD-DMM | `_select_type`, `_select_coupling`, `_await`, `Reading.function` | `TestConfirmation` (3), `test_an_echo_is_not_found_inside_a_frame`; on hardware `test_a_tour_of_the_safe_functions` and the panel test |
| DMM-FR-030 | DMM-ARC-001 | DMM-DD-DMM, DMM-DD-CONST | `set_range`, `select_auto_range`, `RANGES` | `TestRanges` (6) in `test_dmm.py` |
| DMM-FR-031 | DMM-ARC-001 | DMM-DD-DMM | `measure`, `_discard_input` | `test_a_measurement_is_taken_after_the_call` |
| DMM-FR-032 | DMM-ARC-001 | DMM-DD-DMM, DMM-DD-CONST | `_patience`, `GATE_TIME` | `test_the_ten_second_gate_is_waited_for`; on hardware `test_the_frequency_gate` |
| DMM-FR-033 | DMM-ARC-001 | DMM-DD-DMM | `select_hertz`, frequency branch of `set_range` | `test_hertz_needs_an_ac_range`, `test_the_ten_second_gate_is_waited_for` |
| DMM-FR-034 | DMM-ARC-001 | DMM-DD-DMM | `Tti1604.read` | `test_the_meter_s_reading` |
| DMM-FR-035 | DMM-ARC-001 | DMM-DD-DMM, DMM-DD-PROTO, DMM-DD-CONST | `measure`, `Reading.blank`, `RANGING_TIME` | `test_a_measurement_waits_past_the_blank_frames_of_ranging`, `test_a_display_still_blank_after_the_ranging_time_is_returned`; on hardware `test_an_open_input_on_ohms_is_an_overrange` |
| DMM-FR-036 | DMM-ARC-001 | DMM-DD-DMM, DMM-DD-SIM | `select_hertz`, `_stalled_in_hertz`, `_check_stalled` (in `read`, `current_state`, `_send_character`), `STALL_CHECK`, `_take_frames`, `_await` | `test_frequency_with_no_signal_says_how_to_recover`, `test_after_recovery_another_fault_has_its_own_message`, `test_a_frame_in_flight_as_hz_is_pressed_is_not_a_refusal`, `test_two_frames_after_the_hz_key_are_a_refusal`, `test_a_refused_hz_key_names_what_the_readings_show`, `test_a_key_lost_to_a_meter_stuck_in_hertz_says_so`, `test_a_key_that_brings_no_reading_says_none_came`; on hardware `hz_no_signal_driver.txt` (#181); `SWE4-UT-DMMPANEL` `test_without_a_signal_the_frequency_steps_are_skipped` |
| DMM-FR-045 | DMM-ARC-001 | DMM-DD-DMM, DMM-DD-SIM | `connect(simulated_value=...)` | `test_the_bench_can_say_what_the_simulated_meter_reads`; `specs/sensor_power_signal_and_link.yaml` against `benches/simulated_bench.yaml`; `SWE4-UT-FIVEINST` (8) |
| DMM-FR-046 | DMM-ARC-001 | DMM-DD-SIM | `SimulatedTti1604`: `frame`, `_digit_bytes`, `_auto_range_code`, `poll_within`, `measurement_time` | `TestTheMeterAsTheManualDescribesIt` (11) |
| DMM-FR-070 | DMM-ARC-001 | DMM-DD-CLI | `cli.py` | `test_cli.py` (8) |
| DMM-FR-080 | DMM-ARC-001 | — (a test artefact, ETB-SWE4-001 §1.6) | `tests/bench/tti1604/test_bench.py`, `conftest.py` | `SWE4-UT-DMMBENCH`: dry run against the simulator, 10 passed, 4 skipped (the reference tests) with no reference and with each reference in turn; on hardware when a meter is attached |
| DMM-FR-081 | DMM-ARC-001 | — (a bench tool, as `examples/10_psu_front_panel_check.py` is for the supply) | `examples/12_dmm_front_panel_check.py` | `SWE4-UT-DMMPANEL` (7): every step taken and logged with the driver's read-back, answers and a mismatch recorded, `q` stopping early, and the meter left on DC volts, auto, local after a completed, stopped or failed run |
| DMM-NFR-001 | DMM-ARC-001 | DMM-DD-DMM | pyserial reached only through `SerialTransport`; `sim://` needs none | `test_layer_dependencies_point_one_way`, the suite runs with no serial library |
| DMM-NFR-002 | DMM-ARC-001 | DMM-DD-DMM, DMM-DD-CLI | no call sends `g`; no `on` sub-command exists | `test_connecting_does_not_touch_the_operate_key` |
| DMM-NFR-003 | DMM-ARC-001 | DMM-DD-CONST | module docstring cites each source; open items listed | Inspection: `docs/dmm/TTi1604_Notes.md` §1, §5 |
| DMM-NFR-004 | DMM-ARC-001 | DMM-DD-CONST | facts recorded in this project's form; licence and authorship cited | Inspection: `docs/dmm/TTi1604_Notes.md` §1 |

## 13. PICO requirements to design, code and test

Firmware tests are in `firmware/pico2_test_board/test/` (`SWE4-UT-PICOFW`); Python
tests in `tests/instruments/pico2_test_board/`.

| Requirement | Architecture | Design unit | Source | Verifying test(s) |
|---|---|---|---|---|
| PICO-FR-001 | PICO-ARC-001 | PICO-DD-PROTOCOL, PICO-DD-PARSER | `cmd_line_push`, `cmd_execute`, `cmd_rd_begin`, `cmd_value_begin` | `test_a_line_is_ready_at_lf`, `test_cr_is_ignored`, `test_a_blank_line_has_no_reply`, `test_rd_name` (C); `test_commands_agree`, `test_errors_agree`, `test_rd` (simulator) |
| PICO-FR-002 | PICO-ARC-001 | PICO-DD-VERSION, PICO-DD-BUILD | `firmware_version.h`, `firmware_version.c`, `CMakeLists.txt` (`FIRMWARE_GIT_SHA`) | `test_rd_sha_reports_the_injected_commit`, `test_rd_identity_matches_the_header` (C); `test_name_and_copyright_agree`, `test_version_is_semantic`; inspection of `CMakeLists.txt` for the SHA injection |
| PICO-FR-003 | PICO-ARC-001 | PICO-DD-PARSER | `cmd_execute` lookup and argument check | `test_an_unknown_command_is_refused`, `test_commands_are_case_sensitive`, `test_an_unexpected_argument_is_refused`, `test_more_tokens_than_are_stored_is_still_refused`, `test_ver_temp_and_reset_are_no_longer_commands`, `test_rd_without_an_option_is_refused`, `test_rd_with_two_options_is_refused`, `test_a_refused_ecureset_does_not_reboot` (C); `test_rd_needs_exactly_one_option`, `test_removed_commands_are_unknown` (3); for `wr` (#328): `test_wr_needs_an_option_and_a_value` (C and simulator; the simulator's includes `wr led-red 2 on` since #202 was merged with #328) |
| PICO-FR-004 | PICO-ARC-001 | PICO-DD-PARSER | `cmd_line_push` discard state, `cmd_report_overflow` | `test_an_over_length_line_is_dropped_whole`, `test_the_line_after_an_overflow_is_accepted`, `test_the_longest_line_that_fits_is_ready`, `test_an_overflow_is_reported` (C) |
| PICO-FR-005 | PICO-ARC-001 | PICO-DD-PARSER, PICO-DD-MAIN | `cmd_rd`, `main` | `test_rd_identity_does_not_touch_the_sensor` (C); `test_identity_survives_a_missing_sensor` |
| PICO-FR-006 | PICO-ARC-001 | PICO-DD-PROTOCOL, PICO-DD-VERSION, PICO-DD-PARSER | `cmd_rd`, `cmd_rd_fields`, `firmware_g_name`, `firmware_g_copyright`, `firmware_g_version`, `firmware_g_sha` | `test_rd_name`, `test_rd_copyright`, `test_rd_version`, `test_rd_sha_reports_the_injected_commit`, `test_rd_identity_matches_the_header` (C); `test_rd` (simulator: the four identity options) |
| PICO-FR-007 | PICO-ARC-001 | PICO-DD-PARSER, PICO-DD-DRIVER | `cmd_rd` (`NAK` branch), `Pico2TestBoard.rd`, `RdRefusedError` | `test_rd_unknown_option_is_a_nak`, `test_rd_options_are_case_sensitive`, `test_rd_a_partial_option_is_a_nak`, `test_rd_the_longest_option_is_echoed_whole` (C); `test_rd[rd colour-…]` (simulator), `test_nak` |
| PICO-FR-008 | PICO-ARC-001 | PICO-DD-PROTOCOL, PICO-DD-PARSER | `cmd_wr`, `cmd_wr_led`, `cmd_leds`, `cmd_led_lookup`, `cmd_led_state`, `cmd_value_begin`, `cmd_fgen_wr` (an option that is not an LED) | `test_wr_led_red_on_and_off`, `test_wr_each_led_drives_only_its_own_pin`, `test_wr_on_twice_stays_on`, `test_wr_unknown_option_is_a_nak`, `test_wr_bad_value_is_a_nak_and_changes_nothing`, `test_wr_needs_an_option_and_a_value`, `test_wr_the_longest_option_is_echoed_whole` (C); `test_wr_led_on_and_off`, `test_wr_refused` (5), `test_wr_needs_an_option_and_a_value` (simulator); `test_an_unknown_option_is_sent_as_given_and_refused` (driver); confirmed on the real Pico 2 on 2026-11-12 (ETB-SWE4-002 §13A.8); `SWE4-UT-PICOSPEC` (2): `specs/pico2_test_board.yaml` on the simulated bench (#330) |
| PICO-FR-009 | PICO-ARC-001 | PICO-DD-PARSER, PICO-DD-HAL | `cmd_rd` (LED options), `cmd_led_state`, `hal_led_get` | `test_leds_are_off_until_written`, `test_wr_led_red_on_and_off`, `test_leds_do_not_touch_the_sensor` (C); `test_leds_are_off_at_boot`, `test_wr_led_on_and_off` (simulator); confirmed on the real Pico 2 on 2026-11-12 (ETB-SWE4-002 §13A.8); `SWE4-UT-PICOSPEC` (2): `specs/pico2_test_board.yaml` on the simulated bench (#330) |
| PICO-FR-010 | PICO-ARC-001 | PICO-DD-BOARD, PICO-DD-HAL | `board_config.h`, `hal_init` | `test_default_address_agrees`; inspection of `board_config.h`; the target build |
| PICO-FR-011 | PICO-ARC-001 | PICO-DD-BOARD, PICO-DD-HAL | `BOARD_LED_RED_PIN`, `BOARD_LED_YELLOW_PIN`, `BOARD_LED_GREEN_PIN`, `hal_init`, `hal_led_set`, `hal_led_get` | `test_leds_are_off_until_written`, `test_wr_each_led_drives_only_its_own_pin` (C); `test_leds_are_off_at_boot`, `test_ecureset_turns_the_leds_off` (simulator); inspection of `board_config.h` and `hal_pico.c`; on the bench on 2026-11-12, each LED seen to light (ETB-SWE4-002 §13A.8) |
| PICO-FR-020 | PICO-ARC-001 | PICO-DD-SHT30, PICO-DD-PARSER | `sht30_measure`, `cmd_rd_temperature` | `test_measure_sends_the_high_repeatability_command`, `test_measure_waits_out_the_conversion_then_reads_six_bytes`, `test_rd_temperature_takes_one_measurement` (C); `test_every_reading_is_a_new_measurement` |
| PICO-FR-021 | PICO-ARC-001 | PICO-DD-SHT30, PICO-DD-PARSER | `sht30_crc8`, `sht30_take_word`, `cmd_rd_temperature` | `test_crc_matches_the_datasheet_check_value`, `test_measure_reports_a_corrupted_frame`, `test_rd_temperature_with_a_corrupted_frame`, `test_status_with_a_corrupted_word`, `test_read_status_checks_the_crc` (C); `test_error` (crc), `test_a_crc_failure_affects_one_reading` |
| PICO-FR-022 | PICO-ARC-001 | PICO-DD-SHT30 | `sht30_ticks_to_millicelsius` | `test_temperature_end_points`, `test_temperature_mid_scale`, `test_temperature_rounds_to_nearest`, `test_humidity_end_points_and_mid_scale` (C); `test_matches_the_firmware_vectors` (5) |
| PICO-FR-023 | PICO-ARC-001 | PICO-DD-SHT30, PICO-DD-PARSER | `sht30_from_hal`, `cmd_from_sht30`, `cmd_rd_temperature` | `test_measure_reports_an_absent_sensor`, `test_measure_reports_a_bus_timeout`, `test_measure_reports_a_nack_on_the_read`, `test_rd_temperature_with_no_sensor`, `test_rd_temperature_with_no_answer_to_the_read`, `test_rd_temperature_with_a_bus_timeout`, `test_rd_temperature_with_a_bus_timeout_on_the_read`, `test_status_with_no_sensor`, `test_status_with_a_bus_timeout`, `test_sreset_with_no_sensor` (C); `test_faults` |
| PICO-FR-024 | PICO-ARC-001 | PICO-DD-SHT30, PICO-DD-PARSER | `sht30_read_status`, `cmd_status` | `test_read_status`, `test_status_reports_the_register`, `test_status_with_no_sensor` (C); `test_status_after_power_up` |
| PICO-FR-025 | PICO-ARC-001 | PICO-DD-SHT30, PICO-DD-MAIN | `sht30_soft_reset`, `cmd_sreset`, `main` | `test_soft_reset_sends_the_command_and_waits`, `test_soft_reset_of_an_absent_sensor_does_not_wait`, `test_sreset` (C); inspection of `main.c` |
| PICO-FR-026 | PICO-ARC-001 | PICO-DD-SHT30 | `sht30_decode` | `test_a_bad_temperature_crc_leaves_the_reading_untouched`, `test_a_bad_humidity_crc_leaves_the_reading_untouched`, `test_read_status_checks_the_crc` (C) |
| PICO-FR-027 | PICO-ARC-001 | PICO-DD-TEXT, PICO-DD-PARSER, PICO-DD-CONST | `text_centi`, `cmd_rd_temperature`, `milli_to_centi_text` | `test_centi_units_have_two_places`, `test_centi_rounds_half_away_from_zero`, `test_negative_centi_units_carry_the_sign`, `test_centi_never_prints_minus_zero`, `test_centi_extremes_are_formatted`, `test_rd_temperature_has_two_places`, `test_rd_temperature_is_rounded`, `test_rd_temperature_below_zero`, `test_rd_temperature_just_below_zero_has_no_sign`, `test_rd_temperature_with_no_sensor` (C); `test_two_places_half_away_from_zero` (12), `test_rd_temperature`, `test_error` (3) |
| PICO-FR-030 | PICO-ARC-001 | PICO-DD-PARSER, PICO-DD-HAL | `cmd_ecureset`, `cmd_after`, `hal_reboot`, `hal_reboot_to_bootloader` | `test_ecureset_replies_before_rebooting`, `test_bootsel_replies_before_rebooting`, `test_a_refused_ecureset_does_not_reboot` (C); `test_ecureset` (simulator) |
| PICO-FR-031 | PICO-ARC-001 | PICO-DD-BUILD | `CMakeLists.txt`, `pico_sdk_import.cmake` | Target build of the #131 firmware: `pico2_test_board.uf2`, 58 368 B; 28 764 B text, 3 476 B bss, 0 warnings (ETB-SWE4-002 §13A.2); flashed and run on a Pico 2 (§13A.7) |
| PICO-FR-040 | PICO-ARC-001 | PICO-DD-DRIVER | `_post_open`, `firmware_info` | `test_another_device_is_refused`, `test_connecting_sends_only_rd`, `test_connect_through_the_factory`; `SWE4-UT-PICOSPEC` (2): `specs/pico2_test_board.yaml` on the simulated bench (#330) |
| PICO-FR-041 | PICO-ARC-001 | PICO-DD-DRIVER | `firmware_info`, `FirmwareInfo`, `name`, `version`, `sha`, `_read_identity` | `TestIdentity` (8): `test_name_version_and_sha`, `test_firmware_info`, `test_identity`, `test_a_different_version_is_reported_as_it_is` |
| PICO-FR-042 | PICO-ARC-001 | PICO-DD-DRIVER | `read`, `Reading` | `TestReading` (9): `test_temperature`, `test_below_zero`, `test_two_decimal_places`, `test_every_reading_is_a_new_measurement` |
| PICO-FR-043 | PICO-ARC-001 | PICO-DD-DRIVER | `execute`, `rd`, `SensorError` | `test_status_with_no_sensor`, `test_err_reply`, `test_a_malformed_err_reply` |
| PICO-FR-044 | — | — | — | **Withdrawn** (#131): `rd temperature` carries no raw word. The format check that replaces it is traced under PICO-FR-047. |
| PICO-FR-045 | PICO-ARC-001 | PICO-DD-DRIVER | `_normalise_resource` | `test_resource_forms` (6) |
| PICO-FR-046 | PICO-ARC-001 | PICO-DD-DRIVER | `status`, `SensorStatus`, `soft_reset_sensor`, `reset` (`ecureset`), `enter_bootloader` | `TestStatusAndControl` (9), notably `test_reboot_is_ecureset` |
| PICO-FR-047 | PICO-ARC-001 | PICO-DD-DRIVER | `rd`, `read`, `NoReadingError`, `RdRefusedError` | `TestRd` (4): `test_other_options`, `test_nak`, `test_err_reply`, `test_a_reply_that_is_neither_ack_nor_nak`; `test_a_reply_for_another_option_is_refused`; `test_a_value_not_to_two_places_is_refused` (5); `TestFailedReadings`: `test_error` (3), `test_no_reading_is_an_instrument_error` |
| PICO-FR-048 | PICO-ARC-001 | PICO-DD-DRIVER | `Pico2TestBoard.read` | `test_the_thermometer_s_temperature` |
| PICO-FR-049 | PICO-ARC-001 | PICO-DD-DRIVER, PICO-DD-CONST | `Pico2TestBoard.wr`, `_acknowledged`, `led`, `set_led`, `_led_state`, `WrRefusedError`, `led_option`, `WR_OPTIONS` | `TestLeds` (14): `test_set_and_read_back` (3), `test_each_led_is_its_own`, `test_wr_returns_the_value_read_back`, `test_an_unknown_colour_is_refused_before_sending`, `test_nak_is_wr_refused`, `test_a_state_that_did_not_take_is_refused`, `test_a_state_that_is_neither_on_nor_off_is_refused`, `test_a_wr_reply_for_another_option_is_refused`; since #202 was merged with #328, `test_an_led_takes_no_channel`, `test_an_led_and_a_generator_setting_share_wr`, `test_an_unknown_option_is_sent_as_given_and_refused`, `test_wr_refused_is_a_command_refused` |
| PICO-FR-050 | PICO-ARC-001 | PICO-DD-SIM | `simulator.py`, `register_driver("pico2-test-board", …)` and `"pico2"` (#330; `"pico-sht30"` and `"thermometer"` kept), `_cmd_wr`, `_led_text` | `SWE4-UT-PICOSIM` (45), `test_faults`; the LEDs (#328): `test_leds_are_off_at_boot`, `test_wr_led_on_and_off`, `test_wr_refused` (5), `test_wr_needs_an_option_and_a_value`, `test_ecureset_turns_the_leds_off` |
| PICO-FR-060 | PICO-ARC-001 | PICO-DD-CLI | `cli.py`, `benchtools/cli.py` | `test_temp`, `test_temp_series`, `test_count_must_be_positive`, `test_status`, `test_sreset_and_bootsel`, `test_json_file`, `test_connection_failure_is_reported`, `test_reachable_from_the_top_level` |
| PICO-FR-061 | PICO-ARC-001 | PICO-DD-CLI | `_cmd_info`, `_cmd_rd`, `_cmd_ecureset` | `test_info`, `test_rd` (8: the five values and, since #328, the three LEDs), `test_rd_rejects_an_unknown_option`, `test_ecureset` |
| PICO-FR-062 | PICO-ARC-001 | PICO-DD-CLI | `_cmd_wr`, `WR_OPTIONS`, `LED_STATES` | `test_wr` (6), `test_wr_refuses_before_sending` (4) |
| PICO-FR-070 | PICO-ARC-001 | PICO-DD-FLASH | `PicoFlasher._enter_bootloader`, `find_bootloader_drives`, `candidate_roots`, `touch_1200` | `test_success_from_running_firmware`, `test_success_from_bootloader`, `test_falls_back_to_1200_baud_when_the_protocol_does_not_answer`, `test_touch_1200_error_is_a_note_not_a_failure`, `test_touch_1200_note_reaches_the_result`, `test_drive_is_recognised_by_its_info_file`, `test_windows_roots`, `test_linux_roots`, `test_macos_roots` |
| PICO-FR-071 | PICO-ARC-001 | PICO-DD-FLASH | `Uf2Image.parse`, `for_rp2350`, `is_thermometer` (the firmware name) | `test_image_is_parsed`, `test_not_a_whole_number_of_blocks`, `test_bad_magic`, `test_missing_file`, `test_rp2040_image_is_refused`, `test_other_firmware_needs_any_image` |
| PICO-FR-072 | PICO-ARC-001 | PICO-DD-FLASH | `copy_image`, `PicoFlasher.flash` | `test_copy_image_writes_the_file`, `test_copy_error_while_drive_remains`, `test_copy_error_after_the_drive_went_is_not_an_error`, `test_copy_failure` |
| PICO-FR-073 | PICO-ARC-001 | PICO-DD-FLASH | `PicoFlasher._verify` (`rd name`, `rd version`, `rd sha` through `firmware_info`), `Uf2Image.version`, `Uf2Image.sha`, `_port_after`, `find_pico_ports`, `FlashResult` | `test_success_from_running_firmware`, `test_version_mismatch_is_reported_not_raised`, `test_build_mismatch_is_reported` (a commit SHA mismatch), `test_ambiguous_sha_is_not_compared`, `test_missing_version_is_not_compared`, `test_port_found_by_vendor_id`, `test_no_verify` |
| PICO-FR-074 | PICO-ARC-001 | PICO-DD-FLASH | `PicoFlasher._wait_for`, `_one_drive`, `_port_after`, `candidate_roots` | `test_bootloader_timeout`, `test_no_drive_and_no_port`, `test_two_drives_need_drive_option`, `test_drive_that_never_goes_away`, `test_port_that_never_comes_back`, `test_other_systems_are_unsupported` |
| PICO-FR-075 | PICO-ARC-001 | PICO-DD-CLI, PICO-DD-FLASH | `_cmd_flash`, `build_parser`, `main` (standalone sub-commands), `FlashResult.as_dict` | `test_cli_flash`, `test_cli_flash_mismatch_exits_1`, `test_cli_flash_error_exits_1` |
| PICO-FR-076 | PICO-ARC-001 | PICO-DD-FLASH, PICO-DD-SIM | `SimulatedRp2350` (`copy` takes the image's version and SHA), `SimulatedPico2TestBoard.on_bootloader` | `test_simulated_drive_is_removed`, and every flasher test above that uses the `board` fixture |
| PICO-FR-080 | PICO-ARC-001 | PICO-DD-FGEN | `fgen_build_table`, `fgen_next_sample`, `fgen_start_gpio` | `test_band_limited_waves_are_normalised`, `test_sine2_never_exceeds_full_scale`, `test_the_gpio_channel_uses_pwm` |
| PICO-FR-081 | PICO-ARC-001 | PICO-DD-PARSER, PICO-DD-FGEN | `cmd_wr`, `cmd_fgen_wr`, `cmd_parse_milli`, `fgen_write` | `test_wr_with_no_channel_means_channel_1`, `test_wr_a_named_channel`, `test_frequency_forms`, `test_every_wave_name` |
| PICO-FR-082 | PICO-ARC-001 | PICO-DD-PARSER, PICO-DD-FGEN | `fgen_value_valid`, `cmd_parse_value` | `test_frequency_range_is_refused_not_clamped`, `test_malformed_numbers_are_refused`, `test_the_gpio_channel_is_square_only`, `test_a_bad_channel_is_refused` |
| PICO-FR-083 | PICO-ARC-001 | PICO-DD-PARSER, PICO-DD-FGEN | `cmd_rd`, `cmd_fgen_rd`, `fgen_read` | `test_defaults`, `test_wr_does_not_change_a_running_channel` |
| PICO-FR-084 | PICO-ARC-001 | PICO-DD-PARSER, PICO-DD-FGEN | `cmd_routine`, `fgen_start`, `fgen_abort` | `test_a_continuous_run_cannot_be_restarted`, `test_a_finite_run_can_be_restarted_with_new_settings`, `test_results_for_every_channel`, `test_a_finite_run_completes_after_its_cycles` |
| PICO-FR-085 | PICO-ARC-001 | PICO-DD-DRIVER | `wr`, `freq_start`, `start_freq`, `abort_freq`, `abort_all`, `freq_status`, `CommandRefusedError`, `WrRefusedError` | `test_start_freq_writes_then_starts`, `test_status_of_every_channel`, `test_a_refused_wr_raises`, `test_wr_refused_is_a_command_refused` |
| PICO-FR-086 | PICO-ARC-001 | PICO-DD-SIM | `_cmd_wr`, `_cmd_routine`, `_update_run` | `test_commands`, `test_a_finite_run_completes_on_time`, `test_the_arithmetic_matches_the_firmware_vectors` |
| PICO-FR-087 | PICO-ARC-001 | PICO-DD-CLI | `_cmd_wr`, `_cmd_rd`, `_cmd_routine` | `test_cli_wr_with_no_channel`, `test_cli_rd_a_setting_on_a_channel`, `test_cli_routine_results_every_channel` |
| PICO-FR-088 | PICO-ARC-001 | PICO-DD-FGEN | `FGEN_SAMPLE_RATE_MHZ`, `fgen_harmonics`, `fgen_store_scratch` | `test_the_sample_rate_is_an_integer_division_of_the_clock`, `test_harmonics_stop_at_the_dac_pass_band`, `test_a_full_scale_sine_reaches_full_scale_without_clipping` |
| PICO-FR-089 | PICO-ARC-001 | PICO-DD-FGEN, PICO-DD-HAL | `fgen_init`, `fgen_poll`, `fgen_abort_all`, `hal_init`, `hal_dac_mute` (no pin driven without `BOARD_DAC_MUTE_PIN`, as on the bench) | `test_outputs_are_silent_before_a_start`, `test_the_dac_starts_muted`, `test_the_dac_mutes_only_after_the_hold`, `test_routine_all_abort` |

### PICO non-functional

| Requirement | Evidence |
|---|---|
| PICO-NFR-001 | `hal.h` is the only seam; `hal_pico.c` is the only file including SDK headers and is excluded from the host test build, which compiles the other sources unchanged (`SWE4-UT-PICOFW`, 83 cases). |
| PICO-NFR-002 | `test_firmware_uses_no_stdio_formatting`, `test_firmware_sources_use_tabs`; review against MISRA C:2012 in `docs/pico2_test_board/PICO2_Test_Board_Notes.md` §6, with deviations recorded there and in `hal_pico.c`. No `malloc`, no recursion, fixed-width types throughout. |
| PICO-NFR-003 | Target build and host test build both pass with `-Wall -Wextra -Wconversion -Wshadow -Wstrict-prototypes -Werror`; host tests pass under ASan and UBSan (ETB-SWE4-002 §13A). |
| PICO-NFR-004 | `SWE4-UT-PICOFWPROTO` (9): `test_commands_agree`, `test_errors_agree`, `test_protocol_version_agrees`, `test_sensor_agrees`, `test_name_and_copyright_agree`, `test_version_is_semantic`, `test_default_address_agrees`. |
| PICO-NFR-005 | `test_no_mandatory_third_party_imports`; the port is reached through CORE-DD-SERIAL, whose pyserial import is deferred. |
| PICO-NFR-006 | `.github/workflows/style.yml` step "Run CStyleCheck (PICO2 Test Board)", `fail-on: info`, no baseline; `.cstylecheck-pico-aliases.txt`, `.cstylecheck-pico-exclusions.yml`. Local run with CStyleCheck v1.5.1: 18 files, 0 errors, 0 warnings, 0 info. |

## 14. SER requirements to design, code and test

Tests are in `tests/instruments/serial_capture/`.

| Requirement | Architecture | Design unit | Source | Verifying test(s) |
|---|---|---|---|---|
| SER-FR-001 | SER-ARC-001 | SER-DD-DRIVER | `SerialCapture.connect`, `_normalise_resource`, `parse_format`, `make_transport` | `test_a_bare_port_is_a_serial_port`, `test_identity`, `test_defaults`, `test_a_bad_format_is_refused_at_connect`, `TestFormat` (9), `test_nothing_is_written_to_the_device`, `TestSocketPort` (2), `test_the_port_takes_the_line_settings` |
| SER-FR-002 | SER-ARC-001 | SER-DD-CONSOLE | `execute`, `Reply`, `_ack`, `_nack` | `TestForm` (6): `test_words_are_not_case_sensitive_and_the_echo_is_as_sent`, `test_spaces_are_collapsed`; `test_the_reply_carries_the_value` |
| SER-FR-003 | SER-ARC-001 | SER-DD-CONSOLE | `_rd`, `_READINGS`, `SerialCapture.line` | `TestRd` (16): `test_before_a_capture` (14), `test_after_a_capture`, `test_the_reply_carries_the_value` |
| SER-FR-004 | SER-ARC-001 | SER-DD-CONSOLE, SER-DD-DRIVER | `_wr`, `_number`, `set_baudrate`, `set_format`, `window_ms`, `pattern`, `_reconfigure` | `TestWr` (20): `test_replies` (16), `test_settings_take`, `test_port_settings_are_busy_during_a_capture`, `test_a_pattern_keeps_its_case_and_spaces`; `TestSettings` (5); `test_settings_the_port_refuses_leave_the_old_ones`, `test_a_port_that_cannot_open_at_a_new_rate_reopens_at_the_old` |
| SER-FR-005 | SER-ARC-001 | SER-DD-CONSOLE, SER-DD-DRIVER | `_routine`, `start_capture`, `abort_capture`, `results`, `CaptureResult.summary`, `CaptureBusyError` (`errors.py`) | `TestRoutine` (7): `test_start_results_abort`, `test_abort_all`, `test_complete_with_a_match`, `test_invalid` (4); `test_start_returns_at_once_and_abort_stops_it`, `test_aborting_a_finished_capture_leaves_it`, `test_a_start_waits_for_the_last_reader_to_finish`, `test_a_reader_that_will_not_stop_refuses_the_next_start`, `test_start_says_running_even_if_the_capture_ends_at_once` |
| SER-FR-006 | SER-ARC-001 | SER-DD-DRIVER | `start_capture`, `_read_until_done`, `_record`, `_read_lines`, `split_lines`, `_stop_reader`, `_join_reader` | `test_the_window_ends_it`, `test_a_match_ends_it_early_and_gives_the_value`, `test_a_pattern_without_a_group_has_no_value`, `test_no_match_in_the_window`, `test_silence_is_a_result_not_an_error`, `test_a_new_capture_forgets_the_last`, `test_what_came_before_the_capture_is_discarded`; `TestLineEndings` (8), `TestPortFailures` (6), `TestStopping` (10); `specs/serial_capture.yaml` on the simulated bench |
| SER-FR-007 | SER-ARC-001 | SER-DD-CONSOLE, SER-DD-DRIVER | `set_lines`, `lines_on`, `_record`, `on_line` | `test_only_wr_lines_switches_the_line_output`, `test_lines_on_shows_them`, `test_lines_are_not_shown_unless_switched_on`, `test_a_failing_live_output_does_not_end_the_capture`, `test_an_abort_drops_the_live_lines_not_yet_shown`, `test_off_with_white_space_clears_the_pattern` (3), `TestLiveOutput` (5), `TestLiveOutputEnds` (5), `TestOutputLock` (2), `TestLiveOutputUnderTheLock` (2), `test_join_thread_waits_for_the_end_or_the_timeout`, `test_a_capture_that_ends_before_the_commands_still_shows_its_lines` |
| SER-FR-008 | SER-ARC-001 | SER-DD-DRIVER | `_record` (`log_event`, kind `line`) | `test_every_line_is_a_line_event`, `test_lines_on_without_a_sink_logs_at_info` |
| SER-FR-009 | SER-ARC-001 | SER-DD-DRIVER | `command`, `capture`, `start_capture`, `wait_capture`, `abort_capture`, `results`, `CaptureResult`, `CapturedLine`, `MAX_LINES` | `test_line_by_number`, `test_wait_gives_up`, `test_as_dict`, `test_the_lines_kept_are_bounded_and_every_line_counted`, `test_a_dead_port_aborts_the_capture_and_says_why`; `specs/serial_capture.yaml` on the simulated bench |
| SER-FR-010 | SER-ARC-001 | SER-DD-SIM | `SimulatedSerialDevice` | `SWE4-UT-SERSIM` (6) |
| SER-FR-011 | SER-ARC-001 | SER-DD-DRIVER | `register_driver("serial", …)`, `_SOURCE_PREFIXES` | `test_registered_as_a_bench_driver`; `test_shipped_benches.py` with the `uart` instrument of `benches/simulated_bench.yaml` |
| SER-FR-012 | SER-ARC-001 | SER-DD-CLI | `cli.py`, `benchtools/cli.py` | `SWE4-UT-SERCLI` (11): `test_commands_in_order`, `test_a_running_capture_is_waited_for_and_shown`, `test_a_nack_fails`, `test_a_nack_fails_even_when_later_commands_succeed`, `test_commands_from_standard_input`, `test_a_bad_format_does_not_connect`, `test_reached_from_the_top_level`, `test_ctrl_c_while_closing_still_closes_the_port`, `test_ctrl_c_while_closing_drops_the_waiting_lines_at_once` |
| SER-FR-013 | SER-ARC-001 | SER-DD-CONSOLE | `execute`, `_invalid` | `test_unknown_commands` (4), `test_invalid` (4), the `NACK Invalid Command` cases of `test_before_a_capture` and `test_replies` |

### SER non-functional

| Requirement | Evidence |
|---|---|
| SER-NFR-001 | `test_no_mandatory_third_party_imports`; the port is reached through CORE-DD-SERIAL, whose pyserial import is deferred. |

## 15. PSCOPE requirements to design, code and test

Tests are in `tests/instruments/picoscope3000/`. They run against the simulated
unit (PSCOPE-FR-020) and, for the `ctypes` seam, a fake library. What the
bench's PicoScope 3405D MSO has and has not confirmed is in ETB-SWE4-002 §13C
and the open items of §19 (OPEN-11).

| Requirement | Architecture | Design unit | Source | Verifying test(s) |
|---|---|---|---|---|
| PSCOPE-FR-001 | PSCOPE-ARC-001 | PSCOPE-DD-SCOPE, PSCOPE-DD-SDK | `PicoScope3000.connect`, `Ps3000aSdk.open`, `Ps3000aSdk.close`, `POWER_STATUSES` | `test_resource_forms`, `test_open_passes_the_serial_and_closes`, `test_power_source_is_confirmed_when_asked`, `test_not_found_is_a_connection_failure`; on the bench unit 2026-11-13 (ETB-SWE4-002 §13C.2) |
| PSCOPE-FR-002 | PSCOPE-ARC-001 | PSCOPE-DD-SCOPE, PSCOPE-DD-SDK, PSCOPE-DD-CONST | `_read_identity`, `unit_info`, `check`, `status_text`, `STATUS_NAMES` | `test_identity`, `test_a_refused_call_raises_with_its_status`, `test_check`, `test_status_text_names_only_what_was_seen`, `test_info`; on the bench unit 2026-11-13 |
| PSCOPE-FR-003 | PSCOPE-ARC-001 | PSCOPE-DD-CONST, PSCOPE-DD-SCOPE | `RANGES`, `range_for_volts`, `Channel.parse`, `configure_channel` | `test_ranges_are_the_ten_the_unit_accepts`, `test_range_for_volts_rounds_up` (6), `test_range_beyond_20_v_is_refused`, `test_channel_names` (6), `test_channel_numbers_and_indices`, `test_range_rounds_up_and_offset_is_checked`; ranges measured on the bench unit |
| PSCOPE-FR-004 | PSCOPE-ARC-001 | PSCOPE-DD-SCOPE, PSCOPE-DD-CONST | `configure_channel`, `enable_channel`, `get_channel_setup`, `ChannelSetup`, `analogue_offset_limits`, `OFFSET_LIMITS`, `Coupling` | `test_range_rounds_up_and_offset_is_checked`, `test_offset_moves_the_window_not_the_reading`, `test_open_leaves_a_known_state`; offset limits measured on the bench unit |
| PSCOPE-FR-005 | PSCOPE-ARC-001 | PSCOPE-DD-CONST, PSCOPE-DD-SCOPE | `sample_interval_s`, `timebase_for`, `set_timebase`, `set_sample_interval` | `test_interval_matches_the_bench_unit` (9), `test_timebase_for_is_not_faster_than_asked_except_below_1ns` (8), `test_timebase_for_refuses_nonsense` |
| PSCOPE-FR-006 | PSCOPE-ARC-001 | PSCOPE-DD-SCOPE, PSCOPE-DD-SDK, PSCOPE-DD-SIM | `set_record_length`, `capture` (`sdk.timebase`), `Ps3000aSdk.timebase`, `SimulatedPs3000a.timebase`, `_memory_share` | `test_four_channels_and_digital_in_one_block` (the timebase refused), `test_capture_in_si_units` (length and pre-trigger), `test_record_length_and_threshold_checks` |
| PSCOPE-FR-007 | PSCOPE-ARC-001 | PSCOPE-DD-SCOPE, PSCOPE-DD-CONST | `configure_digital_port`, `_level`, `enabled_ports`, `DIGITAL_PORTS` | `test_record_length_and_threshold_checks`, `test_open_leaves_a_known_state`, `test_four_channels_and_digital_in_one_block` |
| PSCOPE-FR-008 | PSCOPE-ARC-001 | PSCOPE-DD-SCOPE, PSCOPE-DD-CONST | `configure_edge_trigger`, `ThresholdDirection`, `set_simple_trigger` | `test_capture_in_si_units`, `test_trigger_level_must_be_on_screen`, `test_signal_generator_drives_channel_a`; `RISE` on the bench unit. Other directions: PSCOPE-OPEN-05 |
| PSCOPE-FR-009 | PSCOPE-ARC-001 | PSCOPE-DD-SCOPE, PSCOPE-DD-SDK | `configure_digital_trigger`, `DigitalDirection`, `Ps3000aSdk.set_digital_trigger` | `test_digital_trigger_finds_the_edge`, `test_digital_trigger_needs_its_port`, `test_digital_trigger` (CLI). Not on hardware: PSCOPE-OPEN-02 |
| PSCOPE-FR-010 | PSCOPE-ARC-001 | PSCOPE-DD-SCOPE | `disable_trigger`, `capture` (deadline, `stop`), `AcquisitionTimeoutError` | `test_no_trigger_times_out_and_auto_captures`, `test_open_leaves_a_known_state`, `test_signal_generator_drives_channel_a` |
| PSCOPE-FR-011 | PSCOPE-ARC-001 | PSCOPE-DD-SCOPE, PSCOPE-DD-SDK | `capture`, `_scale`, `BlockCapture`, `Ps3000aSdk.get_values`, `Waveform.from_codes` | `test_capture_in_si_units`, `test_four_channels_and_digital_in_one_block`, `test_offset_moves_the_window_not_the_reading`, `test_nothing_enabled_is_refused`; on the bench unit, one block of four channels and both ports, and a 1 kHz sine on A (ETB-SWE4-002 §13C.2). Against a known signal on every channel: PSCOPE-OPEN-04 |
| PSCOPE-FR-012 | PSCOPE-ARC-001 | PSCOPE-DD-SCOPE, PSCOPE-DD-SDK | `_scale` (digital), `BlockCapture.bits`, `get_values` (low 8 bits) | `test_four_channels_and_digital_in_one_block`, `test_digital_trigger_finds_the_edge`, `test_csv_holds_analog_and_digital`. Against a real logic signal: PSCOPE-OPEN-01 |
| PSCOPE-FR-013 | PSCOPE-ARC-001 | PSCOPE-DD-SCOPE, PSCOPE-DD-SIM | `_scale` (`overrange`, `full_scale_code`) | `test_overrange_is_reported` |
| PSCOPE-FR-014 | PSCOPE-ARC-001 | PSCOPE-DD-SCOPE | `capture_single`, `measure_channel_spread`, `save_csv` | `test_channel_spread_matches_the_tds3014b_step`, `test_capture_in_si_units` (`measure_period`) |
| PSCOPE-FR-015 | PSCOPE-ARC-001 | PSCOPE-DD-SCOPE | `BlockCapture.to_csv` | `test_csv_holds_analog_and_digital`, `test_capture_analog_and_digital` (CLI) |
| PSCOPE-FR-016 | PSCOPE-ARC-001 | PSCOPE-DD-SCOPE, PSCOPE-DD-SDK, PSCOPE-DD-CONST | `set_signal_generator`, `WaveType`, `Ps3000aSdk.set_siggen` | `test_signal_generator_drives_channel_a`, `test_signal_generator_limits`, `test_siggen_on_and_off`, `test_errors_are_reported_not_raised`. Not on hardware: PSCOPE-OPEN-03 |
| PSCOPE-FR-017 | PSCOPE-ARC-001 | PSCOPE-DD-SCOPE | `signal_generator_off` | `test_signal_generator_drives_channel_a`, `test_siggen_on_and_off`. Not on hardware: PSCOPE-OPEN-03 |
| PSCOPE-FR-018 | PSCOPE-ARC-001 | PSCOPE-DD-CONST, PSCOPE-DD-SCOPE | `ModelLimits`, `PS3405D_LIMITS`, `PicoScope3000.limits` | `test_identity` (the variant), `test_range_rounds_up_and_offset_is_checked` (no fifth channel), `test_signal_generator_limits`, `test_record_length_and_threshold_checks` (the threshold range) |
| PSCOPE-FR-019 | PSCOPE-ARC-001 | PSCOPE-DD-SCOPE | `register_driver("picoscope3000", …)`, `register_driver("picoscope", …)`, `EVENT_SOURCE`, `_SOURCE_PREFIXES` | `test_identity` (`event_source`); `test_shipped_benches.py` with the `pscope` instrument of `benches/simulated_bench.yaml` |
| PSCOPE-FR-020 | PSCOPE-ARC-001 | PSCOPE-DD-SIM | `SimulatedPs3000a`, `ChannelSignal` | `SWE4-UT-PSCOPE` (18) runs against it; notably `test_four_channels_and_digital_in_one_block`, `test_digital_trigger_finds_the_edge`, `test_no_trigger_times_out_and_auto_captures`, `test_overrange_is_reported`, `test_signal_generator_drives_channel_a` |
| PSCOPE-FR-030 | PSCOPE-ARC-001 | PSCOPE-DD-CLI | `cli.py`, `benchtools/cli.py` | `SWE4-UT-PSCOPECLI` (6): `test_info`, `test_capture_analog_and_digital`, `test_digital_trigger`, `test_siggen_on_and_off`, `test_errors_are_reported_not_raised`, `test_top_level_command` |

### PSCOPE non-functional

| Requirement | Evidence |
|---|---|
| PSCOPE-NFR-001 | `test_library_found_in_the_named_folder`, `test_missing_library_says_what_to_install`; `test_no_mandatory_third_party_imports` (no third-party import at module level; `ctypes` is standard library); inspection of `sdk.py`: the library is loaded in `Ps3000aSdk._load`, on the first `open()`, so importing the package and `sim://` need no library. |

## 15A. PPK requirements to design, code and test

Tests are in `tests/instruments/ppk2/`. They run against the simulated kit
(PPK-FR-010). What the bench's PPK2 has and has not confirmed is in
ETB-SWE4-002 §13D and the open items of §19 (OPEN-12).

| Requirement | Architecture | Design unit | Source | Verifying test(s) |
|---|---|---|---|---|
| PPK-FR-001 | PPK-ARC-001 | PPK-DD-DRIVER | `Ppk2.connect`, `_resolve_port`, `find_ppk2_ports`, `_open`, `_close` | `test_only_ppk2s_are_listed`, `test_a_kit_is_found_by_serial_number` (3), `test_a_missing_kit`, `test_a_kit_back_on_usb_within_the_wait_is_found`, `test_two_kits_need_a_serial_number`, `test_a_port_still_off_usb_is_retried`, `test_a_port_that_never_comes_back_is_an_error`, `test_closing_stops_sampling`. On hardware: ETB-SWE4-002 §13D |
| PPK-FR-002 | PPK-ARC-001 | PPK-DD-DRIVER, PPK-DD-PROTOCOL | `_post_open`, `_read_metadata`, `_read_identity`, `parse_metadata` | `test_identity_and_event_name`, `test_connecting_reads_the_kit_and_changes_nothing`, `test_metadata_is_asked_for_once`, `test_metadata_that_never_ends_is_an_error`, `test_the_bench_kit_s_text`, `test_nan_is_none_and_text_is_kept` |
| PPK-FR-003 | PPK-ARC-001 | PPK-DD-PROTOCOL, PPK-DD-CONST | `Calibration`, `split_word`, `SampleDecoder.feed`, `DEFAULT_MODIFIERS` | `test_calibration_takes_the_kit_s_values`, `test_zero_and_missing_keep_nordic_s_defaults`, `test_a_value_that_is_not_a_number_keeps_the_default`, `test_the_formula`, `test_split_word`, `test_a_range_above_four_is_read_as_four`, `test_words_split_across_reads`, `test_lost_samples_are_counted_from_the_counter`. Through a real load: PPK-OPEN-01 |
| PPK-FR-004 | PPK-ARC-001 | PPK-DD-PROTOCOL | `SampleDecoder._filter` | `test_the_spike_filter_smooths_three_samples_after_a_range_change`, `test_the_top_range_holds_the_previous_average_for_two_samples` |
| PPK-FR-005 | PPK-ARC-001 | PPK-DD-DRIVER, PPK-DD-PROTOCOL | `set_mode`, `set_voltage`, `power`, `power_on`, `power_off`, `regulator_command`, `millivolts`, `mode_command`, `running_command` | `test_mode_switches_the_dut_power_off_first`, `test_an_unknown_mode_is_refused` (2), `test_voltage`, `test_a_voltage_above_the_limit_or_outside_the_range_is_refused` (2), `test_power`, `test_a_source_kit_above_the_limit_is_not_switched_on`, `test_power_on_is_refused_until_the_mode_is_known`, `test_a_source_kit_with_no_voltage_is_not_switched_on`, `test_a_voltage_limit_outside_the_kit_s_range_is_refused`, `test_bytes`, `test_the_regulator_takes_millivolts_high_byte_first`, `test_a_voltage_outside_the_range_is_refused` (3), `test_settings` (CLI, 4), `test_supplying_needs_a_voltage_limit` (CLI, 2). On hardware: ETB-SWE4-002 §13D |
| PPK-FR-006 | PPK-ARC-001 | PPK-DD-DRIVER, PPK-DD-MEASUREMENT | `measure`, `_record`, `average_current`, `Measurement` | `test_nothing_drawn_with_the_power_off`, `test_the_simulated_device_s_profile`, `test_sampling_stops_after`, `test_lost_samples_are_reported`, `test_average_current`, `test_a_duration_out_of_range_is_refused` (3), `test_average_peak_minimum_charge`, `test_no_samples`, `test_bits`, `test_summary_and_dict` |
| PPK-FR-007 | PPK-ARC-001 | PPK-DD-DRIVER | `_record` (`_STREAM_READ`, the deadline) | `test_a_kit_that_stops_sending` |
| PPK-FR-008 | PPK-ARC-001 | PPK-DD-MEASUREMENT | `Measurement.pulses`, `pulses_above`, `find_pulses`, `Pulse`, `PulseResult` | `test_whole_pulses_above_a_threshold`, `test_pulses_cut_by_the_ends_are_incomplete`, `test_release_keeps_a_noisy_top_whole`, `test_pulses_marked_by_a_logic_input`, `test_no_pulses`, `test_pulses_above_with_another_threshold`, `test_find_pulses_directly`, `test_inconsistent_options_are_refused` (4), `test_pulses_by_logic_input`, `test_threshold_and_line_together_are_refused`, `test_the_simulated_device_s_profile`. On a real device: PPK-OPEN-02 |
| PPK-FR-009 | PPK-ARC-001 | PPK-DD-DRIVER | `_report`, `log_event`, `log_reading` | `test_settings_are_logged`, `test_a_measurement_is_logged` |
| PPK-FR-010 | PPK-ARC-001 | PPK-DD-SIM | `SimulatedPpk2` | `SWE4-UT-PPK` (38) runs against it; notably `test_the_simulated_device_s_profile`, `test_pulses_by_logic_input`, `test_lost_samples_are_reported`, `test_adc_inverts_amps_to_within_a_count` (5) |
| PPK-FR-011 | PPK-ARC-001 | PPK-DD-CLI | `cli.py`, `benchtools/cli.py` | `SWE4-UT-PPKCLI` (13): `test_info`, `test_measure_with_pulses_and_a_csv`, `test_measure_lists_the_pulses_when_asked`, `test_settings` (4), `test_errors_exit_1`, `test_supplying_needs_a_voltage_limit` (2), `test_list`, `test_dispatch_from_the_top_level_command` |
| PPK-FR-012 | PPK-ARC-001 | PPK-DD-DRIVER | `register_driver("ppk2", …)`, `EVENT_SOURCE`, `_SOURCE_PREFIXES`, `specs/ppk2.yaml` | `test_identity_and_event_name` (`event_source`), `test_the_example_specification_passes_on_the_simulated_bench`; `test_shipped_benches.py` |

### PPK non-functional

| Requirement | Evidence |
|---|---|
| PPK-NFR-001 | `test_no_mandatory_third_party_imports` (no third-party import at module level); inspection of `ppk2.py`: pyserial is imported only in `find_ppk2_ports` and by the serial transport when a port opens, so importing the package and `sim://` need neither; SWE4-UT-PPK and -PPKCLI run on the simulated kit. |

## 15B. SHAKER requirements to design, code and test

Tests are in `tests/instruments/shaker/`. They run against the simulated
board and exciter (SHAKER-FR-010) and, for the Kepler reference, a scripted
dongle. What the bench has and has not confirmed is in ETB-SWE4-002 §13E and
the open items of §19 (OPEN-13).

| Requirement | Architecture | Design unit | Source | Verifying test(s) |
|---|---|---|---|---|
| SHAKER-FR-001 | SHAKER-ARC-001 | SHAKER-DD-DRIVER | `Shaker.connect`, `__init__`, `_post_open`, `_read_identity`, `_close` | `test_identity_and_event_name`, `test_connecting_stops_the_channel`, `test_off_and_close_stop_the_channel`, `test_closing_closes_the_reference`, `test_info` (CLI) |
| SHAKER-FR-002 | SHAKER-ARC-001 | SHAKER-DD-DRIVER, SHAKER-DD-CONST | `check_frequency`, `check_amplitude`, `ShakerLimitError`, `limits`, `DEFAULT_AMP_MAX_PCT`, `DEFAULT_FREQ_RANGE_HZ` | `test_limits_that_make_no_sense_are_refused`, `test_limits`, `test_settings_outside_the_limits_are_refused_with_nothing_sent`, `test_a_limit_error_is_a_configuration_error`, `test_calibrate_checks_every_setting_first`, `test_a_setting_beyond_the_limit_is_an_error` (CLI) |
| SHAKER-FR-003 | SHAKER-ARC-001 | SHAKER-DD-DRIVER | `on`, `set_frequency`, `set_amplitude`, `state` | `test_on_writes_a_finite_sine_and_starts`, `test_a_running_shaker_is_restarted_with_new_settings`, `test_settings_while_off_wait_for_on`, `test_on_needs_a_frequency_and_an_amplitude`, `test_on_and_off` (CLI) |
| SHAKER-FR-004 | SHAKER-ARC-001 | SHAKER-DD-DRIVER, SHAKER-DD-CONST | `_post_open`, `_close`, `_safely`, `off`, `on` (`cycles`), `DEFAULT_ON_LIMIT_S` | `test_connecting_stops_the_channel`, `test_the_run_ends_by_itself_after_the_on_limit`, `test_off_and_close_stop_the_channel`, `test_detach_leaves_it_running`, `test_an_error_while_measuring_stops_the_shaker`, `test_an_error_in_the_loop_stops_the_shaker`, `test_a_target_beyond_the_limit_is_not_reached_and_stops`. On hardware: ETB-SWE4-002 §13E |
| SHAKER-FR-005 | SHAKER-ARC-001 | SHAKER-DD-DRIVER | `specs/shaker.yaml` (`warning`) | `test_the_example_specification_passes_on_the_simulated_bench`; inspection of `specs/shaker.yaml` |
| SHAKER-FR-006 | SHAKER-ARC-001 | SHAKER-DD-VIBRATION, SHAKER-DD-REFERENCE | `fit_tone`, `_fit`, `velocity_rms_of_tone`, `band_velocity_rms`, `analyse`, `Vibration`, `capture_settings`, `Shaker.measure` | `SWE4-UT-SHAKERVIB` (17), notably `test_the_fit_finds_amplitude_and_frequency`, `test_the_fit_ignores_noise`, `test_noise_adds_to_the_band_not_the_tone`; `test_measure_reads_the_tone`, `test_a_measurement_is_logged_with_a_reading`. On hardware: ETB-SWE4-002 §13E |
| SHAKER-FR-007 | SHAKER-ARC-001 | SHAKER-DD-DRIVER, SHAKER-DD-CALIBRATION | `open_loop.py`: `OpenLoopMixin`, `set_velocity`, `_expectation`, `Setting`, `calibration_status`, `_fit_warning`, `_mass_warnings`, `_mains`, `_valid_calibration`; `_mode`, `_sensor`; `expectation.py`: `expectation_for`, `mains_warning`, `ShakerLimitError`; `Calibration.warnings`, `traceable`, `against`, `reference_name`, `mains_harmonic`, `Fit`, `problems`, `age_days`, `CalibrationRangeError` | `TestSetVelocity` (`test_open_loop_from_the_calibration`, `test_the_result_names_the_calibration`, `test_verified_by_the_check_within_the_uncertainty`, `test_verified_by_the_reference_in_the_calibration_mode`, `test_verify_needs_something_to_read`, `test_what_the_bench_cannot_reach_sends_nothing`, `test_a_frequency_not_calibrated_is_interpolated`, `test_a_velocity_beyond_those_measured_is_extrapolated_with_a_warning`, `test_beyond_the_bench_limit_is_refused`, `test_no_calibration_is_refused`, `test_an_invalid_calibration_is_refused`, `test_a_status_when_valid`, `test_a_mass_unlike_the_calibration_warns`, `test_the_setting_is_logged`); `TestReviewRoundOne` (`test_verify_with_nothing_to_read_sends_nothing`, `test_the_use_mode_needs_the_exciter_named`, `test_an_unmatched_board_serial_is_a_warning`, `test_the_setting_says_what_it_was_calibrated_against`, `test_a_deviation_above_the_limit_is_a_warning`, `test_50_hz_is_set_with_both_warnings`, `test_mains_can_be_switched_off`, `test_a_negative_mains_is_refused`); `TestModes`; `TestExpectation`, `TestValidity` (SHAKERCAL); `test_the_uncertainty_limit_and_mains`, `test_calibrate_then_set_in_the_use_mode`, `test_set_beyond_what_the_bench_reaches_is_an_error`, `test_set_with_no_calibration_is_an_error` (CLI). On hardware: ETB-SWE4-002 §13E |
| SHAKER-FR-008 | SHAKER-ARC-001 | SHAKER-DD-DRIVER | `closed_loop.py`: `ClosedLoopMixin`, `regulate`, `_start_amplitude`, `_step`, `Regulation`, `_next_amplitude`, `hold`, `Hold`, `checked_number`; `_need_reference` | `test_reaches_the_target_within_tolerance`, `test_no_step_more_than_doubles`, `test_a_target_beyond_the_limit_is_not_reached_and_stops`, `test_too_few_iterations_is_not_reached`, `test_a_tight_tolerance`, `test_the_band_can_be_regulated`, `test_refused`, `test_the_loop_is_logged`, `test_holds_after_regulating`, `test_a_target_given_that_it_is_not_at`, `test_refused_when_off_or_with_no_target`, `test_the_use_mode_does_not_calibrate_or_regulate`, `test_hold_is_refused_in_the_use_mode`, `test_regulate_and_hold` (CLI). On hardware: ETB-SWE4-002 §13E |
| SHAKER-FR-009 | SHAKER-ARC-001 | SHAKER-DD-CALIBRATION, SHAKER-DD-DRIVER | `Calibration`, `CalibrationPoint`, `fit`, `Fit`, `_repeatability`, `_interpolation`, `_uncertainty`, `coverage_factor`, `amplitude_for`, `OpenLoopMixin._mains_notes`, `save`, `load`, `from_dict`, `utc_now`, `Shaker.calibrate` (`mounting`, `tone_frequency_hz`), `load_calibration`, `connect` (`calibration`) | `SWE4-UT-SHAKERCAL` (89), notably `TestFit` (`test_interpolation_takes_the_largest_error`, `test_points_near_the_noise_floor_are_left_out`, `test_few_degrees_of_freedom_widen_the_coverage_factor`, `test_not_traceable_unless_the_reference_says_so`), `TestHelpers`, `test_save_and_load`, `test_the_mounting_and_the_tone_frequency_are_kept`, `test_what_it_was_made_with_is_kept`, `test_refused`; `test_a_missing_calibration_file_is_not_an_error`, `test_a_bad_calibration_file_is`, `test_a_calibration_starts_the_loop_close`, `test_a_calibration_is_loaded_from_the_bench_file`, `test_load_calibration`, `test_a_calibration_of_another_measure_is_not_used`, `test_calibrate_checks_every_setting_first`, `test_the_calibration_records_what_it_was_made_with`, `test_the_reference_may_state_its_mass_and_uncertainty`, `test_calibrating_needs_the_exciter_named`, `test_mains_is_a_warning_in_the_calibration_mode`, `test_calibrate_and_save` (CLI). On hardware: ETB-SWE4-002 §13E |
| SHAKER-FR-010 | SHAKER-ARC-001 | SHAKER-DD-SIMULATOR | `ExciterModel`, `SimulatedReference` | `SWE4-UT-SHAKER` (117) runs against it; notably `test_the_model_is_not_proportional`, `test_it_reads_what_the_board_generates`, `test_measure_when_off_reads_noise` |
| SHAKER-FR-011 | SHAKER-ARC-001 | SHAKER-DD-CLI | `cli.py`, `benchtools/cli.py` | `SWE4-UT-SHAKERCLI` (18): `test_info`, `test_regulate_and_hold`, `test_measure`, `test_calibrate_and_save`, `test_calibrate_then_set_in_the_use_mode`, `test_set_beyond_what_the_bench_reaches_is_an_error`, `test_set_with_no_calibration_is_an_error`, `test_expect`, `test_on_and_off`, `test_a_setting_beyond_the_limit_is_an_error`, `test_a_bad_reference_option`, `test_a_reference_plugin_not_loaded`, `test_reference_options_are_typed` |
| SHAKER-FR-012 | SHAKER-ARC-001 | SHAKER-DD-DRIVER, SHAKER-DD-REFERENCE, SHAKER-DD-KEPLERREF | `register_driver("shaker", …)`, `EVENT_SOURCE`, `_SOURCE_PREFIXES`, `_open_reference`, `Registry.hook_of`, `REFERENCE_HOOK`, `ReferenceAccelerometer`, `check_reference`, `REFERENCE_INTERFACE_VERSION`, `plugins/kepler/reference.py` | `test_registered`, `test_a_reference_from_a_plugin`, `test_errors_name_what_is_loaded`, `test_a_failure_opening_the_reference_closes_the_generator`, `test_a_plugin_reference_missing_a_member_is_refused_and_closed`, `test_a_plugin_reference_of_another_version_is_refused`, `test_the_protocol_and_the_check_agree`, `SWE4-UT-SHAKERKEP` (15), notably `test_only_reads_and_the_screen_routine_are_sent`; `test_the_example_specification_passes_on_the_simulated_bench`; `test_shipped_benches.py`. On hardware: ETB-SWE4-002 §13E |
| SHAKER-FR-013 | SHAKER-ARC-001 | SHAKER-DD-CALIBRATION, SHAKER-DD-DRIVER, SHAKER-DD-CLI | `expectation.py`: `Expectation`, `expectation_for`, `_response`, `_interpolated`, `between`, `forward`, `inverse`, `_extrapolate`, `left_out_error`, `predictors`, `brackets`, `difference`, `tone_deviation`, `_table`, `forward_term`, `_expanded`, `REPRODUCIBILITY_NOTE`; `OpenLoopMixin.expect`, `_expectation`; `cli.py` (`expect`); `specs/shaker.yaml` | `TestExpectation` (21), `TestBrackets` (2), `TestCurves` (3) (SHAKERCAL); `TestExpect` (6) (SHAKER); `test_expect` (CLI); `test_the_example_specification_passes_on_the_simulated_bench`. On hardware: the expectation from the bench sweep, ETB-SWE4-002 §13E |

### SHAKER non-functional

| Requirement | Evidence |
|---|---|
| SHAKER-NFR-001 | `test_no_mandatory_third_party_imports` and `test_layering.py`; SWE4-UT-SHAKER and -SHAKERCLI run on a bare install against the simulator; inspection: no device name or command under `benchtools/instruments/shaker/`, the Kepler reference is in `plugins/kepler/reference.py` |

## 16. RUN requirements to design, code and test

| Requirement | Architecture | Design unit | Source | Verifying test(s) |
|---|---|---|---|---|
| RUN-FR-001 | ARC-001 | RUN-DD-BENCH | `runner/bench.py` | `test_named_bench_file`, `test_simulate_overrides_the_configured_resource` |
| RUN-FR-002 | ARC-001 | RUN-DD-BENCH | `BenchConfig`, `load_bench` | `TestBenchConfig` (6), `TestInstrumentConfig` (7) |
| RUN-FR-003 | ARC-001 | RUN-DD-BENCH | driver registry | `TestDriverRegistry` (2), `test_unknown_driver_lists_the_registered_ones` |
| RUN-FR-004 | ARC-001 | RUN-DD-BENCH | `Bench.get`, `Bench.close` | `test_instruments_connect_on_first_use`, `test_the_same_instance_is_reused`, `test_close_releases_everything` |
| RUN-FR-005 | ARC-001 | RUN-DD-BENCH | `BenchConfig.simulated`, `Bench(simulate=)` | `test_simulated_factory`, `test_simulated_run_passes` |
| RUN-FR-006 | ARC-001 | RUN-DD-BENCH | `Bench.is_simulated` | `test_all_sim_resources_count_as_simulated`, `test_a_real_resource_is_not_simulated`, `test_a_mixed_bench_is_not_simulated`, `test_simulate_flag_forces_it` |
| RUN-FR-007 | RUN-ARC-001, AD-27 | RUN-DD-BENCH, CORE-DD-PATHS | `Bench._resolve_options`, `BenchConfig.directory`, `resolve_input_path`, `@input_paths` on `JLinkProbe.connect` and `NordicDongle.connect` | `TestBenchOptions` (4), `test_a_shipped_specification_runs_the_same_from_outside_the_checkout` (14), `TestResolveInputPath` (14), `TestEveryDriverDeclaresItsInputFiles` (28) |
| RUN-FR-008 | RUN-ARC-001, AD-28 | RUN-DD-SPEC, RUN-DD-BENCH, RUN-DD-REPORT | `_parse_instruments`, `TestSpec.instrument_events`; `InstrumentConfig.event`, `Bench.name_events`, `event_source_for`, `check_event_sources`; `BenchRunner.run`; the report's Instruments table | `SWE4-UT-EVENTNAMES` (21) |
| RUN-FR-010 | ARC-001 | RUN-DD-SPEC | `runner/spec.py` | `test_json_needs_no_third_party_package`, `test_yaml_when_available` |
| RUN-FR-011 | ARC-001 | RUN-DD-SPEC | `TestSpec.from_mapping` | `TestSpecParsing` (8) |
| RUN-FR-012 | ARC-001 | RUN-DD-SPEC | `TestCase.requirement` | `test_case_requirements_list_is_joined`, `test_requirement_roll_up` |
| RUN-FR-013 | ARC-001 | RUN-DD-RESOLVE | `runner/resolve.py` | `TestResolution` (9), `TestErrors` (4) |
| RUN-FR-014 | ARC-001 | RUN-DD-SPEC | validation in `from_mapping` | `test_malformed_specifications_are_reported` (7), `TestExpectationParsing` (6) |
| RUN-FR-015 | ARC-001 | RUN-DD-SPEC | `TestCase.skip` | `test_skip_is_carried`, `test_skipped_test_is_not_executed` |
| RUN-FR-016 | ARC-001 | RUN-DD-RESOLVE, RUN-DD-SPEC | `Reference`, `parse_references`, `resolve_references`, `Expectation.limit_against`; `BenchRunner.run_step` resolves arguments | `TestReferences` (9), `TestLimitsTakenFromAnEarlierStep` (6), `SWE4-UT-BRINGUP` (12); `SWE4-UT-SELFCHECK` (7), `SWE4-UT-FIVEINST` (8) |
| RUN-FR-017 | RUN-ARC-001, AD-27 | RUN-DD-RUNNER, CORE-DD-PATHS | `BenchRunner.run_step` resolves declared arguments; `resolve_arguments`, `search_locations`, `@input_paths` on the S2-LP, dongle and probe methods | `TestStepArguments` (3), `test_a_shipped_specification_runs_the_same_from_outside_the_checkout` (14), `TestResolveInputPath` (14), `TestResolveArguments` (3), `TestDeclaration` (3) |
| RUN-FR-020 | ARC-001 | RUN-DD-LIMITS | `Limit` | `TestChecking.test_maximum/minimum/two_sided` |
| RUN-FR-021 | ARC-001 | RUN-DD-LIMITS | `Limit.window` | `test_absolute_tolerance`, `test_percentage_tolerance`, `test_exact_equality` |
| RUN-FR-022 | ARC-001 | RUN-DD-SPEC | `Expectation.scale` | `test_measured_value_is_scaled_for_the_limit` |
| RUN-FR-023 | ARC-001 | RUN-DD-LIMITS | `Limit.text`, `LimitOutcome.reason` | `TestRendering` (6), `test_out_of_limit_is_a_failure_not_an_error` |
| RUN-FR-024 | ARC-001 | RUN-DD-LIMITS | `TextLimit`, `Expectation._limit_for`, `_format_value` | `TestTextLimits` (8), `test_the_reported_version_is_recorded_as_text`; `SWE4-UT-FIVEINST` (8) |
| RUN-FR-025 | ARC-001 | RUN-DD-SPEC, RUN-DD-ENGINE | `spec.render`, `Expectation.format`, `BenchRunner._render_limit`, `MeasurementRecord.as_dict` | `TestHowAValueIsReported` (8), `test_the_identifier_is_reported_in_hex`, `test_the_number_is_still_in_the_record` |
| RUN-FR-030 | ARC-001 | RUN-DD-RUNNER, -RESULTS | `runner/runner.py`, `results.py` | `TestHappyPath` (7); `SWE4-UT-SELFCHECK` (7) |
| RUN-FR-031 | ARC-001 | RUN-DD-RUNNER | error vs failure classification | `TestFailureVersusError` (9); `SWE4-UT-SELFCHECK` (7) |
| RUN-FR-032 | ARC-001 | RUN-DD-RUNNER | setup abort, teardown `finally` | `test_setup_failure_aborts_the_suite`, `test_teardown_runs_even_after_a_failure` |
| RUN-FR-033 | ARC-001 | RUN-DD-RUNNER | `stop_on_error` | `test_a_failure_does_not_stop_later_tests`, `test_stop_on_error_abandons_the_rest`; `SWE4-UT-SELFCHECK` (7) |
| RUN-FR-034 | ARC-001 | RUN-DD-RUNNER | `_resolve_action` | `test_private_methods_are_unreachable` |
| RUN-FR-035 | ARC-001 | RUN-DD-BENCH | `Bench.require` | `test_missing_instrument_is_reported_before_anything_runs`, `test_require_reports_everything_missing`, `test_the_simulated_bench_provides_every_shipped_specification` (14) |
| RUN-FR-036 | ARC-001 | RUN-DD-RUNNER | `_resolve_action` property branch | `TestPropertySteps` (6), notably `test_the_value_is_the_one_at_the_time_of_the_step` |
| RUN-FR-037 | ARC-001 | RUN-DD-BENCH, RUN-DD-RESULTS, RUN-DD-REPORT | `Bench.describe_instruments`, `RunRecord.instruments`, the report's Instruments table | `TestDescribingInstruments` (4), `TestInstrumentsInTheRecord` (2), `TestInstrumentsSection` (4); `SWE4-UT-SELFCHECK` (7) |
| RUN-FR-040 | ARC-001 | RUN-DD-RESULTS | `requirements_verified` | `test_requirement_roll_up`, `test_requirement_takes_the_worst_of_its_tests`, `test_requirements_table` |
| RUN-FR-041 | ARC-001 | RUN-DD-REPORT | `write_json` | `TestJson` (3) |
| RUN-FR-042 | ARC-001 | RUN-DD-REPORT | `format_markdown` | `TestMarkdown` (8) |
| RUN-FR-043 | ARC-001 | RUN-DD-REPORT | `write_junit` | `TestJunit` (6) |
| RUN-FR-054 | RUN-ARC-001 | RUN-DD-SPEC, RUN-DD-RUNCLI | `TestSpec.warning`, `_warnings_of`, `_announce_warnings` | `test_the_warning_is_printed_before_anything_runs` |
| RUN-FR-055 | RUN-ARC-001 | RUN-DD-RUNCLI | `_announce_warnings` (stderr) | `test_the_warning_is_printed_before_anything_runs` |
| RUN-FR-056 | RUN-ARC-001 | RUN-DD-RUNCLI | `_acknowledged`, `--acknowledge` | `test_hardware_without_a_terminal_refuses_to_start`, `test_a_terminal_is_asked_and_yes_proceeds`, `test_anything_but_yes_stops_the_run` (4) |
| RUN-FR-057 | RUN-ARC-001 | RUN-DD-RUNCLI | `_acknowledged`, `_EXIT_NOT_ACKNOWLEDGED` | `test_a_simulated_run_is_not_gated`, `test_a_specification_with_no_warning_is_never_gated` |
| RUN-FR-058 | RUN-ARC-001 | RUN-DD-SPEC, RUN-DD-RESULTS, RUN-DD-REPORT | `substitute_parameters`, `TestSpec.parameters`, `RunRecord.parameters` | `SWE4-UT-PARAMS` (7) |
| RUN-FR-059 | RUN-ARC-001 | RUN-DD-RUNNER, RUN-DD-RESULTS, RUN-DD-REPORT, RUN-DD-CLI | `BenchRunner.run(selection)`, `check_selection`, `NOT_SELECTED`, `RunRecord.selection`, `--test` | `SWE4-UT-SELECT` (14) |
| RUN-FR-060 | RUN-ARC-001 | RUN-DD-RUNNER | `BenchRunner.run`, `_plan`, `run_case`, `_log_case_end`, `run_step`, `_execute_step`, `PHASE_*` | `SWE4-UT-RUNEVENTS` (21) |
| RUN-FR-061 | RUN-ARC-001 | RUN-DD-CONTROL, RUN-DD-RUNNER, RUN-DD-CLI | `ControlServer`, `HOST`, `--control` | `SWE4-UT-CONTROL` (33) |
| RUN-FR-062 | RUN-ARC-001 | RUN-DD-CONTROL, RUN-DD-RUNNER, RUN-DD-CLI | `RunControl.checkpoint`, `request`, `status`; `run_steps` | `SWE4-UT-CONTROL` (33) |
| RUN-FR-063 | RUN-ARC-001 | RUN-DD-CONTROL, RUN-DD-RUNNER, RUN-DD-CLI | `ABORT`, `ABORTED`, `_run_tests`, `_Interrupted` | `SWE4-UT-CONTROL` (33) |
| RUN-FR-064 | RUN-ARC-001 | RUN-DD-CONTROL, RUN-DD-RUNNER, RUN-DD-CLI | `RESTART_FROM`, `_restart`, `_restart_refusal`, `_references_in`, `run_case(first, kept)`, `SKIPPED_BY_OPERATOR` | `SWE4-UT-CONTROL` (33) |
| RUN-FR-065 | RUN-ARC-001 | RUN-DD-CONTROL, RUN-DD-RUNNER, RUN-DD-CLI | `RunControl._refusal`, `control` and `control_applied` records | `SWE4-UT-CONTROL` (33) |
| RUN-FR-066 | RUN-ARC-001 | RUN-DD-CONTROL, RUN-DD-RUNNER | `READ_SETUP`, `_read_setups` | `TestRunner` (3) |
| RUN-FR-067 | ARC-001 | RUN-DD-LIMITS, RUN-DD-SPEC | `TextLimit.one_of`, `ignore_case`, `Expectation.ignore_case` | `SWE4-UT-COMPARE`: `TestTextForms`, `test_equals_from_a_saved_reply_ignoring_case`, `test_a_bound_written_as_not_a_finite_number_is_a_load_error`, `test_an_empty_text_in_one_of_is_a_value_like_any_other`, `TestRoundThreeOfReview` |
| RUN-FR-068 | ARC-001 | RUN-DD-LIMITS | `TextLimit.matches`, `reason` | `SWE4-UT-COMPARE`: `test_matches_is_a_whole_match_with_a_reason`, `test_a_malformed_text_limit_is_a_load_error` |
| RUN-FR-069 | ARC-001, AD-22 | RUN-DD-SPEC | `Expectation._deferred`, `limit_against` | `SWE4-UT-COMPARE`: `TestBoundsFromSavedValues`, `test_a_loaded_battery_no_higher_than_unloaded_in_a_run`, `test_a_reading_above_the_saved_bound_fails_and_says_by_how_much`, `test_a_saved_bound_that_is_not_finite_is_an_error`, `test_a_malformed_limit_with_a_saved_value_is_still_a_load_error` |
| RUN-FR-070 | ARC-001, AD-22 | RUN-DD-RUNNER | `_action_compute`, `COMPUTE_OPERATIONS` | `SWE4-UT-COMPARE`: `TestCompute` |
| RUN-FR-071 | ARC-001 | RUN-DD-SPEC, RUN-DD-BENCH | `VersionRequirement`, `parse_version`, `required_benchtools`, `TestSpec.requires`, `BenchConfig.requires` | `SWE4-UT-SPEC`: `TestVersions`, `TestTheRequiresBlock`, `TestSpecificationRequires`, `TestBenchRequires`, `TestTheRunCommand` |
| RUN-FR-072 | ARC-001 | RUN-DD-RESULTS, RUN-DD-RUNNER, RUN-DD-REPORT, CORE-DD-PLUGINS, VIEW-DD-STATE, VIEW-DD-REPORT | `RunRecord.benchtools`, `benchtools_ref`, `benchtools_dirty`, `requires`; `benchtools_source`, `source_ref`; `run_start`; `benchtools_text`, `requires_text`; the viewer report's Run table | `SWE4-UT-SPEC`: `TestTheVersionIsRecorded`, `TestTheCommitBesideTheVersion`, `TestTheRequirementIsRecorded` |
| VIEW-FR-001 | VIEW-ARC-001 | VIEW-DD-SERVER, VIEW-DD-PAGE | `ViewerServer`, `_Handler._static`, `static/*`, `benchtools view` | `TestPage` (4), `TestCommandLine` (2) |
| VIEW-FR-002 | VIEW-ARC-001 | VIEW-DD-SERVER | `_Handler._host_allowed`, `GUARD_HEADER` | `TestGuards` (4) |
| VIEW-FR-003 | VIEW-ARC-001 | VIEW-DD-STATE, VIEW-DD-SERVER | `RunState.apply`, `Hub.follow`, `Hub.poll` | `SWE4-UT-VIEWSTATE` (14), `test_attach_to_a_finished_log_shows_the_run` |
| VIEW-FR-004 | VIEW-ARC-001 | VIEW-DD-STATE, VIEW-DD-PAGE | `describe_step`, `RunState`, `renderRun` | `TestDescribeStep` (4), `TestRebuild` (6) |
| VIEW-FR-005 | VIEW-ARC-001 | VIEW-DD-SERVER, VIEW-DD-PAGE | `Hub.since`, `Hub.wait`, `_Handler._events`, `connect` | `test_the_event_stream_replays_the_log_then_the_state`, `test_records_arriving_later_are_not_lost` |
| VIEW-FR-006 | VIEW-ARC-001 | VIEW-DD-SERVER, VIEW-DD-PAGE | `_Handler._control`, `send_control`, `updateControls`, `control` | `TestControl` (4), `TestControlRecords` (4) |
| VIEW-FR-007 | VIEW-ARC-001 | VIEW-DD-SERVER | `Catalogue`, `Launcher.start` | `TestCatalogue` (2), `TestStart` (4) |
| VIEW-FR-008 | VIEW-ARC-001 | VIEW-DD-SERVER, VIEW-DD-PAGE | `Launcher.start` (warning), `showSpec` | `test_a_warning_must_be_acknowledged_on_hardware`, `test_specifications_with_their_test_cases_and_warnings` |
| VIEW-FR-009 | VIEW-ARC-001 | VIEW-DD-SERVER, VIEW-DD-STATE, VIEW-DD-PAGE | `/api/attach`, `Hub.control_port`, `_on_control_listening`, `renderEvents` | `test_attach_needs_a_log_and_a_numeric_port`, `test_the_control_port_is_taken_from_the_log` |
| VIEW-FR-010 | VIEW-ARC-001 | VIEW-DD-TRAFFIC, VIEW-DD-PAGE | `classify`, `Traffic`, `loadInstruments` | `TestClassify` (11), `TestPairing` (7), `test_every_supply_query_has_its_reply`, `test_no_dongle_reply_is_left_unasked` |
| VIEW-FR-011 | VIEW-ARC-001 | VIEW-DD-TRAFFIC, VIEW-DD-SERVER | `PsuPanel`, `JlinkPanel`, `panel_for`, `Hub._apply` | `TestPanels` (3), `test_the_panels_are_built` |
| VIEW-FR-012 | VIEW-ARC-001 | VIEW-DD-TRAFFIC, VIEW-DD-SERVER, VIEW-DD-PAGE | `Traffic.view(t0, t1)`, `Hub.instruments`, `/api/instruments`, `toggleStep` | `test_a_step_s_window_holds_only_its_own_traffic`, `TestInstruments` (4) |
| VIEW-FR-013 | VIEW-ARC-001 | VIEW-DD-RADIO, VIEW-DD-PAGE | `RfFrames`, `loadRadio` | `TestFrames` (6) |
| VIEW-FR-014 | VIEW-ARC-001 | VIEW-DD-RADIO, VIEW-DD-SERVER | `RfFrames.view(sensor)`, `/api/radio` | `test_each_sensor_s_latest_frame_of_each_type`, `test_one_sensor_only` |
| VIEW-FR-015 | VIEW-ARC-001 | VIEW-DD-RADIO, VIEW-DD-SERVER, VIEW-DD-PAGE | `BleAir`, `parse_fields`, `Hub.bluetooth`, `/api/ble`, `loadBle` | `TestBle` (6) |
| VIEW-FR-016 | VIEW-ARC-001 | VIEW-DD-GRAPHS | `Readings`, `lineChart` | `TestReadings` (5), `test_the_hub_serves_graphs` |
| VIEW-FR-017 | VIEW-ARC-001 | VIEW-DD-GRAPHS | `advertising`, `_intervals` | `TestAdvertising` (4) |
| VIEW-FR-018 | VIEW-ARC-001 | VIEW-DD-GRAPHS, VIEW-DD-SERVER | `step_markers`, `Hub.graphs`, `/api/graphs`, `lineChart` | `test_step_markers_in_time_order` |
| VIEW-FR-019 | VIEW-ARC-001 | VIEW-DD-PAGE | `heldBack`, `renderCount`, `events-pause` | Browser check (SWE4 report); `test_the_hub_tags_records_and_lists_the_tests` |
| VIEW-FR-020 | VIEW-ARC-001 | VIEW-DD-TAGS, VIEW-DD-PAGE | `Tagger._kinds`, `shown`, `KINDS` | `TestKinds` (9) |
| VIEW-FR-021 | VIEW-ARC-001 | VIEW-DD-TAGS, VIEW-DD-SERVER, VIEW-DD-PAGE | `sensor_of`, `Tagger.tag`, `Tagger.tests`, `shown` | `TestSensor` (6), `TestTest` (3), `test_the_hub_tags_records_and_lists_the_tests` |
| VIEW-FR-022 | VIEW-ARC-001 | VIEW-DD-STATUS | `InstrumentStatus`, `renderStatus` | `TestInstruments` (3), `test_the_hub_serves_status` |
| VIEW-FR-023 | VIEW-ARC-001 | VIEW-DD-STATUS | `progress`, `_steps_to_run` | `test_part_way_through`, `test_a_test_case_that_ended_early_leaves_the_total`, `test_test_cases_not_selected_are_not_counted`, `test_a_restart_counts_its_steps_again`, `test_setup_and_teardown_are_named` |
| VIEW-FR-024 | VIEW-ARC-001 | VIEW-DD-STATUS | `_expected`, `MIN_STEPS_FOR_ESTIMATE` | `test_the_estimate_uses_the_same_step_then_its_action_then_all` |
| VIEW-FR-025 | VIEW-ARC-001 | VIEW-DD-SERVER | `_authorised`, `_sign_in`, `is_loopback`, `new_token`, `--bind` | `TestToken` (8), `test_another_address_without_a_token_is_refused`, `test_reached_by_another_address_of_this_machine` |
| VIEW-FR-026 | VIEW-ARC-001 | VIEW-DD-SERVER | `_post_refusal`, `--read-only` | `TestReadOnly` (2) |
| VIEW-FR-027 | VIEW-ARC-001 | VIEW-DD-SERVER, RUN-DD-CONTROL | `ViewerServer(tls=)`, `--tls-cert`, `--tls-key`; `ControlServer` on `HOST` | `test_https_with_a_certificate`, `test_it_listens_on_127_0_0_1_only` |
| VIEW-FR-028 | VIEW-ARC-001 | VIEW-DD-KEPLER | `KeplerPanel.feed`, `KeplerView.feed`, `byte_roles`, `header_rows`, `payload_rows`, `renderLatest` | `TestLatestData` (6) |
| VIEW-FR-029 | VIEW-ARC-001 | VIEW-DD-KEPLER | `KeplerView.view` (config, groups), `CONFIG_GROUPS`, `renderConfig` | `TestConfig` (4), `test_the_frames_list_names_config_parameters` |
| VIEW-FR-030 | VIEW-ARC-001 | VIEW-DD-KEPLER | `KeplerView` (identification), `renderIdentification` | `TestIdentification` (2) |
| VIEW-FR-031 | VIEW-ARC-001 | VIEW-DD-SENSOR | `SensorSeries.feed`, `_first_copy` | `TestEnvironment` (3) |
| VIEW-FR-032 | VIEW-ARC-001 | VIEW-DD-SENSOR | `SensorSeries._alive`, `_twf`, `to_mg`, `to_mm_s`, `lineChart` (raw) | `TestConversion` (2), `TestShortInterval` (7) |
| VIEW-FR-033 | VIEW-ARC-001 | VIEW-DD-SENSOR | `SensorSeries.view` (ticks, delta), `zoom` | `TestTicks` (2) |
| VIEW-FR-034 | VIEW-ARC-001 | VIEW-DD-TWF | `TwfAssembler.feed`, `_Capture.waveform` | `test_sample_for_sample_under_each_method` (4), `test_a_missing_packet_is_a_gap`, `test_distance_spreads_a_lost_packet_across_the_waveform`, `test_the_twf_scale_sets_mg_and_the_odr_code_the_time`, `test_packet_zero_after_a_complete_capture_starts_the_next` |
| VIEW-FR-035 | VIEW-ARC-001 | VIEW-DD-TWF | `benchtools.analysis.spectrum`: `spectrum`, `fill_gaps`, `_fft`; `TwfAssembler.view`, `loadTwf` | `TestSpectrum` (5) |
| VIEW-FR-036 | VIEW-ARC-001 | VIEW-DD-TWF | `TwfAssembler.view` (fallback), `zoomTwf` | `test_buffer_and_axis_from_the_frame` |
| VIEW-FR-037 | VIEW-ARC-001 | VIEW-DD-DIAG | `Diagnostics`, `_TypeStats`, `KeplerPanel.action` (reset), `loadDiagnostics` | `test_frames_packets_and_drops`, `test_periods_mean_deviation_and_extremes_with_their_frames`, `test_a_lost_first_copy_still_counts_the_frame`, `test_a_burst_closes_after_a_gap_without_a_first_copy`, `test_a_burst_still_arriving_is_not_yet_counted`, `test_types_without_a_counter_count_no_drops`, `test_one_sensor_at_a_time_and_reset` |
| VIEW-FR-038 | VIEW-ARC-001 | VIEW-DD-DIAG | `_TypeStats.recent`, Auto/Hold | `test_the_last_ten_frames_newest_first_with_their_deltas`, `test_an_unknown_type_is_counted_not_an_error` |
| VIEW-FR-039 | VIEW-ARC-001 | VIEW-DD-DIAG | `SyncTracker` | `TestSync` (5) |
| VIEW-FR-040 | VIEW-ARC-001 | VIEW-DD-REPORT | `NotesStore`, `/api/notes`, `notes.js` | `TestNotes` (4), `test_the_api_saves_notes_and_serves_the_report` |
| VIEW-FR-041 | VIEW-ARC-001 | VIEW-DD-REPORT | `build_report`, `_block`, `Hub.panel_reports`, `KeplerPanel.report`, `svg_chart`, `/api/report` | `TestSvgChart` (2), `TestReport` (3); `SWE4-UT-PLUGINS`: `test_the_report_carries_each_panels_sections`, `test_a_panel_whose_report_fails_is_left_out` |
| VIEW-FR-042 | VIEW-ARC-001 | VIEW-DD-REPORT | `_CSS` (print), `report-print` | `test_it_is_self_contained_and_escaped` |
| VIEW-FR-043 | VIEW-ARC-001 | VIEW-DD-STGUI | `StGui`, `rf_setup_rows` | `test_rf_setup_rows`, `test_the_hub_serves_the_page_and_the_file` |
| VIEW-FR-044 | VIEW-ARC-001 | VIEW-DD-STGUI | `register_rows`, `regs_text`, `/api/stgui/regs` | `test_register_rows_mark_a_changed_register`, `test_the_register_file_round_trips` |
| VIEW-FR-045 | VIEW-ARC-001 | VIEW-DD-STGUI | `st_row`, `/api/stgui/refresh`, `stgui.js` | `test_frames_as_st_s_gui_lists_them`, `test_nothing_read_yet` |
| VIEW-FR-046 | VIEW-ARC-001 | VIEW-DD-SERVER | `ViewerServer.handle_error`, `_CLIENT_WENT_AWAY` | `TestClientGoesAway` (7) |
| VIEW-FR-047 | VIEW-ARC-001, AD-29 | VIEW-DD-SERVER, VIEW-DD-RADIO, VIEW-DD-KEPLER | `dut_panels`, `plugins_view` (tabs), `run_plugins`, `Hub.panel_view`, `panel_call`, `Hub.panel_action`, `Hub.panel_reports`, `_plugin_static`, `missing_plugins`; `plugins.decode` in `sensor_of`, `decode_with_plugin` and `plugin_of_decoder` in `RfFrames.feed`; the `frame_summary` and `sensor_fields` hooks of the plugin that reads the frame, `plain_summary`; `static/plugins.js`, `registerRfView`, `addRfTab`; `KeplerPanel` | `SWE4-UT-PLUGINS`: `TestViewer`, `TestViewerWithoutThePlugins`, `TestPanelInterface`, `TestRoundOneOfReview303`, `TestTheRecordNamesItsDecoder` |
| VIEW-FR-048 | VIEW-ARC-001 | VIEW-DD-STEPEVENTS, VIEW-DD-SERVER, VIEW-DD-PAGE | `StepEvents`, `category`, `step_view`, `step_query`, `Hub.step`, `/api/step`, `toggleStep`, `stepPanel` | `SWE4-UT-VIEWSTEPS`: `test_every_step_lists_exactly_its_own_records`, `TestAttribution` (8), `TestCategory` (13), `TestRunBound` (5); `TestStep` (6), `TestFollowRebuilds` (2) |
| RUN-FR-050 | ARC-001 | RUN-DD-CLI | `runner/cli.py` | `TestRunCommand` (8) |
| RUN-FR-051 | ARC-001 | RUN-DD-CLI | exit statuses | `test_simulated_run_passes`, `test_failure_exits_nonzero`, `test_no_bench_and_no_simulate_is_a_usage_error` |
| RUN-FR-052 | ARC-001 | RUN-DD-CLI | report path suffixing | `test_several_specs_get_suffixed_reports` |
| RUN-FR-053 | ARC-001 | RUN-DD-CLI | `benchtools/cli.py` | `TestTopLevelDispatch` (7) |

## 17. Architecture to design to source

| Architectural element | Design unit | Source |
|---|---|---|
| CORE-ARC-006 | CORE-DD-INSTRUMENT | `core/instrument.py` |
| CORE-ARC-001 | CORE-DD-SCPI | `core/scpi.py` |
| CORE-ARC-002 | CORE-DD-TRANSPORT | `core/transport/base.py` |
| CORE-ARC-003 | CORE-DD-VXI11, -SOCKET, -VISA, -PROCESS, -SERIAL, -FACTORY | `core/transport/{vxi11,socket_raw,visa_backend,process,serial_port,factory,constants}.py` |
| CORE-ARC-004 | CORE-DD-SIM, CORE-DD-MOCK | `core/simulator.py`, `core/transport/mock.py` |
| CORE-ARC-005 | CORE-DD-ENUMS, -VALIDATE, -ERR | `core/{enums,validation,errors}.py` |
| CORE-ARC-007 | CORE-DD-FIRMWARE | `core/firmware.py` |
| ANA-ARC-001 | ANA-DD-WAVEFORM | `analysis/waveform.py` |
| ANA-ARC-002 | ANA-DD-MEASURE, ANA-DD-PLOT | `analysis/{measure,plotting}.py` |
| INST-ARC-001 | INST-DD-GENERIC | `instruments/generic.py` |
| SCOPE-ARC-001 | SCOPE-DD-SCOPE, -CONST, -SIM, -CLI | `instruments/tek3014b/*.py` |
| PSCOPE-ARC-001 | PSCOPE-DD-SCOPE, -SDK, -CONST, -SIM, -CLI | `instruments/picoscope3000/{scope,sdk,constants,simulator,cli}.py` |
| PPK-ARC-001 | PPK-DD-DRIVER, -PROTOCOL, -MEASUREMENT, -CONST, -SIM, -CLI | `instruments/ppk2/{ppk2,protocol,measurement,constants,simulator,cli}.py` |
| SHAKER-ARC-001 | SHAKER-DD-DRIVER, -CONST, -REFERENCE, -VIBRATION, -CALIBRATION, -SIMULATOR, -CLI, -KEPLERREF | `instruments/shaker/{shaker,constants,reference,vibration,calibration,simulator,cli}.py`, `plugins/kepler/reference.py` |
| JLINK-ARC-001 | JLINK-DD-GDBMI, -SESSION, -SERVER, -RTT, -SWO, -TIMING, -CONST, -SIM, -PROBE, -CLI | `instruments/jlink/*.py` |
| BLE-ARC-001 | BLE-DD-PROTOCOL, -SESSION, -PROFILE, -LATENCY, -CONST, -DONGLE, -SIM, -CLI | `instruments/nordic_dongle/*.py` |
| BLE-ARC-001 | BLE-DD-CDC, -TIMESTAMP, -SCANNER, -NUS, -CMD, -MAIN, -BUILD, -TEST | `firmware/nordic_dongle/{src,include,config,ses,gcc,scripts,test}/*` |
| S2LP-ARC-001 | S2LP-DD-S2LP, -REGS, -CONFIG, -PROTOCOL, -SESSION, -PACKETS, -SIM, -CLI, -CONST | `instruments/s2lp/{s2lp,registers,configuration,protocol,session,packets,simulator,cli,constants}.py` |
| PSU-ARC-001 | PSU-DD-PSU, -CONST, -SIM, -CLI | `instruments/gpd3303d/{psu,constants,simulator,cli}.py` |
| DMM-ARC-001 | DMM-DD-DMM, -PROTO, -CONST, -SIM, -CLI | `instruments/tti1604/{dmm,protocol,constants,simulator,cli}.py` |
| SER-ARC-001 | SER-DD-DRIVER, -CONSOLE, -CONST, -SIM, -CLI | `instruments/serial_capture/{capture,errors,console,constants,simulator,cli}.py` |
| S2LP-ARC-001 | S2LP-DD-KITHOST, S2LP-DD-KITFW | `instruments/s2lp/{kit_firmware,kit_driver}.py`, `firmware/s2lp_kit/{include,src,test}/*` |
| RUN-ARC-001 | RUN-DD-SPEC, -LIMITS, -RESOLVE, -BENCH, -RESULTS, -RUNNER, -CONTROL, -REPORT, -CLI | `runner/*.py`, `cli.py` |
| PICO-ARC-001 | PICO-DD-DRIVER, -CONST, -SIM, -CLI, -FLASH | `instruments/pico2_test_board/{thermometer,constants,simulator,cli,flash}.py` |
| PICO-ARC-001 | PICO-DD-PROTOCOL, -VERSION, -BOARD, -HAL, -SHT30, -TEXT, -PARSER, -MAIN, -BUILD, -TEST | `firmware/pico2_test_board/{include,src,test}/*`, `CMakeLists.txt`, `pico_sdk_import.cmake` |
| VIEW-ARC-001 | VIEW-DD-STATE, -SERVER, -TRAFFIC, -RADIO, -GRAPHS, -TAGS, -STEPEVENTS, -STATUS, -KEPLER, -SENSOR, -TWF, -DIAG, -REPORT, -STGUI, -PAGE | `viewer/*.py`, `viewer/static/*` |

## 18. Coverage analysis

| Question | Answer |
|---|---|
| Requirements with no verifying test | **None.** All 554 functional requirements in force (555 declared; PICO-FR-044 is withdrawn) and 41 non-functional requirements trace to at least one test, or to a recorded inspection where a test is not the appropriate method (CORE-NFR-002, BLE-FR-090, BLE-NFR-002, and part of CORE-NFR-001). The firmware requirements are verified against the artefact the firmware is built from, in CI. The dongle firmware has also been flashed and run on the bench dongle since 2026-10-04: QS-01 over BLE (ETB-SYS5-002 §6.1) and the bench runs in ETB-SWE4-002 §10.5 to §10.8 (CON-07). |
| Tests not tracing to a requirement | **None.** Every test file names its requirements in its module docstring. |
| Source modules with no design unit | **None**, checked mechanically since #368. Every Python module under `benchtools/` and `plugins/`, and every C file under `firmware/`, names a unit declared in ETB-SWE3-001 (`test_every_module_names_a_declared_design_unit`); a package's `__init__.py` and `__main__.py` carry a `Traces to` line but need not name a unit. No file cites an ID of another scheme, such as `SWE3-DD-VXI11` or `SWE1-FR-001` (`test_no_file_cites_a_unit_of_another_scheme`, `test_no_file_cites_an_id_of_a_retired_scheme`). Before #368 the check accepted a `Traces to` line with no unit in it, and did not read the firmware outside the dongle (ETB-SUP1-002, AUD-v0.03-035) |
| Design units with no source | **None**, checked by `test_every_design_unit_is_cited_by_its_code` since #368: each unit of ETB-SWE3-001 is named by a tracked source, build or page-script file. Before #368, six units were named by no code (AUD-v0.03-035) |
| Stakeholder requirements not decomposed | **None of those in scope.** STK-01 to STK-11 and STK-14 to STK-17 trace downward; STK-06 additionally produces BENCHTOOLS-VISA-001 as its work product. STK-12 is partly addressed (AD-15 constrains the driver boundary for it, and AD-23 reads a markdown command document as a test) and Robot Framework itself is deferred: CON-06, OPEN-04. STK-13 is decomposed into `PSU-` and verified; STK-19 and STK-20 into `S2LP-` and AD-20. STK-18 is decomposed into `DMM-` and verified against a simulated meter and over a serial loopback. It has also run against the physical meter: QS-09 on 2026-10-04 failed (#181), and after the #181 fix the meter's bench test passed 9, skipped 5 and failed none on 2026-10-28 (CON-10, `docs/aspice/qualification/2026-10-28/181_tti1604/`). DMM-OPEN-07 is closed and DMM-OPEN-01 partly answered; the other items in `docs/dmm/TTi1604_Notes.md` §5 are still unconfirmed. |
| Architectural decisions without a verifying test | **None.** AD-01 → `test_full_driver_over_the_socket`; AD-02 → `test_layering.py`; AD-03 → `TestDriverRegistry`; AD-04 → `TestFraming`; AD-05 → `test_payload_containing_a_hash_byte_is_not_re_parsed`; AD-06 → `TestChannelSpread`; AD-07 → `test_busy_is_polled_until_clear`; AD-08 → `TestSpecParsing`; AD-09 → `TestFailureVersusError`; AD-10 → `test_all_sim_resources_count_as_simulated`; AD-11 → `test_the_probe_is_an_instrument_but_not_scpi`, `test_scpi_instrument_is_an_instrument`; AD-12 → `SWE4-UT-GDBMI`, `SWE4-UT-GDBSESSION`, `test_connect_to_the_simulator`; AD-13 → `test_resource_parsing`, `test_a_remote_server_is_never_spawned`; AD-14 → `SWE4-UT-TIMING`, `test_a_short_interval_is_flagged_untrustworthy`; AD-15 → `test_serialises_for_a_report`, `test_shipped_specifications_are_valid`; AD-16 → `SWE4-UT-BLEFW`; AD-17 → `test_both_clocks_are_recorded`, `test_the_host_clock_resolves_a_millisecond`; AD-18 → `test_a_lossy_link_is_declared_rather_than_averaged`, `test_a_dropping_dongle_says_so`; AD-19 → `TestOutputSwitching` (11), notably `test_the_last_channel_off_opens_the_real_switch` and `test_setting_a_voltage_on_a_parked_channel_does_not_energise_it`; AD-20 → `SWE4-UT-S2LPPROTO` and `SWE4-UT-S2LPSESSION` verify the driver against ST's declared command set, and `test_a_polled_capture_reports_its_gaps` verifies the honesty the decision requires; AD-21 → `TestTracking` in `test_psu.py` (14), with `TestTracking` in `test_simulator.py` (10) establishing that the supply really does discard what the driver refuses to send; AD-22 → `TestReferences` (9) and `TestLimitsTakenFromAnEarlierStep` (6) for the mechanism, and `SWE4-UT-BRINGUP` (12) for what it is for - the shipped chained specification, with each fact it establishes broken in turn to confirm it would fail; AD-23 → `SWE4-UT-BLESCRIPT` (58), including `TestTheShippedDocument`, which runs `specs/sensor_commands.md` against the simulated sensor so the worked example cannot rot.; AD-24 → the shared conversion vectors in `test_sht30.c` and `test_matches_the_firmware_vectors`, and the shared two-place vectors in `test_text.c` and `test_two_places_half_away_from_zero`. Since #131 the raw word no longer travels with the reading, so the host-side cross-check AD-24 called for is gone (PICO-FR-044 withdrawn); AD-24 is marked superseded by #131 in ETB-SWE2-001 0.8, and what replaces it - the two-place format check and `Error`/`NAK` - is verified under PICO-FR-027 and -047; AD-25 → `TestConfirmation` (3), `test_an_echo_is_not_found_inside_a_frame`, `TestRanges` (6) in `test_dmm.py`; AD-26 → `TestTheSerialLink` (2), `TestStreamReading` (7), `test_a_measurement_is_taken_after_the_call`, `test_the_ten_second_gate_is_waited_for`; AD-27 → `SWE4-UT-PATHS` (70), notably `test_a_shipped_specification_runs_the_same_from_outside_the_checkout`; AD-28 → `SWE4-UT-EVENTNAMES` (21), notably `test_records_carry_the_specification_s_names`, and `test_two_instruments_of_one_driver_are_told_apart`; AD-29 → `SWE4-UT-PLUGINS` (61); AD-30 → `SWE4-UT-JLINKSEGGER` (118), notably `test_gdb_is_the_default`, `test_it_is_still_a_jlink_probe` and `test_a_gdb_only_operation_is_refused_by_name_before_the_probe_is_used`, and `SWE4-UT-JLINKIMAGE` (15); AD-31 → `SWE4-UT-PPKPROTO` (23), notably `test_the_formula` and `test_the_spike_filter_smooths_three_samples_after_a_range_change`, and `test_connecting_reads_the_kit_and_changes_nothing`; AD-32 → `SWE4-UT-S2LPKITFW` (37), `SWE4-UT-S2LPKITHOST` (65), the bench runs of 2026-11-14 (`84_kit_firmware/`, `84_kit_driver/`) and the transmit run of 2026-12-09 (`463_kit_tx/`); AD-33 → `SWE4-UT-BLE` `test_drop_notices_add_up_to_the_dongle_s_own_count`, `SWE4-UT-FWUNIT` `test_dropped_lines_are_reported_once_the_queue_has_room` and the hardware run of 2026-11-17 (`396_dongle_drop/`); AD-34 → `SWE4-UT-JLINK` `test_every_monitor_command_flushes_gdb_s_register_cache`; AD-35 → `SWE4-UT-SHAKER` `test_a_reference_from_a_plugin`, `SWE4-UT-SHAKERKEP` `test_only_reads_and_the_screen_routine_are_sent` and `SWE4-UT-SHAKERVIB` `test_noise_adds_to_the_band_not_the_tone`; AD-36 → `SWE4-UT-SHAKER` `test_open_loop_from_the_calibration`, `test_an_invalid_calibration_is_refused`, `test_the_use_mode_does_not_calibrate_or_regulate` and `SWE4-UT-SHAKERCAL` `test_expanded_uncertainty_with_and_without_the_reference` |

## 19. Open items

| ID | Item | Owner action |
|---|---|---|
| OPEN-01 | Bench confirmation items in BENCHTOOLS-VISA-001 §5.1 (device name, portmapper transport, hardcopy format, measurement settling, record lengths) | Discharge on first use with physical hardware. |
| OPEN-02 | TDS3000 SCPI command spellings not transcribed from the programmer manual (CON-02) | Spot-check against Tektronix 071-0381-03 on first bench use. |
| OPEN-03 | No requirements yet for the instrument families still named for future work (CON-03): loads, signal sources, logic and protocol analysers. STK-13, STK-18 and STK-19/STK-20 are **closed**: the GPD-3303D supply (PSU-FR-001 … -060), the TTi 1604 multimeter (DMM-FR-001 … -081) and the S2-LP kit (S2LP-FR-001 … -060) are each specified, designed, implemented and tested | Add a prefixed requirements section, design unit, test group and matrix rows per instrument as each driver is written, as was done for `PSU-` and `DMM-`. |
| OPEN-04 | **Narrowed.** Tests written as a markdown document are implemented for the BLE command set: `BLE-FR-100 … -116`, `-119`, AD-23, `specs/sensor_commands.md`, and the template `specs/templates/ble_sensor_test.md`, whose rows each map to one Robot Framework keyword and whose `${NAME}` variables are Robot's own syntax. What remains undecided is Robot Framework itself (STK-12, CON-06) - a general keyword layer over every instrument, rather than one document format for one element | Decide whether to adopt Robot Framework. If adopted, add a `ROBOT-` element in front of the existing runner; AD-15 has kept the driver boundary suitable for it, and AD-23 is evidence that a document-driven test needs no framework to be useful. |
| OPEN-05 | J-Link bench confirmation items (CON-04, CON-05) — `docs/jlink/JLink_Integration_Notes.md` §4: Windows execution, real MI version behaviour, SWO timestamp scaling, RTT control-block discovery, flash timing. The probe has been used on the bench since 2026-10-04 (CON-04): JLINK-OPEN-01 and -02 closed and JLINK-OPEN-04's figures recorded that day (ETB-SYS5-002 §9), and JLINK-OPEN-05 closed on 2026-11-14 | **Narrowed.** What remains is JLINK-OPEN-03, SWO timestamp scaling (CON-05): measure a known interval with `CYCLE_COUNTER` and with `SWO_ITM` and compare. |
| OPEN-06 | The dongle firmware builds, links, fits and packages against nRF5 SDK 17.1.0 in CI, and has been flashed and run on the bench dongle (PCA10059, COM10) since 2026-10-04 (CON-07) | **Narrowed**: BLE-OPEN-01 is discharged — `.github/workflows/firmware.yml` run 12 on `f66a248`, 51 652 bytes of flash and 12 636 of static RAM (ETB-SWE4-002 §7.6). BLE-OPEN-04 closed on 2026-10-04 (ETB-SYS5-002 §9) and BLE-OPEN-05 on 2026-10-28. What remains is BLE-OPEN-02 (behaviour under load) and BLE-OPEN-03 (timestamp accuracy), in `docs/ble/BLE_Dongle_Notes.md` §5.3. |
| OPEN-07 | S2-LP kit bench confirmation items — `docs/s2lp/S2LP_Devkit_Notes.md` §7: the firmware's exact reply text and error codes, the board name it reports, the meaning of `S2LPGetNBytesBatch`'s reference-timer argument, and the link budget in practice | Discharge on first use with a kit. Tracked there as S2LP-OPEN-01 to S2LP-OPEN-05. Nothing in them blocks use of the driver: the parser reads tags by name and keeps every line, so an unexpected reply is visible rather than fatal. |
| OPEN-08 | PSU bench confirmation items — ETB-IF-001 §12: the command interval a real supply needs, settling time, the slaved-channel behaviour, series and parallel tracking bits, current programming resolution, and `VOUT` read-back | PSU-OPEN-01 and -02 closed 2026-09-26; PSU-OPEN-06 partly. The rest open, tracked in ETB-IF-001 §12. |
| OPEN-09 | Pico 2 thermometer bench confirmation items (CON-09) — `docs/pico2_test_board/PICO2_Test_Board_Notes.md` §7. **Done 2026-10-03** on a real Pico 2 on Windows: reflashing with `benchtools pico2 flash` by all three routes into the bootloader (PICO-OPEN-05, closed); with no module connected, the #131 target build, USB enumeration, `rd name`, `rd copyright`, `rd version` and `rd sha`, `NAK`, the `err` replies, `Error` without the module, and `ecureset` (PICO-OPEN-01 closed, PICO-OPEN-06 confirmed in part); and `flash` installing the #131 firmware and confirming its name, version and commit SHA by `rd`. **Still open:** `rd temperature` with a real value to two places and the module's pull-ups, accuracy against a reference thermometer, the reference PDFs that could not be fetched in the build environment, and drive discovery on Linux and macOS. *Note, 2026-11-12 (#328):* the SHT30-D module is now connected on GP4/GP5 and the thermometer read about 23 °C, and the three indicator LEDs were confirmed with `wr` and `rd` on the same Pico 2 (ETB-SWE4-002 §13A.8); the items above are not closed by this note. The frequency generator's (#202) command set was run on the same Pico 2 on 2026-11-12 (ETB-SWE4-002 §13A.9), but its analogue outputs have not been observed: PICO-OPEN-07, with the DAC module's bench wiring as the owner stated it on 2026-11-12 (DIN GP9, VIN on VBUS, `MUTE` not connected). *Note, 2026-11-13 (#202):* the DAC board is an Adafruit UDA1334A, rewired to DIN GP6, BCLK GP7 and WSEL GP8; at 48 828.125 Hz a scope showed a 1 kHz sine on channel 1 and a 2 kHz sine on channel 2 (ETB-SWE4-002 §13A.9). PICO-OPEN-07 stays open, confirmed in part | Discharge when an SHT30-D module is connected. Tracked there as PICO-OPEN-02 (confirmed in part: `Error` and `err 4` with no module), PICO-OPEN-03, PICO-OPEN-04 and PICO-OPEN-06. |
| OPEN-10 | TTi 1604 bench confirmation items (CON-10) — `docs/dmm/TTi1604_Notes.md` §5: DMM-OPEN-01 … -08 | Run `tests/bench/tti1604` (SWE4-UT-DMMBENCH) and the panel test with the meter attached, and keep the findings record. A meter is connected to the owner's bench PC. |
| OPEN-11 | PicoScope 3000D MSO bench confirmation items (CON-11), confirmed so far on the bench's 3405D MSO on 2026-11-13: open, close, identity, the ranges, offset limits, timebases and memory, a block of four analogue channels and both digital ports at 8 ns with no signal connected, a 1 kHz sine on channel A, and 32 settings of the PICO2 Test Board's generator on channel A (ETB-SWE4-002 §13C, ETB-PICO-002 §5.3). **Open:** PSCOPE-OPEN-01, the digital bits against a real logic signal; PSCOPE-OPEN-02, the digital trigger; PSCOPE-OPEN-03, the signal generator's output; PSCOPE-OPEN-04, the acceptance of #200 - four analogue channels and the digital channels in one block against a known signal on each; PSCOPE-OPEN-05, the SDK values marked unverified in `constants.py` | Wire the signal generator to an analogue channel and a logic source to the digital inputs, and run the captures and the digital trigger on the unit; record the result in ETB-SWE4-002 §13C and `docs/picoscope3000/PicoScope3000_Notes.md`. |
| OPEN-12 | Nordic PPK2 bench confirmation items (CON-12), confirmed so far on the bench's kit on 2026-11-14 with nothing wired to it: the metadata and calibration, 100 000 samples a second with none lost, the mode and voltage read back, the voltage limit, the DUT power switched in both modes (ETB-SWE4-002 §13D). **Open:** PPK-OPEN-01, a current through a real load against a reference meter; PPK-OPEN-02, the pulse figures on a real device's current; PPK-OPEN-03, the logic inputs driven by a signal | Wire a known load (a resistor) to VOUT and GND, and a logic source to D0; measure in each range against the TTi 1604; record the result in ETB-SWE4-002 §13D and `docs/ppk2/PPK2_Notes.md`. |
| OPEN-13 | Shaker bench confirmation items (CON-13), confirmed on the bench PC on 2026-12-09 with a Kepler sensor (5C314E) on the exciter: the generator channel driving the exciter; in the calibration mode a calibration against 5C314E (not traceable) at 10 Hz, 50 Hz and 159.2 Hz with its uncertainty, recomputed after the first review by Student's t (8.7 %, 97 %, 3.5 %), and at 48 and 52 Hz repeating within 1.3 % where 50 Hz did not; in the use mode 5 mm/s at 10 Hz and 1 mm/s at 159.2 Hz set open loop and read by the sensor as a check within the stated uncertainty; the calibration sweep of 15 frequencies from 10 Hz to 200 Hz with 5C314E held by a magnet, now the bench calibration, with the expected deviation at and between them; the limits and the channel stopped after every measurement (ETB-SWE4-002 §13E). SHAKER-OPEN-01, a traceable reference accelerometer, closed as not planned (the owner, 2026-12-09: too expensive). **Open:** SHAKER-OPEN-02, the V10-D targets at 159.2 Hz (5 and 10 mm/s), which this exciter does not reach within 80 % of the generator; SHAKER-OPEN-03, the shaker in a runner specification on real instruments (QS-19); SHAKER-OPEN-04, the exciter's unrepeatable response at 25, 50 and 100 Hz, likely mains beating, set with warnings, the magnet mount a hypothesis; SHAKER-OPEN-05, the calibration on a device of another mass or mounting; SHAKER-OPEN-06, the reproducibility between calibrations (the 159.2 Hz curve moved +4.3 % to +6.9 % between two calibrations; U is within one mounting, noted in every result); SHAKER-OPEN-07, a 24/26 Hz repeat before any half-mains rule. `docs/shaker/Shaker_Notes.md` | A stronger exciter or an amplifier, by the owner's decision (#246); no traceable reference will be bought |

---

## 20. System Requirements to Integration Cases (SYS.4)

Each system requirement and the integration cases of ETB-SYS4-001 §5 that
exercise its interfaces (#362). The forward trace, from each case to its
interface, elements and requirements, is in ETB-SYS4-001 §5. A requirement with
no case is about the bench as a whole, and only qualification verifies it
(ETB-SYS5-001).

| System requirement | Integration cases |
|---|---|
| ETB-SYS2-001 | None: a property of the bench as a whole, verified by qualification |
| ETB-SYS2-002 | None: a property of the bench as a whole, verified by qualification |
| ETB-SYS2-003 | None: a property of the bench as a whole, verified by qualification |
| ETB-SYS2-004 | None: a property of the bench as a whole, verified by qualification |
| ETB-SYS2-010 | ETB-SIT-01, ETB-SIT-03, ETB-SIT-17, ETB-SIT-19 |
| ETB-SYS2-011 | None: a property of the bench as a whole, verified by qualification |
| ETB-SYS2-012 | None: a property of the bench as a whole, verified by qualification |
| ETB-SYS2-013 | None: a property of the bench as a whole, verified by qualification |
| ETB-SYS2-014 | None: a property of the bench as a whole, verified by qualification |
| ETB-SYS2-015 | ETB-SIT-03 |
| ETB-SYS2-016 | None: a property of the bench as a whole, verified by qualification |
| ETB-SYS2-017 | ETB-SIT-22 |
| ETB-SYS2-018 | None: a property of the run's set-up, verified by qualification |
| ETB-SYS2-020 | ETB-SIT-03 |
| ETB-SYS2-021 | ETB-SIT-03 |
| ETB-SYS2-022 | ETB-SIT-04 |
| ETB-SYS2-023 | ETB-SIT-05 |
| ETB-SYS2-024 | ETB-SIT-05 |
| ETB-SYS2-025 | None: a property of the bench as a whole, verified by qualification |
| ETB-SYS2-026 | ETB-SIT-19, ETB-SIT-20 |
| ETB-SYS2-030 | ETB-SIT-06, ETB-SIT-07 |
| ETB-SYS2-031 | ETB-SIT-06, ETB-SIT-07 |
| ETB-SYS2-032 | ETB-SIT-06 |
| ETB-SYS2-033 | ETB-SIT-06 |
| ETB-SYS2-034 | ETB-SIT-06, ETB-SIT-09 |
| ETB-SYS2-035 | ETB-SIT-06, ETB-SIT-15 |
| ETB-SYS2-036 | ETB-SIT-07, ETB-SIT-13 |
| ETB-SYS2-037 | ETB-SIT-23 |
| ETB-SYS2-040 | ETB-SIT-10 |
| ETB-SYS2-041 | ETB-SIT-10, ETB-SIT-13 |
| ETB-SYS2-042 | ETB-SIT-11 |
| ETB-SYS2-043 | ETB-SIT-11 |
| ETB-SYS2-044 | None: a property of the bench as a whole, verified by qualification |
| ETB-SYS2-045 | ETB-SIT-12 |
| ETB-SYS2-046 | ETB-SIT-14, ETB-SIT-24 |
| ETB-SYS2-047 | ETB-SIT-14, ETB-SIT-24 |
| ETB-SYS2-051 | ETB-SIT-21 |
| ETB-SYS2-052 | ETB-SIT-21 |
| ETB-SYS2-053 | ETB-SIT-21 |
| ETB-SYS2-048 | ETB-SIT-08, ETB-SIT-12 |
| ETB-SYS2-049 | ETB-SIT-08, ETB-SIT-12 |
| ETB-SYS2-050 | ETB-SIT-08, ETB-SIT-12 |
| ETB-SYS2-054 | ETB-SIT-10, ETB-SIT-12 |
| ETB-SYS2-055 | ETB-SIT-10 |
| ETB-SYS2-060 | ETB-SIT-01 |
| ETB-SYS2-061 | ETB-SIT-02 |
| ETB-SYS2-062 | ETB-SIT-15 |
| ETB-SYS2-063 | None: a property of the bench as a whole, verified by qualification |
| ETB-SYS2-064 | ETB-SIT-02 |
| ETB-SYS2-065 | ETB-SIT-17, ETB-SIT-18 |
| ETB-SYS2-066 | ETB-SIT-25 |
| ETB-SYS2-070 | None: a property of the bench as a whole, verified by qualification |
| ETB-SYS2-071 | None: a property of the bench as a whole, verified by qualification |
| ETB-SYS2-072 | None: a property of the bench as a whole, verified by qualification |
| ETB-SYS2-073 | None: a property of the bench as a whole, verified by qualification |
| ETB-SYS2-074 | None: a property of the bench as a whole, verified by qualification |
| ETB-SYS2-075 | None: a property of the bench as a whole, verified by qualification |
| ETB-SYS2-076 | None: a property of the bench as a whole, verified by qualification |
| ETB-SYS2-077 | None: a property of the bench as a whole, verified by qualification |
| ETB-SYS2-078 | None: a property of the bench as a whole, verified by qualification |
| ETB-SYS2-079 | ETB-SIT-16 |
| ETB-SYS2-080 | None: a property of the bench as a whole, verified by qualification |
| ETB-SYS2-081 | None: a property of the bench as a whole, verified by qualification |
| ETB-SYS2-082 | None: a property of the bench as a whole, verified by qualification |
| ETB-SYS2-083 | None: a property of the bench as a whole, verified by qualification |
| ETB-SYS2-084 | None: a property of the bench as a whole, verified by qualification |
| ETB-SYS2-085 | None: a property of the bench as a whole, verified by qualification |
| ETB-SYS2-086 | None: a property of the bench as a whole, verified by qualification |
| ETB-SYS2-090 | None: a property of the bench as a whole, verified by qualification |
| ETB-SYS2-091 | ETB-SIT-10 |
| ETB-SYS2-092 | None: a property of the bench as a whole, verified by qualification |
| ETB-SYS2-093 | None: a property of the bench as a whole, verified by qualification |
| ETB-SYS2-094 | None: a property of the bench as a whole, verified by qualification |
| ETB-SYS2-095 | None: a property of the bench as a whole, verified by qualification |

---

## 21. System Requirements to Qualification Scenarios (SYS.5)

Each system requirement of ETB-SYS2-001 and the scenarios of ETB-SYS5-001 §5 that
qualify it (#363). The result of each scenario on hardware is in ETB-SYS5-002.

| System requirement | Scenarios |
|---|---|
| ETB-SYS2-001 | QS-01, QS-05 |
| ETB-SYS2-002 | QS-01, QS-01b |
| ETB-SYS2-003 | QS-02, QS-06 |
| ETB-SYS2-004 | QS-01, QS-06 |
| ETB-SYS2-010 | QS-10 |
| ETB-SYS2-011 | QS-10 |
| ETB-SYS2-012 | QS-10 |
| ETB-SYS2-013 | QS-11 |
| ETB-SYS2-014 | QS-10 |
| ETB-SYS2-015 | QS-01, QS-05, QS-10 |
| ETB-SYS2-016 | QS-05, QS-10 |
| ETB-SYS2-017 | QS-15 |
| ETB-SYS2-018 | QS-18 |
| ETB-SYS2-020 | QS-01 |
| ETB-SYS2-021 | QS-01 |
| ETB-SYS2-022 | QS-03 |
| ETB-SYS2-023 | QS-03 |
| ETB-SYS2-024 | QS-03 |
| ETB-SYS2-025 | QS-03 |
| ETB-SYS2-026 | QS-12 |
| ETB-SYS2-030 | QS-01, QS-01b |
| ETB-SYS2-031 | QS-01, QS-01b |
| ETB-SYS2-032 | QS-06 |
| ETB-SYS2-033 | QS-01b |
| ETB-SYS2-034 | QS-01 |
| ETB-SYS2-035 | QS-01b |
| ETB-SYS2-036 | QS-01, QS-06, QS-01b |
| ETB-SYS2-037 | QS-13 |
| ETB-SYS2-040 | QS-01 |
| ETB-SYS2-041 | QS-01, QS-01b |
| ETB-SYS2-042 | QS-02 |
| ETB-SYS2-043 | QS-02 |
| ETB-SYS2-044 | QS-02 |
| ETB-SYS2-045 | QS-01 |
| ETB-SYS2-046 | QS-07 |
| ETB-SYS2-047 | QS-07 |
| ETB-SYS2-051 | QS-09 |
| ETB-SYS2-052 | QS-09 |
| ETB-SYS2-053 | QS-09 |
| ETB-SYS2-048 | QS-01 |
| ETB-SYS2-049 | QS-01 |
| ETB-SYS2-050 | QS-01 |
| ETB-SYS2-054 | QS-16 |
| ETB-SYS2-055 | QS-16 |
| ETB-SYS2-060 | QS-04 |
| ETB-SYS2-061 | QS-04 |
| ETB-SYS2-062 | QS-04 |
| ETB-SYS2-063 | QS-04 |
| ETB-SYS2-064 | QS-04 |
| ETB-SYS2-065 | QS-14 |
| ETB-SYS2-066 | QS-19 |
| ETB-SYS2-070 | QS-01, QS-10 |
| ETB-SYS2-071 | QS-01 |
| ETB-SYS2-072 | QS-01 |
| ETB-SYS2-073 | QS-02 |
| ETB-SYS2-074 | QS-02 |
| ETB-SYS2-075 | QS-02 |
| ETB-SYS2-076 | QS-01, QS-02 |
| ETB-SYS2-077 | QS-02 |
| ETB-SYS2-078 | QS-01, QS-05, QS-10 |
| ETB-SYS2-079 | QS-05, QS-10 |
| ETB-SYS2-080 | QS-02 |
| ETB-SYS2-081 | QS-02 |
| ETB-SYS2-082 | QS-02 |
| ETB-SYS2-083 | QS-02 |
| ETB-SYS2-084 | QS-10 |
| ETB-SYS2-085 | QS-17 |
| ETB-SYS2-086 | QS-17 |
| ETB-SYS2-090 | QS-08 |
| ETB-SYS2-091 | QS-08 |
| ETB-SYS2-092 | QS-08 |
| ETB-SYS2-093 | QS-11 |
| ETB-SYS2-094 | QS-06 |
| ETB-SYS2-095 | QS-11 |

---

## 22. Integration and Qualification Cases (SWE.5, SWE.6)

The software integration cases (ETB-SWE5-001 §6) and the software qualification
cases (ETB-SWE6-001 §5) each name the tests that realise them, with their
release result. `tests/test_traceability.py`
(`TestIntegrationAndQualificationCases`) fails if a case names no test, or if a
test it names does not exist (#370). Each integration case traces to the
stage of ETB-SWE5-001 §4 it belongs to and to the architecture elements of
ETB-SWE2-001 §6 it joins, as ETB-SWE5-001 §6 gives them:

| Case | Stage (ETB-SWE5-001 §4) | Architecture elements |
|---|---|---|
| ETB-IT-01 | I1 | CORE-ARC-002, CORE-ARC-003 |
| ETB-IT-02 | I1, I7 | CORE-ARC-002, CORE-ARC-003, BLE-ARC-001 |
| ETB-IT-03 | I2, I3 | CORE-ARC-001, CORE-ARC-003, CORE-ARC-004, SCOPE-ARC-001, DMM-ARC-001, S2LP-ARC-001 |
| ETB-IT-04 | I4, I6 | RUN-ARC-001, CORE-ARC-006, INST-ARC-001 |
| ETB-IT-05 | I5 | RUN-ARC-001, INST-ARC-001 |
| ETB-IT-06 | I5 | RUN-ARC-001, INST-ARC-001 |
| ETB-IT-07 | I6 | RUN-ARC-001, CORE-ARC-004 |
| ETB-IT-08 | I7 | BLE-ARC-001 |
| ETB-IT-09 | I5, I7 | RUN-ARC-001, BLE-ARC-001 |
| ETB-IT-10 | I5 | RUN-ARC-001, INST-ARC-001 |
| ETB-IT-11 | I9 | RUN-ARC-001, VIEW-ARC-001, and the core event log (`core.events`) |
| ETB-IT-12 | I10 | S2LP-ARC-001, RUN-ARC-001, VIEW-ARC-001, and the core plugin registry (`core.plugins`, AD-29) |
| ETB-IT-13 | I11 | S2LP-ARC-001 |
| ETB-IT-14 | I12, I5 | PICO-ARC-001, RUN-ARC-001 |
| ETB-IT-15 | I13 | SER-ARC-001, RUN-ARC-001 |
| ETB-IT-16 | I8 | BLE-ARC-001 |

The qualification cases trace to the requirements they qualify:

| Case | Requirements qualified |
|---|---|
| ETB-QT-01 | CORE-FR-014, INST-FR-002, RUN-FR-037 |
| ETB-QT-02 | RUN-FR-016, RUN-FR-024, RUN-FR-025 |
| ETB-QT-02a | RUN-FR-016, RUN-FR-024, DMM-FR-045, BLE-FR-025 |
| ETB-QT-03 | BLE-FR-100, BLE-FR-105, BLE-FR-108 |
| ETB-QT-04 | BLE-FR-103, BLE-FR-104, BLE-FR-106 |
| ETB-QT-05 | RUN-FR-023, RUN-FR-031, RUN-FR-033, BLE-FR-101, BLE-FR-106 |
| ETB-QT-06 | RUN-FR-016, RUN-FR-060 |
| ETB-QT-07 | RUN-FR-025 |
| ETB-QT-08 | PSU-FR-001, PSU-FR-010, PSU-FR-012, PSU-FR-021 |
| ETB-QT-09 | PSU-FR-006 |
| ETB-QT-10 | PSU-FR-006, PSU-FR-043 |
| ETB-QT-11 | JLINK-FR-020, JLINK-FR-024, JLINK-FR-043 |
| ETB-QT-12 | JLINK-FR-043 |
| ETB-QT-13 | JLINK-FR-054 |
| ETB-QT-14 | BLE-FR-022, BLE-FR-043 |
| ETB-QT-15 | BLE-FR-047, BLE-FR-102, BLE-FR-104, BLE-FR-109 |
| ETB-QT-16 | SCOPE-FR-060, SCOPE-FR-062, ANA-FR-016 |
| ETB-QT-17 | RUN-FR-006, RUN-FR-042, RUN-FR-043 |
| ETB-QT-18 | RUN-FR-035 |
| ETB-QT-19 | RUN-FR-041, RUN-FR-043, RUN-FR-050 |
| ETB-QT-20 | JLINK-FR-024, BLE-FR-014, RUN-FR-016 |
| ETB-QT-21 | RUN-FR-054, RUN-FR-055, RUN-FR-056, RUN-FR-057 |

---

## 23. Stakeholder Needs to System Requirements (SYS.2)

Each stakeholder requirement (ETB-SWE1-001 §4) and the system requirements that
refine it (#364).

| Stakeholder | System requirements |
|---|---|
| STK-01 | ETB-SYS2-010, ETB-SYS2-060, ETB-SYS2-061 |
| STK-02 | ETB-SYS2-060, ETB-SYS2-065 |
| STK-03 | ETB-SYS2-060 |
| STK-04 | ETB-SYS2-060, ETB-SYS2-061, ETB-SYS2-063, ETB-SYS2-065 |
| STK-05 | ETB-SYS2-004, ETB-SYS2-062, ETB-SYS2-063, ETB-SYS2-064, ETB-SYS2-065 |
| STK-06 | ETB-SYS2-090 |
| STK-07 | ETB-SYS2-010, ETB-SYS2-011, ETB-SYS2-012, ETB-SYS2-013, ETB-SYS2-014, ETB-SYS2-018, ETB-SYS2-065, ETB-SYS2-094 |
| STK-08 | ETB-SYS2-001, ETB-SYS2-003, ETB-SYS2-004, ETB-SYS2-011, ETB-SYS2-012, ETB-SYS2-013, ETB-SYS2-014, ETB-SYS2-015, ETB-SYS2-016, ETB-SYS2-018, ETB-SYS2-070, ETB-SYS2-071, ETB-SYS2-072, ETB-SYS2-075, ETB-SYS2-076, ETB-SYS2-078, ETB-SYS2-079, ETB-SYS2-086, ETB-SYS2-094, ETB-SYS2-095 |
| STK-09 | ETB-SYS2-002, ETB-SYS2-010, ETB-SYS2-030, ETB-SYS2-031, ETB-SYS2-032, ETB-SYS2-033, ETB-SYS2-034, ETB-SYS2-035, ETB-SYS2-036, ETB-SYS2-045, ETB-SYS2-048, ETB-SYS2-049 |
| STK-10 | ETB-SYS2-002, ETB-SYS2-034 |
| STK-11 | ETB-SYS2-090 |
| STK-12 | ETB-SYS2-073, ETB-SYS2-074, ETB-SYS2-075, ETB-SYS2-076, ETB-SYS2-077, ETB-SYS2-080, ETB-SYS2-081, ETB-SYS2-082, ETB-SYS2-083, ETB-SYS2-084 |
| STK-13 | ETB-SYS2-010, ETB-SYS2-020, ETB-SYS2-021, ETB-SYS2-022, ETB-SYS2-023, ETB-SYS2-024, ETB-SYS2-025 |
| STK-14 | ETB-SYS2-010, ETB-SYS2-041, ETB-SYS2-042, ETB-SYS2-043, ETB-SYS2-044, ETB-SYS2-055, ETB-SYS2-077, ETB-SYS2-081, ETB-SYS2-082, ETB-SYS2-083 |
| STK-15 | ETB-SYS2-040, ETB-SYS2-041, ETB-SYS2-045, ETB-SYS2-048, ETB-SYS2-049, ETB-SYS2-050, ETB-SYS2-054 |
| STK-16 | ETB-SYS2-036, ETB-SYS2-043, ETB-SYS2-091, ETB-SYS2-092 |
| STK-17 | ETB-SYS2-015, ETB-SYS2-044, ETB-SYS2-076, ETB-SYS2-084, ETB-SYS2-086 |
| STK-18 | ETB-SYS2-010, ETB-SYS2-051, ETB-SYS2-052, ETB-SYS2-053, ETB-SYS2-093 |
| STK-19 | ETB-SYS2-010, ETB-SYS2-046, ETB-SYS2-047, ETB-SYS2-092 |
| STK-20 | ETB-SYS2-047, ETB-SYS2-093 |
| STK-21 | ETB-SYS2-010, ETB-SYS2-017, ETB-SYS2-092 |
| STK-22 | ETB-SYS2-017, ETB-SYS2-036 |
| STK-23 | ETB-SYS2-085 |
| STK-24 | ETB-SYS2-010, ETB-SYS2-037 |
| STK-25 | ETB-SYS2-010, ETB-SYS2-026 |
| STK-26 | ETB-SYS2-066 |

---

## 24. System Requirements to Elements and Software Requirements (SYS.2, SYS.3, SWE.1)

Each system requirement of ETB-SYS2-001: the stakeholder requirements it refines,
the system elements of ETB-SYS3-001 it is allocated to, and the software
requirements of ETB-SWE1-001 that refine it (#364).

| System requirement | Stakeholder | Elements | Software requirements |
|---|---|---|---|
| ETB-SYS2-001 | STK-08 | SE-CORE, SE-RUNNER | CORE-FR-066, CORE-FR-068, CORE-FR-070, JLINK-FR-009, RUN-FR-041, RUN-FR-053, RUN-FR-054, RUN-FR-055, RUN-FR-056, RUN-FR-057, RUN-FR-071, RUN-FR-072, VIEW-FR-007, VIEW-FR-008 |
| ETB-SYS2-002 | STK-10, STK-09 | SE-RUNNER, SE-DRIVERS, SE-PROBE, SE-TARGET | JLINK-FR-053, JLINK-FR-054, JLINK-FR-080, JLINK-FR-081, JLINK-FR-102 |
| ETB-SYS2-003 | STK-08 | SE-CORE, SE-RUNNER, SE-DRIVERS | CORE-FR-016, CORE-NFR-005, CORE-NFR-006, JLINK-FR-022, JLINK-FR-054, BLE-FR-002, BLE-FR-102, S2LP-FR-015, PICO-FR-043, RUN-FR-031, RUN-FR-043, RUN-FR-063 |
| ETB-SYS2-004 | STK-08, STK-05 | SE-CORE, SE-RUNNER, SE-DRIVERS, SE-ANALYSIS | CORE-FR-024, CORE-FR-061, CORE-NFR-004, ANA-FR-004, SCOPE-FR-053, SCOPE-FR-061, JLINK-FR-067, BLE-FR-004, BLE-FR-044, BLE-FR-054, BLE-FR-036, PSU-FR-003, PSU-FR-011, PSU-FR-022, S2LP-FR-043, DMM-FR-005, DMM-FR-011, DMM-FR-013, DMM-FR-028, DMM-FR-031, DMM-FR-035, PICO-FR-021, PICO-FR-023, PICO-FR-026, PICO-FR-027, PSCOPE-FR-013, PPK-FR-007 |
| ETB-SYS2-010 | STK-01, STK-07, STK-09, STK-13, STK-14, STK-18, STK-19, STK-21, STK-24, STK-25 | SE-HOST, SE-CORE, SE-DRIVERS, SE-SCOPE, SE-PSCOPE, SE-PSU, SE-PPK, SE-PROBE, SE-DONGLE, SE-S2LP, SE-DMM, SE-PICO2, SE-SERIAL | CORE-FR-001, CORE-FR-002, CORE-FR-003, CORE-FR-005, CORE-FR-006, CORE-FR-007, CORE-FR-008, CORE-FR-017, CORE-FR-010, CORE-FR-011, CORE-FR-012, CORE-FR-020, CORE-FR-021, CORE-FR-023, CORE-FR-028, CORE-NFR-008, CORE-NFR-009, INST-FR-001, INST-FR-003, PSU-FR-042, PSCOPE-FR-001 |
| ETB-SYS2-011 | STK-07, STK-08 | SE-CORE, SE-DRIVERS, SE-RUNNER | CORE-FR-010, CORE-FR-012, CORE-FR-020, CORE-NFR-008, CORE-NFR-009, INST-FR-001, INST-FR-003, JLINK-FR-080, BLE-FR-080, PSU-FR-050, S2LP-FR-050, SER-FR-011, PSCOPE-FR-019, PPK-FR-012, RUN-FR-002, RUN-FR-004, RUN-FR-035 |
| ETB-SYS2-012 | STK-07, STK-08 | SE-CORE, SE-DRIVERS, SE-RUNNER | CORE-FR-004, CORE-FR-014, CORE-FR-062, CORE-FR-040, INST-FR-002, SCOPE-FR-090, JLINK-FR-090, JLINK-FR-091, BLE-FR-080, BLE-FR-120, BLE-NFR-006, PSU-FR-050, S2LP-FR-050, S2LP-FR-087, DMM-FR-045, DMM-FR-046, PICO-FR-050, PICO-FR-076, PICO-FR-086, PICO-NFR-001, SER-FR-010, PSCOPE-FR-020, PPK-FR-010, RUN-FR-005 |
| ETB-SYS2-013 | STK-07, STK-08 | SE-CORE, SE-DRIVERS | CORE-FR-062, CORE-FR-040, CORE-FR-041, SCOPE-FR-090, JLINK-FR-090, JLINK-FR-091, BLE-FR-080, BLE-FR-120, PSU-FR-050, S2LP-FR-050, S2LP-FR-087, DMM-FR-046, PICO-FR-050, PICO-FR-086, SER-FR-010, PSCOPE-FR-020, PPK-FR-010 |
| ETB-SYS2-014 | STK-07, STK-08 | SE-CORE, SE-RUNNER | CORE-FR-069, RUN-FR-001, RUN-FR-002, RUN-FR-003, RUN-FR-007 |
| ETB-SYS2-015 | STK-08, STK-17 | SE-CORE, SE-DRIVERS, SE-RUNNER | CORE-FR-013, CORE-FR-022, INST-FR-001, PSU-FR-040, S2LP-FR-033, S2LP-FR-035, DMM-FR-005, PICO-FR-040, PICO-FR-041, PSCOPE-FR-002, PPK-FR-002, RUN-FR-037 |
| ETB-SYS2-016 | STK-08 | SE-CORE, SE-RUNNER | RUN-FR-006, RUN-FR-037, RUN-FR-057 |
| ETB-SYS2-017 | STK-21, STK-22 | SE-PICO2, SE-DRIVERS | PICO-FR-001, PICO-FR-002, PICO-FR-003, PICO-FR-004, PICO-FR-005, PICO-FR-006, PICO-FR-007, PICO-FR-008, PICO-FR-009, PICO-FR-010, PICO-FR-011, PICO-FR-020, PICO-FR-021, PICO-FR-022, PICO-FR-023, PICO-FR-024, PICO-FR-025, PICO-FR-026, PICO-FR-027, PICO-FR-030, PICO-FR-031, PICO-FR-040, PICO-FR-041, PICO-FR-042, PICO-FR-043, PICO-FR-044, PICO-FR-045, PICO-FR-046, PICO-FR-047, PICO-FR-048, PICO-FR-049, PICO-FR-050, PICO-FR-060, PICO-FR-061, PICO-FR-062, PICO-FR-070, PICO-FR-071, PICO-FR-072, PICO-FR-073, PICO-FR-074, PICO-FR-075, PICO-FR-076, PICO-FR-080, PICO-FR-081, PICO-FR-082, PICO-FR-083, PICO-FR-084, PICO-FR-085, PICO-FR-086, PICO-FR-087, PICO-FR-088, PICO-FR-089, PICO-NFR-001, PICO-NFR-004 |
| ETB-SYS2-018 | STK-07, STK-08 | SE-PLUGINS, SE-CORE | CORE-FR-066, CORE-FR-067, CORE-FR-068, CORE-FR-069 |
| ETB-SYS2-020 | STK-13 | SE-PSU, SE-DRIVERS | PSU-FR-001, PSU-FR-002, PSU-FR-003, PSU-FR-004, PSU-FR-005, PSU-FR-024, PSU-FR-030, PSU-FR-031, PSU-FR-032, PSU-FR-033, PSU-FR-034, PSU-FR-035, PSU-FR-041, PSU-FR-060 |
| ETB-SYS2-021 | STK-13 | SE-PSU, SE-DRIVERS | PSU-FR-001, PSU-FR-010, PSU-FR-011, PSU-FR-012, PSU-FR-044, PSU-FR-060 |
| ETB-SYS2-022 | STK-13 | SE-PSU, SE-DRIVERS | PSU-FR-012, PSU-FR-020, PSU-FR-021, PSU-FR-022, PSU-FR-023, PSU-FR-040, PSU-FR-060, PSU-NFR-003, VIEW-FR-011 |
| ETB-SYS2-023 | STK-13 | SE-PSU, SE-DRIVERS | PSU-FR-006, PSU-FR-060 |
| ETB-SYS2-024 | STK-13 | SE-PSU, SE-DRIVERS | PSU-FR-034, PSU-FR-043, PSU-NFR-002 |
| ETB-SYS2-025 | STK-13 | SE-PSU, SE-DRIVERS | PSU-FR-004 |
| ETB-SYS2-026 | STK-25 | SE-PPK, SE-DRIVERS, SE-TARGET | PPK-FR-001, PPK-FR-002, PPK-FR-003, PPK-FR-004, PPK-FR-005, PPK-FR-006, PPK-FR-007, PPK-FR-008, PPK-FR-009, PPK-FR-010, PPK-FR-011, PPK-FR-012 |
| ETB-SYS2-030 | STK-09 | SE-PROBE, SE-DRIVERS, SE-TARGET | CORE-FR-009, JLINK-FR-003, JLINK-FR-007, JLINK-FR-008, JLINK-FR-009, JLINK-FR-010, JLINK-FR-020, JLINK-FR-021, JLINK-FR-022, JLINK-FR-023, JLINK-FR-025, JLINK-FR-026, JLINK-FR-100 |
| ETB-SYS2-031 | STK-09 | SE-PROBE, SE-DRIVERS, SE-TARGET | CORE-FR-009, JLINK-FR-001, JLINK-FR-002, JLINK-FR-004, JLINK-FR-005, JLINK-FR-006, JLINK-FR-008, JLINK-FR-010, JLINK-FR-030, JLINK-FR-031, JLINK-FR-032, JLINK-FR-033, JLINK-FR-034, JLINK-FR-035, JLINK-FR-036, JLINK-FR-100, VIEW-FR-011 |
| ETB-SYS2-032 | STK-09 | SE-PROBE, SE-DRIVERS, SE-TARGET | JLINK-FR-001, JLINK-FR-008, JLINK-FR-040, JLINK-FR-043, JLINK-FR-100 |
| ETB-SYS2-033 | STK-09 | SE-PROBE, SE-DRIVERS, SE-TARGET | JLINK-FR-001, JLINK-FR-011, JLINK-FR-031, JLINK-FR-041, JLINK-FR-042, JLINK-FR-045, JLINK-FR-100 |
| ETB-SYS2-034 | STK-09, STK-10 | SE-PROBE, SE-DRIVERS, SE-TARGET | JLINK-FR-008, JLINK-FR-050, JLINK-FR-051, JLINK-FR-052, JLINK-FR-053, JLINK-FR-054, JLINK-FR-055, JLINK-FR-100, JLINK-FR-101, JLINK-FR-102 |
| ETB-SYS2-035 | STK-09 | SE-PROBE, SE-DRIVERS, SE-TARGET | JLINK-FR-060, JLINK-FR-061, JLINK-FR-062, JLINK-FR-063, JLINK-FR-064, JLINK-FR-065, JLINK-FR-066, JLINK-FR-067, JLINK-FR-100, JLINK-NFR-004 |
| ETB-SYS2-036 | STK-09, STK-16, STK-22 | SE-CORE, SE-PROBE, SE-DRIVERS, SE-DONGLE, SE-PICO2 | CORE-FR-050, JLINK-FR-024, BLE-FR-012, BLE-FR-013, BLE-FR-014, BLE-FR-121, PICO-FR-002, PICO-FR-006, PICO-FR-070, PICO-FR-071, PICO-FR-072, PICO-FR-073, PICO-FR-074, PICO-FR-075, PICO-FR-076 |
| ETB-SYS2-037 | STK-24 | SE-SERIAL, SE-DRIVERS, SE-TARGET | SER-FR-001, SER-FR-002, SER-FR-003, SER-FR-004, SER-FR-005, SER-FR-006, SER-FR-007, SER-FR-008, SER-FR-009, SER-FR-013, SER-FR-010, SER-FR-011, SER-FR-012 |
| ETB-SYS2-040 | STK-15 | SE-DONGLE, SE-DRIVERS | BLE-FR-001, BLE-FR-020, BLE-FR-021, BLE-FR-022, BLE-FR-030, BLE-FR-031, BLE-FR-032, BLE-FR-033, BLE-FR-034, BLE-FR-035, BLE-FR-036, BLE-FR-070, VIEW-FR-015, VIEW-FR-017 |
| ETB-SYS2-041 | STK-14, STK-15 | SE-DONGLE, SE-DRIVERS, SE-TARGET | BLE-FR-001, BLE-FR-002, BLE-FR-023, BLE-FR-024, BLE-FR-025, BLE-FR-026, BLE-FR-040, BLE-FR-042, BLE-FR-043, BLE-FR-044, BLE-FR-045, BLE-FR-046, BLE-FR-047, BLE-FR-048, BLE-FR-049, BLE-FR-070, BLE-FR-071, BLE-FR-117, BLE-FR-121, BLE-FR-122, BLE-NFR-003 |
| ETB-SYS2-042 | STK-14 | SE-DONGLE, SE-DRIVERS | BLE-FR-010, BLE-FR-041, BLE-FR-050, BLE-FR-052, BLE-FR-053, BLE-FR-054, BLE-FR-070 |
| ETB-SYS2-043 | STK-14, STK-16 | SE-DONGLE, SE-DRIVERS | BLE-FR-010, BLE-FR-011, BLE-FR-050, BLE-FR-051, BLE-FR-123, BLE-NFR-002, BLE-NFR-003, BLE-NFR-005 |
| ETB-SYS2-044 | STK-17, STK-14 | SE-DONGLE, SE-DRIVERS | BLE-FR-004, BLE-FR-060, BLE-FR-061, BLE-FR-062, BLE-FR-108, BLE-FR-003, BLE-FR-005 |
| ETB-SYS2-045 | STK-15, STK-09 | SE-DONGLE, SE-DRIVERS, SE-PROBE, SE-RUNNER | BLE-FR-026, BLE-FR-071 |
| ETB-SYS2-046 | STK-19 | SE-S2LP, SE-DRIVERS | CORE-FR-067, S2LP-FR-002, S2LP-FR-003, S2LP-FR-004, S2LP-FR-005, S2LP-FR-010, S2LP-FR-011, S2LP-FR-012, S2LP-FR-013, S2LP-FR-014, S2LP-FR-015, S2LP-FR-016, S2LP-FR-017, S2LP-FR-018, S2LP-FR-019, S2LP-FR-021, S2LP-FR-020, S2LP-FR-030, S2LP-FR-031, S2LP-FR-032, S2LP-FR-033, S2LP-FR-035, S2LP-FR-034, S2LP-FR-040, S2LP-FR-041, S2LP-FR-042, S2LP-FR-043, S2LP-FR-044, S2LP-FR-045, S2LP-FR-047, S2LP-FR-048, S2LP-FR-049, S2LP-FR-046, S2LP-FR-050, S2LP-FR-070, S2LP-FR-071, S2LP-FR-072, S2LP-FR-073, S2LP-FR-085, S2LP-FR-086, S2LP-FR-088, S2LP-FR-089, S2LP-FR-090, S2LP-FR-091, S2LP-FR-092, S2LP-FR-094, S2LP-FR-095, S2LP-FR-096, S2LP-FR-097, S2LP-FR-099, S2LP-FR-100, S2LP-FR-101, S2LP-FR-080, S2LP-FR-081, S2LP-FR-082, S2LP-FR-083, S2LP-FR-084, S2LP-FR-060, S2LP-NFR-004, RUN-FR-066, VIEW-FR-013, VIEW-FR-014, VIEW-FR-028, VIEW-FR-029, VIEW-FR-030, VIEW-FR-031, VIEW-FR-032, VIEW-FR-033, VIEW-FR-034, VIEW-FR-035, VIEW-FR-036, VIEW-FR-037, VIEW-FR-038, VIEW-FR-039, VIEW-FR-043, VIEW-FR-044, VIEW-FR-045, VIEW-FR-047 |
| ETB-SYS2-047 | STK-20, STK-19 | SE-S2LP, SE-DRIVERS | S2LP-FR-001, S2LP-FR-033, S2LP-FR-093, S2LP-FR-094, S2LP-FR-095, S2LP-FR-096, S2LP-FR-097, S2LP-FR-098, S2LP-FR-099, S2LP-FR-100, S2LP-FR-101 |
| ETB-SYS2-048 | STK-09, STK-15 | SE-PROBE, SE-DRIVERS, SE-TARGET | JLINK-FR-025, JLINK-FR-026, JLINK-FR-040, JLINK-FR-043 |
| ETB-SYS2-049 | STK-09, STK-15 | SE-PROBE, SE-DRIVERS, SE-RUNNER | JLINK-FR-043 |
| ETB-SYS2-050 | STK-15 | SE-RUNNER, SE-DRIVERS, SE-DONGLE | RUN-FR-025 |
| ETB-SYS2-051 | STK-18 | SE-DMM, SE-DRIVERS | CORE-FR-061, DMM-FR-001, DMM-FR-002, DMM-FR-003, DMM-FR-004, DMM-FR-006, DMM-FR-007, DMM-FR-008, DMM-FR-009, DMM-FR-010, DMM-FR-011, DMM-FR-012, DMM-FR-013, DMM-FR-014, DMM-FR-015, DMM-FR-016, DMM-FR-017, DMM-FR-019, DMM-FR-021, DMM-FR-027, DMM-FR-028, DMM-FR-022, DMM-FR-023, DMM-FR-024, DMM-FR-025, DMM-FR-029, DMM-FR-030, DMM-FR-031, DMM-FR-032, DMM-FR-033, DMM-FR-034, DMM-FR-035, DMM-FR-036, DMM-FR-026, DMM-FR-070, DMM-FR-080, DMM-FR-081, DMM-NFR-002 |
| ETB-SYS2-052 | STK-18 | SE-DMM, SE-DRIVERS | DMM-FR-020, DMM-FR-021, DMM-FR-031 |
| ETB-SYS2-053 | STK-18 | SE-DMM, SE-DRIVERS | DMM-FR-018 |
| ETB-SYS2-054 | STK-15 | SE-DONGLE, SE-DRIVERS | BLE-FR-030, BLE-FR-031, BLE-FR-032, BLE-FR-033, BLE-FR-034, BLE-FR-035 |
| ETB-SYS2-055 | STK-14 | SE-DONGLE, SE-DRIVERS, SE-TARGET | BLE-FR-121 |
| ETB-SYS2-060 | STK-01, STK-02, STK-03, STK-04 | SE-SCOPE, SE-DRIVERS | CORE-FR-001, CORE-FR-002, CORE-FR-003, CORE-FR-005, CORE-FR-007, CORE-FR-008, CORE-FR-011, CORE-FR-021, CORE-FR-023, CORE-FR-026, CORE-FR-028, CORE-FR-031, SCOPE-FR-010, SCOPE-FR-011, SCOPE-FR-012, SCOPE-FR-013, SCOPE-FR-014, SCOPE-FR-015, SCOPE-FR-016, SCOPE-FR-020, SCOPE-FR-021, SCOPE-FR-022, SCOPE-FR-030, SCOPE-FR-031, SCOPE-FR-100, SCOPE-FR-101 |
| ETB-SYS2-061 | STK-01, STK-04 | SE-SCOPE, SE-DRIVERS, SE-CORE | CORE-FR-001, CORE-FR-002, CORE-FR-005, CORE-FR-007, CORE-FR-008, CORE-FR-011, CORE-FR-027, ANA-FR-001, ANA-FR-002, ANA-FR-003, SCOPE-FR-040, SCOPE-FR-041, SCOPE-FR-042, SCOPE-FR-043, SCOPE-FR-050, SCOPE-FR-051, SCOPE-FR-052, SCOPE-FR-080, SCOPE-FR-081, SCOPE-FR-100 |
| ETB-SYS2-062 | STK-05 | SE-ANALYSIS, SE-DRIVERS, SE-SCOPE, SE-PSCOPE | ANA-FR-004, ANA-FR-010, ANA-FR-011, ANA-FR-012, ANA-FR-013, ANA-FR-014, ANA-FR-015, ANA-FR-016, ANA-FR-017, ANA-FR-021, ANA-FR-022, SCOPE-FR-053, SCOPE-FR-060, SCOPE-FR-061, SCOPE-FR-062, SCOPE-FR-100, PSCOPE-FR-014 |
| ETB-SYS2-063 | STK-04, STK-05 | SE-ANALYSIS | ANA-FR-001, ANA-FR-002, ANA-FR-003, ANA-FR-005, ANA-FR-010, ANA-FR-011, ANA-FR-012, ANA-FR-013, ANA-FR-014, ANA-FR-015, ANA-FR-017, ANA-FR-020, SCOPE-FR-062, PSCOPE-FR-015 |
| ETB-SYS2-064 | STK-05 | SE-ANALYSIS, SE-DRIVERS, SE-CORE | CORE-FR-065, ANA-FR-022, SCOPE-FR-060, JLINK-NFR-004, BLE-FR-041, BLE-FR-053, BLE-NFR-005, PSU-NFR-003, S2LP-NFR-003, DMM-FR-015, VIEW-FR-016, VIEW-FR-018 |
| ETB-SYS2-065 | STK-02, STK-04, STK-05, STK-07 | SE-PSCOPE, SE-DRIVERS, SE-ANALYSIS, SE-TARGET | PSCOPE-FR-001, PSCOPE-FR-002, PSCOPE-FR-003, PSCOPE-FR-004, PSCOPE-FR-005, PSCOPE-FR-006, PSCOPE-FR-007, PSCOPE-FR-008, PSCOPE-FR-009, PSCOPE-FR-010, PSCOPE-FR-011, PSCOPE-FR-012, PSCOPE-FR-013, PSCOPE-FR-014, PSCOPE-FR-015, PSCOPE-FR-016, PSCOPE-FR-017, PSCOPE-FR-018, PSCOPE-FR-019, PSCOPE-FR-020, PSCOPE-FR-030, PSCOPE-NFR-001 |
| ETB-SYS2-066 | STK-26 | SE-SHAKER, SE-PICO2, SE-DRIVERS, SE-PLUGINS, SE-TARGET | SHAKER-FR-001, SHAKER-FR-002, SHAKER-FR-003, SHAKER-FR-004, SHAKER-FR-005, SHAKER-FR-006, SHAKER-FR-007, SHAKER-FR-008, SHAKER-FR-009, SHAKER-FR-010, SHAKER-FR-011, SHAKER-FR-012, SHAKER-FR-013 |
| ETB-SYS2-070 | STK-08 | SE-RUNNER, SE-CORE | CORE-FR-066, CORE-FR-067, CORE-FR-068, CORE-FR-069, PSCOPE-FR-014, RUN-FR-001, RUN-FR-003, RUN-FR-010, RUN-FR-011, RUN-FR-013, RUN-FR-014, RUN-FR-015, RUN-FR-017, RUN-FR-034, RUN-FR-036, RUN-FR-050, RUN-FR-059, RUN-FR-071 |
| ETB-SYS2-071 | STK-08 | SE-RUNNER | BLE-FR-118, RUN-FR-016, RUN-FR-058, RUN-FR-069, RUN-FR-070 |
| ETB-SYS2-072 | STK-08 | SE-RUNNER | BLE-FR-101, BLE-FR-117, BLE-FR-118, BLE-FR-122, RUN-FR-020, RUN-FR-021, RUN-FR-022, RUN-FR-023, RUN-FR-025, RUN-FR-024, RUN-FR-067, RUN-FR-068, RUN-FR-069 |
| ETB-SYS2-073 | STK-12 | SE-RUNNER, SE-DRIVERS | BLE-FR-100, BLE-FR-101, BLE-FR-107, BLE-FR-116 |
| ETB-SYS2-074 | STK-12 | SE-DRIVERS, SE-RUNNER | BLE-FR-103, BLE-FR-104 |
| ETB-SYS2-075 | STK-08, STK-12 | SE-RUNNER, SE-DRIVERS | BLE-FR-106, RUN-FR-030, RUN-FR-031, RUN-FR-032, RUN-FR-033, RUN-FR-059, RUN-FR-063 |
| ETB-SYS2-076 | STK-08, STK-12, STK-17 | SE-RUNNER, SE-DRIVERS | BLE-FR-105, BLE-FR-114, RUN-FR-030, VIEW-FR-004, VIEW-FR-010, VIEW-FR-012, VIEW-FR-048 |
| ETB-SYS2-077 | STK-12, STK-14 | SE-DRIVERS, SE-DONGLE | BLE-FR-105, BLE-FR-115 |
| ETB-SYS2-078 | STK-08 | SE-RUNNER, SE-CORE | CORE-FR-070, BLE-FR-108, RUN-FR-012, RUN-FR-023, RUN-FR-040, RUN-FR-042, RUN-FR-050, RUN-FR-052, RUN-FR-072, VIEW-FR-041, VIEW-FR-042 |
| ETB-SYS2-079 | STK-08 | SE-RUNNER | BLE-FR-116, RUN-FR-041, RUN-FR-043, RUN-FR-051 |
| ETB-SYS2-080 | STK-12 | SE-DRIVERS, SE-DONGLE | BLE-FR-101, BLE-FR-102, BLE-FR-109 |
| ETB-SYS2-081 | STK-12, STK-14 | SE-DRIVERS, SE-DONGLE, SE-RUNNER | BLE-FR-110, BLE-FR-111, RUN-FR-058 |
| ETB-SYS2-082 | STK-12, STK-14 | SE-DRIVERS, SE-DONGLE | BLE-FR-047, BLE-FR-112, BLE-FR-119 |
| ETB-SYS2-083 | STK-12, STK-14 | SE-DRIVERS, SE-DONGLE | BLE-FR-048, BLE-FR-113 |
| ETB-SYS2-084 | STK-12, STK-17 | SE-DRIVERS, SE-RUNNER, SE-CORE, SE-VIEWER | CORE-FR-063, CORE-FR-060, CORE-FR-064, CORE-FR-065, BLE-FR-115, BLE-FR-123, PSU-FR-044, S2LP-FR-088, S2LP-FR-080, S2LP-FR-084, DMM-FR-034, PICO-FR-048, SER-FR-008, PPK-FR-009, RUN-FR-008, RUN-FR-060, RUN-FR-061, RUN-FR-062, RUN-FR-063, RUN-FR-064, RUN-FR-065, RUN-FR-066, VIEW-FR-001, VIEW-FR-002, VIEW-FR-003, VIEW-FR-004, VIEW-FR-005, VIEW-FR-006, VIEW-FR-007, VIEW-FR-008, VIEW-FR-009, VIEW-FR-010, VIEW-FR-011, VIEW-FR-012, VIEW-FR-013, VIEW-FR-014, VIEW-FR-015, VIEW-FR-016, VIEW-FR-017, VIEW-FR-018, VIEW-FR-019, VIEW-FR-020, VIEW-FR-021, VIEW-FR-022, VIEW-FR-023, VIEW-FR-024, VIEW-FR-025, VIEW-FR-026, VIEW-FR-027, VIEW-FR-028, VIEW-FR-029, VIEW-FR-030, VIEW-FR-031, VIEW-FR-032, VIEW-FR-033, VIEW-FR-034, VIEW-FR-035, VIEW-FR-036, VIEW-FR-037, VIEW-FR-038, VIEW-FR-039, VIEW-FR-040, VIEW-FR-041, VIEW-FR-042, VIEW-FR-043, VIEW-FR-044, VIEW-FR-045, VIEW-FR-046, VIEW-FR-047, VIEW-FR-048 |
| ETB-SYS2-085 | STK-23 | SE-VIEWER, SE-RUNNER, SE-CORE | RUN-FR-061, RUN-FR-062, RUN-FR-063, RUN-FR-064, RUN-FR-065, RUN-FR-066, VIEW-FR-001, VIEW-FR-002, VIEW-FR-003, VIEW-FR-004, VIEW-FR-005, VIEW-FR-006, VIEW-FR-007, VIEW-FR-008, VIEW-FR-009, VIEW-FR-010, VIEW-FR-011, VIEW-FR-012, VIEW-FR-013, VIEW-FR-014, VIEW-FR-015, VIEW-FR-016, VIEW-FR-017, VIEW-FR-018, VIEW-FR-019, VIEW-FR-020, VIEW-FR-021, VIEW-FR-022, VIEW-FR-023, VIEW-FR-024, VIEW-FR-025, VIEW-FR-026, VIEW-FR-027, VIEW-FR-028, VIEW-FR-029, VIEW-FR-030, VIEW-FR-031, VIEW-FR-032, VIEW-FR-033, VIEW-FR-034, VIEW-FR-035, VIEW-FR-036, VIEW-FR-037, VIEW-FR-038, VIEW-FR-039, VIEW-FR-040, VIEW-FR-041, VIEW-FR-042, VIEW-FR-043, VIEW-FR-044, VIEW-FR-045, VIEW-FR-046, VIEW-FR-047, VIEW-FR-048 |
| ETB-SYS2-086 | STK-08, STK-17 | SE-RUNNER | RUN-FR-054, RUN-FR-055, RUN-FR-056, RUN-FR-057 |
| ETB-SYS2-090 | STK-11, STK-06 | SE-HOST, SE-CORE, SE-DRIVERS | CORE-FR-006, CORE-FR-009, CORE-FR-017, CORE-NFR-001, CORE-NFR-002, JLINK-FR-003, JLINK-FR-004, JLINK-FR-007, JLINK-NFR-001, JLINK-NFR-002, JLINK-NFR-003, BLE-NFR-004, PSU-NFR-001, S2LP-NFR-001, DMM-NFR-001, PICO-NFR-005, SER-NFR-001, PSCOPE-NFR-001, PPK-NFR-001, SHAKER-NFR-001 |
| ETB-SYS2-091 | STK-16 | SE-DONGLE | BLE-FR-090, BLE-NFR-006 |
| ETB-SYS2-092 | STK-16, STK-21, STK-19 | SE-DONGLE, SE-PICO2, SE-S2LP | BLE-NFR-001, S2LP-NFR-005, PICO-NFR-002, PICO-NFR-003, PICO-NFR-006 |
| ETB-SYS2-093 | STK-20, STK-18 | SE-S2LP, SE-DMM, SE-DRIVERS | S2LP-FR-093, S2LP-NFR-002, DMM-NFR-003, DMM-NFR-004 |
| ETB-SYS2-094 | STK-07, STK-08 | SE-CORE, SE-DRIVERS, SE-RUNNER, SE-ANALYSIS, SE-VIEWER | CORE-FR-015, CORE-FR-024, CORE-FR-025, CORE-FR-030, CORE-FR-031, CORE-NFR-003, CORE-NFR-004, CORE-NFR-005, CORE-NFR-006, SCOPE-FR-043, SCOPE-FR-101, JLINK-FR-002, JLINK-FR-034, BLE-FR-045, BLE-FR-049, BLE-FR-107, PSU-FR-002, S2LP-FR-002, S2LP-FR-013, S2LP-FR-018, S2LP-FR-032, DMM-FR-009, DMM-FR-036, PICO-FR-047, PICO-FR-082, SER-FR-013, RUN-FR-014 |
| ETB-SYS2-095 | STK-08 | SE-CORE, SE-RUNNER, SE-DRIVERS, SE-ANALYSIS, SE-VIEWER, SE-PLUGINS | CORE-NFR-007 |

---

## 25. Software Requirements to System Requirements (SWE.1)

Each software requirement of ETB-SWE1-001 and the system requirements it refines
(#364). For a non-functional requirement, which has no Source cell in ETB-SWE1-001,
the stakeholder source is given here.

| Software requirement | System requirements | Stakeholder source |
|---|---|---|
| CORE-FR-001 | ETB-SYS2-010, ETB-SYS2-060, ETB-SYS2-061 | STK-01, STK-06 |
| CORE-FR-002 | ETB-SYS2-010, ETB-SYS2-060, ETB-SYS2-061 | STK-01 |
| CORE-FR-003 | ETB-SYS2-010, ETB-SYS2-060 | STK-01, STK-07 |
| CORE-FR-004 | ETB-SYS2-012 | STK-07 |
| CORE-FR-005 | ETB-SYS2-010, ETB-SYS2-060, ETB-SYS2-061 | STK-01 |
| CORE-FR-006 | ETB-SYS2-090, ETB-SYS2-010 | STK-06 |
| CORE-FR-007 | ETB-SYS2-010, ETB-SYS2-060, ETB-SYS2-061 | STK-01 |
| CORE-FR-008 | ETB-SYS2-010, ETB-SYS2-060, ETB-SYS2-061 | STK-01 |
| CORE-FR-009 | ETB-SYS2-090, ETB-SYS2-030, ETB-SYS2-031 | STK-07, STK-09, STK-11 |
| CORE-FR-017 | ETB-SYS2-010, ETB-SYS2-090 | STK-14, STK-18 |
| CORE-FR-010 | ETB-SYS2-010, ETB-SYS2-011 | STK-07 |
| CORE-FR-011 | ETB-SYS2-010, ETB-SYS2-060, ETB-SYS2-061 | STK-01 |
| CORE-FR-012 | ETB-SYS2-010, ETB-SYS2-011 | STK-07, STK-09 |
| CORE-FR-013 | ETB-SYS2-015 | STK-07 |
| CORE-FR-014 | ETB-SYS2-012 | STK-07 |
| CORE-FR-015 | ETB-SYS2-094 | STK-07 |
| CORE-FR-016 | ETB-SYS2-003 | STK-07 |
| CORE-FR-020 | ETB-SYS2-010, ETB-SYS2-011 | STK-07 |
| CORE-FR-021 | ETB-SYS2-010, ETB-SYS2-060 | STK-07 |
| CORE-FR-022 | ETB-SYS2-015 | STK-07 |
| CORE-FR-023 | ETB-SYS2-010, ETB-SYS2-060 | STK-07 |
| CORE-FR-024 | ETB-SYS2-094, ETB-SYS2-004 | STK-07 |
| CORE-FR-025 | ETB-SYS2-094 | STK-07 |
| CORE-FR-026 | ETB-SYS2-060 | STK-01 |
| CORE-FR-027 | ETB-SYS2-061 | STK-04, STK-07 |
| CORE-FR-028 | ETB-SYS2-010, ETB-SYS2-060 | STK-07 |
| CORE-FR-030 | ETB-SYS2-094 | STK-07 |
| CORE-FR-031 | ETB-SYS2-094, ETB-SYS2-060 | STK-03, STK-07 |
| CORE-FR-050 | ETB-SYS2-036 | STK-07, STK-16 |
| CORE-FR-061 | ETB-SYS2-051, ETB-SYS2-004 | STK-18 |
| CORE-FR-062 | ETB-SYS2-012, ETB-SYS2-013 | STK-07, STK-18 |
| CORE-FR-063 | ETB-SYS2-084 | STK-19 |
| CORE-FR-060 | ETB-SYS2-084 | STK-19 |
| CORE-FR-064 | ETB-SYS2-084 | STK-19 |
| CORE-FR-065 | ETB-SYS2-084, ETB-SYS2-064 | STK-23 |
| CORE-FR-066 | ETB-SYS2-018, ETB-SYS2-001, ETB-SYS2-070 | STK-07, STK-08 |
| CORE-FR-067 | ETB-SYS2-018, ETB-SYS2-046, ETB-SYS2-070 | STK-08, STK-19 |
| CORE-FR-068 | ETB-SYS2-018, ETB-SYS2-001, ETB-SYS2-070 | STK-08 |
| CORE-FR-069 | ETB-SYS2-018, ETB-SYS2-070, ETB-SYS2-014 | STK-08 |
| CORE-FR-070 | ETB-SYS2-001, ETB-SYS2-078 | STK-08 |
| CORE-FR-040 | ETB-SYS2-012, ETB-SYS2-013 | STK-07 |
| CORE-FR-041 | ETB-SYS2-013 | STK-07 |
| CORE-NFR-001 | ETB-SYS2-090 | STK-06, STK-11; ETB-SYS2-090 |
| CORE-NFR-002 | ETB-SYS2-090 | STK-11; ETB-SYS2-090 |
| CORE-NFR-003 | ETB-SYS2-094 | STK-07; ETB-SYS2-094 |
| CORE-NFR-004 | ETB-SYS2-094, ETB-SYS2-004 | STK-07; ETB-SYS2-094, ETB-SYS2-004 |
| CORE-NFR-005 | ETB-SYS2-094, ETB-SYS2-003 | STK-07; ETB-SYS2-094 |
| CORE-NFR-006 | ETB-SYS2-094, ETB-SYS2-003 | STK-07; ETB-SYS2-094 |
| CORE-NFR-007 | ETB-SYS2-095 | no stakeholder requirement; a verification-quality rule (nearest ETB-SYS2-095) |
| CORE-NFR-008 | ETB-SYS2-010, ETB-SYS2-011 | STK-07 |
| CORE-NFR-009 | ETB-SYS2-010, ETB-SYS2-011 | STK-07 |
| ANA-FR-001 | ETB-SYS2-061, ETB-SYS2-063 | STK-04 |
| ANA-FR-002 | ETB-SYS2-061, ETB-SYS2-063 | STK-04 |
| ANA-FR-003 | ETB-SYS2-061, ETB-SYS2-063 | STK-04 |
| ANA-FR-004 | ETB-SYS2-062, ETB-SYS2-004 | STK-05 |
| ANA-FR-005 | ETB-SYS2-063 | STK-04 |
| ANA-FR-010 | ETB-SYS2-062, ETB-SYS2-063 | STK-05 |
| ANA-FR-011 | ETB-SYS2-062, ETB-SYS2-063 | STK-05 |
| ANA-FR-012 | ETB-SYS2-062, ETB-SYS2-063 | STK-05 |
| ANA-FR-013 | ETB-SYS2-062, ETB-SYS2-063 | STK-05 |
| ANA-FR-014 | ETB-SYS2-062, ETB-SYS2-063 | STK-05 |
| ANA-FR-015 | ETB-SYS2-062, ETB-SYS2-063 | STK-05 |
| ANA-FR-016 | ETB-SYS2-062 | STK-05 |
| ANA-FR-017 | ETB-SYS2-062, ETB-SYS2-063 | STK-05 |
| ANA-FR-020 | ETB-SYS2-063 | STK-04 |
| ANA-FR-021 | ETB-SYS2-062 | STK-05 |
| ANA-FR-022 | ETB-SYS2-062, ETB-SYS2-064 | STK-05 |
| INST-FR-001 | ETB-SYS2-010, ETB-SYS2-011, ETB-SYS2-015 | STK-07, STK-08 |
| INST-FR-002 | ETB-SYS2-012 | STK-07 |
| INST-FR-003 | ETB-SYS2-010, ETB-SYS2-011 | STK-07 |
| SCOPE-FR-010 | ETB-SYS2-060 | STK-02 |
| SCOPE-FR-011 | ETB-SYS2-060 | STK-02 |
| SCOPE-FR-012 | ETB-SYS2-060 | STK-03 |
| SCOPE-FR-013 | ETB-SYS2-060 | STK-03 |
| SCOPE-FR-014 | ETB-SYS2-060 | STK-03 |
| SCOPE-FR-015 | ETB-SYS2-060 | STK-03 |
| SCOPE-FR-016 | ETB-SYS2-060 | STK-03 |
| SCOPE-FR-020 | ETB-SYS2-060 | STK-04 |
| SCOPE-FR-021 | ETB-SYS2-060 | STK-04 |
| SCOPE-FR-022 | ETB-SYS2-060 | STK-04 |
| SCOPE-FR-030 | ETB-SYS2-060 | STK-04 |
| SCOPE-FR-031 | ETB-SYS2-060 | STK-04 |
| SCOPE-FR-040 | ETB-SYS2-061 | STK-04 |
| SCOPE-FR-041 | ETB-SYS2-061 | STK-04 |
| SCOPE-FR-042 | ETB-SYS2-061 | STK-04 |
| SCOPE-FR-043 | ETB-SYS2-061, ETB-SYS2-094 | STK-04 |
| SCOPE-FR-050 | ETB-SYS2-061 | STK-04, STK-05 |
| SCOPE-FR-051 | ETB-SYS2-061 | STK-04 |
| SCOPE-FR-052 | ETB-SYS2-061 | STK-04 |
| SCOPE-FR-053 | ETB-SYS2-062, ETB-SYS2-004 | STK-05 |
| SCOPE-FR-060 | ETB-SYS2-062, ETB-SYS2-064 | STK-05 |
| SCOPE-FR-061 | ETB-SYS2-004, ETB-SYS2-062 | STK-05 |
| SCOPE-FR-062 | ETB-SYS2-062, ETB-SYS2-063 | STK-05 |
| SCOPE-FR-080 | ETB-SYS2-061 | STK-04 |
| SCOPE-FR-081 | ETB-SYS2-061 | STK-04 |
| SCOPE-FR-090 | ETB-SYS2-012, ETB-SYS2-013 | STK-06 |
| SCOPE-FR-100 | ETB-SYS2-060, ETB-SYS2-061, ETB-SYS2-062 | STK-04, STK-05 |
| SCOPE-FR-101 | ETB-SYS2-060, ETB-SYS2-094 | STK-01 |
| JLINK-FR-001 | ETB-SYS2-031, ETB-SYS2-032, ETB-SYS2-033 | STK-09 |
| JLINK-FR-002 | ETB-SYS2-031, ETB-SYS2-094 | STK-09 |
| JLINK-FR-003 | ETB-SYS2-030, ETB-SYS2-090 | STK-09, STK-11 |
| JLINK-FR-004 | ETB-SYS2-031, ETB-SYS2-090 | STK-09, STK-11 |
| JLINK-FR-005 | ETB-SYS2-031 | STK-09 |
| JLINK-FR-006 | ETB-SYS2-031 | STK-09 |
| JLINK-FR-007 | ETB-SYS2-030, ETB-SYS2-090 | STK-09, STK-11 |
| JLINK-FR-008 | ETB-SYS2-030, ETB-SYS2-031, ETB-SYS2-032, ETB-SYS2-034 | STK-09 |
| JLINK-FR-009 | ETB-SYS2-030, ETB-SYS2-001 | STK-09, STK-12 |
| JLINK-FR-010 | ETB-SYS2-030, ETB-SYS2-031 | STK-09 |
| JLINK-FR-011 | ETB-SYS2-033 | STK-09 |
| JLINK-FR-020 | ETB-SYS2-030 | STK-09 |
| JLINK-FR-021 | ETB-SYS2-030 | STK-09 |
| JLINK-FR-022 | ETB-SYS2-030, ETB-SYS2-003 | STK-09 |
| JLINK-FR-023 | ETB-SYS2-030 | STK-09 |
| JLINK-FR-024 | ETB-SYS2-036 | STK-09, STK-16 |
| JLINK-FR-025 | ETB-SYS2-030, ETB-SYS2-048 | STK-08 |
| JLINK-FR-026 | ETB-SYS2-030, ETB-SYS2-048 | STK-08, STK-09 |
| JLINK-FR-030 | ETB-SYS2-031 | STK-09 |
| JLINK-FR-031 | ETB-SYS2-031, ETB-SYS2-033 | STK-09 |
| JLINK-FR-032 | ETB-SYS2-031 | STK-09 |
| JLINK-FR-033 | ETB-SYS2-031 | STK-09 |
| JLINK-FR-034 | ETB-SYS2-031, ETB-SYS2-094 | STK-09 |
| JLINK-FR-035 | ETB-SYS2-031 | STK-09 |
| JLINK-FR-036 | ETB-SYS2-031 | STK-09 |
| JLINK-FR-040 | ETB-SYS2-032, ETB-SYS2-048 | STK-09 |
| JLINK-FR-041 | ETB-SYS2-033 | STK-09 |
| JLINK-FR-042 | ETB-SYS2-033 | STK-09 |
| JLINK-FR-043 | ETB-SYS2-032, ETB-SYS2-048, ETB-SYS2-049 | STK-09 |
| JLINK-FR-045 | ETB-SYS2-033 | STK-09 |
| JLINK-FR-050 | ETB-SYS2-034 | STK-09 |
| JLINK-FR-051 | ETB-SYS2-034 | STK-09 |
| JLINK-FR-052 | ETB-SYS2-034 | STK-09 |
| JLINK-FR-053 | ETB-SYS2-034, ETB-SYS2-002 | STK-09, STK-10 |
| JLINK-FR-054 | ETB-SYS2-034, ETB-SYS2-002, ETB-SYS2-003 | STK-09, STK-10 |
| JLINK-FR-055 | ETB-SYS2-034 | STK-09 |
| JLINK-FR-060 | ETB-SYS2-035 | STK-09 |
| JLINK-FR-061 | ETB-SYS2-035 | STK-09 |
| JLINK-FR-062 | ETB-SYS2-035 | STK-09 |
| JLINK-FR-063 | ETB-SYS2-035 | STK-09 |
| JLINK-FR-064 | ETB-SYS2-035 | STK-09 |
| JLINK-FR-065 | ETB-SYS2-035 | STK-09 |
| JLINK-FR-066 | ETB-SYS2-035 | STK-05, STK-09 |
| JLINK-FR-067 | ETB-SYS2-035, ETB-SYS2-004 | STK-09 |
| JLINK-FR-080 | ETB-SYS2-002, ETB-SYS2-011 | STK-10 |
| JLINK-FR-081 | ETB-SYS2-002 | STK-10, STK-12 |
| JLINK-FR-090 | ETB-SYS2-012, ETB-SYS2-013 | STK-09 |
| JLINK-FR-091 | ETB-SYS2-012, ETB-SYS2-013 | STK-09 |
| JLINK-FR-100 | ETB-SYS2-030, ETB-SYS2-031, ETB-SYS2-032, ETB-SYS2-033, ETB-SYS2-034, ETB-SYS2-035 | STK-09, STK-12 |
| JLINK-FR-101 | ETB-SYS2-034 | STK-09, STK-10 |
| JLINK-FR-102 | ETB-SYS2-034, ETB-SYS2-002 | STK-09, STK-10 |
| JLINK-NFR-001 | ETB-SYS2-090 | STK-06, STK-11; ETB-SYS2-090 |
| JLINK-NFR-002 | ETB-SYS2-090 | STK-11; ETB-SYS2-090 |
| JLINK-NFR-003 | ETB-SYS2-090 | STK-11; ETB-SYS2-090 |
| JLINK-NFR-004 | ETB-SYS2-035, ETB-SYS2-064 | STK-09; ETB-SYS2-035, ETB-SYS2-064 |
| BLE-FR-001 | ETB-SYS2-041, ETB-SYS2-040 | STK-14, STK-15 |
| BLE-FR-002 | ETB-SYS2-041, ETB-SYS2-003 | STK-14 |
| BLE-FR-003 | ETB-SYS2-044 | STK-15 |
| BLE-FR-004 | ETB-SYS2-044, ETB-SYS2-004 | STK-15, STK-17 |
| BLE-FR-005 | ETB-SYS2-044 | STK-15 |
| BLE-FR-010 | ETB-SYS2-042, ETB-SYS2-043 | STK-14, STK-15 |
| BLE-FR-011 | ETB-SYS2-043 | STK-14 |
| BLE-FR-012 | ETB-SYS2-036 | STK-14, STK-16 |
| BLE-FR-013 | ETB-SYS2-036 | STK-14 |
| BLE-FR-014 | ETB-SYS2-036 | STK-14, STK-16, STK-17 |
| BLE-FR-020 | ETB-SYS2-040 | STK-15 |
| BLE-FR-021 | ETB-SYS2-040 | STK-15 |
| BLE-FR-022 | ETB-SYS2-040 | STK-15 |
| BLE-FR-023 | ETB-SYS2-041 | STK-15 |
| BLE-FR-024 | ETB-SYS2-041 | STK-15 |
| BLE-FR-025 | ETB-SYS2-041 | STK-15 |
| BLE-FR-026 | ETB-SYS2-045, ETB-SYS2-041 | STK-15 |
| BLE-FR-040 | ETB-SYS2-041 | STK-14 |
| BLE-FR-041 | ETB-SYS2-042, ETB-SYS2-064 | STK-14 |
| BLE-FR-042 | ETB-SYS2-041 | STK-14 |
| BLE-FR-043 | ETB-SYS2-041 | STK-14 |
| BLE-FR-044 | ETB-SYS2-041, ETB-SYS2-004 | STK-14 |
| BLE-FR-045 | ETB-SYS2-041, ETB-SYS2-094 | STK-14 |
| BLE-FR-046 | ETB-SYS2-041 | STK-14, STK-15 |
| BLE-FR-047 | ETB-SYS2-041, ETB-SYS2-082 | STK-14 |
| BLE-FR-048 | ETB-SYS2-083, ETB-SYS2-041 | STK-14 |
| BLE-FR-049 | ETB-SYS2-041, ETB-SYS2-094 | STK-14 |
| BLE-FR-050 | ETB-SYS2-042, ETB-SYS2-043 | STK-14 |
| BLE-FR-051 | ETB-SYS2-043 | STK-14 |
| BLE-FR-052 | ETB-SYS2-042 | STK-14 |
| BLE-FR-053 | ETB-SYS2-042, ETB-SYS2-064 | STK-14 |
| BLE-FR-054 | ETB-SYS2-042, ETB-SYS2-004 | STK-14 |
| BLE-FR-030 | ETB-SYS2-054, ETB-SYS2-040 | STK-15 |
| BLE-FR-031 | ETB-SYS2-054, ETB-SYS2-040 | STK-15 |
| BLE-FR-032 | ETB-SYS2-054, ETB-SYS2-040 | STK-15 |
| BLE-FR-033 | ETB-SYS2-054, ETB-SYS2-040 | STK-15 |
| BLE-FR-034 | ETB-SYS2-054, ETB-SYS2-040 | STK-15 |
| BLE-FR-035 | ETB-SYS2-054, ETB-SYS2-040 | STK-15 |
| BLE-FR-036 | ETB-SYS2-040, ETB-SYS2-004 | STK-15 |
| BLE-FR-060 | ETB-SYS2-044 | STK-17 |
| BLE-FR-061 | ETB-SYS2-044 | STK-17 |
| BLE-FR-062 | ETB-SYS2-044 | STK-17 |
| BLE-FR-070 | ETB-SYS2-040, ETB-SYS2-041, ETB-SYS2-042 | STK-14, STK-15 |
| BLE-FR-071 | ETB-SYS2-041, ETB-SYS2-045 | STK-14, STK-15 |
| BLE-FR-080 | ETB-SYS2-011, ETB-SYS2-012, ETB-SYS2-013 | STK-08, STK-15 |
| BLE-FR-100 | ETB-SYS2-073 | STK-12, STK-15 |
| BLE-FR-101 | ETB-SYS2-072, ETB-SYS2-073, ETB-SYS2-080 | STK-12, STK-15 |
| BLE-FR-102 | ETB-SYS2-080, ETB-SYS2-003 | STK-12, STK-15 |
| BLE-FR-103 | ETB-SYS2-074 | STK-12, STK-15 |
| BLE-FR-104 | ETB-SYS2-074 | STK-12, STK-15 |
| BLE-FR-105 | ETB-SYS2-076, ETB-SYS2-077 | STK-12, STK-15, STK-17 |
| BLE-FR-106 | ETB-SYS2-075 | STK-12, STK-15 |
| BLE-FR-107 | ETB-SYS2-073, ETB-SYS2-094 | STK-12 |
| BLE-FR-108 | ETB-SYS2-078, ETB-SYS2-044 | STK-12, STK-17 |
| BLE-FR-109 | ETB-SYS2-080 | STK-12, STK-15 |
| BLE-FR-110 | ETB-SYS2-081 | STK-12 |
| BLE-FR-111 | ETB-SYS2-081 | STK-12, STK-14 |
| BLE-FR-112 | ETB-SYS2-082 | STK-12, STK-14 |
| BLE-FR-113 | ETB-SYS2-083 | STK-12, STK-14 |
| BLE-FR-114 | ETB-SYS2-076 | STK-12 |
| BLE-FR-115 | ETB-SYS2-084, ETB-SYS2-077 | STK-12, STK-17 |
| BLE-FR-116 | ETB-SYS2-079, ETB-SYS2-073 | STK-12, STK-15 |
| BLE-FR-117 | ETB-SYS2-041, ETB-SYS2-072 | STK-12 |
| BLE-FR-118 | ETB-SYS2-071, ETB-SYS2-072 | STK-12 |
| BLE-FR-119 | ETB-SYS2-082 | STK-12, STK-14 |
| BLE-FR-120 | ETB-SYS2-012, ETB-SYS2-013 | STK-08, STK-15 |
| BLE-FR-121 | ETB-SYS2-055, ETB-SYS2-041, ETB-SYS2-036 | STK-08, STK-12 |
| BLE-FR-122 | ETB-SYS2-041, ETB-SYS2-072 | STK-14 |
| BLE-FR-123 | ETB-SYS2-043, ETB-SYS2-084 | STK-19 |
| BLE-FR-090 | ETB-SYS2-091 | STK-16 |
| BLE-NFR-001 | ETB-SYS2-092 | STK-16; ETB-SYS2-092 |
| BLE-NFR-006 | ETB-SYS2-091, ETB-SYS2-012 | STK-16; ETB-SYS2-091 |
| BLE-NFR-002 | ETB-SYS2-043 | STK-14; ETB-SYS2-043 |
| BLE-NFR-003 | ETB-SYS2-041, ETB-SYS2-043 | STK-14, STK-16; ETB-SYS2-041, ETB-SYS2-043 |
| BLE-NFR-004 | ETB-SYS2-090 | STK-11; ETB-SYS2-090 |
| BLE-NFR-005 | ETB-SYS2-043, ETB-SYS2-064 | STK-14; ETB-SYS2-043, ETB-SYS2-064 |
| PSU-FR-001 | ETB-SYS2-020, ETB-SYS2-021 | STK-13 |
| PSU-FR-002 | ETB-SYS2-020, ETB-SYS2-094 | STK-13 |
| PSU-FR-003 | ETB-SYS2-020, ETB-SYS2-004 | STK-13 |
| PSU-FR-004 | ETB-SYS2-020, ETB-SYS2-025 | STK-13 |
| PSU-FR-005 | ETB-SYS2-020 | STK-13 |
| PSU-FR-006 | ETB-SYS2-023 | STK-13, STK-17 |
| PSU-FR-010 | ETB-SYS2-021 | STK-13 |
| PSU-FR-011 | ETB-SYS2-021, ETB-SYS2-004 | STK-13 |
| PSU-FR-012 | ETB-SYS2-021, ETB-SYS2-022 | STK-13 |
| PSU-FR-020 | ETB-SYS2-022 | STK-13, STK-17 |
| PSU-FR-021 | ETB-SYS2-022 | STK-13 |
| PSU-FR-022 | ETB-SYS2-022, ETB-SYS2-004 | STK-13 |
| PSU-FR-023 | ETB-SYS2-022 | STK-13, STK-17 |
| PSU-FR-024 | ETB-SYS2-020 | STK-13 |
| PSU-FR-030 | ETB-SYS2-020 | STK-13 |
| PSU-FR-031 | ETB-SYS2-020 | STK-13 |
| PSU-FR-032 | ETB-SYS2-020 | STK-13 |
| PSU-FR-033 | ETB-SYS2-020 | STK-13 |
| PSU-FR-034 | ETB-SYS2-020, ETB-SYS2-024 | STK-13 |
| PSU-FR-035 | ETB-SYS2-020 | STK-13 |
| PSU-FR-040 | ETB-SYS2-022, ETB-SYS2-015 | STK-13, STK-17 |
| PSU-FR-041 | ETB-SYS2-020 | STK-13 |
| PSU-FR-042 | ETB-SYS2-010 | STK-13 |
| PSU-FR-043 | ETB-SYS2-024 | STK-13, STK-17 |
| PSU-FR-044 | ETB-SYS2-084, ETB-SYS2-021 | STK-13, STK-23 |
| PSU-FR-050 | ETB-SYS2-011, ETB-SYS2-012, ETB-SYS2-013 | STK-08, STK-13 |
| PSU-FR-060 | ETB-SYS2-020, ETB-SYS2-021, ETB-SYS2-022, ETB-SYS2-023 | STK-13 |
| PSU-NFR-001 | ETB-SYS2-090 | STK-11; ETB-SYS2-090 |
| PSU-NFR-002 | ETB-SYS2-024 | STK-13; ETB-SYS2-024 (ETB-RISK-008) |
| PSU-NFR-003 | ETB-SYS2-064, ETB-SYS2-022 | STK-13; ETB-SYS2-064, ETB-SYS2-022 |
| S2LP-FR-001 | ETB-SYS2-047 | STK-19, STK-20 |
| S2LP-FR-002 | ETB-SYS2-046, ETB-SYS2-094 | STK-19 |
| S2LP-FR-003 | ETB-SYS2-046 | STK-19 |
| S2LP-FR-004 | ETB-SYS2-046 | STK-19 |
| S2LP-FR-005 | ETB-SYS2-046 | STK-19 |
| S2LP-FR-010 | ETB-SYS2-046 | STK-19 |
| S2LP-FR-011 | ETB-SYS2-046 | STK-19 |
| S2LP-FR-012 | ETB-SYS2-046 | STK-19 |
| S2LP-FR-013 | ETB-SYS2-046, ETB-SYS2-094 | STK-19 |
| S2LP-FR-014 | ETB-SYS2-046 | STK-19 |
| S2LP-FR-015 | ETB-SYS2-046, ETB-SYS2-003 | STK-19 |
| S2LP-FR-016 | ETB-SYS2-046 | STK-19 |
| S2LP-FR-017 | ETB-SYS2-046 | STK-19 |
| S2LP-FR-018 | ETB-SYS2-046, ETB-SYS2-094 | STK-19 |
| S2LP-FR-019 | ETB-SYS2-046 | STK-19 |
| S2LP-FR-021 | ETB-SYS2-046 | STK-19 |
| S2LP-FR-020 | ETB-SYS2-046 | STK-19 |
| S2LP-FR-030 | ETB-SYS2-046 | STK-19 |
| S2LP-FR-031 | ETB-SYS2-046 | STK-19 |
| S2LP-FR-032 | ETB-SYS2-046, ETB-SYS2-094 | STK-19 |
| S2LP-FR-033 | ETB-SYS2-046, ETB-SYS2-047, ETB-SYS2-015 | STK-19 |
| S2LP-FR-035 | ETB-SYS2-046, ETB-SYS2-015 | STK-19 |
| S2LP-FR-034 | ETB-SYS2-046 | STK-19 |
| S2LP-FR-040 | ETB-SYS2-046 | STK-19 |
| S2LP-FR-041 | ETB-SYS2-046 | STK-19 |
| S2LP-FR-042 | ETB-SYS2-046 | STK-19 |
| S2LP-FR-043 | ETB-SYS2-046, ETB-SYS2-004 | STK-19 |
| S2LP-FR-044 | ETB-SYS2-046 | STK-19 |
| S2LP-FR-045 | ETB-SYS2-046 | STK-19 |
| S2LP-FR-047 | ETB-SYS2-046 | STK-19 |
| S2LP-FR-048 | ETB-SYS2-046 | STK-19 |
| S2LP-FR-049 | ETB-SYS2-046 | STK-19 |
| S2LP-FR-046 | ETB-SYS2-046 | STK-19 |
| S2LP-FR-050 | ETB-SYS2-011, ETB-SYS2-012, ETB-SYS2-013, ETB-SYS2-046 | STK-08, STK-19 |
| S2LP-FR-070 | ETB-SYS2-046 | STK-19 |
| S2LP-FR-071 | ETB-SYS2-046 | STK-19 |
| S2LP-FR-072 | ETB-SYS2-046 | STK-19 |
| S2LP-FR-073 | ETB-SYS2-046 | STK-19 |
| S2LP-FR-085 | ETB-SYS2-046 | STK-19 |
| S2LP-FR-086 | ETB-SYS2-046 | STK-19 |
| S2LP-FR-087 | ETB-SYS2-012, ETB-SYS2-013 | STK-08, STK-15 |
| S2LP-FR-088 | ETB-SYS2-046, ETB-SYS2-084 | STK-19 |
| S2LP-FR-089 | ETB-SYS2-046 | STK-19 |
| S2LP-FR-090 | ETB-SYS2-046 | STK-19 |
| S2LP-FR-091 | ETB-SYS2-046 | STK-19 |
| S2LP-FR-092 | ETB-SYS2-046 | STK-19 |
| S2LP-FR-093 | ETB-SYS2-047, ETB-SYS2-093 | STK-19 |
| S2LP-FR-094 | ETB-SYS2-046, ETB-SYS2-047 | STK-19 |
| S2LP-FR-095 | ETB-SYS2-046, ETB-SYS2-047 | STK-19 |
| S2LP-FR-096 | ETB-SYS2-046, ETB-SYS2-047 | STK-19 |
| S2LP-FR-097 | ETB-SYS2-046, ETB-SYS2-047 | STK-19 |
| S2LP-FR-098 | ETB-SYS2-047 | STK-19 |
| S2LP-FR-099 | ETB-SYS2-046, ETB-SYS2-047 | STK-19 |
| S2LP-FR-100 | ETB-SYS2-046, ETB-SYS2-047 | STK-19 |
| S2LP-FR-101 | ETB-SYS2-046, ETB-SYS2-047 | STK-19 |
| S2LP-FR-080 | ETB-SYS2-046, ETB-SYS2-084 | STK-19, STK-23 |
| S2LP-FR-081 | ETB-SYS2-046 | STK-19, STK-23 |
| S2LP-FR-082 | ETB-SYS2-046 | STK-19, STK-23 |
| S2LP-FR-083 | ETB-SYS2-046 | STK-19, STK-23 |
| S2LP-FR-084 | ETB-SYS2-046, ETB-SYS2-084 | STK-19, STK-23 |
| S2LP-FR-060 | ETB-SYS2-046 | STK-19 |
| S2LP-NFR-001 | ETB-SYS2-090 | STK-11; ETB-SYS2-090 |
| S2LP-NFR-002 | ETB-SYS2-093 | STK-20; ETB-SYS2-093 |
| S2LP-NFR-003 | ETB-SYS2-064 | STK-19; ETB-SYS2-064 |
| S2LP-NFR-004 | ETB-SYS2-046 | STK-19; ETB-SYS2-046 |
| S2LP-NFR-005 | ETB-SYS2-092 | STK-19 (kit firmware, #84); ETB-SYS2-092 |
| DMM-FR-001 | ETB-SYS2-051 | STK-18 |
| DMM-FR-002 | ETB-SYS2-051 | STK-18 |
| DMM-FR-003 | ETB-SYS2-051 | STK-18 |
| DMM-FR-004 | ETB-SYS2-051 | STK-18 |
| DMM-FR-005 | ETB-SYS2-015, ETB-SYS2-004 | STK-18, STK-17 |
| DMM-FR-006 | ETB-SYS2-051 | STK-18 |
| DMM-FR-007 | ETB-SYS2-051 | STK-18 |
| DMM-FR-008 | ETB-SYS2-051 | STK-18, STK-17 |
| DMM-FR-009 | ETB-SYS2-051, ETB-SYS2-094 | STK-18 |
| DMM-FR-010 | ETB-SYS2-051 | STK-18 |
| DMM-FR-011 | ETB-SYS2-051, ETB-SYS2-004 | STK-18 |
| DMM-FR-012 | ETB-SYS2-051 | STK-18 |
| DMM-FR-013 | ETB-SYS2-051, ETB-SYS2-004 | STK-18 |
| DMM-FR-014 | ETB-SYS2-051 | STK-18 |
| DMM-FR-015 | ETB-SYS2-051, ETB-SYS2-064 | STK-18 |
| DMM-FR-016 | ETB-SYS2-051 | STK-18 |
| DMM-FR-017 | ETB-SYS2-051 | STK-18 |
| DMM-FR-018 | ETB-SYS2-053 | STK-18 |
| DMM-FR-019 | ETB-SYS2-051 | STK-18, STK-17 |
| DMM-FR-020 | ETB-SYS2-052 | STK-18, STK-17 |
| DMM-FR-021 | ETB-SYS2-051, ETB-SYS2-052 | STK-18 |
| DMM-FR-027 | ETB-SYS2-051 | STK-18 |
| DMM-FR-028 | ETB-SYS2-051, ETB-SYS2-004 | STK-18 |
| DMM-FR-022 | ETB-SYS2-051 | STK-18 |
| DMM-FR-023 | ETB-SYS2-051 | STK-18 |
| DMM-FR-024 | ETB-SYS2-051 | STK-18 |
| DMM-FR-025 | ETB-SYS2-051 | STK-18 |
| DMM-FR-029 | ETB-SYS2-051 | STK-18 |
| DMM-FR-030 | ETB-SYS2-051 | STK-18 |
| DMM-FR-031 | ETB-SYS2-051, ETB-SYS2-052, ETB-SYS2-004 | STK-18, STK-17 |
| DMM-FR-032 | ETB-SYS2-051 | STK-18 |
| DMM-FR-033 | ETB-SYS2-051 | STK-18 |
| DMM-FR-034 | ETB-SYS2-084, ETB-SYS2-051 | STK-18, STK-23 |
| DMM-FR-035 | ETB-SYS2-051, ETB-SYS2-004 | STK-18 |
| DMM-FR-036 | ETB-SYS2-051, ETB-SYS2-094 | STK-18 |
| DMM-FR-026 | ETB-SYS2-051 | STK-18 |
| DMM-FR-045 | ETB-SYS2-012 | STK-18, STK-16 |
| DMM-FR-046 | ETB-SYS2-012, ETB-SYS2-013 | STK-18 |
| DMM-FR-070 | ETB-SYS2-051 | STK-18 |
| DMM-FR-080 | ETB-SYS2-051 | STK-18 |
| DMM-FR-081 | ETB-SYS2-051 | STK-18 |
| DMM-NFR-001 | ETB-SYS2-090 | STK-11; ETB-SYS2-090 |
| DMM-NFR-002 | ETB-SYS2-051 | STK-18; ETB-SYS2-051 |
| DMM-NFR-003 | ETB-SYS2-093 | STK-18; ETB-SYS2-093 |
| DMM-NFR-004 | ETB-SYS2-093 | STK-18; ETB-SYS2-093 |
| PICO-FR-001 | ETB-SYS2-017 | STK-21 |
| PICO-FR-002 | ETB-SYS2-017, ETB-SYS2-036 | STK-22 |
| PICO-FR-003 | ETB-SYS2-017 | STK-21 |
| PICO-FR-004 | ETB-SYS2-017 | STK-21 |
| PICO-FR-005 | ETB-SYS2-017 | STK-21, STK-22 |
| PICO-FR-006 | ETB-SYS2-017, ETB-SYS2-036 | STK-22 |
| PICO-FR-007 | ETB-SYS2-017 | STK-21, STK-22 |
| PICO-FR-008 | ETB-SYS2-017 | STK-21 |
| PICO-FR-009 | ETB-SYS2-017 | STK-21 |
| PICO-FR-010 | ETB-SYS2-017 | STK-21 |
| PICO-FR-011 | ETB-SYS2-017 | STK-21 |
| PICO-FR-020 | ETB-SYS2-017 | STK-21 |
| PICO-FR-021 | ETB-SYS2-017, ETB-SYS2-004 | STK-21 |
| PICO-FR-022 | ETB-SYS2-017 | STK-21 |
| PICO-FR-023 | ETB-SYS2-017, ETB-SYS2-004 | STK-21 |
| PICO-FR-024 | ETB-SYS2-017 | STK-21 |
| PICO-FR-025 | ETB-SYS2-017 | STK-21 |
| PICO-FR-026 | ETB-SYS2-017, ETB-SYS2-004 | STK-21 |
| PICO-FR-027 | ETB-SYS2-017, ETB-SYS2-004 | STK-21 |
| PICO-FR-030 | ETB-SYS2-017 | STK-21 |
| PICO-FR-031 | ETB-SYS2-017 | STK-21 |
| PICO-FR-040 | ETB-SYS2-017, ETB-SYS2-015 | STK-21, STK-22 |
| PICO-FR-041 | ETB-SYS2-017, ETB-SYS2-015 | STK-22 |
| PICO-FR-042 | ETB-SYS2-017 | STK-21 |
| PICO-FR-043 | ETB-SYS2-017, ETB-SYS2-003 | STK-21 |
| PICO-FR-044 | ETB-SYS2-017 | STK-21 |
| PICO-FR-045 | ETB-SYS2-017 | STK-21 |
| PICO-FR-046 | ETB-SYS2-017 | STK-21 |
| PICO-FR-047 | ETB-SYS2-017, ETB-SYS2-094 | STK-21 |
| PICO-FR-048 | ETB-SYS2-017, ETB-SYS2-084 | STK-21, STK-23 |
| PICO-FR-049 | ETB-SYS2-017 | STK-21 |
| PICO-FR-050 | ETB-SYS2-012, ETB-SYS2-013, ETB-SYS2-017 | STK-08, STK-21 |
| PICO-FR-060 | ETB-SYS2-017 | STK-21, STK-22 |
| PICO-FR-061 | ETB-SYS2-017 | STK-21, STK-22 |
| PICO-FR-062 | ETB-SYS2-017 | STK-21 |
| PICO-FR-070 | ETB-SYS2-017, ETB-SYS2-036 | STK-21 |
| PICO-FR-071 | ETB-SYS2-017, ETB-SYS2-036 | STK-21 |
| PICO-FR-072 | ETB-SYS2-017, ETB-SYS2-036 | STK-21 |
| PICO-FR-073 | ETB-SYS2-017, ETB-SYS2-036 | STK-21, STK-22 |
| PICO-FR-074 | ETB-SYS2-017, ETB-SYS2-036 | STK-21 |
| PICO-FR-075 | ETB-SYS2-017, ETB-SYS2-036 | STK-21, STK-22 |
| PICO-FR-076 | ETB-SYS2-012, ETB-SYS2-017, ETB-SYS2-036 | STK-08, STK-21 |
| PICO-FR-080 | ETB-SYS2-017 | #202 |
| PICO-FR-081 | ETB-SYS2-017 | #202 |
| PICO-FR-082 | ETB-SYS2-017, ETB-SYS2-094 | #202 |
| PICO-FR-083 | ETB-SYS2-017 | #202 |
| PICO-FR-084 | ETB-SYS2-017 | #202 |
| PICO-FR-085 | ETB-SYS2-017 | #202 |
| PICO-FR-086 | ETB-SYS2-012, ETB-SYS2-013, ETB-SYS2-017 | #202 |
| PICO-FR-087 | ETB-SYS2-017 | #202 |
| PICO-FR-088 | ETB-SYS2-017 | #202 |
| PICO-FR-089 | ETB-SYS2-017 | #202 |
| PICO-NFR-001 | ETB-SYS2-017, ETB-SYS2-012 | STK-21; ETB-SYS2-017 |
| PICO-NFR-002 | ETB-SYS2-092 | STK-21; ETB-SYS2-092 |
| PICO-NFR-003 | ETB-SYS2-092 | STK-21; ETB-SYS2-092 |
| PICO-NFR-004 | ETB-SYS2-017 | STK-21; ETB-SYS2-017 |
| PICO-NFR-005 | ETB-SYS2-090 | STK-11; ETB-SYS2-090 |
| PICO-NFR-006 | ETB-SYS2-092 | STK-21; ETB-SYS2-092 |
| SER-FR-001 | ETB-SYS2-037 | STK-24 |
| SER-FR-002 | ETB-SYS2-037 | STK-24 |
| SER-FR-003 | ETB-SYS2-037 | STK-24 |
| SER-FR-004 | ETB-SYS2-037 | STK-24 |
| SER-FR-005 | ETB-SYS2-037 | STK-24 |
| SER-FR-006 | ETB-SYS2-037 | STK-24 |
| SER-FR-007 | ETB-SYS2-037 | STK-24 |
| SER-FR-008 | ETB-SYS2-037, ETB-SYS2-084 | STK-23, STK-24 |
| SER-FR-009 | ETB-SYS2-037 | STK-24 |
| SER-FR-013 | ETB-SYS2-037, ETB-SYS2-094 | STK-24 |
| SER-FR-010 | ETB-SYS2-012, ETB-SYS2-013, ETB-SYS2-037 | STK-08, STK-24 |
| SER-FR-011 | ETB-SYS2-011, ETB-SYS2-037 | STK-24 |
| SER-FR-012 | ETB-SYS2-037 | STK-24 |
| SER-NFR-001 | ETB-SYS2-090 | STK-11; ETB-SYS2-090 |
| PSCOPE-FR-001 | ETB-SYS2-065, ETB-SYS2-010 | STK-07 |
| PSCOPE-FR-002 | ETB-SYS2-065, ETB-SYS2-015 | STK-07 |
| PSCOPE-FR-003 | ETB-SYS2-065 | STK-02, STK-03 |
| PSCOPE-FR-004 | ETB-SYS2-065 | STK-02, STK-03 |
| PSCOPE-FR-005 | ETB-SYS2-065 | STK-04 |
| PSCOPE-FR-006 | ETB-SYS2-065 | STK-04 |
| PSCOPE-FR-007 | ETB-SYS2-065 | STK-02 |
| PSCOPE-FR-008 | ETB-SYS2-065 | STK-04 |
| PSCOPE-FR-009 | ETB-SYS2-065 | STK-04 |
| PSCOPE-FR-010 | ETB-SYS2-065 | STK-04 |
| PSCOPE-FR-011 | ETB-SYS2-065 | STK-02, STK-04 |
| PSCOPE-FR-012 | ETB-SYS2-065 | STK-02, STK-04 |
| PSCOPE-FR-013 | ETB-SYS2-065, ETB-SYS2-004 | STK-05 |
| PSCOPE-FR-014 | ETB-SYS2-065, ETB-SYS2-062, ETB-SYS2-070 | STK-05, STK-07 |
| PSCOPE-FR-015 | ETB-SYS2-065, ETB-SYS2-063 | STK-04 |
| PSCOPE-FR-016 | ETB-SYS2-065 | STK-07 |
| PSCOPE-FR-017 | ETB-SYS2-065 | STK-07 |
| PSCOPE-FR-018 | ETB-SYS2-065 | STK-07 |
| PSCOPE-FR-019 | ETB-SYS2-011, ETB-SYS2-065 | STK-08 |
| PSCOPE-FR-020 | ETB-SYS2-012, ETB-SYS2-013, ETB-SYS2-065 | STK-08 |
| PSCOPE-FR-030 | ETB-SYS2-065 | STK-04, STK-07 |
| PSCOPE-NFR-001 | ETB-SYS2-090, ETB-SYS2-065 | STK-06, STK-11; ETB-SYS2-090, ETB-SYS2-065 |
| PPK-FR-001 | ETB-SYS2-026 | STK-25 |
| PPK-FR-002 | ETB-SYS2-026, ETB-SYS2-015 | STK-25 |
| PPK-FR-003 | ETB-SYS2-026 | STK-25 |
| PPK-FR-004 | ETB-SYS2-026 | STK-25 |
| PPK-FR-005 | ETB-SYS2-026 | STK-25 |
| PPK-FR-006 | ETB-SYS2-026 | STK-25 |
| PPK-FR-007 | ETB-SYS2-026, ETB-SYS2-004 | STK-25 |
| PPK-FR-008 | ETB-SYS2-026 | STK-25 |
| PPK-FR-009 | ETB-SYS2-026, ETB-SYS2-084 | STK-23, STK-25 |
| PPK-FR-010 | ETB-SYS2-012, ETB-SYS2-013, ETB-SYS2-026 | STK-08, STK-25 |
| PPK-FR-011 | ETB-SYS2-026 | STK-25 |
| PPK-FR-012 | ETB-SYS2-011, ETB-SYS2-026 | STK-08, STK-25 |
| PPK-NFR-001 | ETB-SYS2-090 | STK-11; ETB-SYS2-090 |
| SHAKER-FR-001 | ETB-SYS2-066 | STK-26 |
| SHAKER-FR-002 | ETB-SYS2-066 | STK-26 |
| SHAKER-FR-003 | ETB-SYS2-066 | STK-26 |
| SHAKER-FR-004 | ETB-SYS2-066 | STK-26 |
| SHAKER-FR-005 | ETB-SYS2-066 | STK-26 |
| SHAKER-FR-006 | ETB-SYS2-066 | STK-26 |
| SHAKER-FR-007 | ETB-SYS2-066 | STK-26 |
| SHAKER-FR-008 | ETB-SYS2-066 | STK-26 |
| SHAKER-FR-009 | ETB-SYS2-066 | STK-26 |
| SHAKER-FR-010 | ETB-SYS2-066 | STK-26 |
| SHAKER-FR-011 | ETB-SYS2-066 | STK-26 |
| SHAKER-FR-012 | ETB-SYS2-066 | STK-26 |
| SHAKER-FR-013 | ETB-SYS2-066 | STK-26 |
| SHAKER-NFR-001 | ETB-SYS2-090 | STK-11, STK-26 |
| RUN-FR-001 | ETB-SYS2-070, ETB-SYS2-014 | STK-08 |
| RUN-FR-002 | ETB-SYS2-014, ETB-SYS2-011 | STK-08 |
| RUN-FR-003 | ETB-SYS2-014, ETB-SYS2-070 | STK-08 |
| RUN-FR-004 | ETB-SYS2-011 | STK-08 |
| RUN-FR-005 | ETB-SYS2-012 | STK-08 |
| RUN-FR-006 | ETB-SYS2-016 | STK-08 |
| RUN-FR-007 | ETB-SYS2-014 | STK-08 |
| RUN-FR-008 | ETB-SYS2-084 | STK-08, STK-19 |
| RUN-FR-010 | ETB-SYS2-070 | STK-08 |
| RUN-FR-011 | ETB-SYS2-070 | STK-08 |
| RUN-FR-012 | ETB-SYS2-078 | STK-08 |
| RUN-FR-013 | ETB-SYS2-070 | STK-08 |
| RUN-FR-014 | ETB-SYS2-070, ETB-SYS2-094 | STK-08 |
| RUN-FR-015 | ETB-SYS2-070 | STK-08 |
| RUN-FR-016 | ETB-SYS2-071 | STK-08, STK-16 |
| RUN-FR-017 | ETB-SYS2-070 | STK-08 |
| RUN-FR-020 | ETB-SYS2-072 | STK-08 |
| RUN-FR-021 | ETB-SYS2-072 | STK-08 |
| RUN-FR-022 | ETB-SYS2-072 | STK-08 |
| RUN-FR-023 | ETB-SYS2-072, ETB-SYS2-078 | STK-08 |
| RUN-FR-025 | ETB-SYS2-072, ETB-SYS2-050 | STK-08, STK-16 |
| RUN-FR-024 | ETB-SYS2-072 | STK-08, STK-16 |
| RUN-FR-030 | ETB-SYS2-075, ETB-SYS2-076 | STK-08 |
| RUN-FR-031 | ETB-SYS2-003, ETB-SYS2-075 | STK-08 |
| RUN-FR-032 | ETB-SYS2-075 | STK-08 |
| RUN-FR-033 | ETB-SYS2-075 | STK-08 |
| RUN-FR-034 | ETB-SYS2-070 | STK-08 |
| RUN-FR-035 | ETB-SYS2-011 | STK-08 |
| RUN-FR-036 | ETB-SYS2-070 | STK-08 |
| RUN-FR-037 | ETB-SYS2-015, ETB-SYS2-016 | STK-08, STK-16, STK-17 |
| RUN-FR-040 | ETB-SYS2-078 | STK-08 |
| RUN-FR-041 | ETB-SYS2-079, ETB-SYS2-001 | STK-08 |
| RUN-FR-042 | ETB-SYS2-078 | STK-08 |
| RUN-FR-043 | ETB-SYS2-079, ETB-SYS2-003 | STK-08 |
| RUN-FR-050 | ETB-SYS2-070, ETB-SYS2-078 | STK-08 |
| RUN-FR-051 | ETB-SYS2-079 | STK-08 |
| RUN-FR-052 | ETB-SYS2-078 | STK-08 |
| RUN-FR-053 | ETB-SYS2-001 | STK-07, STK-08 |
| RUN-FR-054 | ETB-SYS2-086, ETB-SYS2-001 | STK-08, STK-17 |
| RUN-FR-055 | ETB-SYS2-086, ETB-SYS2-001 | STK-08 |
| RUN-FR-056 | ETB-SYS2-086, ETB-SYS2-001 | STK-08, STK-17 |
| RUN-FR-057 | ETB-SYS2-086, ETB-SYS2-016, ETB-SYS2-001 | STK-08 |
| RUN-FR-058 | ETB-SYS2-071, ETB-SYS2-081 | STK-08 |
| RUN-FR-059 | ETB-SYS2-070, ETB-SYS2-075 | STK-08 |
| RUN-FR-060 | ETB-SYS2-084 | STK-19 |
| RUN-FR-061 | ETB-SYS2-085, ETB-SYS2-084 | STK-08, STK-19 |
| RUN-FR-062 | ETB-SYS2-085, ETB-SYS2-084 | STK-08, STK-19 |
| RUN-FR-063 | ETB-SYS2-085, ETB-SYS2-075, ETB-SYS2-003, ETB-SYS2-084 | STK-08, STK-19 |
| RUN-FR-064 | ETB-SYS2-085, ETB-SYS2-084 | STK-08, STK-19 |
| RUN-FR-065 | ETB-SYS2-085, ETB-SYS2-084 | STK-08, STK-19 |
| RUN-FR-066 | ETB-SYS2-085, ETB-SYS2-084, ETB-SYS2-046 | STK-23 |
| RUN-FR-067 | ETB-SYS2-072 | STK-08 |
| RUN-FR-068 | ETB-SYS2-072 | STK-08 |
| RUN-FR-069 | ETB-SYS2-071, ETB-SYS2-072 | STK-08 |
| RUN-FR-070 | ETB-SYS2-071 | STK-08 |
| RUN-FR-071 | ETB-SYS2-001, ETB-SYS2-070 | STK-08 |
| RUN-FR-072 | ETB-SYS2-001, ETB-SYS2-078 | STK-08 |
| VIEW-FR-001 | ETB-SYS2-085, ETB-SYS2-084 | STK-23 |
| VIEW-FR-002 | ETB-SYS2-085, ETB-SYS2-084 | STK-23 |
| VIEW-FR-003 | ETB-SYS2-085, ETB-SYS2-084 | STK-23 |
| VIEW-FR-004 | ETB-SYS2-085, ETB-SYS2-084, ETB-SYS2-076 | STK-23 |
| VIEW-FR-005 | ETB-SYS2-085, ETB-SYS2-084 | STK-23 |
| VIEW-FR-006 | ETB-SYS2-085, ETB-SYS2-084 | STK-23 |
| VIEW-FR-007 | ETB-SYS2-085, ETB-SYS2-084, ETB-SYS2-001 | STK-23 |
| VIEW-FR-008 | ETB-SYS2-085, ETB-SYS2-084, ETB-SYS2-001 | STK-23 |
| VIEW-FR-009 | ETB-SYS2-085, ETB-SYS2-084 | STK-23 |
| VIEW-FR-010 | ETB-SYS2-085, ETB-SYS2-084, ETB-SYS2-076 | STK-23 |
| VIEW-FR-011 | ETB-SYS2-085, ETB-SYS2-084, ETB-SYS2-022, ETB-SYS2-031 | STK-23 |
| VIEW-FR-012 | ETB-SYS2-085, ETB-SYS2-084, ETB-SYS2-076 | STK-23 |
| VIEW-FR-013 | ETB-SYS2-085, ETB-SYS2-084, ETB-SYS2-046 | STK-23 |
| VIEW-FR-014 | ETB-SYS2-085, ETB-SYS2-084, ETB-SYS2-046 | STK-23 |
| VIEW-FR-015 | ETB-SYS2-085, ETB-SYS2-084, ETB-SYS2-040 | STK-23 |
| VIEW-FR-016 | ETB-SYS2-085, ETB-SYS2-084, ETB-SYS2-064 | STK-23 |
| VIEW-FR-017 | ETB-SYS2-085, ETB-SYS2-084, ETB-SYS2-040 | STK-23 |
| VIEW-FR-018 | ETB-SYS2-085, ETB-SYS2-084, ETB-SYS2-064 | STK-23 |
| VIEW-FR-019 | ETB-SYS2-085, ETB-SYS2-084 | STK-23 |
| VIEW-FR-020 | ETB-SYS2-085, ETB-SYS2-084 | STK-23 |
| VIEW-FR-021 | ETB-SYS2-085, ETB-SYS2-084 | STK-23 |
| VIEW-FR-022 | ETB-SYS2-085, ETB-SYS2-084 | STK-23 |
| VIEW-FR-023 | ETB-SYS2-085, ETB-SYS2-084 | STK-23 |
| VIEW-FR-024 | ETB-SYS2-085, ETB-SYS2-084 | STK-23 |
| VIEW-FR-025 | ETB-SYS2-085, ETB-SYS2-084 | STK-23 |
| VIEW-FR-026 | ETB-SYS2-085, ETB-SYS2-084 | STK-23 |
| VIEW-FR-027 | ETB-SYS2-085, ETB-SYS2-084 | STK-23 |
| VIEW-FR-028 | ETB-SYS2-085, ETB-SYS2-084, ETB-SYS2-046 | STK-23 |
| VIEW-FR-029 | ETB-SYS2-085, ETB-SYS2-084, ETB-SYS2-046 | STK-23 |
| VIEW-FR-030 | ETB-SYS2-085, ETB-SYS2-084, ETB-SYS2-046 | STK-23 |
| VIEW-FR-031 | ETB-SYS2-085, ETB-SYS2-084, ETB-SYS2-046 | STK-23 |
| VIEW-FR-032 | ETB-SYS2-085, ETB-SYS2-084, ETB-SYS2-046 | STK-23 |
| VIEW-FR-033 | ETB-SYS2-085, ETB-SYS2-084, ETB-SYS2-046 | STK-23 |
| VIEW-FR-034 | ETB-SYS2-085, ETB-SYS2-084, ETB-SYS2-046 | STK-23 |
| VIEW-FR-035 | ETB-SYS2-085, ETB-SYS2-084, ETB-SYS2-046 | STK-23 |
| VIEW-FR-036 | ETB-SYS2-085, ETB-SYS2-084, ETB-SYS2-046 | STK-23 |
| VIEW-FR-037 | ETB-SYS2-085, ETB-SYS2-084, ETB-SYS2-046 | STK-23 |
| VIEW-FR-038 | ETB-SYS2-085, ETB-SYS2-084, ETB-SYS2-046 | STK-23 |
| VIEW-FR-039 | ETB-SYS2-085, ETB-SYS2-084, ETB-SYS2-046 | STK-23 |
| VIEW-FR-040 | ETB-SYS2-085, ETB-SYS2-084 | STK-23 |
| VIEW-FR-041 | ETB-SYS2-085, ETB-SYS2-084, ETB-SYS2-078 | STK-23 |
| VIEW-FR-042 | ETB-SYS2-085, ETB-SYS2-084, ETB-SYS2-078 | STK-23 |
| VIEW-FR-043 | ETB-SYS2-085, ETB-SYS2-084, ETB-SYS2-046 | STK-23 |
| VIEW-FR-044 | ETB-SYS2-085, ETB-SYS2-084, ETB-SYS2-046 | STK-23 |
| VIEW-FR-045 | ETB-SYS2-085, ETB-SYS2-084, ETB-SYS2-046 | STK-23 |
| VIEW-FR-046 | ETB-SYS2-085, ETB-SYS2-084 | STK-23 |
| VIEW-FR-047 | ETB-SYS2-085, ETB-SYS2-084, ETB-SYS2-046 | STK-23 |
| VIEW-FR-048 | ETB-SYS2-085, ETB-SYS2-084, ETB-SYS2-076 | STK-23 |

---

## 26. Software Architecture to System Architecture (SWE.2)

Each architectural element of ETB-SWE2-001 §6 and the system elements of
ETB-SYS3-001 §5 it realises (#364). The device plugins (AD-29) realise SE-PLUGINS
through CORE-ARC-003's registry and VIEW-ARC-001's panels.

| Software element | System elements |
|---|---|
| CORE-ARC-001 | SE-CORE |
| CORE-ARC-002 | SE-CORE |
| CORE-ARC-003 | SE-CORE |
| CORE-ARC-004 | SE-CORE |
| CORE-ARC-005 | SE-CORE |
| CORE-ARC-006 | SE-CORE |
| CORE-ARC-007 | SE-CORE |
| ANA-ARC-001 | SE-ANALYSIS |
| ANA-ARC-002 | SE-ANALYSIS |
| INST-ARC-001 | SE-DRIVERS |
| SCOPE-ARC-001 | SE-DRIVERS, SE-SCOPE |
| PSCOPE-ARC-001 | SE-DRIVERS, SE-PSCOPE |
| BLE-ARC-001 | SE-DRIVERS, SE-DONGLE |
| JLINK-ARC-001 | SE-DRIVERS, SE-PROBE |
| S2LP-ARC-001 | SE-DRIVERS, SE-S2LP |
| PSU-ARC-001 | SE-DRIVERS, SE-PSU |
| DMM-ARC-001 | SE-DRIVERS, SE-DMM |
| PICO-ARC-001 | SE-DRIVERS, SE-PICO2 |
| SER-ARC-001 | SE-DRIVERS, SE-SERIAL |
| PPK-ARC-001 | SE-DRIVERS, SE-PPK |
| SHAKER-ARC-001 | SE-DRIVERS, SE-SHAKER, SE-PICO2, SE-PLUGINS |
| RUN-ARC-001 | SE-RUNNER |
| VIEW-ARC-001 | SE-VIEWER, SE-PLUGINS |

---

## 27. Review & Approval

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
