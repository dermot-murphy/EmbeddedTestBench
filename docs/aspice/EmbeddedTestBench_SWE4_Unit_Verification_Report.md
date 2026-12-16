<img src="../../assets/brand/svg/logos/embeddedtestbench-logo-compact.svg" alt="Embedded Test Bench" width="240">

# Software Unit Verification Report

*Automotive SPICE® PAM v4.0 | SWE.4 Software Unit Verification*

---

## 1. Document Identification & Control

| Field | Value | Field | Value |
|---|---|---|---|
| **Document ID** | ETB-SWE4-002 | **Version** | [latest, §2](#2-revision-history) |
| **Project** | Embedded Test Bench | **Date** | [latest, §2](#2-revision-history) |
| **Status** | [by location, ETB-SUP1-001 §6.3](EmbeddedTestBench_SUP1_Quality_Assurance_Plan.md#63-document-status) | **Classification** | Internal |
| **Author** | Claude | **Reviewer** | Dermot Murphy |
| **Approver** | Dermot Murphy | **Related Process** | SWE.4 |

> **Note — Reviewer independence (ETB-DEV-002):** The Reviewer and Approver are the same person (Dermot Murphy). This is accepted under deviation record **ETB-DEV-002** (`docs/aspice/EmbeddedTestBench_DEV002_Independent_Review_Deviation.md`) on the basis that Embedded Test Bench has a single human team member.

---

## 2. Revision History

| Version | Date | Author | Description of Change |
|---|---|---|---|
| 0.1 | 2026-09-19 | Claude | Initial |
| 0.2 | 2026-09-26 | Claude | §13.4: PSU-OPEN-01 and -02 closed and PSU-OPEN-06 partly confirmed on a real supply (#61, #63). |
| 0.3 | 2026-09-30 | Claude | §15: D-42 added and closed — `RttClient` polled its backend outside its lock, so the reader thread and a caller's read could poll at once. (D-41 is used on `main` by #106.) |
| 0.4 | 2026-09-30 | Claude | Execution summary re-run after adding the `PICO-` element; test groups SWE4-UT-PICO, -PICOSIM, -PICOCLI and -PICOFWPROTO added to §5; §13A added for the Pico 2 thermometer firmware and driver (#104). |
| 0.5 | 2026-10-02 | Claude | #115: execution summary re-run; §13B added for the TTi 1604 (the serial read defect, confirmation, ranges, the frequency gate, the bench test and front-panel check); D-43 and D-44 added and closed; DMM rows added to §5 and §6.1. |
| 0.6 | 2026-10-02 | Claude | #116: execution summary re-run; SWE4-UT-PATHS added to §5; §14.3 added - every shipped specification run from outside the checkout, before and after; D-45 added and closed. |
| 0.7 | 2026-10-02 | Claude | #120: execution summary re-run; §14.3 notes that the simulated bench now defines `rtt`, so `kepler_temperature.yaml` reaches `dongle.select` like the other Kepler specifications. |
| 0.8 | 2026-10-02 | Claude | #124: execution summary re-run; SWE4-UT-BLECLI count updated; D-46 added and closed. |
| 0.9 | 2026-10-02 | Claude | #126: execution summary re-run; SWE4-UT-EVENTNAMES added to §5; D-47 added and closed. |
| 1.0 | 2026-10-03 | Claude | #127: execution summary re-run on the bench PC (Windows, without coverage); SWE4-UT-PICOFLASH added to §5; §13A.6 added for reflashing the Pico 2 with no BOOTSEL press; PICO-OPEN-05 added to §13A.5. Then, after hardware confirmation on a real Pico 2 on 2026-10-03: execution summary re-run (2 756 executed, two `touch_1200` cases added); SWE4-UT-PICOFLASH 32 → 34; §4 CON-09 paragraph, §13A.5 (PICO-OPEN-01 and -05 closed, PICO-OPEN-02 not yet tested) and §13A.6 (the three methods on hardware and the Windows 1200-baud finding) updated. |
| 1.1 | 2026-10-03 | Claude | #131: whole suite re-run on Windows (§4); SWE4-UT-PICO, -PICOSIM, -PICOCLI and -PICOFWPROTO counts updated in §5; §13A re-run for the `rd` command set - 83 firmware unit cases, built with clang 21 on Windows; two-place rounding vectors added to §13A.3; §13A.2 target build repeated for #131 on the bench PC (Arm GNU 14.2.1, 0 warnings, new size figures); §13A.4 records what was not repeated; PICO-OPEN-01 and -02 restated for `rd`, PICO-OPEN-06 added; §13A.7 records the first run on a real Pico 2 - PICO-OPEN-01 closed, -02 and -06 confirmed except a reading with the sensor attached. With #127 merged: §13A.6 revised for `flash` confirming the build by `rd` (name, version and commit SHA read from the image in place of the title and build date), SWE4-UT-PICOFLASH 34 → 35, the Pico directory re-run after the merge (140 cases), and the `rd` firmware flashed and confirmed by `flash` on the real Pico 2; the first-run section is §13A.7, after #127's §13A.6. |
| 1.2 | 2026-10-03 | Claude | #134: SWE4-UT-SELECT added to §5 (14 cases, pass). |
| 1.3 | 2026-10-03 | Claude | #135: SWE4-UT-RUNEVENTS added to §5 (21 cases, pass). |
| 1.4 | 2026-10-03 | Claude | #136: SWE4-UT-CONTROL added to §5 (33 cases, pass). |
| 1.5 | 2026-10-03 | Claude | #137: SWE4-UT-VIEWSTATE (14) and SWE4-UT-VIEWSERVER (25) added to §5, pass. The page was also exercised in a browser against a simulated run: start, live tree, pause, restart while paused, the Event log page, and a phone-width layout. |
| 1.6 | 2026-10-03 | Claude | #138: SWE4-UT-VIEWTRAFFIC (26) added to §5 and SWE4-UT-VIEWSERVER 25 → 29, pass. The Instruments page was exercised in a browser against a simulated run of five instruments. |
| 1.7 | 2026-10-03 | Claude | #139: SWE4-UT-VIEWRADIO (14) added to §5, pass. The RF and BLE pages were exercised in a browser on the same simulated log. |
| 1.8 | 2026-10-03 | Claude | #140: SWE4-UT-VIEWGRAPHS (16) added to §5, pass. The Graphs page was exercised in a browser on a simulated run with supply, thermometer, meter and dongle. |
| 1.9 | 2026-10-03 | Claude | #148: SWE4-UT-VIEWTAGS (19) added to §5, pass. The Event log page's pause, resume and filters were exercised in a browser on a log of two runs, two sensors and BLE, with records appended while paused. |
| 1.10 | 2026-10-03 | Claude | #149: SWE4-UT-VIEWSTATUS (10) added to §5, pass. The status bar was exercised in a browser during a simulated run and on a finished log. |
| 1.11 | 2026-10-03 | Claude | #141: SWE4-UT-VIEWREMOTE (22) added to §5, pass, including the viewer bound to the bench PC's LAN address and refusing a request without the token. |
| 1.12 | 2026-10-03 | Claude | #151: SWE4-UT-S2LPTABLES (19) added to §5, pass; SWE4-UT-S2LPKEPLER now 29. |
| 1.13 | 2026-10-03 | Claude | #152: SWE4-UT-VIEWKEPLER (12) added to §5, pass. Latest Data, Config and Identification were exercised in a browser on a simulated sensor's ALIVE, VERSION and twelve CONFIG frames. |
| 1.14 | 2026-10-03 | Claude | #153: SWE4-UT-VIEWSENSOR (16) added to §5, pass. The three graphs and zoom were exercised in a browser on an hour of a sensor's ALIVE frames, three copies each, with a tick reset. |
| 1.15 | 2026-10-03 | Claude | #154: SWE4-UT-VIEWTWF (15) added to §5, pass. The TWF screen was exercised in a browser on a 2048-sample polynomial-permuted waveform, three repeats, one packet lost: 50 and 120 Hz peaks, zoom. |
| 1.16 | 2026-10-03 | Claude | #155: SWE4-UT-VIEWDIAG (14) added to §5, pass. Diagnostics and Sync were exercised in a browser on ALIVE bursts with copies lost and a LORES-HIRES handshake. |
| 1.17 | 2026-10-03 | Claude | #156: SWE4-UT-VIEWREPORT (10) added to §5, pass; SWE4-UT-VIEWSENSOR 17. Notes and the report were exercised in a browser on a run combined with Kepler, ALIVE, TWF and sync frames. |
| 1.18 | 2026-10-03 | Claude | #157: SWE4-UT-VIEWSTGUI (11) added to §5, pass. Refresh was exercised in a browser during a simulated run using the S2-LP: the run read its setup between steps and passed. |
| 1.19 | 2026-10-04 | Claude | #129: §14A added - #124 (choosing a sensor by part of its name) and #126 (per-instrument event-log names) confirmed on the bench PC with sensor 5C1712, the PCA10059 dongle and a Pico 2 with no module connected; D-46 and D-47 note the confirmation. PICO-OPEN-02 stays open. |
| 1.20 | 2026-10-04 | Claude | #183: product renamed to Embedded Test Bench - document file name prefix `EmbeddedTestBench_`, identifier prefix `ETB-` (was `TB-`), product name in prose. Earlier revision rows keep the names in use when they were written. |
| 1.21 | 2026-10-05 | Claude | #204: Review & Approval table points to the merge of the pull request that last changed the document, which is the review and approval (ETB-SUP8-001 §5.7); no per-change signatures or dates. |
| 1.22 | 2026-10-05 | Claude | #177: whole suite re-run (§4); SWE4-UT-JLINK re-counted 86 → 98 and SWE4-UT-JLINKSIM 23 → 25 in §5; §9.3 added - `reset(halt=False)` on the bench before and after the fix; D-48 added and closed, and D-39 notes that D-48 replaces its model. |
| 1.23 | 2026-10-05 | Claude | #178: whole suite re-run (§4); SWE4-UT-JLINK 98 → 100 and SWE4-UT-JLINKSIM 25 → 27 in §5; §9.4 added - registers read after `reset(halt=True)` on the bench, before and after the fix, with the cause confirmed; D-49 added and closed. |
| 1.24 | 2026-10-05 | Claude | #194: the compact brand logo added above the title, the same line in every controlled document (ETB-SUP8-001 §6.3). |
| 1.25 | 2026-10-05 | Claude | #214: whole suite re-run (§4); SWE4-UT-BLESAMPLE (5) added to §5; §10.4 added - `sample_command` timed on a 15.6 ms clock under CPython 3.11, before and after the fix; D-50 added and closed. |
| 1.26 | 2026-10-05 | Claude | #180: whole suite re-run (§4); SWE4-UT-BLE re-counted 64 → 99 and SWE4-UT-BLESCRIPT 58 → 109 in §5; D-51 added and closed in the simulator, not yet confirmed on hardware. |
| 1.27 | 2026-10-06 | Claude | #180: §10.5 added - `open_link` and the `connect` step after `ECURESET HARD` on the bench PC with sensor 5C1712; 0x3E seen 6 times in 18 links and recovered each time; D-51 confirmed on hardware. |
| 1.28 | 2026-10-22 | Claude | #121: §14.4 added - the Kepler specifications' BLE, RTT and supply steps on the simulated bench, and the facts they check broken in turn. |
| 1.29 | 2026-10-23 | Claude | #244: §10.6 added - a sensor's firmware updated over BLE by the dongle on the bench, and refused by its bootloader. |
| 1.30 | 2026-10-23 | Claude | #271: §10.7 added - DFU data lost on 5C1712's SDK 15.2 bootloader, the fix that failed and the one that passed, on the bench; D-52 added. |
| 1.31 | 2026-10-23 | Claude | #275: §10.8 added - V10-F-01 on the bench with the bootloader link retry; D-53 added. |
| 1.32 | 2026-10-24 | Claude | #286: §5 regenerated from a whole-suite run on the branch with `develop` 9b7da17 merged in (3 374 passed, 95% coverage, §4): one row per ETB-SWE4-001 group, 19 of them missing before (including SWE4-UT-S2LPKEPLER); firmware CTest counts added; two test files with no group noted. |
| 1.33 | 2026-10-25 | Claude | #294: SWE4-UT-VIEWSERVER 29 → 36, pass, from a run of `viewer/test_server.py` on this branch on 2026-10-25 (36 passed). The §5 total is still the 1.32 whole-suite run's. |
| 1.34 | 2026-10-25 | Claude | #292: §5 rows for SWE4-UT-SELFCHECK (7) and SWE4-UT-FIVEINST (8), the two files no group named, with their results from the 1.32 run; the note about them removed. SWE4-UT-TRACE 27 → 30, pass, from a run of `test_traceability.py` on this branch on 2026-10-25 (30 passed); the §5 total is still the 1.32 run's. |
| 1.35 | 2026-10-25 | Claude | #293: SWE4-UT-TRANSPORT 29 → 31 and SWE4-UT-S2LPFRAME 3 → 10, pass, from runs of `core/transport/test_base.py` (31 passed) and `instruments/s2lp/test_kepler_frame.py` (10 passed) on this branch on 2026-10-25. The §5 total is still the 1.32 whole-suite run's; the whole suite passed at 0960059 on this branch (3 382). The bench run for #293 is in `docs/aspice/qualification/2026-10-25/`. |
| 1.36 | 2026-10-25 | Claude | #210: §5 row for SWE4-UT-DOCVER (27), and SWE4-UT-PUBLISH 43 → 45, pass, from runs of `test_doc_versions.py` (27 passed) and `test_publish_docs.py` (45 passed) on this branch on 2026-10-25. The §5 total is still the 1.32 whole-suite run's. |
| 1.37 | 2026-10-25 | Claude | #210, review of #301: SWE4-UT-DOCVER 27 → 61, pass, from a run of `test_doc_versions.py` on this branch on 2026-10-25 (61 passed). The §5 total is still the 1.32 whole-suite run's. |
| 1.38 | 2026-10-25 | Claude | #238: §5 row for SWE4-UT-PLUGINS (61), pass, from a run of `core/test_plugins.py` on this branch on 2026-10-25 (61 passed, Windows). The §5 total is still the 1.32 whole-suite run's. |
| 1.39 | 2026-10-26 | Claude | #242: §5 row for SWE4-UT-COMPARE (62); SWE4-UT-BLESAMPLE 5 → 21; pass, from runs of `runner/test_compare_steps.py` (62 passed) and `instruments/nordic_dongle/test_sampling.py` (21 passed) on this branch on 2026-10-26. The §5 total is still the 1.32 whole-suite run's. |
| 1.40 | 2026-10-27 | Claude | #299: SWE4-UT-S2LP 143 → 150, pass, from a run of `instruments/s2lp/test_s2lp.py` on this branch on 2026-10-27. The §5 total is still the 1.32 whole-suite run's. |
| 1.41 | 2026-10-27 | Claude | #305: SWE4-UT-DOCVER 61 → 63, pass, from a run of `test_doc_versions.py` on this branch on 2026-10-27 (63 passed). The §5 total is still the 1.32 whole-suite run's. |
| 1.42 | 2026-10-27 | Claude | #122: §14.5 added - the Kepler specifications' radio side on the simulated bench; SWE4-UT-KEPLERSIM 11 → 123, pass, from a run of `test_kepler_simulated.py` and `test_simulated_air.py` on this branch on 2026-10-27 (123 passed). The §5 total is still the 1.32 whole-suite run's. |
| 1.43 | 2026-10-28 | Claude | #314: SWE4-UT-KEPLERSIM 123 → 131, pass, from a run of `test_kepler_simulated.py` and `test_simulated_air.py` on this branch on 2026-10-28 (131 passed). The §5 total is still the 1.32 whole-suite run's. |
| 1.44 | 2026-10-28 | Claude | #243: SWE4-UT-S2LPMEASURES added, 77, pass; SWE4-UT-BLE 116 → 121 and SWE4-UT-KEPLERSIM 131 → 132 (after #314), pass, from runs of `test_frame_measures.py` (77 passed), `test_dongle.py` (121 passed) and `test_kepler_simulated.py` with `test_simulated_air.py` (132 passed) on this branch on 2026-10-28. The §5 total is still the 1.32 whole-suite run's. |
| 1.45 | 2026-10-28 | Claude | #274: SWE4-UT-BLEDFU 40 → 47 and SWE4-UT-BLESIM 30 → 35, pass, from a run of `tests/instruments/nordic_dongle` on this branch on 2026-10-28; SWE4-UT-FWUNIT 189 → 192, pass (CTest, 8 binaries, bench PC). The §5 total is still the 1.32 whole-suite run's. BLE-OPEN-05 (BENCHTOOLS-BLE-001 §5.3) closed on hardware on 2026-10-28: through bootloader V1.01.0000 and V2.00.0000 on 5C1712, dongle 1.8.0 reported an ATT MTU of 23 and 20-byte pieces, PASS (`docs/aspice/qualification/2026-10-28/274_dfu_piece_mtu/`). |
| 1.46 | 2026-10-28 | Claude | #181: SWE4-UT-DMM 34 → 43 and SWE4-UT-DMMPANEL 7 → 9, pass, from a run of `tests/instruments/tti1604` on this branch on 2026-10-28. SWE4-UT-DMMBENCH run on the real TTi 1604 (COM13, FTDI A9LQ0R81A, inputs open) on 2026-10-28: 9 passed, 5 skipped (no reference wired), 0 failed, against 6 passed and 4 failed in QS-09; evidence in `docs/aspice/qualification/2026-10-28/181_tti1604/`. The section 5 total is still the 1.32 whole-suite run's. |
| 1.47 | 2026-10-28 | Claude | #247: §5 rows for SWE4-UT-SER (37), -SERCONSOLE (49), -SERSIM (6) and -SERCLI (7), pass, from a run of `tests/instruments/serial_capture` on this branch on 2026-10-28 (99 passed, Windows). The section 5 total is still the 1.32 whole-suite run's. |
| 1.48 | 2026-10-29 | Claude | #247, review of #318: SWE4-UT-SER 37 → 54 and SWE4-UT-SERCLI 7 → 8, pass, from a run of `tests/instruments/serial_capture` on this branch on 2026-10-29 (117 passed, Windows). The section 5 total is still the 1.32 whole-suite run's. |
| 1.49 | 2026-10-29 | Claude | #247, review of #318 round 2: SWE4-UT-SER 54 → 61, pass, from a run of `tests/instruments/serial_capture` on this branch on 2026-10-29 (124 passed, Windows). The section 5 total is still the 1.32 whole-suite run's. |
| 1.50 | 2026-10-29 | Claude | #247, review of #318 round 3: SWE4-UT-SER 61 → 63 and SWE4-UT-SERCONSOLE 49 → 52, pass, from a run of `tests/instruments/serial_capture` on this branch on 2026-10-29 (129 passed, Windows). The section 5 total is still the 1.32 whole-suite run's. |
| 1.51 | 2026-10-29 | Claude | #247, review of #318 round 4: SWE4-UT-SER 63 → 68 and SWE4-UT-SERCLI 8 → 9, pass, from a run of `tests/instruments/serial_capture` on this branch on 2026-10-29 (135 passed, Windows). The section 5 total is still the 1.32 whole-suite run's. |
| 1.52 | 2026-10-29 | Claude | #247, review of #318 round 5: SWE4-UT-SER 68 → 75 and SWE4-UT-SERCLI 9 → 10, pass, from a run of `tests/instruments/serial_capture` on this branch on 2026-10-29 (143 passed, Windows). The section 5 total is still the 1.32 whole-suite run's. |
| 1.53 | 2026-10-29 | Claude | #247, review of #318 round 6: SWE4-UT-SER 75 → 78 and SWE4-UT-SERCLI 10 → 11, pass, from a run of `tests/instruments/serial_capture` on this branch on 2026-10-29 (147 passed, Windows). The section 5 total is still the 1.32 whole-suite run's. |
| 1.54 | 2026-11-12 | Claude | #328: §13A.8 added - the Pico thermometer's indicator LEDs. SWE4-UT-PICOFW 83 → 92 (`cmd_parser` 55, 0 failures, clang 21 on Windows); SWE4-UT-PICO 44 → 54, SWE4-UT-PICOSIM 36 → 45 and SWE4-UT-PICOCLI 16 → 29, pass, from a run of `tests/instruments/pico_sht30` on this branch on 2026-11-12 (172 passed, Windows); `wr` and `rd` of the LEDs confirmed on the real Pico 2, and the SHT30-D connected and reading about 23 °C. PICO-OPEN-02 noted. The section 5 total is still the 1.32 whole-suite run's. |
| 1.55 | 2026-11-08 | Claude | #202: §5 row for SWE4-UT-PICOFGEN. |
| 1.56 | 2026-11-12 | Claude | #202: merged with #328 (LEDs). §13A.9 added: protocol 2.2 and `V1.02.0000`; SWE4-UT-PICOFW 140 cases (`fgen` 48), pass, clang 21 with ASan and UBSan on Windows; `tests/instruments/pico_sht30` 242 cases, pass; the generator not yet run on hardware, with the bench wiring of 2026-11-12. The section 5 total is still the 1.32 whole-suite run's. |
| 1.57 | 2026-11-13 | Claude | #202: §13A.9: the bench of 2026-11-13 - the DAC board an Adafruit UDA1334A, rewired to GP6, GP7 and GP8, the DAC at 48 828.125 Hz, and a 1 kHz and a 2 kHz sine observed by scope on channels 1 and 2. PICO-OPEN-07 stays open, confirmed in part. |
| 1.58 | 2026-11-13 | Claude | #330: §5 row for SWE4-UT-PICOSPEC (2 cases, pass, run on its own); the rest of §5 is not re-run. |
| 1.59 | 2026-11-13 | Claude | #200: §5 rows for SWE4-UT-PSCOPE (18), -PSCOPECONST (34), -PSCOPESDK (7) and -PSCOPECLI (6), pass, from a run of `tests/instruments/picoscope3000` on this branch on 2026-11-13 (65 passed, Windows). §13C added: those results, what the bench's PicoScope 3405D MSO showed on 2026-11-13, and what it has not yet shown (PSCOPE-OPEN-01 … -05). The section 5 total is still the 1.32 whole-suite run's. |
| 1.60 | 2026-11-13 | Claude | #319: SWE4-UT-SERIAL 31 → 37, pass, from a run of `core/transport/test_serial.py` on this branch on 2026-11-13 (37 passed, Windows). The section 5 total is still the 1.32 whole-suite run's. |
| 1.61 | 2026-11-13 | Claude | #319, review of #332: SWE4-UT-SERIAL 37 → 39, pass, from a run of `core/transport/test_serial.py` on this branch on 2026-11-13 (39 passed, Windows). The section 5 total is still the 1.32 whole-suite run's. |
| 1.62 | 2026-11-13 | Claude | #313: §5 rows for SWE4-UT-S2LPKEPLER (63 → 75) and SWE4-UT-VIEWKEPLER (12 → 13), pass, from a whole-suite run on this branch on 2026-11-13 (Windows). The section 5 total is still the 1.32 whole-suite run's. |
| 1.63 | 2026-11-13 | Claude | #201: §5 row for SWE4-UT-VIEWSTEPS (26), and SWE4-UT-VIEWSERVER 36 → 42, pass, from a run of `tests/viewer` on this branch on 2026-11-13 (Windows). The Run page's step events were also exercised in a browser on a simulated run's event log. The section 5 total is still the 1.32 whole-suite run's. |
| 1.64 | 2026-11-14 | Claude | #201, review of #334: SWE4-UT-VIEWSTEPS 26 → 31 and SWE4-UT-VIEWSERVER 42 → 44, pass, from a run of `viewer/test_step_events.py` and `viewer/test_server.py` on this branch on 2026-11-14 (Windows). The section 5 total is still the 1.32 whole-suite run's. |
| 1.65 | 2026-11-13 | Claude | #71: §5 rows for SWE4-UT-JLINKSEGGER (87, pass) and SWE4-UT-JLINKIMAGE (15, pass), from a run of the whole suite on this branch on 2026-11-13 (Windows 10, Python 3.14). The rest of §5 is not regenerated. |
| 1.66 | 2026-11-14 | Claude | #71 review round 1: §5 SWE4-UT-JLINKSEGGER 87 → 107, pass, from a run of the whole suite on this branch on 2026-11-14 (Windows 10, Python 3.14). The rest of §5 is not regenerated. |
| 1.67 | 2026-11-14 | Claude | #71 review round 3: §5 SWE4-UT-JLINKSEGGER 107 → 118, pass, from a run of the whole suite on this branch on 2026-11-14 (Windows 10, Python 3.14). The rest of §5 is not regenerated. |
| 1.68 | 2026-11-14 | Claude | #71 bench check JLINK-OPEN-05: §5 SWE4-UT-JLINKSEGGER 118 → 120, pass - Commander's connect notices are not failures, the simulator connects only when a command needs it, and `identify` sends `f`; from a run of the J-Link tests on this branch on 2026-11-14 (Windows 10, Python 3.11). The rest of §5 is not regenerated. |
| 1.69 | 2026-11-14 | Claude | #71 bench check review round 1: §5 SWE4-UT-JLINKSEGGER 120 → 122, pass - `JTAGConf>` fails a run, and on Windows the RTT Logger is stopped with CTRL_BREAK (skipped elsewhere); from a run of the J-Link tests on this branch on 2026-11-14 (Windows 10, Python 3.11). The rest of §5 is not regenerated. |
| 1.70 | 2026-11-14 | Claude | #303: §5 SWE4-UT-PLUGINS 61 → 66, pass - the panel interface, the viewer with no plugin, no viewer module naming a Kepler field; SWE4-UT-VIEWSENSOR (17), -VIEWTWF (15), -VIEWDIAG (14), -VIEWKEPLER (13), -VIEWREPORT (10) and -VIEWRADIO (14) pass unchanged in count against the Kepler plugin's modules; from a whole-suite run on this branch on 2026-11-14 (Windows 10, Python 3.11; `core/transport/test_process.py` left out, it needs `cat`). The rest of §5 is not regenerated. |
| 1.71 | 2026-11-14 | Claude | #303 review round 1: §5 SWE4-UT-PLUGINS 66 → 69, pass, from a run of `core/test_plugins.py` and `viewer/` on this branch on 2026-11-14 (Windows 10, Python 3.11). The page was exercised in a browser (the app's built-in pane) on an event log of a simulated run with Kepler ALIVE and VERSION frames from two sensors and a 256-sample TWFA X capture. With `--plugin plugins/kepler`: the nine Kepler tabs between Frames and ST GUI; the sensor drop-down filtering the sensor table; Latest Data's ten frames with byte colours from `kepler.css`, Pause and Resume; Config's six groups; Identification V11.00.0000; Short Interval's axis selector (X) and three charts, Environment two and Ticks one, Zoom in, out and Reset; TWF's waveform and spectrum, axis Y with no capture saying so, TWFB falling back to TWFA, zoom and Reset; Diagnostics' three type rows, Auto and Hold, Reset clearing the sensor through `POST /api/panel`; Sync; ST GUI; Download report an attachment with Run and the eight Kepler sections. With no plugin: only Frames and ST GUI, both opening, and the report with Run alone; no console errors. The rest of §5 is not regenerated. |
| 1.72 | 2026-11-14 | Claude | #342: §5 rows for SWE4-UT-PPK (36), -PPKPROTO (22), -PPKMEAS (15) and -PPKCLI (10), pass, from a run of `tests/instruments/ppk2` on this branch on 2026-11-14 (83 passed, Windows). §13D added: those results, what the bench's PPK2 showed on 2026-11-14 with nothing wired to it, and what it has not yet shown (PPK-OPEN-01 … -03). The section 5 total is still the 1.32 whole-suite run's. |
| 1.73 | 2026-11-14 | Claude | #342 review round 1: §5 and §13D.1 counts after round 1: SWE4-UT-PPK 38, -PPKPROTO 23, -PPKCLI 13 (89 passed). |
| 1.74 | 2026-11-14 | Claude | #340: §5 SWE4-UT-PLUGINS 69 → 73, pass, from a run of `tests/` on this branch on 2026-11-14 (Windows 10, Python 3.14): no failures. |
| 1.75 | 2026-11-14 | Claude | #340 review round 1: §5 SWE4-UT-PLUGINS 73 → 74, pass, from a run of `tests/` on this branch on 2026-11-14 (Windows 10, Python 3.14): no failures. |
| 1.76 | 2026-11-14 | Claude | #195: §5 SWE4-UT-PUBLISH 45 → 48, pass, from a run of `tests/` on this branch on 2026-11-14 (Windows 10, Python 3.14): no failures. |
| 1.77 | 2026-11-14 | Claude | #335: §5 SWE4-UT-S2LPKEPLER 75 → 84, pass, from a run of `tests/` on this branch on 2026-11-14 (Windows 10, Python 3.14): no failures. |
| 1.78 | 2026-11-14 | Claude | #335 (2): §5 SWE4-UT-S2LPKEPLER 84 -> 90, pass, from a run of `tests/` on this branch on 2026-11-14 (Windows 10, Python 3.14): no failures. |
| 1.79 | 2026-11-14 | Claude | #335 (3): §5 SWE4-UT-S2LPKEPLER 90 -> 91, pass, from a run of `tests/` on this branch on 2026-11-14 (Windows 10, Python 3.14): no failures. |
| 1.80 | 2026-11-14 | Claude | #84: §5 row for SWE4-UT-S2LPKITFW (17), pass, from a local run (Windows, MinGW gcc, CTest) on 2026-11-14; the bench runs are in `qualification/2026-11-14/84_kit_firmware/`. |
| 1.81 | 2026-11-14 | Claude | #84 review round 1: §5 SWE4-UT-S2LPKITFW 17 -> 21, pass, local run 2026-11-14; host commands while receiving checked on the kit (`84_kit_firmware/r1_check/`). |
| 1.82 | 2026-11-14 | Claude | #84 (driver): §5 row for SWE4-UT-S2LPKITHOST (31), pass, from a run of `instruments/s2lp/` on this branch on 2026-11-14 (Windows 10, Python 3.14): no failures; the bench run is in `qualification/2026-11-14/84_kit_driver/`. The §5 total is still the 1.32 whole-suite run's. |
| 1.83 | 2026-11-14 | Claude | #84 review round 3: §5 SWE4-UT-S2LPKITHOST 31 -> 35, pass, from a run of `instruments/s2lp/` on this branch on 2026-11-14 (772 passed). The §5 total is still the 1.32 whole-suite run's. |
| 1.84 | 2026-11-15 | Claude | #349: §5 SWE4-UT-JLINK 118 -> 121 (`test_attach.py`) and SWE4-UT-JLINKSIM 30 -> 32, pass, from a run of `instruments/jlink/` and `runner/` on this branch on 2026-11-15. The §5 total is still the 1.32 whole-suite run's. |
| 1.85 | 2026-11-15 | Claude | #352: §5 SWE4-UT-JLINK 121 -> 126 (`test_variable_address.py`), pass, from a run of `instruments/jlink/` on this branch on 2026-11-15. The §5 total is still the 1.32 whole-suite run's. |
| 1.86 | 2026-11-15 | Claude | #352 review round 1: §5 SWE4-UT-JLINK 126 -> 130 (`test_variable_address.py` 5 -> 9), pass, from a run of `instruments/jlink/` on this branch on 2026-11-15. |
| 1.87 | 2026-11-15 | Claude | #352 review round 2: §5 SWE4-UT-JLINK 130 -> 132 (`>>=` and `<<=` cases), pass, from a run of `instruments/jlink/` on this branch on 2026-11-15. |
| 1.88 | 2026-11-17 | Claude | #371: the Status cell links to the status rule, ETB-SUP1-001 §6.3. A document's status follows from where it is in the repository (Released, Agreed, In review, In work) and is not written in by hand. Blank lines that split this table removed. |
| 1.89 | 2026-11-17 | Claude | #377: Referenced Documents cite each controlled document at the version of its last numbered revision row, kept by `scripts/doc_versions.py` (ETB-SUP8-001 §6.2). |
| 1.90 | 2026-11-17 | Claude | #369: §4.0 gives the results of the release `v0.03.0000` per Python leg and firmware job, from the CI runs on `4b71a51`, with the per-test JUnit kept in `docs/aspice/unit_results/v0.03.0000/`. §5 is regenerated from that run, and its rows sum to the run's total. §16 - PC-1, PC-2, PC-3 and PC-8 and the verdict are current; the retired ID BENCHTOOLS-TRACE-001 is replaced by ETB-RTM-001 §18; the dongle has run on hardware. §17 is marked as earlier revisions' checks. |
| 1.91 | 2026-11-17 | Claude | #369, review round 1 (PR #395): §5's total is the release run's, 4 557, and the paragraphs after it describe that run, not revision 1.32's. |
| 1.92 | 2026-11-17 | Claude | #370: SWE4-UT-INTEGRATION row; its first release result will be the next release's. |
| 1.93 | 2026-11-18 | Claude | #387: §5 row for SWE4-UT-EXPORT (18), pass, from a run of `test_export_github_records.py` on this branch on 2026-11-18 (18 passed). The §5 total is still the `v0.03.0000` release run's. |
| 1.94 | 2026-11-18 | Claude | #387, review round 1 (PR #408): SWE4-UT-EXPORT 18 → 19, pass, from a run of `test_export_github_records.py` on this branch on 2026-11-18 (19 passed). The §5 total is still the `v0.03.0000` release run's. |
| 1.95 | 2026-11-19 | Claude | #411: SWE4-UT-TIMING 29 → 30, pass, from a run of `instruments/jlink/test_timing.py` on this branch on 2026-11-19 (30 passed). The §5 total is still the `v0.03.0000` release run's. |
| 1.96 | 2026-11-19 | Claude | #411, review round 1 (PR #412): SWE4-UT-TIMING 30 → 31, pass, from a run of `instruments/jlink/test_timing.py` on this branch on 2026-11-19 (31 passed). The §5 total is still the `v0.03.0000` release run's. |
| 1.97 | 2026-12-02 | Claude | #380: §5 - the three rows changed after the release (SWE4-UT-EXPORT, -TIMING, -INTEGRATION) are marked with the pull request and run they come from, SWE4-UT-INTEGRATION 8 → 9 from a run on this branch on 2026-12-02, and the totals are given separately: the release run's 4 557 and the table's 4 587. §16 - PC-7, PC-8, PC-9, PC-10, PC-11 and PC-12 cite the sections that hold their evidence. §15 - D-52 and D-53 have their regression tests in their own cell, so each row has the table's five cells. |
| 1.98 | 2026-12-03 | Claude | #433: §5 - SWE4-UT-RELREC, 33 tests, added after the release; the table's total is 4 620. Review round 1 (PR #434): SWE4-UT-RELREC 33 → 49, the total 4 636; the intro says four rows changed after the release. |
| 1.99 | 2026-12-03 | Claude | #430, review round 1 (PR #438): §5 - SWE4-UT-BLE, -BLEPROTO and -BLESESSION gained tests after the release (#430); their rows keep the release run's counts. |
| 1.100 | 2026-12-03 | Claude | #431: §5 - SWE4-UT-INTEGRATION 9 → 25, from a run on its branch on 2026-12-03, and the table's sum 4 636 → 4 652. SWE4-UT-RUNCLI, -REPORT and -SCOPE gained tests (#431); their rows keep the release run's counts. |
| 1.101 | 2026-12-04 | Claude | #427: §5 - SWE4-UT-CONSTRAINTS gained tests after the release (#385, #427); its row keeps the release run's count. |
| 1.102 | 2026-12-04 | Claude | #445: §4.1, §7.5, §15, §16 and §17 cite the current sections (§4.1, §7.2 to §7.6), not the old §1 and §4.2 to §4.6; §17 gives 4 557 as the suite at `v0.03.0000`, not the current one. |
| 1.103 | 2026-12-04 | Claude | #447: §15 - each run of defect rows that a blank line or a paragraph had cut off its table has its own header and separator, so it renders as a table. §5 - SWE4-UT-TRACE gained tests after the release (#447); its row keeps the release run's count. |
| 1.104 | 2026-12-07 | Claude | #410: §4.0.1 gives the results of the release `v0.04.0000` from CI on `develop` at `3116450`, the release branch's base: `tests.yml` run 47395407280 (4 750 passed and 2 skipped on each Linux leg, 4 752 passed on Windows, coverage 95.33 % to 95.36 %), `lint`, `style` and `bench`, and `firmware.yml` run 47325489781 on `8a0614e`, unchanged under `firmware/` since. The `v0.03.0000` results move to §4.0.2, unchanged. §5 is regenerated from that one run (4 752); SWE4-UT-JLINK names `test_gdb_view.py`. §16 PC-1, PC-2 and PC-8 and §17 cite both releases. |
| 1.105 | 2026-12-07 | Claude | #410, review round 1 (PR #453): F18, §7.4 listed the 5 dongle CTest binaries of the first issue (131 cases), while CI runs 8. §7.4 now lists the 8 of `firmware/nordic_dongle/test/CMakeLists.txt`, adding `test_firmware_version`, `test_cmd_dfu` and `test_dfu_client`, all passed in `firmware.yml` run 47325489781 (8 of 8), with the cases counted from the `RUN_TEST` calls at `3116450` (197); PC-12 cites that run. |
| 1.106 | 2026-12-07 | Claude | #410, review round 1 (PR #453): F2/F7 - §4.0.1, the per-test record of `v0.04.0000` is kept in `docs/aspice/unit_results/v0.04.0000/`: `pytest-3.12.xml` from `tests.yml` run 47395407280 and the three firmware JUnit files from `firmware.yml` run 47325489781, each listed with its artefact's expiry date (2027-03-04 for `pytest`, 2027-01-03 for the firmware). §4.0.2 gives the expiry dates of the `v0.03.0000` artefacts (2026-12-17 and 2027-02-15) instead of "after 90 days", which was wrong for the firmware artefacts, kept for 30 days; on the owner's decision of 2026-12-07 |
| 1.107 | 2026-12-09 | Claude | #239: §5 row for SWE4-UT-JLINKBACKUP (52, pass); SWE4-UT-JLINKCLI 30 → 35 and SWE4-UT-KEPLERSIM 132 → 136, pass, from a run of the whole suite on this branch on 2026-12-09 (Windows 10, Python 3.14). The rest of §5 is not regenerated. |
| 1.108 | 2026-12-09 | Claude | #239, review round 1 (pre-push): §5 - SWE4-UT-JLINKBACKUP 52 → 68, SWE4-UT-JLINKCLI 35 → 37, SWE4-UT-JLINKSIM 32 → 33, pass, from a run of the whole suite on this branch on 2026-12-09 (Windows 10, Python 3.14). |
| 1.109 | 2026-12-09 | Claude | #239, review round 2 (pre-push): §5 - SWE4-UT-JLINKBACKUP 68 → 70, pass, from a run of the whole suite on this branch on 2026-12-09 (Windows 10, Python 3.14). |
| 1.110 | 2026-12-09 | Claude | #246: §5 rows for SWE4-UT-SHAKER (63), -SHAKERVIB (17), -SHAKERCAL (14), -SHAKERKEP (15) and -SHAKERCLI (11), pass, from a run of `tests/instruments/shaker` on the branch on 2026-12-09 (120 passed, Windows); §13E, the shaker's results, with the bench check of 2026-12-09. Revised the same day for the owner's two-mode design (the shaker holds one sensor): §5 counts 95, 40, 14 (181 passed); §13E.1 restated, §13E.2 the two-mode bench check, §13E.3 the closed loop as first run, SHAKER-OPEN-05. Review round 1 (pre-push): §5 and §13E.1 counts (SHAKER 110, SHAKERCAL 69, SHAKERCLI 17; 228 passed); §13E.2 - the uncertainty recomputed (Student's t), the calibration's new SHA-256, against 5C314E, the 48/50/52 Hz mains check; §13E.4 - OPEN-01 and -04. Owner's approval with changes (2026-12-09), with review round 2: §5 SWE4-UT-SHAKER 117, -SHAKERCAL 81, -SHAKERCLI 18 (248 shaker cases); §13E.2A, the calibration sweep of 15 frequencies, now the bench calibration, with the expected deviation between frequencies. Review round 3 (pre-push): §5 SWE4-UT-SHAKERCAL 85 (252 shaker cases); §13E.2A the 159.2 Hz shift between calibrations and the deviations with unrepeatable frequencies passed over; §13E.4 SHAKER-OPEN-06 and -07. Review round 4 (pre-push): §5 SWE4-UT-SHAKERCAL 89 (256 shaker cases); §13E.2A the deviations with an unrepeatable frequency not a bracket outside its own band. |
| 1.111 | 2026-12-09 | Claude | #239: §9.5 added - the J-Link backup and the restore from it on the bench, sensor 5C168B, both backends (JLINK-OPEN-06). |
| 1.112 | 2026-12-09 | Claude | #239, part 3: §5 row for SWE4-UT-KEPREF (23, pass); SWE4-UT-RELREC 49 → 74, pass, from runs of the two test files on this branch on 2026-12-09 (Windows 10, Python 3.14). The §5 total is still the `v0.04.0000` release run's. |
| 1.113 | 2026-12-09 | Claude | #239, review round 1 (PR #474): §5 - SWE4-UT-KEPREF 23 → 36, pass, from a run of `tests/test_kepler_reference.py` on this branch on 2026-12-09 (Windows 10, Python 3.14). |
| 1.114 | 2026-12-10 | Claude | #239, the first Kepler reference run on 5C168B: §5 - SWE4-UT-JLINK 143 → 144 (a running core halted to read or write memory) and SWE4-UT-JLINKSIM 33 → 35 (a memory read, and a write, refused while GDB knows the core runs), pass, from a run of the whole suite on this branch on 2026-12-10 (Windows 10, Python 3.14). |
| 1.115 | 2026-12-10 | Claude | #239, the owner's instruction that an ID is shown in hex: §5 - SWE4-UT-KEPREF 36 → 38 (the kept ID word reported in hex by `kepler_reference.yaml` and `qs01b_debug.yaml`), pass, from a run of `tests/test_kepler_reference.py` on this branch on 2026-12-10 (Windows 10, Python 3.14). |
| 1.116 | 2026-12-10 | Claude | #239, the owner's instruction that addresses are always shown in hex: §5 - SWE4-UT-REPORT 26 → 27 and SWE4-UT-VIEWSTGUI 11 → 12, pass, from a run of the whole suite on this branch on 2026-12-10 (Windows 10, Python 3.14). |
| 1.117 | 2026-12-10 | Claude | #239, review round 1 (PR #477): §5 - SWE4-UT-EVENTS 54 → 56 and SWE4-UT-KEPREF 38 → 40, pass, from a run of the whole suite on this branch on 2026-12-10 (Windows 10, Python 3.14). |
| 1.118 | 2026-12-10 | Claude | #239, review round 2 (PR #477): §5 - SWE4-UT-KEPREF 40 → 42, pass, from a run of `tests/test_kepler_reference.py` on this branch on 2026-12-10 (Windows 10, Python 3.14). |
| 1.119 | 2026-12-10 | Claude | #472: §5 - SWE4-UT-JLINK 144 → 147, pass, from a run of the whole suite on this branch on 2026-12-10 (Windows 10, Python 3.14). |
| 1.120 | 2026-12-10 | Claude | #471: §5 - SWE4-UT-JLINK 144 → 147 and SWE4-UT-KEPLERSIM 136 → 143, pass, from a run of the whole suite on this branch on 2026-12-10 (Windows 10, Python 3.14). |
| 1.121 | 2026-12-10 | Claude | #471, merging `develop` after #472 (#479): §5 - SWE4-UT-JLINK 147 → 150 (144, with 3 from `test_simulated_target.py` and 3 from `test_flash_time.py`), pass, from a run of `tests/instruments/jlink/` on this branch on 2026-12-10. |
| 1.122 | 2026-12-14 | Claude | #488: §4.0.1 gives the results of the release `v0.05.0000` from CI on `develop` at `d267d95`, the release branch's base: `tests.yml` run 49153803832 (5 331 passed and 2 skipped on each Linux leg, 5 333 passed on Windows, coverage 95.52 % to 95.53 %), `lint`, `style` and `bench`, and `firmware.yml` run 48359489869 on `4a9ab72`, unchanged under `firmware/` since; the per-test record is kept in `docs/aspice/unit_results/v0.05.0000/`. The `v0.04.0000` results move to §4.0.2 and the `v0.03.0000` results to §4.0.3, unchanged but for their section references. §5 is regenerated from that one run (5 333), with each row's files as ETB-SWE4-001 names them: SWE4-UT-SPEC adds `runner/test_requires.py`, SWE4-UT-BLESCRIPT gives each file's full path, and SWE4-UT-S2LPKITFW counts 3 CTest binaries. §7.4, §16 PC-1, PC-2, PC-8 and PC-12 and §17 cite the new sections. |
| next | 2026-12-13 | Claude | #421: §5 rows for SWE4-UT-CAMPAIGN (133, pass) and SWE4-UT-QUALREC (28, pass), from runs of the two test files on this branch on 2026-12-13 (Windows 10, Python 3.14). The §5 total is still the `v0.04.0000` release run's. |
| next | 2026-12-13 | Claude | #421, review round 1 (pre-push): SWE4-UT-CAMPAIGN count 133. |
| next | 2026-12-16 | Claude | #421, merging `develop` after the `v0.05.0000` release: §5 SWE4-UT-TRACE 52 from `develop`; SWE4-UT-CAMPAIGN and SWE4-UT-QUALREC are outside the `v0.05.0000` total; both files rerun on the merged branch on 2026-12-16, 133 and 28 passed (Windows 10, Python 3.14), and the two cells cite that run. |

---

## 3. Purpose & Scope

### 3.1 Purpose

This document records what the verification of ETB-SWE4-001 actually produced: the run, its coverage, the measured accuracy of every quantitative claim, the defects it found and their disposition, and the verdict against the pass criteria.

It is deliberately a separate work product from the specification. A specification and its results in one file can be edited into agreement; kept apart, a claim that stopped being true has to be changed where a reader can see it.

### 3.2 Referenced Documents

| Document ID | Title | Version |
|---|---|---|
| ETB-SYS2-001 | Embedded Test Bench System Requirements Specification | 0.22 |
| ETB-SWE1-001 | Embedded Test Bench Software Requirements Specification | 1.96 |
| ETB-SWE2-001 | Embedded Test Bench Software Architecture Description | 0.49 |
| ETB-SWE3-001 | Embedded Test Bench Software Detailed Design | 1.127 |
| ETB-RTM-001 | Embedded Test Bench Requirements Traceability Matrix | 1.118 |
| ETB-SWE4-001 | Embedded Test Bench Software Unit Verification Specification | 1.149 |

---

## 4. Execution summary

### 4.0 Release results

One subsection per release, newest first. Each keeps the results it recorded
when it was written.

#### 4.0.1 Release `v0.05.0000` (#488)

These are the results of CI on `develop` at `d267d95` (2026-12-13), the commit
the branch `release/v0.05.0000` was cut from. The release branch adds to it
only the version number and documents, so no code or test differs. They are
recorded before the release pull request merges, as for `v0.04.0000`
(ETB-MAN3-002 §6.9). The release pull request's own CI, and the CI on its
merge commit, will confirm them on the release head; those runs are not
recorded here. §5 is generated from this run.

| Metric | Python 3.8 | Python 3.9 | Python 3.12 | Python 3.14, Windows |
|---|---|---|---|---|
| Tests executed | 5 333 | 5 333 | 5 333 | 5 333 |
| Passed | **5 331** | **5 331** | **5 331** | **5 333** |
| Failed | 0 | 0 | 0 | 0 |
| Errors | 0 | 0 | 0 | 0 |
| Skipped | 2 | 2 | 2 | 0 |
| Statement coverage | 95.53 % (24 660 statements, 1 103 missed) | 95.52 % (24 660, 1 106) | 95.53 % (24 701, 1 103) | 95.53 % (24 701, 1 104) |
| Run | `tests.yml` run 49153803832, 2026-12-13 | As 3.8 | As 3.8 | As 3.8 |

The figures are the pytest summary and coverage lines of each leg's log
(`gh run view 49153803832 --log`, read on 2026-12-14). Each leg's JUnit
(artefacts `pytest-3.8`, `pytest-3.9`, `pytest-3.12` and `pytest-3.14`) gives
the same: 5 333 testcases, 0 failures, 0 errors, and 2, 2, 2 and 0 skipped.
Every leg reached the required 90 % coverage.

The two skips on the Linux legs are the same two Windows-only tests as at
`v0.04.0000` (§4.0.2). Each Linux leg's JUnit names them, with pytest's
reason; they are also the only two `s` marks in each Linux leg's progress
output, 309th and 1 154th:

- `test_plugins.py::TestRoundTwoOfReview::test_a_folder_named_in_another_case_is_the_same_plugin` ("case-insensitive paths are Windows'");
- `test_segger.py::TestRtt::test_on_windows_the_logger_is_stopped_with_ctrl_break` ("Windows only").

Both passed on the Windows leg, which skipped nothing.

The other CI checks on `d267d95`, all successful:

| Check | Run | Result |
|---|---|---|
| `lint` (`pylint`) | 49153804005 | `pylint: 0 finding(s)` |
| `style` (`Embedded C standard`) | 49153803908 | CStyleCheck v2.0.0, four uses: 0 errors, 0 warnings, 0 info in each (files checked: dongle sources 23, PICO2 Test Board 23, S2-LP kit 22, dongle unit tests 15). Cppcheck MISRA C:2012: exit code 0 for each of `nordic_dongle`, `pico2_test_board` and `s2lp_kit` |
| `bench` (`Simulated bench`) | 49153803941 | 9 passed, 0 failed, 0 errored, 0 skipped across 2 specifications (`specs/sensor_bringup.yaml` 7, `specs/sensor_commands.yaml` 2), simulated |

The firmware unit tests did not run on `d267d95`: `firmware.yml` runs only
when `firmware/**` or the workflow itself changes (ETB-SWE4-001 §4.8). Its last
run on `develop` is run 48359489869 on `4a9ab72` (2026-12-09), and nothing
under `firmware/` or in `.github/workflows/firmware.yml` changed between
`4a9ab72` and `d267d95` (`git log 4a9ab72..d267d95 -- firmware
.github/workflows/firmware.yml`: no commits). Its results therefore stand for
`d267d95`:

| Firmware | CTest binaries | Result |
|---|---|---|
| Dongle (`firmware/nordic_dongle/test`) | 8 | All pass (8 of 8) |
| PICO2 Test Board (`firmware/pico2_test_board/test`), ASan and UBSan | 4 | All pass (4 of 4) |
| S2-LP kit (`firmware/s2lp_kit/test`) | 3 | All pass (3 of 3); `test_tx` was added by #463 |

The three firmware build jobs of the same run also succeeded.

**Per-test record (SWE.4.BP4).** The JUnit XML of the Python 3.12 leg and of
the three firmware jobs is kept in `docs/aspice/unit_results/v0.05.0000/`, the
same set as for `v0.04.0000` (§4.0.2). Each file is the CI artefact as
downloaded, unchanged:

| File | CI artefact | Run | Testcases | Result | Artefact expires |
|---|---|---|---|---|---|
| `pytest-3.12.xml` | `pytest-3.12` (`pytest.xml`) | `tests.yml` 49153803832 on `d267d95` | 5 333 | 5 331 passed, 2 skipped, 0 failed, 0 errors | 2027-03-13 |
| `firmware-nordic_dongle.xml` | `firmware-unit-test-results` (`results.xml`) | `firmware.yml` 48359489869 on `4a9ab72` | 8 | 8 passed | 2027-01-08 |
| `firmware-pico2_test_board.xml` | `pico-unit-test-results` (`results.xml`) | As above | 4 | 4 passed | 2027-01-08 |
| `firmware-s2lp_kit.xml` | `s2lp-kit-unit-test-results` (`results.xml`) | As above | 3 | 3 passed | 2027-01-08 |

The expiry dates are those the GitHub API gives for each artefact (read
2026-12-14). The JUnit of the Python 3.8, 3.9 and 3.14 (Windows) legs is not
kept, as for the earlier releases; their totals are in the table above, and
their artefacts expire on 2027-03-13. The per-group counts of §5 are the
testcases of `pytest-3.12.xml`, each counted against the file that holds it;
they sum to 5 333, each leg's count, and the JUnit of the other three legs
gives the same count for every group.

**Not run.** SWE4-UT-DMMBENCH (`tests/bench/tti1604`) needs a physical
TTi 1604 and is outside the default run (ETB-SWE4-001 §4.1), as at
`v0.04.0000`.

#### 4.0.2 Release `v0.04.0000` (#410)

These are the results of CI on `develop` at `3116450` (2026-12-04), the commit
the branch `release/v0.04.0000` was cut from. The release branch adds to it
only the version number and documents, so no code or test differs. They are
recorded before the release pull request merges, as ETB-MAN3-002 §6.9 asks.
The release pull request's own CI, and the CI on its merge commit, will confirm
them on the release head; those runs are not recorded here. §5 was generated
from this run until `v0.05.0000` (§4.0.1).

| Metric | Python 3.8 | Python 3.9 | Python 3.12 | Python 3.14, Windows |
|---|---|---|---|---|
| Tests executed | 4 752 | 4 752 | 4 752 | 4 752 |
| Passed | **4 750** | **4 750** | **4 750** | **4 752** |
| Failed | 0 | 0 | 0 | 0 |
| Errors | 0 | 0 | 0 | 0 |
| Skipped | 2 | 2 | 2 | 0 |
| Statement coverage | 95.33 % (22 381 statements, 1 046 missed) | 95.34 % (22 381, 1 044) | 95.36 % (22 423, 1 040) | 95.36 % (22 423, 1 041) |
| Run | `tests.yml` run 47395407280, 2026-12-04 | As 3.8 | As 3.8 | As 3.8 |

The figures are the pytest summary and coverage lines of each leg's log
(`gh run view 47395407280 --log`, read on 2026-12-07). Every leg reached the
required 90 % coverage.

The two skips on the Linux legs are the same two Windows-only tests as at
`v0.03.0000` (§4.0.3). The log does not name them, because pytest runs with
`-q` and without `-rs`. They were identified from the position of the two `s`
marks in each Linux leg's progress output, 296th and 1 060th, against the
collection order of the suite at `3116450` (`pytest --collect-only`, 4 752
tests):

- `test_plugins.py::TestRoundTwoOfReview::test_a_folder_named_in_another_case_is_the_same_plugin`;
- `test_segger.py::TestRtt::test_on_windows_the_logger_is_stopped_with_ctrl_break`.

Both passed on the Windows leg, which skipped nothing.

The other CI checks on `3116450`, all successful:

| Check | Run | Result |
|---|---|---|
| `lint` (`pylint`) | 47395406774 | `pylint: 0 finding(s)` |
| `style` (`Embedded C standard`) | 47395407307 | CStyleCheck v2.0.0, four uses: 0 errors, 0 warnings, 0 info in each (files checked: dongle sources 23, PICO2 Test Board 23, S2-LP kit 19, dongle unit tests 15). Cppcheck MISRA C:2012: exit code 0 for each of `nordic_dongle`, `pico2_test_board` and `s2lp_kit` |
| `bench` (`Simulated bench`) | 47395406922 | 9 passed, 0 failed, 0 errored, 0 skipped across 2 specifications (`specs/sensor_bringup.yaml` 7, `specs/sensor_commands.yaml` 2), simulated |

The firmware unit tests did not run on `3116450`: `firmware.yml` runs only
when `firmware/**` or the workflow itself changes (ETB-SWE4-001 §4.8). Its last
run on `develop` is run 47325489781 on `8a0614e` (2026-12-04), and nothing
under `firmware/` or in `.github/workflows/firmware.yml` changed between
`8a0614e` and `3116450` (`git log 8a0614e..3116450 -- firmware
.github/workflows/firmware.yml`: no commits). Its results therefore stand for
`3116450`:

| Firmware | CTest binaries | Result |
|---|---|---|
| Dongle (`firmware/nordic_dongle/test`) | 8 | All pass (8 of 8) |
| PICO2 Test Board (`firmware/pico2_test_board/test`), ASan and UBSan | 4 | All pass (4 of 4) |
| S2-LP kit (`firmware/s2lp_kit/test`) | 2 | All pass (2 of 2) |

The three firmware build jobs of the same run also succeeded.

**Per-test record (SWE.4.BP4).** The JUnit XML of the Python 3.12 leg and of
the three firmware jobs is kept in `docs/aspice/unit_results/v0.04.0000/`, the
same set as for `v0.03.0000` (§4.0.3). It was added in review round 1 of the
release pull request #453 (finding F7), on the owner's decision of 2026-12-07;
when this subsection was first written it was not kept. Each file is the CI
artefact as downloaded, unchanged:

| File | CI artefact | Run | Testcases | Result | Artefact expires |
|---|---|---|---|---|---|
| `pytest-3.12.xml` | `pytest-3.12` (`pytest.xml`) | `tests.yml` 47395407280 on `3116450` | 4 752 | 4 750 passed, 2 skipped, 0 failed, 0 errors | 2027-03-04 |
| `firmware-nordic_dongle.xml` | `firmware-unit-test-results` (`results.xml`) | `firmware.yml` 47325489781 on `8a0614e` | 8 | 8 passed | 2027-01-03 |
| `firmware-pico2_test_board.xml` | `pico-unit-test-results` (`results.xml`) | As above | 4 | 4 passed | 2027-01-03 |
| `firmware-s2lp_kit.xml` | `s2lp-kit-unit-test-results` (`results.xml`) | As above | 2 | 2 passed | 2027-01-03 |

The expiry dates are those the GitHub API gives for each artefact (read
2026-12-07). `firmware.yml` keeps its unit-test results for 30 days
(`retention-days: 30`); the `pytest` artefacts are kept for the repository's
default of 90 days. The JUnit of the Python 3.8, 3.9 and 3.14 (Windows) legs
is not kept, as for `v0.03.0000`; their totals are in the table above, and
their artefacts expire on 2027-03-04. The per-group counts of §5 were taken
from the collection of the suite at `3116450`, whose total, 4 752, equals each
leg's count and the number of testcases in `pytest-3.12.xml`.

**Not run.** SWE4-UT-DMMBENCH (`tests/bench/tti1604`) needs a physical
TTi 1604 and is outside the default run (ETB-SWE4-001 §4.1), as at
`v0.03.0000`.

#### 4.0.3 Release `v0.03.0000` (#369)

The results for the released baseline. These come from the CI runs on the
release's merge commit `4b71a51`, the commit the tag `v0.03.0000` points at.
§5 was generated from them until `v0.04.0000` (§4.0.2).

| Metric | Python 3.8 | Python 3.9 | Python 3.12 |
|---|---|---|---|
| Tests executed | 4 557 | 4 557 | 4 557 |
| Passed | **4 555** | **4 555** | **4 555** |
| Failed | 0 | 0 | 0 |
| Errors | 0 | 0 | 0 |
| Skipped | 2 | 2 | 2 |
| Statement coverage | 95.25 % (22 272 statements, 1 058 missed) | 95.28 % (22 265, 1 051) | 95.31 % (22 308, 1 046) |
| Run | `tests.yml` run 44057132180, 2026-11-17 | As 3.8 | As 3.8 |

The two skips are platform skips, as designed. Both tests run only on
Windows, and CI runs on Linux:

- `test_plugins.py::TestRoundTwoOfReview::test_a_folder_named_in_another_case_is_the_same_plugin` ("case-insensitive paths are Windows'");
- `test_segger.py::TestRtt::test_on_windows_the_logger_is_stopped_with_ctrl_break` ("Windows only").

The firmware unit tests, from `firmware.yml` run 44057131868 on the same
commit:

| Firmware | CTest binaries | Result |
|---|---|---|
| Dongle (`firmware/nordic_dongle/test`) | 8 | All pass |
| PICO2 Test Board (`firmware/pico2_test_board/test`), ASan and UBSan | 4 | All pass |
| S2-LP kit (`firmware/s2lp_kit/test`) | 2 | All pass |

**Per-test record (SWE.4.BP4).** The JUnit XML of the Python 3.12 leg and of
the three firmware jobs is kept in `docs/aspice/unit_results/v0.03.0000/`.
Each test's result for the release can therefore be read without the CI
artefacts, which GitHub deletes when they expire: the three firmware
unit-test artefacts of run 44057131868 on 2026-12-17 (30 days), and the
`pytest` artefacts of run 44057132180 on 2027-02-15 (90 days), as the GitHub
API gives them (read 2026-12-07). The Python 3.8 and 3.9 legs' artefacts give
the same totals; they were not kept.

**Not run in the release run.** SWE4-UT-DMMBENCH (`tests/bench/tti1604`) needs a
physical TTi 1604 and is outside the default run (ETB-SWE4-001 §4.1). Its
last run is the 2026-10-04 one (ETB-SYS5-002 QS-09).

### 4.1 Earlier runs

Revision 1.32's run (#286), which §5 was generated from until #369:

| Metric | Result |
|---|---|
| Tests executed | **3 374** |
| Passed | **3 374** |
| Failed | 0 |
| Errors | 0 |
| Skipped | 0 |
| Statement coverage | **95%** (17 517 statements, 840 missed) |
| Execution time | 246.9 s, with coverage instrumentation |
| Runtime | CPython 3.14.7, Windows 10 (10.0.19045) |
| Framework | pytest 9.1.1, pytest-cov 7.1.0 |
| Code | the #286 branch with `develop` 9b7da17 merged in (after #287 and #252) |

Command:

```
python -m pytest -p no:cacheprovider --cov=benchtools --cov-report=term --junitxml=<file>
```

Every optional extra (`matplotlib`, `pyvisa`, `pyyaml`, `pyserial`) was
installed, so nothing skipped. In revision 1.0, six tests in
`core/transport/test_visa.py` skipped because `pyvisa` was not installed on the
bench PC; they skip without it, as designed.

The suite was also run with all extras blocked - `matplotlib`, `pyvisa`,
`pyyaml` and `pyserial` - to confirm the claim that the package works
without them: **2 444 passed, 51 skipped, 2 failed. The two failures are on `develop` already and are not this change's: `test_events.py::TestWhatFeedsIt::test_the_runner_reports_each_test_s_result` and `test_serial.py::TestHandshakeLines::test_requested_states_are_applied_after_opening` both need pyserial and do not skip without it** (revision 0.5). They were blocked by a
`sitecustomize` that raises `ModuleNotFoundError` for those four names, which
is closer to a machine that never had them than uninstalling is. (The totals
differ from the revision 0.5 full run because the runner command-line module is skipped as a whole
rather than test by test — the shipped specifications are YAML, so without
`pyyaml` there is nothing in that module to run. Its JSON equivalents are covered
in `test_spec.py`.) The whole J-Link driver runs in that configuration, which is
the evidence for JLINK-NFR-001.

No J-Link probe, target board, GDB, GDB Server, BLE dongle, BLE sensor or TTi
1604 multimeter was present for this run, and no test needs one (PC-8): the probe is substituted at
the GDB/MI boundary, the RTT and SWO sockets by a loopback server, the dongle at
its line protocol, and the serial port by pyserial's own `loop://` handler.

Revision 1.0 re-ran the whole suite with #127's `flash` command on the bench
PC: **3 189 executed, 3 183 passed, 0 failed, 6 skipped**, in 228.6 s without
coverage (`python -m pytest -q -x`); revision 0.9 had measured 95% coverage
(13 695 statements, 679 missed).
Revision 1.32 re-ran the whole suite to regenerate §5 (#286); the table at
the top of this section is that run.
Revision 1.21 re-ran the whole suite with #177's change to `reset` on the same
bench PC: **3 132 tests, 3 126 passed, 0 failed, 0 errors, 6 skipped**, in
212.4 s, CPython 3.11.1 on Windows 10, pytest 9.0.3
(`python -m pytest -q -p no:cacheprovider`, JUnit XML for the counts). The six
skips are `test_visa.py`, as above; coverage was not measured.
A repeat of the run after the documents were updated failed one test,
`test_sampling.py::test_readings_are_spaced_by_the_interval` (0.391 s measured
against at least 0.4 s): a host-timing check in the BLE dongle driver, which
this change does not touch. Run alone it failed once in three runs; it is
intermittent on this PC and is not this change's.
Revision 1.22 re-ran the whole suite with #178's register-cache flush, on the
same bench PC and Python: **3 136 tests, 3 130 passed, 0 failed, 0 errors, 6
skipped**, in 209.8 s.
Two later runs, after the documents were updated, each failed only
`test_readings_are_spaced_by_the_interval` (0.391 s again). The same test failed
2 of 6 runs on an unmodified export of `origin/develop` on this PC, so it is
intermittent there and not this change's: 0.391 s is 25 ticks of the
15.625 ms clock `time.monotonic()` uses here (`GetTickCount64`), one tick short
of 0.4 s.
Revision 1.1 re-ran the whole suite with #131's `rd` command set on the same
Windows bench PC, before #127 was merged into it: **2 753 tests, 2 747 passed,
0 failed, 0 errors, 6 skipped**, in 189.6 s, CPython 3.14.7 on Windows 10,
pytest 9.1.1 (`python -m pytest`, JUnit XML for the counts). The six skips are
`test_visa.py`, because `pyvisa` is not installed on that machine, and
`pytest-cov` is not installed there either, so coverage was not measured. After
the merge of #127, only the Pico directory and the traceability check were
re-run (§5, §13A.6); the whole suite has not been re-run on the merged code.
Revision 0.9 re-ran the whole suite with #126's per-instrument event-log names
(CPython 3.11.15 on Linux, with coverage: 2 721 executed, 2 720 passed, 1
skipped). Its change to the Embedded Test Bench monitor's Events
page was also driven headless (Xvfb, Python 3.12 with Tk): declared names get a
check box and colour of their own, and a lower-case log reads the same.
Revision 0.8 re-ran it with #124's change to choosing a sensor on the BLE
command line, merged with #120.
Revision 0.7 re-ran it with #120's `rtt` entry on the simulated bench.
Revision 0.6 re-ran the whole suite with #116's input-path resolution. The run with every optional extra blocked was not
repeated for 0.6: the change adds no import of an optional package, and
`test_input_paths.py` skips its one YAML-dependent test when `pyyaml` is absent.
Revision 0.5 re-ran the whole suite with #115's changes to the TTi 1604 driver
and the core transport. Revision 0.4 re-ran the whole suite on the merge of `develop` - including
D-42's regression test (#107) - with the `PICO-` element (#104). The per-group table in §5 has
not been regenerated for the groups `develop` added since revision 0.1, so its
rows did not sum to the total: the total was the collected count. Revision
1.32 regenerated the table from one run (§5).

**The Pico 2 thermometer firmware has run on a real Pico 2, but not yet with
a sensor attached** (CON-09). Its 83 host unit tests pass and it agrees with its
driver (§13A). On 2026-10-03 the host's `flash` command reflashed it on Windows
by all three routes into the bootloader (PICO-OPEN-05, §13A.6). The #131
firmware, with the `rd` command set, was cross-compiled on the bench PC and
flashed to the same Pico 2 the same day, and `flash` confirmed its name,
version and commit SHA by `rd`; every reply that does not need the SHT30-D
module was confirmed there (§13A.7). A real temperature value waits for the
module (PICO-OPEN-02).

**The dongle firmware is built but not executed** (CON-07): no dongle is
available. It is verified against the driver it must agree with, against the
hygiene rules of §7.3, by its own unit tests (§7.4), and by a real
cross-compile, link and DFU package against nRF5 SDK 17.1.0 in CI (§7.6).
Behaviour on silicon remains BLE-OPEN-02 to -04.

## 5. Results by test group

Regenerated for the release `v0.05.0000` (#488) from one run: CI on `develop`
at `d267d95`, the release branch's base (§4.0.1). Each pytest row's count is
the number of testcases from its files in
`docs/aspice/unit_results/v0.05.0000/pytest-3.12.xml`, the JUnit of the Python
3.12 leg of `tests.yml` run 49153803832; the rows sum to 5 333, the count of
every leg, and each leg's JUnit gives every row the same count. Its result is
that run's: 0 failed and 0 errors on every leg, and on the Windows leg all
5 333 passed. The firmware rows come from `firmware.yml` run 48359489869, which
stands for `d267d95` (§4.0.1). There is one row for each test group in
ETB-SWE4-001, in that document's order, and each row names the files that
ETB-SWE4-001 names: SWE4-UT-SPEC adds `runner/test_requires.py`, which was
missing from this row, and SWE4-UT-BLESCRIPT gives each file's full path. A
firmware row counts CTest binaries, not Unity cases. The rows marked as changed
after `v0.04.0000` (#239, #246) now give this run's count, and the marks are
removed.

The tables for `v0.04.0000` (#410) and `v0.03.0000` (#369), generated from
those releases' runs (§4.0.2, §4.0.3), are in this document's history and in
`docs/aspice/unit_results/`. Revision 1.32 (#286) first generated this table
from a branch run; earlier revisions added rows by hand.
`tests/test_traceability.py` fails when a group in ETB-SWE4-001 has no row
here.

| Test group | File | Tests | Result |
|---|---|---|---|
| SWE4-UT-DMMBENCH | `bench/tti1604/test_bench.py` | 0 | Not run: needs a real TTi 1604 named by `BENCHTOOLS_TTI1604`; `tests/bench` is outside the default run |
| SWE4-UT-LAYERING | `test_layering.py` | 164 | Pass |
| SWE4-UT-CONSTRAINTS | `test_constraints.py` | 17 | Pass |
| SWE4-UT-LINT | `test_lint_script.py` | 5 | Pass |
| SWE4-UT-PUBLISH | `test_publish_docs.py` | 48 | Pass |
| SWE4-UT-PLUGINS | `core/test_plugins.py` | 74 | Pass, 1 skipped (on the Linux legs, Windows only; passed on the Windows leg) |
| SWE4-UT-DOCVER | `test_doc_versions.py` | 70 | Pass |
| SWE4-UT-RELREC | `test_release_records.py` | 74 | Pass |
| SWE4-UT-EXPORT | `test_export_github_records.py` | 19 | Pass |
| SWE4-UT-KEPREF | `test_kepler_reference.py` | 42 | Pass |
| SWE4-UT-CAMPAIGN | `test_campaign.py` | 133 | Pass (#421: run of `tests/test_campaign.py` on the branch, 2026-12-16, 133 passed, Windows; not in the `v0.05.0000` total) |
| SWE4-UT-QUALREC | `test_qualification_records.py` | 28 | Pass (#421: run of `tests/test_qualification_records.py` on the branch, 2026-12-16, 28 passed, Windows; not in the `v0.05.0000` total) |
| SWE4-UT-TRACE | `test_traceability.py` | 52 | Pass |
| SWE4-UT-SCPI | `core/test_scpi.py` | 28 | Pass |
| SWE4-UT-INSTRUMENT | `core/test_instrument.py` | 20 | Pass |
| SWE4-UT-PROCESS | `core/transport/test_process.py` | 20 | Pass |
| SWE4-UT-SIMBASE | `core/test_simulator.py` | 22 | Pass |
| SWE4-UT-VALIDATE | `core/test_validation.py` | 23 | Pass |
| SWE4-UT-TRANSPORT | `core/transport/test_base.py` | 31 | Pass |
| SWE4-UT-VXI11 | `core/transport/test_vxi11.py` | 22 | Pass |
| SWE4-UT-SOCKET | `core/transport/test_socket.py` | 12 | Pass |
| SWE4-UT-VISA | `core/transport/test_visa.py` | 6 | Pass |
| SWE4-UT-FACTORY | `core/transport/test_factory.py` | 23 | Pass |
| SWE4-UT-WAVEFORM | `analysis/test_waveform.py` | 34 | Pass |
| SWE4-UT-MEASURE | `analysis/test_measure.py` | 35 | Pass |
| SWE4-UT-PLOT | `analysis/test_plotting.py` | 15 | Pass |
| SWE4-UT-SAMPLES | `analysis/test_samples.py` | 9 | Pass |
| SWE4-UT-SCOPE | `instruments/tek3014b/test_scope.py` | 89 | Pass |
| SWE4-UT-ENV | `instruments/tek3014b/test_simulator.py` | 19 | Pass |
| SWE4-UT-CLI | `instruments/tek3014b/test_cli.py` | 20 | Pass |
| SWE4-UT-GDBMI | `instruments/jlink/test_gdbmi.py` | 38 | Pass |
| SWE4-UT-GDBSESSION | `instruments/jlink/test_session.py` | 22 | Pass |
| SWE4-UT-JLINK | `instruments/jlink/test_probe.py`, `instruments/jlink/test_attach.py`, `instruments/jlink/test_gdb_view.py`, `instruments/jlink/test_variable_address.py`, `instruments/jlink/test_simulated_target.py`, `instruments/jlink/test_flash_time.py` | 150 | Pass |
| SWE4-UT-RTT | `instruments/jlink/test_rtt.py` | 22 | Pass |
| SWE4-UT-SWO | `instruments/jlink/test_swo.py` | 20 | Pass |
| SWE4-UT-TIMING | `instruments/jlink/test_timing.py` | 31 | Pass |
| SWE4-UT-JLINKSERVER | `instruments/jlink/test_server.py` | 45 | Pass |
| SWE4-UT-JLINKSOCKETS | `instruments/jlink/test_sockets.py` | 16 | Pass |
| SWE4-UT-JLINKSIM | `instruments/jlink/test_simulator.py` | 35 | Pass |
| SWE4-UT-JLINKCLI | `instruments/jlink/test_cli.py` | 37 | Pass |
| SWE4-UT-JLINKRTTONLY | `instruments/jlink/test_rtt_only.py` | 6 | Pass |
| SWE4-UT-JLINKSEGGER | `instruments/jlink/test_segger.py` | 122 | Pass, 1 skipped (on the Linux legs, Windows only; passed on the Windows leg) |
| SWE4-UT-JLINKIMAGE | `instruments/jlink/test_image.py` | 15 | Pass |
| SWE4-UT-JLINKBACKUP | `instruments/jlink/test_backup.py` | 70 | Pass |
| SWE4-UT-SERIAL | `core/transport/test_serial.py` | 39 | Pass |
| SWE4-UT-BLE | `instruments/nordic_dongle/test_dongle.py` | 128 | Pass |
| SWE4-UT-BLESAMPLE | `instruments/nordic_dongle/test_sampling.py` | 21 | Pass |
| SWE4-UT-BLEPROTO | `instruments/nordic_dongle/test_protocol.py` | 67 | Pass |
| SWE4-UT-FWUNIT | `firmware/nordic_dongle/test/*.c` | 8 | Pass (8 of 8 CTest binaries, `firmware.yml` run 48359489869 on `4a9ab72`, which stands for `d267d95` (§4.0.1); not in the pytest total) |
| SWE4-UT-BLEFW | `instruments/nordic_dongle/test_firmware_protocol.py` | 22 | Pass |
| SWE4-UT-BLESESSION | `instruments/nordic_dongle/test_session.py` | 25 | Pass |
| SWE4-UT-BLEPROFILE | `instruments/nordic_dongle/test_profile.py` | 30 | Pass |
| SWE4-UT-BLESCRIPT | `instruments/nordic_dongle/test_script.py`, `instruments/nordic_dongle/test_script_links.py`, `instruments/nordic_dongle/test_script_timeouts.py` | 147 | Pass |
| SWE4-UT-BLELATENCY | `instruments/nordic_dongle/test_latency.py` | 24 | Pass |
| SWE4-UT-BLESIM | `instruments/nordic_dongle/test_simulator.py` | 37 | Pass |
| SWE4-UT-BLECLI | `instruments/nordic_dongle/test_cli.py` | 50 | Pass |
| SWE4-UT-BLEFIRMWARE | `instruments/nordic_dongle/test_firmware.py` | 50 | Pass |
| SWE4-UT-LIMITS | `runner/test_limits.py` | 45 | Pass |
| SWE4-UT-COMPARE | `runner/test_compare_steps.py` | 62 | Pass |
| SWE4-UT-RESOLVE | `runner/test_resolve.py` | 27 | Pass |
| SWE4-UT-INTEGRATION | `runner/test_integration_cases.py` | 27 | Pass |
| SWE4-UT-BRINGUP | `runner/test_sensor_bringup.py` | 18 | Pass |
| SWE4-UT-KEPLERSIM | `runner/test_kepler_simulated.py`, `instruments/s2lp/test_simulated_air.py` | 143 | Pass |
| SWE4-UT-SELFCHECK | `runner/test_bench_self_check.py` | 7 | Pass |
| SWE4-UT-FIVEINST | `runner/test_sensor_power_signal_and_link.py` | 8 | Pass |
| SWE4-UT-BLEDFU | `instruments/nordic_dongle/test_dfu.py` | 47 | Pass |
| SWE4-UT-EVENTS | `core/test_events.py` | 67 | Pass |
| SWE4-UT-TESTBENCH | `tools/test_test_bench.py` | 32 | Pass |
| SWE4-UT-EVENTNAMES | `runner/test_event_names.py` | 25 | Pass |
| SWE4-UT-COREFW | `core/test_firmware.py` | 13 | Pass |
| SWE4-UT-SPEC | `runner/test_spec.py`, `runner/test_requires.py` | 109 | Pass |
| SWE4-UT-PARAMS | `runner/test_parameters.py` | 7 | Pass |
| SWE4-UT-SELECT | `runner/test_selection.py` | 14 | Pass |
| SWE4-UT-RUNEVENTS | `runner/test_run_events.py` | 21 | Pass |
| SWE4-UT-CONTROL | `runner/test_control.py` | 33 | Pass |
| SWE4-UT-VIEWSTATE | `viewer/test_state.py` | 14 | Pass |
| SWE4-UT-VIEWSERVER | `viewer/test_server.py` | 44 | Pass |
| SWE4-UT-VIEWTRAFFIC | `viewer/test_traffic.py` | 26 | Pass |
| SWE4-UT-VIEWRADIO | `viewer/test_radio.py`, `viewer/radio_log.py` | 14 | Pass |
| SWE4-UT-VIEWGRAPHS | `viewer/test_graphs.py` | 16 | Pass |
| SWE4-UT-VIEWTAGS | `viewer/test_tags.py` | 19 | Pass |
| SWE4-UT-VIEWSTEPS | `viewer/test_step_events.py` | 31 | Pass |
| SWE4-UT-VIEWSTATUS | `viewer/test_status.py` | 10 | Pass |
| SWE4-UT-VIEWREMOTE | `viewer/test_remote.py` | 22 | Pass |
| SWE4-UT-VIEWKEPLER | `viewer/test_kepler_view.py` | 13 | Pass |
| SWE4-UT-VIEWSENSOR | `viewer/test_sensor_series.py` | 17 | Pass |
| SWE4-UT-VIEWTWF | `viewer/test_twf.py` | 15 | Pass |
| SWE4-UT-VIEWDIAG | `viewer/test_diagnostics.py` | 14 | Pass |
| SWE4-UT-VIEWREPORT | `viewer/test_report.py` | 10 | Pass |
| SWE4-UT-VIEWSTGUI | `viewer/test_st_gui.py` | 12 | Pass |
| SWE4-UT-S2LP | `instruments/s2lp/test_s2lp.py` | 150 | Pass |
| SWE4-UT-S2LPREG | `instruments/s2lp/test_registers.py` | 34 | Pass |
| SWE4-UT-S2LPCONFIG | `instruments/s2lp/test_configuration.py` | 64 | Pass |
| SWE4-UT-S2LPPROTO | `instruments/s2lp/test_protocol.py` | 42 | Pass |
| SWE4-UT-S2LPSESSION | `instruments/s2lp/test_session.py` | 33 | Pass |
| SWE4-UT-S2LPSIM | `instruments/s2lp/test_simulator.py` | 48 | Pass |
| SWE4-UT-S2LPKEPLER | `instruments/s2lp/test_kepler.py` | 91 | Pass |
| SWE4-UT-S2LPTABLES | `instruments/s2lp/test_kepler_tables.py` | 19 | Pass |
| SWE4-UT-S2LPPREAMBLE | `instruments/s2lp/test_preamble.py` | 17 | Pass |
| SWE4-UT-S2LPSAMPLES | `instruments/s2lp/test_kepler_samples.py` | 7 | Pass |
| SWE4-UT-S2LPMEASURES | `instruments/s2lp/test_frame_measures.py` | 77 | Pass |
| SWE4-UT-S2LPFRAME | `instruments/s2lp/test_kepler_frame.py` | 10 | Pass |
| SWE4-UT-S2LPEEPROM | `instruments/s2lp/test_eeprom.py` | 13 | Pass |
| SWE4-UT-S2LPCLI | `instruments/s2lp/test_cli.py` | 46 | Pass |
| SWE4-UT-PSU | `instruments/gpd3303d/test_psu.py` | 107 | Pass |
| SWE4-UT-PSUSIM | `instruments/gpd3303d/test_simulator.py` | 40 | Pass |
| SWE4-UT-PSUCLI | `instruments/gpd3303d/test_cli.py` | 23 | Pass |
| SWE4-UT-PSUPANEL | `instruments/gpd3303d/test_front_panel_check.py` | 4 | Pass |
| SWE4-UT-DMMPROTO | `instruments/tti1604/test_protocol.py` | 56 | Pass |
| SWE4-UT-DMM | `instruments/tti1604/test_dmm.py` | 43 | Pass |
| SWE4-UT-DMMSIM | `instruments/tti1604/test_simulator.py` | 28 | Pass |
| SWE4-UT-DMMPANEL | `instruments/tti1604/test_front_panel_check.py` | 9 | Pass |
| SWE4-UT-DMMCLI | `instruments/tti1604/test_cli.py` | 8 | Pass |
| SWE4-UT-PICO | `instruments/pico2_test_board/test_thermometer.py` | 58 | Pass |
| SWE4-UT-PICOSIM | `instruments/pico2_test_board/test_simulator.py` | 45 | Pass |
| SWE4-UT-PICOCLI | `instruments/pico2_test_board/test_cli.py` | 33 | Pass |
| SWE4-UT-PICOFLASH | `instruments/pico2_test_board/test_flash.py` | 35 | Pass |
| SWE4-UT-PICOFWPROTO | `instruments/pico2_test_board/test_firmware_protocol.py` | 9 | Pass |
| SWE4-UT-PICOFGEN | `instruments/pico2_test_board/test_freq_generator.py` | 66 | Pass |
| SWE4-UT-PICOSPEC | `instruments/pico2_test_board/test_spec.py` | 2 | Pass |
| SWE4-UT-SER | `instruments/serial_capture/test_capture.py` | 78 | Pass |
| SWE4-UT-SERCONSOLE | `instruments/serial_capture/test_console.py` | 52 | Pass |
| SWE4-UT-SERSIM | `instruments/serial_capture/test_simulator.py` | 6 | Pass |
| SWE4-UT-SERCLI | `instruments/serial_capture/test_cli.py` | 11 | Pass |
| SWE4-UT-PSCOPE | `instruments/picoscope3000/test_scope.py` | 18 | Pass |
| SWE4-UT-PSCOPECONST | `instruments/picoscope3000/test_constants.py` | 34 | Pass |
| SWE4-UT-PSCOPESDK | `instruments/picoscope3000/test_sdk.py` | 7 | Pass |
| SWE4-UT-PSCOPECLI | `instruments/picoscope3000/test_cli.py` | 6 | Pass |
| SWE4-UT-PPK | `instruments/ppk2/test_ppk2.py` | 38 | Pass |
| SWE4-UT-PPKPROTO | `instruments/ppk2/test_protocol.py` | 23 | Pass |
| SWE4-UT-PPKMEAS | `instruments/ppk2/test_measurement.py` | 15 | Pass |
| SWE4-UT-PPKCLI | `instruments/ppk2/test_cli.py` | 15 | Pass |
| SWE4-UT-SHAKER | `instruments/shaker/test_shaker.py` | 117 | Pass |
| SWE4-UT-SHAKERVIB | `instruments/shaker/test_vibration.py` | 17 | Pass |
| SWE4-UT-SHAKERCAL | `instruments/shaker/test_calibration.py` | 89 | Pass |
| SWE4-UT-SHAKERKEP | `instruments/shaker/test_kepler_reference.py` | 15 | Pass |
| SWE4-UT-SHAKERCLI | `instruments/shaker/test_cli.py` | 18 | Pass |
| SWE4-UT-PICOFW | `firmware/pico2_test_board/test/*.c` | 4 | Pass (4 of 4 CTest binaries, `firmware.yml` run 48359489869 on `4a9ab72`, which stands for `d267d95` (§4.0.1); not in the pytest total) |
| SWE4-UT-S2LPKITFW | `firmware/s2lp_kit/test/*.c` | 3 | Pass (3 of 3 CTest binaries, `firmware.yml` run 48359489869 on `4a9ab72`, which stands for `d267d95` (§4.0.1); not in the pytest total) |
| SWE4-UT-S2LPKITHOST | `instruments/s2lp/test_kit_firmware.py` | 69 | Pass |
| SWE4-UT-BENCH | `runner/test_bench.py`, `runner/test_shipped_benches.py` | 81 | Pass |
| SWE4-UT-ENGINE | `runner/test_runner.py` | 33 | Pass |
| SWE4-UT-REPORT | `runner/test_report.py` | 27 | Pass |
| SWE4-UT-RUNCLI | `runner/test_cli.py` | 26 | Pass |
| SWE4-UT-PATHS | `core/test_paths.py`, `runner/test_input_paths.py` | 77 | Pass |
| **Total (pytest), CI at `d267d95` for `v0.05.0000`** | | **5 333** (5 331 passed and 2 skipped on each Linux leg; 5 333 passed on the Windows leg) | **Pass** |

Every row is from the one run of §4.0.1, so the pytest rows sum to that run's
5 333. At `v0.04.0000` the suite had 4 752 tests (§4.0.2); 581 were added
between the two releases. A row changed after this release is marked with the
pull request and run it comes from, until the next release regenerates the
table. `SWE4-UT-DMMBENCH` needs the real meter and is not part of the default
run.

## 6. Coverage detail

| Element | Module | Statements | Missed | Coverage |
|---|---|---|---|---|
| S2LP | `instruments/s2lp/registers.py` | 95 | 0 | 100% |
| S2LP | `instruments/s2lp/configuration.py` | 130 | 4 | 97% |
| S2LP | `instruments/s2lp/constants.py` | 57 | 1 | 98% |
| S2LP | `instruments/s2lp/protocol.py` | 97 | 4 | 96% |
| S2LP | `instruments/s2lp/s2lp.py` | 386 | 15 | 96% |
| S2LP | `instruments/s2lp/cli.py` | 171 | 9 | 95% |
| S2LP | `instruments/s2lp/session.py` | 123 | 9 | 93% |
| S2LP | `instruments/s2lp/simulator.py` | 231 | 26 | 89% |
| S2LP | `instruments/s2lp/packets.py` | 123 | 19 | 85% |
| PSU | `instruments/gpd3303d/constants.py` | 25 | 0 | 100% |
| PSU | `instruments/gpd3303d/psu.py` | 253 | 5 | 98% |
| PSU | `instruments/gpd3303d/simulator.py` | 140 | 7 | 95% |
| PSU | `instruments/gpd3303d/cli.py` | 113 | 6 | 95% |
| CORE | `core/enums.py` | 20 | 0 | 100% |
| CORE | `core/firmware.py` | 80 | 3 | 96% |
| CORE | `core/errors.py` | 20 | 0 | 100% |
| CORE | `core/transport/constants.py` | 8 | 0 | 100% |
| CORE | `core/validation.py` | 33 | 0 | 100% |
| CORE | `core/instrument.py` | 82 | 2 | 98% |
| CORE | `core/simulator.py` | 96 | 5 | 95% |
| CORE | `core/transport/base.py` | 139 | 7 | 95% |
| CORE | `core/transport/factory.py` | 107 | 5 | 95% |
| CORE | `core/transport/mock.py` | 60 | 4 | 93% |
| CORE | `core/transport/serial_port.py` | 87 | 6 | 93% |
| CORE | `core/scpi.py` | 127 | 11 | 91% |
| CORE | `core/transport/process.py` | 131 | 14 | 89% |
| CORE | `core/transport/socket_raw.py` | 77 | 9 | 88% |
| CORE | `core/transport/vxi11.py` | 318 | 37 | 88% |
| CORE | `core/transport/visa_backend.py` | 75 | 17 | 77% |
| ANA | `analysis/waveform.py` | 164 | 4 | 98% |
| ANA | `analysis/measure.py` | 235 | 10 | 96% |
| ANA | `analysis/plotting.py` | 70 | 3 | 96% |
| INST | `instruments/generic.py` | 7 | 0 | 100% |
| SCOPE | `instruments/tek3014b/constants.py` | 121 | 0 | 100% |
| SCOPE | `instruments/tek3014b/scope.py` | 326 | 17 | 95% |
| SCOPE | `instruments/tek3014b/cli.py` | 213 | 14 | 93% |
| SCOPE | `instruments/tek3014b/simulator.py` | 442 | 35 | 92% |
| JLINK | `instruments/jlink/gdbmi.py` | 215 | 3 | 99% |
| JLINK | `instruments/jlink/constants.py` | 65 | 1 | 98% |
| JLINK | `instruments/jlink/server.py` | 121 | 4 | 97% |
| JLINK | `instruments/jlink/rtt.py` | 233 | 9 | 96% |
| JLINK | `instruments/jlink/swo.py` | 214 | 9 | 96% |
| JLINK | `instruments/jlink/timing.py` | 81 | 3 | 96% |
| JLINK | `instruments/jlink/cli.py` | 191 | 18 | 91% |
| JLINK | `instruments/jlink/probe.py` | 640 | 61 | 90% |
| JLINK | `instruments/jlink/session.py` | 159 | 16 | 90% |
| JLINK | `instruments/jlink/simulator.py` | 473 | 46 | 90% |
| BLE | `instruments/nordic_dongle/profile.py` | 152 | 3 | 98% |
| BLE | `instruments/nordic_dongle/cli.py` | 147 | 4 | 97% |
| BLE | `instruments/nordic_dongle/latency.py` | 93 | 3 | 97% |
| BLE | `instruments/nordic_dongle/script.py` | 243 | 4 | 98% |
| BLE | `instruments/nordic_dongle/protocol.py` | 95 | 3 | 97% |
| BLE | `instruments/nordic_dongle/constants.py` | 72 | 3 | 96% |
| BLE | `instruments/nordic_dongle/dongle.py` | 285 | 13 | 95% |
| BLE | `instruments/nordic_dongle/session.py` | 165 | 9 | 95% |
| BLE | `instruments/nordic_dongle/simulator.py` | 276 | 17 | 94% |
| RUN | `runner/limits.py` | 98 | 1 | 99% |
| RUN | `runner/results.py` | 106 | 0 | 100% |
| RUN | `runner/bench.py` | 134 | 2 | 99% |
| RUN | `runner/report.py` | 138 | 1 | 99% |
| RUN | `runner/spec.py` | 188 | 7 | 96% |
| RUN | `runner/cli.py` | 94 | 3 | 97% |
| RUN | `runner/runner.py` | 139 | 5 | 96% |
| RUN | `runner/resolve.py` | 92 | 0 | 100% |
| — | `cli.py` | 42 | 0 | 100% |
| — | `__main__.py` | 4 | 4 | 0% |
| **TOTAL** | | **7 604** | **444** | **94%** |

The `__init__.py` files are omitted for brevity; `__main__.py` is discussed below.

### 6.1 Justification for uncovered code

| Module | Uncovered code | Justification |
|---|---|---|
| `__main__.py` | The `python -m` entry guard | Four statements executed only by the interpreter's `-m` machinery. The CLI it delegates to is covered, and `python -m benchtools` is exercised manually. |
| `transport/visa_backend.py` | Error branches inside PyVISA interop | Reaching them means making a third-party library fail in specific ways; the code is a thin translation of its exceptions. |
| `transport/vxi11.py` | Some VXI-11 error-code mappings, the UDP portmapper success path, `remote`/`local` edge cases | Error paths on a protocol whose happy path and principal failure paths are covered. Exercising all 15 error codes would need a deliberately malicious server. |
| `transport/socket_raw.py`, `mock.py` | Defensive guards after `_require_open` | Unreachable unless an invariant is already broken. |
| `instruments/tek3014b/*` | Convenience getters and diagnostic fallbacks | Thin delegations, and an exception handler that exists only to stop a diagnostic message from itself raising. |
| `instruments/tek3014b/simulator.py` | Command handlers the driver does not currently emit | The simulator implements more of the instrument than the driver uses, deliberately, so driver extensions do not require simulator changes first. |
| `core/transport/process.py` | Reader-thread races and pipe-closed guards | Reached only when a pipe closes between a `select`-free read and its completion. Marked `pragma: no cover` where genuinely unreachable in-process. |
| `instruments/jlink/probe.py` | Best-effort cleanup paths, and `monitor` fallbacks for GDB versions that answer differently | Each is an `except BenchToolsError` around a tidy-up step whose failure must not replace the real error. Provoking them means making the simulator fail in a way real GDB does not. |
| `instruments/jlink/session.py`, `rtt.py`, `swo.py` | Socket and transport error branches | The happy path and the principal failures (unreachable port, dead GDB, timeout) are covered against a loopback server; the remainder are `OSError` translations. |
| `instruments/jlink/simulator.py` | MI commands the driver does not currently issue | Same rationale as the oscilloscope simulator: it models more of GDB than the driver uses, so extending the driver does not begin with extending the simulator. |
| `instruments/jlink/cli.py`, `nordic_dongle/cli.py` | Argument-error branches of sub-commands whose happy path is covered | Thin `argparse` plumbing; each is one `return 2`. |
| `instruments/tti1604/cli.py` | `--json` file output, `--reject-held` and the connect-error branch (89%; unchanged by #115) | Thin `argparse` plumbing whose happy path is covered; the decoding it reports is covered in full by SWE4-UT-DMMPROTO. |
| `core/transport/serial_port.py` | Buffer-reset and `in_waiting` fallbacks for URL handlers that do not implement them | Reached only with a pyserial URL handler that lacks the call; the guards exist so an exotic handler degrades instead of raising. |
| `instruments/nordic_dongle/session.py`, `dongle.py` | Transport-error branches and best-effort cleanup | The principal failures (timeout, refusal, protocol mismatch) are covered; the remainder translate a dead link. |

Coverage meets PC-2 (≥ 90%) at package level and at every module level except the
four justified above.

## 7. Work-product and architectural verification results

### 7.1 Traceability consistency

| Check | Result |
|---|---|
| All 195 requirements declared in SWE.1 appear in the traceability matrix | Pass |
| The matrix contains no requirement SWE.1 does not define | Pass |
| Every requirement cited in a docstring is defined in SWE.1 | Pass |
| Every design unit cited in a docstring is a section of SWE.3 | Pass |
| Every architectural element cited in a docstring is defined in SWE.2 | Pass |
| Every test group cited in a test is declared in SWE.4-001 | Pass |
| Every source and test module carries a `Traces to` line | Pass |
| Every architectural decision in SWE.2 is traced in the matrix | Pass |

PC-6 is met. These checks found two live inconsistencies when first run — a test
module citing an undeclared group, and a fixture citing a group that had been
renamed — both fixed. That is the point: they are the failure mode that review
does not catch.

### 7.2 Architectural verification

| Check | Result |
|---|---|
| Every module's imports respect the layering (parametrised over all 58 sources) | Pass |
| `benchtools.core` references no instrument, checked over code identifiers | Pass |
| `benchtools.core` imports in a fresh interpreter with no other element loaded | Pass |
| `benchtools.analysis` imports without instruments or the runner | Pass |
| No module imports a third-party package at module level (CORE-NFR-001, JLINK-NFR-001) | Pass |
| Source discovery guard (the suite cannot pass on an empty file list) | Pass |

### 7.3 Firmware verification without a compiler

The dongle firmware cannot be built here, so it is verified against the two
things that do not need a toolchain: the artefact it shares with the driver, and
the rules it is written to.

| Check | Result |
|---|---|
| Every command in `PROTO_COMMAND_TABLE` is known to the driver | Pass (12 commands) |
| The driver invents no command the firmware would reject | Pass |
| Argument bounds agree, command by command | Pass |
| Every documented command has a handler attached in `cmd_parser.c` | Pass |
| Event names agree | Pass (7 events) |
| Error codes agree, symbol by symbol | Pass (11 codes) |
| `PROTO_MAX_*` limits agree with `DongleLimits` | Pass (4 limits) |
| Protocol version and model agree | Pass |
| Every firmware source carries a `Traces to` line | Pass (12 files) |
| No `malloc`/`calloc`/`realloc`/`free` anywhere in the firmware | Pass (BLE-NFR-001) |
| House indentation (tabs) throughout the firmware | Pass |

PC-10 is met.

### 7.4 Firmware unit tests

The firmware now has unit tests of its own: Unity, built by CMake, run by CTest,
with fake SDK headers at the SDK boundary so the firmware's sources compile
unchanged and the logic under test is the logic that runs on the dongle.

The table gives the suite as CI runs it at the release: the 8 CTest binaries of
`firmware/nordic_dongle/test/CMakeLists.txt`, all passed in `firmware.yml` run
47325489781 on `8a0614e`, which stands for `3116450` (§4.0.2). The cases are
the `RUN_TEST` calls in each test file at `3116450`. The first issue of this
report had five binaries and 131 cases.

| Binary | Cases | Result |
|---|---|---|
| `test_cmd_parser` | 63 | Pass |
| `test_ble_scanner` | 34 | Pass |
| `test_nus_client` | 30 | Pass |
| `test_cdc_acm` | 26 | Pass |
| `test_dfu_client` | 19 | Pass |
| `test_timestamp` | 14 | Pass |
| `test_cmd_dfu` | 8 | Pass |
| `test_firmware_version` | 3 | Pass |
| **Total** | **197** | **Pass (8 of 8)** |

```
cmake -S firmware/nordic_dongle/test -B build/firmware-tests
cmake --build build/firmware-tests
ctest --test-dir build/firmware-tests --output-on-failure
```

`test_cmd_parser` is the one to note. The host driver is tested against a
*simulated* dongle; this is the only place the **real firmware's** replies are
checked, so the two halves of the protocol are now verified against each other
from both sides rather than one side being assumed.

The suite found two defects immediately (D-27, D-28), both of the kind that
compile cleanly and behave wrongly.

### 7.5 Firmware compilation against real SDK headers

Since the first issue of this report, the firmware has been **compiled**, in the
`canembed/canembed-arm` container image, which carries `arm-none-eabi-gcc`
10.2.1, SEGGER Embedded Studio 4.16 and nRF5 SDK 15.2.0.

The firmware targets SDK 17.1.0, which is not in the image and cannot be
downloaded here (Nordic's hosts are blocked by the network policy), so this is a
**cross-version** check. It is run by
`firmware/nordic_dongle/scripts/compile_check.sh`.

| Unit | Result |
|---|---|
| `timestamp.c` | Compiles, 0 warnings |
| `cdc_acm.c` | Compiles, 0 warnings |
| `ble_scanner.c` | Compiles, 0 warnings |
| `cmd_parser.c` | Compiles, 0 warnings |
| `nus_client.c` | Compiles apart from two SDK 17 members (`ble_nus_c_init_t.error_handler`, `.p_gatt_queue`) |
| `main.c` | Compiles apart from `ble_db_discovery_init_t`, which SDK 15.2 does not have |

Compiled with `-Wall -Wextra -std=c99 -O2` for Cortex-M4 hard-float. The four
excluded lines are the SDK 17 GATT-queue plumbing, which SDK 15.2 has no
equivalent for; they are listed by the script rather than skipped silently, and
a second pass compiles copies of those two files with exactly those lines
removed - both then compile with 0 warnings.

**What this establishes:** syntax, types, every SDK API this firmware calls that
exists in both versions, and the `sdk_config.h` keys the SDK's own headers
static-assert on. **What it does not:** that the firmware links, fits in flash,
or runs. That is §7.6, which is where BLE-OPEN-01 is discharged.

It found seven defects (D-20 to D-26), one of which was a concurrency error that
no amount of reading had caught.

PC-12 is met: every firmware unit test passes, and the firmware still compiles
for the target after the fixes they prompted.

### 7.6 First build against nRF5 SDK 17.1.0, linked and packaged

The `firmware` workflow builds against the real SDK: it downloads nRF5 SDK
17.1.0, cross-compiles with `arm-none-eabi-gcc` 10.3-2021.10, links, reports the
size, and packages the hex as a DFU zip. It runs on every push touching
`firmware/**`.

Run 12 on commit `f66a248` is the first green one. Both jobs pass and all five
artefacts are produced - `.hex`, `.out`, `.map`, `nordic_dongle_dfu.zip` and
`firmware_manifest.json`.

The link map, from the build's own `size` output:

| | Bytes | Region | Used |
|---|---|---|---|
| Flash (`text` + `data`) | 51 652 | 0x27000 … 0x100000 less the bootloader, 0xd9000 = 888 832 | 5.8% |
| Static RAM (`data` + `bss`) | 12 636 | 0x3d518 = 251 160 above the SoftDevice's requirement | 5.0% |

`text` 49 800, `data` 1 852, `bss` 10 784. The 8 KiB stack and 2 KiB heap are
set by the build (`__STACK_SIZE`, `__HEAP_SIZE`); the `.map` in the artefact is
the authority on where they sit relative to those figures. Either way the image
is nowhere near the region, which was the open question.

**BLE-OPEN-01 is discharged.** The firmware builds, links and fits, and the
GATT-queue lines that SDK 15.2 could not compile do compile against SDK 17.1.0.
What remains is on-silicon behaviour, which is BLE-OPEN-02 to -04 and CON-07 -
none of which can be reached without a dongle.

Getting there took eleven red runs, and what they found is worth recording,
because none of it was reachable by reading:

- The build could not have linked on any machine (D-37). The Makefile named a
  source that does not exist in nrfx 2.x and omitted three that do; a missing
  source was a warning, not an error.
- `sdk_config.h` was missing seven keys (D-38). Each fails inside an unrelated
  SDK file, because SDK modules expand their own configuration macros into
  static assertions and, in one case, into a ternary in C code - so a key is
  required even when the feature it configures is switched off.
- The GATT queue was sized for 20-byte writes against a protocol that sends up
  to 96 (D-36), which would have refused every long command on the part.

One tooling fault is not a product defect but is recorded here because it will
catch anyone following the flashing instructions: an unpinned
`pip install nrfutil` on a current Python does not refuse to install - it
resolves backwards to a Python 2 era release, which dies in `pkg generate` on
`dict.iteritems`. The workflow now pins `nrfutil==6.1.7` and a 3.10 interpreter,
and `docs/ble/BLE_Dongle_Notes.md` §3.2 says why.

PC-5 and PC-9 are met. This is the check that keeps the shared core shareable as
the instruments named in CON-03 are added — and it has already paid: adding the
J-Link driver, which needs a process transport in the core and a non-SCPI
instrument base, moved code *into* the core without any instrument knowledge
leaking in with it.

The third-party import check is new in this revision. CORE-NFR-001 had until now
been verified by inspection and by the extras-blocked run; neither would catch a
module-level `import yaml` added to a module no test imports in that
configuration. It is now parsed for, over every module.

## 8. Quantitative verification of timing accuracy

PC-4 requires injected skews to be recovered to better than one tenth of a sample
interval.

### 8.1 Against synthesised waveforms

Stimulus: 1 MHz, 3.3 V, 2 ns rise time, 100 ps sample interval.

| Injected skew | Recovered | Error | Tolerance asserted |
|---|---|---|---|
| 0 ns (reference) | 0 ns | — | — |
| 12 ns | 12 ns | < 2 ps | 2 ps |
| 25 ns | 25 ns | < 2 ps | 2 ps |
| 5 ns | 5 ns | < 2 ps | 2 ps |
| **Spread (25 ns)** | **25 ns** | **< 2 ps** | 2 ps |

Sub-sample resolution is verified separately: a deliberate 0.35-sample (35 ps)
offset is recovered to within 0.5 ps, i.e. 0.005 of a sample interval.

### 8.2 Through the full driver, against the simulated instrument

Stimulus: four channels at 1 MHz / 3.3 V with skews 0, 12, 25 and 5 ns;
200 ns/div, 10 000 points, giving a 200 ps sample interval.

| Quantity | Result |
|---|---|
| Spread recovered | 25 ns, within 20 ps of injected (0.1 sample interval) |
| Agreement with the instrument's own `DELay` measurement | within 20 ps on all three channel pairs |
| Earliest / latest channel identified | CH1 / CH3, correct |
| End-to-end per-channel skews | 0.000, 12.011, 25.000, 5.011 ns against injected 0, 12, 25, 5 — worst residual 11 ps, i.e. 0.055 of a sample interval |

PC-4 is met.

### 8.3 Period measurement

| Quantity | Result |
|---|---|
| Injected period | 1.000000 µs |
| Host-side mean over 4 periods | 1.000000 µs (relative error < 1 × 10⁻⁶) |
| Peak-to-peak jitter on an ideal signal | < 1 fs (numerical noise only) |
| Instrument-side period | 1.000000 µs |
| Agreement between the two | within 0.1% |

## 9. Debug probe verification results

### 9.1 Timing between two lines of code

The simulated firmware places `sensor.c:40` and `sensor.c:75` exactly 64 000 core
cycles apart, which at the simulated 64 MHz core is exactly 1.000 ms. Five
repetitions of each method, through the driver:

| Method | Measured | Cycles | Resolution | Halts target | Trustworthy | Spread |
|---|---|---|---|---|---|---|
| CYCLE_COUNTER | 1000.000 µs | 64 000 | 0.0156 µs | Yes | Yes | 0 µs |
| TARGET_TIMER | 1000.000 µs | 64 000 | 0.0156 µs | Yes | Yes | 0 µs |
| SWO_ITM | 1000.000 µs | 64 000 | 0.0156 µs | **No** | Yes | 0 µs |
| HOST_CLOCK | 96.040 µs | — | 1000 µs | Yes | **No** | 33.8 µs |

Three independent routes to the injected figure — a DWT register read, two
firmware variables, and a decoded ITM timestamp stream — agree exactly, so the
scaling from ticks to seconds is confirmed by agreement between implementations
rather than against itself.

The fourth row is the point of JLINK-FR-065. The host clock is wrong by a factor
of ten and is *reported* as untrustworthy, because the interval is a tenth of the
method's resolution. A bench test asserting on that figure would be asserting on
scheduling noise, so `is_trustworthy` is asserted in the shipped example
specification (`specs/firmware_timing.yaml`) alongside the limit itself.

`SWO_ITM` recovers the interval with `halts_target` false: the measurement does not
stop the core, which is the only method usable on firmware that must keep running.

### 9.2 Probe operations against the simulated target

| Check | Result |
|---|---|
| Flash from ELF, reporting sections written | Pass — 17 280 bytes in 3 sections |
| Verify against the binary, per section | Pass; a mismatch raises and names the section |
| Verification over an empty section list | Reported as **not** matched, not as a pass |
| Reset halting at the vector, run, halt, step | Pass |
| Breakpoint by source location, function and address | Pass |
| Temporary and conditional breakpoints | Pass, including a condition containing spaces |
| Hardware breakpoint beyond the probe's envelope | Refused, naming the limit (4) |
| Watchpoints on write, read and either | Pass |
| Halt reason reported (breakpoint, watchpoint, step, signal, unknown) | Pass |
| Memory read and write, 8/16/32-bit and arbitrary length | Pass; a transfer longer than the probe's limit is split into several reads (tested with the limit lowered to 16 bytes, so the splitting is observable) |
| Variables by name — integer, string, address, size | Pass; memory and variable views agree |
| Call stack | Pass — 3 frames with function, file and line |
| RTT read, write, command/response, pattern match | Pass, without halting the core |
| RTT logging | Pass; written and flushed per line |
| RTT over a real TCP socket, arriving in fragments | Pass — lines reassembled |
| SWO over a real TCP socket | Pass — events decoded, `collect` honours its timeout |
| GDB Server: already-listening port reused, remote never spawned | Pass |
| GDB Server that exits during start-up | Reported with the server's own output |

### 9.3 Reset without halting, on the bench (#177)

Run on 2026-10-05 on the bench PC: J-Link OB-SAM3U128-V2-NordicSem (S/N
682395790), J-Link software V9.42, Arm GNU 14.2 GDB, sensor 5C1712 (nRF52840)
running a V11.00.0000-95 debug build. A script connected `JLinkProbe`, started
RTT, called `reset(halt=False)`, read DHCSR (`0xE000EDF0`) and the DWT PC sample
register (`0xE000101C`, which reads `0xFFFFFFFF` while the core is halted),
counted RTT lines for 20 s, and closed with `leave_halted` set, so that the
driver's own `monitor go` on close could not hide a halted core. J-Link Commander
then read DHCSR and the PC sample register; its connection does not halt the core.

| Code | DHCSR after `reset(halt=False)` | PC sample | RTT in 20 s | After close |
|---|---|---|---|---|
| Before the fix | `0x00030003` (halted), three reads | `0xFFFFFFFF` | 26 lines, all delivered together 7.3 s after the reset and ending at `Waking 2`, then nothing for the remaining 13 s | Halted (`0x00030003`, PC sample `0xFFFFFFFF`) |
| After the fix | Not readable through GDB: "Cannot execute this command while the target is running" | - | 87 lines: boot, `Waking 1` to `Waking 11`, `Ticks since reset` 1 then 2, battery and RMS readings | Running (`0x00050001`) |

`nrfjprog --memrd` was not used to check whether the core ran: on this bench it
halted a running core and left it halted.

### 9.4 Registers after a reset, on the bench (#178)

Same bench and set-up as §9.3, 2026-10-05. A script connected `JLinkProbe`, read
the PC, called `reset(halt=True)`, read the vector table at address 0
(initial SP `0x20000400`, reset vector `0x00000A81`, so the handler is at
`0x00000A80`), then read `program_counter()` and `registers()` and stepped one
instruction. The diagnostic run also asked the GDB Server for its own view
(`monitor reg pc`, `monitor reg sp`) and then sent `maintenance flush
register-cache`.

| Read after `reset(halt=True)` | Before the fix | After the fix |
|---|---|---|
| PC before the reset | `0x00025F40` | `0x00025F40` |
| GDB Server's `monitor reg pc` / `monitor reg sp` | `0x00000A80` / `0x20000400` | not asked |
| First `program_counter()` | `0x00025F40`, the pre-reset PC (and again on a second read) | `0x00000A80` |
| `registers()` pc, sp, lr, xpsr | `0x00025F40`, `0x2003FF20`, `0x0001671D`, `0x61000000` (all pre-reset) | `0x00000A80`, `0x20000400`, `0xFFFFFFFF`, `0x01000000` |
| After `maintenance flush register-cache` | `0x00000A80`, `0x20000400`, `0xFFFFFFFF`, `0x01000000` | - |
| One instruction step | `0x00000A82` | `0x00000A82` |

So the core had reset; GDB reported the registers it had read at attach until
it was told to flush them, which confirms the cause #178 proposed. After the
fix the first read is the reset handler, SP is the vector table's initial SP,
and LR and xPSR read their architectural reset values. The issue's first read
was `0x00000000` rather than a pre-reset PC; that run was not repeated, and
which earlier value GDB had cached there is not known. `reset(halt=False)` was
also run again with the flush in place: 84 RTT lines in 20 s, the periodic
`Waking n` lines continuing, and the core running after the probe closed.

### 9.5 Backup, and restoring from a backup, on the bench (#239)

Run on 2026-12-09 on the bench PC, unattended on the owner's instruction
(JLINK-OPEN-06): J-Link OB-SAM3U128-V2-NordicSem (S/N 682395790), J-Link
software V9.42, Arm GNU 14.2 GDB, `benchtools` at `develop` 8567d35, sensor
5C168B (nRF52840, Kepler V11.04.0000-455), on which the J-Link has been since
2026-12-04 (5C1712 before; Kepler TX-1255). The supply was off; the J-Link
powered the sensor. Evidence, with the method and the SHA-256 values:
`docs/aspice/qualification/2026-12-09/239_jlink_backup_restore/`.

| Check | `gdb` backend | `segger` backend |
|---|---|---|
| `benchtools jlink backup`, flash 1 MiB and UICR 784 bytes | 10.9 s; agreed byte for byte with an `nrfjprog --readcode --readuicr` taken straight after | - |
| `specs/kepler_backup_restore.yaml`, a copy with 5C168B's address and ID (the committed file names the simulated 5C1712) | PASS 4/4, 122.08 s | PASS 4/4, 129.53 s |
| Its backup | 10.9 s | 9.2 s |
| Its restore: erase, UICR, flash 823,200 bytes, verify, read back | 33.3 s | 46.8 s |
| Every region read back against the manifest | Matched | Matched |
| `RD VERSION`, `RD SHA`, `RD ID`, `RD CONFIG` after the restore | As before | As before |
| `nrfjprog` read after the restore | Byte for byte the read taken before | Byte for byte the read taken before |

Every backup, on both backends, has the same SHA-256 for each region. On `gdb`
the driver's log reports writing the flash in 0.20 s, which is GDB's `load`; the
GDB Server programmed it during the next command, 28.1 s later, and the
restore's 33.3 s includes it. Not run on hardware: a restore of a backup that
differs from the part, the pre-restore backup, a restore from a partial backup
and a failed restore; those are verified by SWE4-UT-JLINKBACKUP only.

## 10. BLE dongle verification results

### 10.1 Advertising profile

The simulated sensor advertises at 100 ms with advertising delays of 0, 3, 7 and
10 ms in rotation - the specification's 0-10 ms advDelay, made deterministic. A
five second capture through the driver:

| Quantity | Measured | Expected by construction |
|---|---|---|
| Advertising events | 49 | 5.0 s / 105 ms, rounded down, plus the first |
| Mean interval | 105.00 ms | 105 ms (100 + mean delay) |
| Minimum interval | 100.00 ms | exactly 100 ms |
| Maximum interval | 110.00 ms | exactly 110 ms |
| Spread | 10.00 ms | exactly 10 ms |
| Jitter (sd) | 3.85 ms | 2.9 ms for uniform advDelay; higher for a 4-point rotation |
| Missed events | 0 | 0 |
| Duty cycle | 1.000 | 1.0 |
| Complete | true | no drops configured |

The bounds are exact, which is the point of a deterministic model: a scaling
error of any size moves them.

The second sensor skips one beacon in five. Over three seconds it reports missed
events and a duty cycle below 1.0, so a dropout is detected rather than averaged
away. With `drop_every` set on the dongle, `is_complete` goes false and the CLI
adds its warning - the case where missed beacons must *not* be blamed on the
sensor.

### 10.2 Command and response

| Check | Result |
|---|---|
| Connect, discover the UART service, report ready | Pass |
| Connection interval reported from the `+conn` event | Pass — 30.0 ms |
| Command and reply | Pass — `version` → `1.4.2` |
| Round trip on the dongle's clock | Pass — 12.500 ms, exactly as modelled |
| A command that takes real work | Pass — 95.000 ms |
| 95 ms flagged trustworthy, 12.5 ms not | Pass — 12.5 ms is inside one connection interval |
| Host-clock figures kept separately | Pass — 0.02 ms in simulation, correctly flagged unresolvable |
| An over-long payload refused before transmission | Pass |
| A sensor that cannot be connected to | Pass — refusal reported with the reason |

The trustworthiness rule is the one worth stating: with a 30 ms connection
interval, a 12.5 ms round trip says where the write landed in the interval, not
what the sensor's firmware did. The tooling refuses to present it as the latter.

### 10.3 Session log

A profile capture logged to a text file contains the commands sent, the replies,
every `+adv` event with both timestamps, and any comment the caller wrote -
flushed per line, so a session that then hangs still has a complete log. Verified
by `TestLogging` in both `SWE4-UT-BLESESSION` and `SWE4-UT-BLE`.

### 10.4 Sample spacing on a coarse clock (#214)

`test_readings_are_spaced_by_the_interval` failed 2 of 6 runs on the bench PC
(CPython 3.11.1, Windows 10), measuring 0.391 s against a bound of 0.4 s for
three commands 0.2 s apart. Before Python 3.13, `time.monotonic()` on Windows is
`GetTickCount64()`, resolution 0.015625 s; 0.391 s is 25 ticks, one short of
0.4 s. From 3.13 it is `QueryPerformanceCounter()`, which is why the suite run in
§4 (CPython 3.14.7) did not show it.

The cause was in `NordicDongle.sample_command`, not only in the test. It read its
start time from that clock, which can lag true time by up to one tick, so a
command could be sent up to 15.6 ms before it was due, and the `times` it
recorded were quantised to 15.6 ms. Changing only the test's clock to
`time.perf_counter()` made the test fail more often on 3.11, not less, which is
what showed it: a precise clock in the test exposes the early send instead of
truncating it in step.

`sample_command` now times with `time.perf_counter()` (`QueryPerformanceCounter()`
on Windows under every supported Python) and sleeps again until the due time has
been reached, so a sleep that returns early cannot send a command early. The test
measures with `perf_counter` and keeps its bound of 0.4 s: no tolerance was added.
A new test makes every sleep return halfway and checks that no command is sent
before it is due.

Run on 2026-10-05 on a Windows 10 PC (10.0.19045) with CPython 3.11.1 and 3.14.7:

| Code | `test_sampling.py` under CPython 3.11 | Under CPython 3.14.7 |
|---|---|---|
| Before the fix, test unchanged | `test_readings_are_spaced_by_the_interval` failed 3 of 10 runs, measuring 0.390 s or 0.391 s | Not run |
| Before the fix, test on `perf_counter`, new test added | `test_readings_are_spaced_by_the_interval` failed 8 of 10 runs; the new test failed 10 of 10 | The new test failed 3 of 3 runs |
| After the fix | 5 of 5 passed in each of 20 runs | 5 of 5 passed in each of 20 runs |

### 10.5 A link that fails to establish, on the bench (#180)

Run on 2026-10-06 on the bench PC: PCA10059 dongle on COM10, sensor 5C1712
(D1:8D:3B:4C:19:96) running V11.00.0000-95-gc051f3665, CPython 3.14.7. The
evidence is in `docs/aspice/qualification/2026-10-06/180_open_link_retry/`.

- **Run 1**, a script: `open_link()` with its default 3 attempts, `RD VERSION`,
  then `ECURESET HARD` and the wait for the drop, 10 times, 2 s apart.
- **Run 2**, a command document: a `connect` step, `RD VERSION`, then 8 cycles
  of `ECURESET HARD` (`<disconnect>`), `connect` and `RD VERSION`.

| Run | Links | Ended with 0x3E | Linked on the next attempt | Result |
|---|---|---|---|---|
| 1: `open_link()` | 10 | 1 (cycle 1) | 1 | Every cycle linked and read the version |
| 2: `connect` steps | 9 | 5 (steps 7, 13, 16, 19, 25) | 5 | **PASS**: 17 passed, 0 failed, 0 errors, 10 skipped |

In run 1 the retried attempt was logged as a WARNING, `connection attempt 1 of
3 to D1:8D:3B:4C:19:96 failed to establish (reason 0x3e); trying again`, and
the same text as a note in the dongle session log. In run 2 each failed try was
an event-log `CONNECT` line with no result, `attempt 1 of 3 failed: ... (reason
0x3e)`, before the line for the link. The dongle session log shows 14 `connect`
commands for the 9 steps: each step made one more link per 0x3E and no more, so
the step's tries and `open_link`'s retry did not multiply.

Each 0x3E came about 0.15 s after the dongle reported the link
(`state=linked`). Five of the six came within 20 s of an `ECURESET HARD`. The
sixth, run 1's cycle 1, was the first link of that session, with no reset just
before it, so the failure is not tied to a reset alone. In run 1, cycles 2 to
10, links made 2 s after a reset did not hit it. The cause is not known; this
section shows only that the retry recovers from it.

### 10.6 Updating a sensor's firmware over BLE, on the bench (#244)

Dongle COM10 on firmware 1.7.0 (protocol 1.7), sensor 5C1712 on application
V11.01.0000-366 and bootloader V2.00.0000, 2026-10-23, hardware. `SESSION SWDL`
over the application's link was acknowledged (`ACK session swdl`) and the
sensor advertised its bootloader at `D1:8D:3B:4C:19:97` as `KAPPA_5C1712-0FDFU`.

| Package | `result` | `extended_error` | `stage` | Sent | Time |
|---|---|---|---|---|---|
| `KAPPAX_APP_SDK17_PCB_V5_DEBUG_OTA.zip` (another PCB) | `ExtendedError` | `HwVersionFailure` | `init` | 144 B | 16.0 s |
| `KAPPAX_APP_SDK17_PCB_V4X_RELEASE_OTA.zip` | `Success` | | `done` | 298 520 B | 108.8 s |

After the second, the sensor answered `RD VERSION` with `V11.02.0000-2-GA83DD6847`,
the package's application. Its flash was then put back from a backup taken
before the run, and it answered `V11.01.0000-366-GE25673EAD` again.

Three attempts failed first, and each changed the firmware:

1. Every Packet write was refused with `NRF_ERROR_DATA_SIZE` (`+dfu state=error
   error=0xc`): the transfer started before the MTU exchange ended, on the
   23-byte default. Writes are now split to the effective MTU less 3.
2. 704 bytes of a 4096-byte object arrived (`error=0x13`, `NRF_ERROR_RESOURCES`):
   the GATT queue gave a write command that found no transmit buffer to its
   error handler. Packet writes now go to the SoftDevice directly, waiting for
   a buffer. The package then went across in 190.7 s at a 30 ms interval.
3. At 7.5 ms, 3348 bytes of 4096 arrived: the writes outran the bootloader's
   17 packet buffers. The client now waits for the bootloader's receipt every
   8 packets. That is the run above.

### 10.7 DFU data lost on an SDK 15.2 bootloader, on the bench (#271)

Dongle COM10 on firmware 1.7.0, sensor 5C1712 put on Kepler V10.00.0000 with
bootloader V1.01.0000 (nRF5 SDK 15.2) by the J-Link before each run, and
restored afterwards, 2026-10-23, hardware. Kepler's field-upgrade test V10-F-01
(innovateuk-sensor `release_legacy_ota.yaml`): `SESSION SWDL`, the SoftDevice
and bootloader V2.00.0000 package, then the V4X application package. Evidence
in `docs/aspice/qualification/2026-10-23/`.

On `v0.02.0000` the first package failed: the target received 4076 of the
first data object's 4096 bytes. The links connected at a 30 ms interval and
carried 20-byte pieces. In every run without a pause, the first receipt
(offset 160) was right and the next reported offset 0 and CRC 0: one piece
was lost about 0.2 s after the object's create.

| Run | Client | Result |
|---|---|---|
| Object created again after a bad receipt | 5e0bdd6 | Loss found at the receipt; the create refused with `InvalidObject`. Failed |
| 0.5 s after each data create (package 1 only) | experiment | `Success`, 177 869 B in 68.5 s, no loss |
| 0.15 s after each data create (package 1 only) | experiment | `Success`, 177 869 B in 53.4 s, no loss |
| Image sent again from its init packet, 0.15 s on the first retry | the fix | Package 1: lost, then `Success` on retry 1, 178 510 B in 53.7 s. Package 2 not found within the specification's 5 s scan: the new bootloader was still swapping itself in |
| The same, with `scan_seconds: 30.0` on package 2 | the fix | **V10-F-01 PASS**, 3 of 3. Package 1: retry 1, `Success`, 178 510 B in 53.6 s. Package 2, to the new V2.00.0000 bootloader: lost the same way, retry 1, `Success`, 299 136 B in 111.6 s. The V5 package refused with `HwVersionFailure` |

A pause after each data create stopped the loss, which points to writes
arriving while the object's flash page is erased; that is inferred, not traced
in the bootloader. The 5 s scan is Kepler's specification's default, not a
fault of the client: a SoftDevice and bootloader package leaves the new
bootloader silent for longer, and the specification needs a longer scan
before package 2.

### 10.8 The bootloader link retry, on the bench (#275)

Same bench and sensor as §10.7, 2026-10-23, hardware, with `benchtools`
0.02.0002. The specification was Kepler's `release_legacy_ota.yaml`, as TX-1184
left it with a 30 s scan before package 2. It is a regression run.

The result was **V10-F-01 PASS**, 3 of 3:
- Package 1: lost data and succeeded on retry 1 (178 510 B in 55.2 s).
- Package 2: the same (299 136 B in 114.2 s).
- The V5 package: refused with `HwVersionFailure`.

No bootloader link failed to establish in this run, and hardware cannot force
it to. Two UART links did, and were tried again by the loop the bootloader
link now shares. The retry of a bootloader link itself is verified by
`test_dfu.py` against the simulator. Evidence in
`docs/aspice/qualification/2026-10-23/275_dfu_connect_retry/`.

## 11. Protocol interoperability results

| Check | Result |
|---|---|
| Built-in VXI-11 client against an independently implemented RPC server | Pass |
| Same driver through `pyvisa` + `pyvisa-py` against the same server | Pass |
| 10 000-point record over a link advertising `maxRecvSize` = 1 kB | Pass, 10 008 bytes intact |
| Command longer than `maxRecvSize` chunked and reassembled | Pass |
| Device-name probe recovers a VXI-11.2-only instrument (`gpib0,1`) | Pass |
| Portmapper `GETPORT` over TCP | Pass |
| Full driver over a raw SCPI socket | Pass |

The second row is the substantive evidence for the VISA determination: an
independent VXI-11 implementation and the built-in one drive the same instrument
to the same result, so the VISA layer is optional middleware.

The GDB/MI side has no equivalent second implementation available in the build
environment: correctness against real GDB is a bench confirmation item
(JLINK-OPEN-02). What is verified here is that the parser handles the grammar as
documented, including the constructs a naive parser gets wrong — see D-09.

## 12. S2-LP kit verification results

No S2-LP kit was present (PC-8). The driver is verified against a simulated kit
that models a **register file with a radio attached**: writing a register changes
what the queries that read it answer, and a packet queued on the simulated air is
delivered to exactly one receive.

### 12.1 The vendor firmware was examined before any was written

STK-20 asked whether ST's firmware is fit for purpose. It was read, not assumed
about: the source of the CLI application ST's S2-LP DK GUI drives is published at
`STMicroelectronics/x-cube-subg2`, under
`Projects/NUCLEO-L053R8/Examples/S2868A1_CLI/`.

| Question | Answer, and where it was read |
|---|---|
| What does the GUI talk to? | `README.md`: "CLI example for S2-LP Expansion Board and S2-LP DK GUI". A CLI application over the kit's USB serial port |
| What is the wire format? | `command-interpreter2.c` — ASCII lines; `command-interpreter2.h` documents the argument letters (`u` one byte, `v` two, `w` four, `b` a string in `{ }` hex or quotes) |
| Can every register be read and written? | Yes: `SDK_CLI_commands.h` declares `SdkEvalSpiReadRegisters` (`uu`) and `SdkEvalSpiWriteRegisters` (`ub`), plus strobes and FIFO access |
| Can it transmit and receive? | Yes: `S2LP_CLI_commands.h` declares `S2LPSendNBytes`, `S2LPSendNBytesBatch`, `S2LPGetNBytes`, `S2LPGetNBytesBatch` |
| What do replies look like? | `SDK_CLI_commands.c` and `response.c` — brace-delimited tags, e.g. `{regs_list: 0x00,0x0A}` and `{timer:000004D2}` |
| Can a long capture be stopped? | Yes: `checkStop()` polls the port for the single character `S` inside the capture loops |
| Line rate | 115200 8N1 (`stm32l0xx_nucleo.c`) |

**Conclusion: fit for purpose, and used unchanged** (AD-20). Nothing in this
repository runs on the kit. Three limits come with that decision and are carried
into the design rather than hidden:

| Limit | Consequence, and what the driver does about it |
|---|---|
| Reception is **polled** — the firmware arms the radio when asked and returns | A packet arriving between calls is invisible. `Capture.gaps` records every re-arm; `is_continuous` is false when there were any, and `capture(continuous=True)` keeps the board in its own loop so that there are none |
| Timestamps are the **motherboard's millisecond timer** | Good enough to order packets and time a sequence, not to characterise protocol timing. The field is named `board_time_ms`, and the limit is stated wherever it is reported |
| ST's package is under **SLA0072**, a limited licence | The protocol is interoperated with; no ST source is vendored. The register map holds facts about the silicon, not vendor prose (S2LP-NFR-002) |

### 12.2 The register map

123 registers, each with its address, reset value, access and named bit fields.
The map is data, so it is verified as data: unique addresses, unique names, no
overlapping fields, every field inside its byte, and every status register
read-only (`SWE4-UT-S2LPREG`, 34 cases).

Read as contiguous runs, a full dump is **15 commands rather than 123** — on a
115200 baud link, the difference between a dump that feels instant and one that
does not. A dump renders as:

```
0x2E PCKTCTRL3              = 0xC0            PCKT_FRMT=3
0x2F PCKTCTRL2              = 0x07  (reset)   MBUS_3OF6_EN=1 MANCHESTER_EN=1 FIX_VAR_LEN=1
```

which is the point of holding the map at all: 123 hex bytes say nothing about
how a radio was configured, and this says it.

### 12.3 Register values from a file

The values a test requires are read from a file of register names and hex
values, applied, and checked back. The check has two modes, and the difference
between them is the point:

| | Loose (default) | Strict |
|---|---|---|
| Registers the file names | must match | must match |
| Registers it does not name | not examined | must be at their reset value |
| Question answered | "is what this test needs set?" | "is the radio in exactly this configuration?" |
| Reads | only the named registers | the whole map |

Applied to a fresh simulated radio and then verified:

```
3 register(s) match config.regs and nothing else is set
```

and after a single stray write to a register the file does not name, the loose
check still passes while the strict one reports:

```
1 set but not named by the file: GPIO0_CONF = 0x55
```

Every way a file can be wrong is refused naming the file and the line — an
unknown register, a value that does not fit a byte, a read-only register, a
register set twice, a line that is not a setting, and an empty file. Applying
verifies by read-back, because this radio's writes are acknowledged by the
firmware rather than by the radio.

### 12.4 A configuration is applied to a known radio

A file that names some registers says nothing about the others, so what a
partial file produces depends on what ran before it. `reset` settles that, and
the reset itself is confirmed before anything is written:

| Applied after a stray write to GPIO0_CONF | Registers not at their default afterwards |
|---|---|
| `apply_configuration(file)` | `GPIO0_CONF`, plus the file's own |
| `apply_configuration(file, reset="defaults")` | the file's own |
| `apply_configuration(file, reset="power")` | the file's own |

which is what makes the strict check meaningful: after a reset and an apply,
"the radio holds this file and nothing else" is a statement the suite has
established rather than inherited.

The device's reset **strobe** is deliberately not one of the choices - see
D-35. A simulated kit whose `SdkEvalSdn` never shuts down produces:

```
InstrumentError: the radio is not at its register defaults after a power reset:
GPIO0_CONF = 0x55 (default 0x0A). The configuration was not applied, because it
would have been written on top of a state nobody established.
```

### 12.5 A capture states how it was taken

| Capture | Packets | Gaps | `is_continuous` | What it may be quoted as |
|---|---|---|---|---|
| `capture(count=3)` — board-side loop | 3 | 0 | yes | a record of the air for its duration |
| `capture(count=2, continuous=False)` | 0 | 9 | no | "nothing was heard while listening" — nothing more |

The second row is the one that matters. Both captures are honest; only the first
supports a statement about what was *not* transmitted.

## 13. Power supply verification results

No GPD-3303D was present (PC-8). The driver is verified against a simulated
supply that models a **load**, which is what makes the interesting condition
reachable: a channel whose load draws more than its limit.

### 13.1 Constant current is detected, not averaged over

Channel 2 with 2 Ω across it, set to 3.3 V with a 500 mA limit:

| Quantity | Value | |
|---|---|---|
| Setpoint | 3.300 V | what the test asked for |
| Measured voltage | 1.000 V | what the board actually got |
| Measured current | 0.500 A | the limit, not the demand |
| Mode | `CC` | the reason for the other three |
| `regulated` | `False` | the one line a test should assert on |

The figure to note is 1.000 V. A driver that reported only the voltage would
hand a test a plausible number describing a circuit nobody asked for, and the
test would fail somewhere else entirely - or, worse, pass.

### 13.2 The emulated per-channel switch behaves as documented

| Action | Channel 1 | Channel 2 | Supply's own switch |
|---|---|---|---|
| both configured, `all_outputs_on()` | 3.300 V | 5.000 V | closed |
| `output_off(1)` | 0.000 V | 5.000 V | **still closed** |
| `set_voltage(1, 5.0)` | 0.000 V | 5.000 V | still closed |
| `output_on(1)` | 5.000 V | 5.000 V | closed |
| `output_off(1)`, `output_off(2)` | 0.000 V | 0.000 V | **open** |

Row three is the property that matters: programming a parked channel does not
energise it. Row five is the other: once every channel is off, the supply's real
switch is opened, so "all off" is not two rails sitting at zero volts.

### 13.3 Channel 2 while the supply is tracking

The element was retargeted from the GPD-2303S to the GPD-3303D. The two
supplies share a command set, and the driver's behaviour is unchanged except
for one property the 3303D brings with its tracking modes: in **series** and
**parallel**, the supply drives CH2 from CH1, and a setpoint addressed to CH2
is accepted and discarded. No error, nothing in `STATUS?`, and a read-back of
CH2 that agrees with CH1.

That is the shape of D-30 and D-31 again - a command that appears to succeed
and changes nothing - so it is refused rather than reported:

| Call, supply in series or parallel tracking | Result |
|---|---|
| `set_voltage(2, 3.3)`, `set_current_limit(2, 0.5)` | refused, naming the mode; nothing sent |
| `output_on(2)`, `output_off(2)` | refused: the per-channel switch is emulated by programming the channel to zero, so it is discarded too |
| `set_voltage(1, 5.0)` | applied - CH1 is the master in both modes, and CH2 follows it |
| `all_outputs_on()`, `all_outputs_off()`, `reset()` | applied: they act on the supply's real switch and on CH1, so a safe state is reachable in every mode |
| tracking mode the status word does not decode | warned about and **allowed**, so one unconfirmed status bit cannot disable setting altogether |

The simulated supply models the discard - `VSET2:` in tracking mode changes
nothing and records no error - so the refusal is tested against the behaviour it
exists for rather than against a rule restating itself. That is the lesson of
D-31 and D-35 applied in advance: a test double that is politely wrong makes
every test above it vacuous.

The supply's third output, the fixed 2.5 / 3.3 / 5 V rail, is outside the
element. It is selected by a front-panel switch that no command reaches, so a
driver could only repeat what it had been told about it.

### 13.4 What could not be verified without the instrument

| Item | Why |
|---|---|
| PSU-OPEN-01 | **Closed 2026-09-26** (ETB-IF-001 §7). Bit 0 is sent first; the output is bit 6, not bit 5 as the manual-based decode assumed; the V1.09 reply is spaced and followed by a legend. The driver was corrected in #61. |
| PSU-OPEN-02 | **Closed 2026-09-26** (ETB-IF-001 §8). `No Error.`, `Invalid Character.`, `Data out of range.`, `Undefined Header.`; one error held, cleared by reading it. |
| PSU-OPEN-03 | The command interval a real GPD-3303D needs. 50 ms is a conservative default taken from the supply having no flow control; the figure to confirm is the smallest interval at which a long sweep loses nothing. |
| PSU-OPEN-04 | Settling time after a setpoint change. The driver does not wait; a specification that measures immediately after `set_voltage` should state its own `sleep`. |
| PSU-OPEN-05 | Whether a real GPD-3303D discards a setpoint sent to the slaved channel **silently**, as modelled here, or records something in `ERR?`. The driver refuses the command either way, so the refusal is right in both cases; what is unconfirmed is the sentence that says the supply reports nothing. Send `VSET2:1.000` in series tracking, then `ERR?`. |
| PSU-OPEN-06 | Independent **confirmed 2026-09-26**: bit 2 `0`, bit 3 `1`, read bit 2 first. The original decode read that as parallel (#61). Series and parallel still need the front-panel switch moved. |

## 13A. Pico 2 thermometer verification results

### 13A.1 Firmware unit tests (`SWE4-UT-PICOFW`)

Host build for #131: clang 21.1.0 on Windows 10 (Ninja, CMake 3.27), C11,
`-Wall -Wextra -Wconversion -Wshadow -Wstrict-prototypes -Werror`,
`-fsanitize=address,undefined -fno-sanitize-recover=all`, Unity v2.6.0, with
`-D_CRT_SECURE_NO_WARNINGS` and the AddressSanitizer runtime on `PATH`
(ETB-SWE4-001 §4.4b). The bench PC's MinGW GCC 6.3 cannot be used: it stops with
an internal compiler error on `-fsanitize=address`, which it did before #131
too. The #104 run, 61 cases, was with GCC on Linux.

| Suite | File | Cases | Result |
|---|---|---|---|
| text | `test/test_text.c` | 15 | Pass |
| sht30 | `test/test_sht30.c` | 22 | Pass |
| cmd_parser | `test/test_cmd_parser.c` | 46 | Pass |
| **Total** | | **83** | **Pass**, no warnings, no sanitizer reports |

Against #104's 61 cases, `text` gains five for `text_centi` (two places,
rounding half away from zero, the sign, no `-0.00`, the extremes), and
`cmd_parser`'s `ver` and `temp` cases are replaced by cases for every `rd`
option, the injected SHA, identity without touching the sensor, `NAK` for an
unknown, partial or wrongly cased option and the longest option echoed whole,
`err 2` for no option or two, the temperature's places, rounding and sign, one
measurement per `rd temperature`, `Error` for each sensor failure (no sensor, a
NACK on the read, a corrupted frame, a bus timeout on either transfer), `ver`,
`temp` and `reset` refused, and `ecureset` replying before it reboots.

### 13A.2 Target build (PICO-FR-031, PICO-NFR-003)

The figures below are for the #131 firmware, built from commit `5c80ae7` on
the Windows 10 bench PC on 2026-10-03. The #104 firmware, built on Linux, was
60 928 bytes as a UF2, with text 29 996 B and bss 3 884 B; the `rd` firmware is
smaller because the humidity and raw-word replies are gone.

| Item | #131 result |
|---|---|
| SDK | Raspberry Pi Pico C SDK 2.1.1, TinyUSB submodule, prebuilt picotool 2.1.1 |
| Toolchain | Arm GNU Toolchain 14.2.Rel1 (`arm-none-eabi-gcc` 14.2.1) |
| Board / platform | `pico2` / `rp2350-arm-s` (Cortex-M33, secure) |
| Warnings on the firmware's own sources | **0** (`-Werror`) |
| Image | `pico2_test_board.uf2`, 58 368 bytes |
| Size (`arm-none-eabi-size`) | text 28 764 B, data 0 B, bss 3 476 B |
| Commit SHA injected | Configure printed `FIRMWARE_GIT_SHA=b6213cc` before the #131 commit was made; after the commit the next build re-configured itself and injected `5c80ae7`, which `rd sha` then reported on the Pico (§13A.6) |

### 13A.3 Conversion reference vectors

The same vectors are asserted in C (`test_sht30.c`) and in Python
(`test_matches_the_firmware_vectors`). Since #131 only the temperature is
reported, and the raw word no longer travels with it; the humidity vectors
still hold for the firmware's conversion:

| Raw word | Temperature | Raw word | Humidity |
|---|---|---|---|
| 0x0000 | −45.000 °C | 0x0000 | 0.000 % |
| 0x0001 | −44.997 °C (rounded, not truncated) | 0x6666 | 40.000 % |
| 0x4000 | −1.249 °C | 0x8000 | 50.001 % |
| 0x6666 | 25.000 °C | 0xFFFF | 100.000 % |
| 0xFFFF | 130.000 °C | | |

CRC-8 check value CRC(0xBE, 0xEF) = 0x92, as the datasheet gives it.

The two-place rounding of `rd temperature` (PICO-FR-027) is asserted the same
way, in C (`test_text.c`, `test_cmd_parser.c`) and in Python
(`test_two_places_half_away_from_zero`, 12 vectors):

| Thousandths | Reported | Thousandths | Reported |
|---|---|---|---|
| 22 848 | `22.85` | −1 234 | `-1.23` |
| 22 844 | `22.84` | −1 235 | `-1.24` |
| 25 000 | `25.00` | −5 | `-0.01` |
| 5 | `0.01` | −4 | `0.00` (never `-0.00`) |
| 4 | `0.00` | −45 000 | `-45.00` |
| 0 | `0.00` | 130 000 | `130.00` |

### 13A.4 Static analysis

**CStyleCheck v1.5.1** (ETB-STD-002 and ETB-STY-001), over all 18 C files of
`firmware/pico2_test_board` - sources, headers and host unit tests - with
`.cstylecheck.yml`, the Pico alias map and the Pico exclusions: **0 errors,
0 warnings, 0 info**, with no baseline (PICO-NFR-006). The first run found 210;
they were fixed in the code (enum member prefixes, `m_` statics, `g_` globals,
`U` suffixes, one non-ASCII character, and `cmd_execute` split under the
60-line limit) or covered by a documented alias or exclusion. That run was for
#104. CStyleCheck is not installed on the bench PC, so for #131 it has not been
run locally; the result is the CI job's (`.github/workflows/style.yml`).

No MISRA checker (for example cppcheck's MISRA addon, PC-lint, Helix QAC) was
available in the build environment. MISRA C:2012 conformance is therefore by
construction and review (`docs/pico2_test_board/PICO2_Test_Board_Notes.md` §6) plus the
mechanical checks of `SWE4-UT-PICOFWPROTO` and CStyleCheck; a MISRA tool run is
PICO-OPEN-04.

### 13A.5 Bench confirmation items

| ID | Item |
|---|---|
| PICO-OPEN-01 | **Closed 2026-10-03** (§13A.7). Flash `pico2_test_board.uf2`, confirm USB enumeration, and confirm `rd name`, `rd copyright`, `rd version` and `rd sha` return the name, copyright, `V1.00.0000` and the SHA the build injected. |
| PICO-OPEN-02 | **Confirmed in part 2026-10-03** (§13A.7): with no module connected, `rd temperature` answers `ACK rd temperature = Error` and `status` answers `err 4`. Still open: a value to two places with the DollaTek module on GP4/GP5 at 0x44. *Note, 2026-11-12 (#328, §13A.8):* the module is now connected on GP4/GP5 and the thermometer read about 23 °C; the item is not closed here. |
| PICO-OPEN-03 | Compare against a reference thermometer: expect agreement within ±0.2 °C typical between 0 and 65 °C, allowing for self-heating of the Pico. |
| PICO-OPEN-04 | The reference PDFs (Pico 2 datasheet and schematic, RP2350 datasheet, SDK guide, Sensirion SHT3x-DIS datasheet) could not be fetched in the build environment; run `docs/pico2_test_board/fetch_datasheets.sh` and commit them. Run a MISRA C:2012 checker over `firmware/pico2_test_board/src`. |
| PICO-OPEN-05 | Reflash a real Pico 2 with `benchtools pico2 flash`: from the running thermometer (`bootsel`), from a board already in its bootloader, and through the 1200-baud reset; confirm the drive is found without `--drive`. **Closed 2026-10-03** on Windows 10: all three methods exited 0 with every check passing (§13A.7). Drive discovery on Linux and macOS is untested on hardware. With the `rd` firmware of #131, `flash -r COM14` (method `bootsel`) passed its `name`, `version` and `sha` checks (§13A.7). |
| PICO-OPEN-06 | **Confirmed in part 2026-10-03** (§13A.2, §13A.7): the `rd` command set (#131) on a real Pico 2. The #131 firmware was cross-compiled with no warnings, its size recorded, the SHA injected, and it was flashed; every `rd` option, the `NAK`, the `err` replies and `ecureset` behaved as specified. Still open: `rd temperature` with a real value to two places, which needs the SHT30-D module connected (PICO-OPEN-02). |

### 13A.6 Reflashing without BOOTSEL (`SWE4-UT-PICOFLASH`, #127)

`instruments/pico2_test_board/test_flash.py`: **35 cases, all pass**. The whole Pico
SHT30 directory, `tests/instruments/pico2_test_board`, is 140 cases, all passing, re-run
after #127 was merged into #131 (`python -m pytest tests/instruments/pico2_test_board
-q`). Since that merge `flash` confirms the build by the `rd` command set
instead of `ver`: the image is recognised by the firmware's name, and its
version and commit SHA are read from it to compare with `rd version` and
`rd sha`. The ambiguous build-date case was replaced by an ambiguous-SHA case,
and a missing-version case was added. No Pico, drive or serial port is involved: every operating-system
interaction is a seam of `PicoFlasher`, and `SimulatedRp2350` plays the board.

| Area | What the cases establish |
|---|---|
| The image | A UF2 laid out as an SDK 2.x RP2350 build lays it out (an `absolute` block ahead of `rp2350-arm-s` blocks) is accepted; bad magic numbers, a length that is not whole blocks and a missing file are refused; an RP2040 image is refused; an image without the thermometer's name (`PICO2 Test Board`) is refused unless `--any-image`; an image with more than one commit SHA, or with no version string, is flashed but that point is not compared, and the result says so in a note. |
| Reaching the bootloader | From the running firmware (`bootsel`); from a board already in its bootloader, with no `bootsel` sent; and, when the port does not answer the protocol, through the 1200-baud reset. An error from the port during that reset is kept as a note in the result, not raised. |
| Confirming the result | The checks are `name`, `version` and `sha`, read by `rd`; the version is the image's unless `--expect-version` is given. A version that differs from `--expect-version`, and a commit SHA that differs from the image's (the old image still running), each give `ok: false` without raising; when no port was given, the one the port search returns is used (the search is simulated here: the USB vendor-ID filter itself runs only through pyserial, untested without a Pico); `--no-verify` is honoured. |
| Failures | Bootloader timeout; no drive and no port; two drives; a copy that fails while the drive remains; a drive that never goes away; a port that never comes back - each raises an error naming what happened. A close error after the drive has gone is not a failure. |
| Drive discovery | A drive is recognised by `INFO_UF2.TXT` naming `RP2350`; the search roots on Windows (the drive-letter list), Linux and macOS (with `glob` patched); any other system is refused with a request for `--drive`. Discovery has not been run against a real mounted RP2350 drive on any system. |
| Command line | `benchtools pico2 -r sim:// flash` prints the JSON result and exits 0; a mismatch exits 1 with the JSON result; an error exits 1 with an `error:` message on stderr. |

**Confirmed on hardware on 2026-10-03** (PICO-OPEN-05, closed), with the
firmware of the time, which answered `ver`; the checks were then `title`,
`version` and `built`, on the bench
PC (Windows 10) with a real Pico 2, USB serial AC5483CD0798FB0B, enumerating
as COM14. The image was built on the bench PC from this branch with Pico SDK
2.1.1, Arm GNU Toolchain 14.2.Rel1 (14.2.1 20241119) and the prebuilt picotool
2.1.1 (x64-win): 60 416 bytes, 118 blocks, families `absolute` and
`rp2350-arm-s`.

| Route | Command | Result |
|---|---|---|
| Already in the bootloader | The board arrived in its bootloader as drive D: (`INFO_UF2.TXT` naming `Board-ID: RP2350`); `benchtools pico2 -r "" flash pico2_test_board.uf2 --expect-version 1.0.0` | `ok: true`, method `already-in-bootloader`; the port found by vendor ID as COM14; about 2.5 s end to end. `ver` afterwards matched the image's build date `2026-10-03T12:06:39Z`. |
| From the running thermometer | Rebuilt for a new build date, then `flash -r COM14 ... --expect-version 1.0.0` | `ok: true`, method `bootsel`; build date `12:06:39Z` → `12:07:19Z`; title, version and build checks all passed. |
| 1200-baud reset | The protocol open made to fail once, so that `flash -r COM14` falls back | `ok: true`, method `1200-baud`; title and build checks passed. |
| From the running thermometer, `rd` firmware (#131, after the merge) | `benchtools pico2 -r COM14 flash pico2_test_board.uf2`, image built from commit `5c80ae7` | `ok: true`, method `bootsel`; checks `name`, `version` (`V1.00.0000`, from the image) and `sha` (`5c80ae7`) all passed. |

The 1200-baud run found a fault, fixed in this branch. On Windows the Pico
reboots while pyserial is still configuring the port at 1200 baud, and pyserial
raises `SerialException` with `PermissionError(13, 'A device attached to the
system is not functioning.', None, 31)`. `touch_1200` raised that as a
`FlashError`, failing a reset that had worked. It now returns the error as a
note in the result, and success is decided by the bootloader drive appearing.
Two cases were added for it (`test_touch_1200_error_is_a_note_not_a_failure`,
`test_touch_1200_note_reaches_the_result`).

This confirms the SDK's 1200-baud reset in this firmware, which is an SDK
USB-serial build; it was not tried on any other firmware. Drive discovery was
confirmed on Windows and port discovery by vendor ID through pyserial; drive
discovery on Linux and macOS has not been tried on hardware. A Pico whose
firmware has crashed, or which does not enumerate on USB, still needs BOOTSEL
or an SWD probe.

### 13A.7 First run on a real Pico 2 (2026-10-03)

Bench PC on Windows 10, a Raspberry Pi Pico 2 with USB serial number
`AC5483CD0798FB0B` on COM14, and **no SHT30-D module connected**. The firmware
of §13A.2 was flashed with `benchtools pico2 flash` (the `bootsel` method of
#127, §13A.6), with no button pressed. The raw replies on COM14 were:

| Sent | Reply | Expected? |
|---|---|---|
| `rd name` | `ACK rd name = PICO2 Test Board` | Yes |
| `rd copyright` | `ACK rd copyright = (c) 2026 Dermot Murphy` | Yes |
| `rd version` | `ACK rd version = V1.00.0000` | Yes |
| `rd sha` | `ACK rd sha = 5c80ae7` | Yes, the commit built |
| `rd temperature` | `ACK rd temperature = Error` | Yes, no sensor is connected |
| `rd colour` | `NAK rd colour = Error` | Yes |
| `rd` | `err 2 wrong number of arguments` | Yes |
| `ver`, `temp`, `reset` | `err 1 unknown command` | Yes, removed by #131 |
| `status` | `err 4 the sensor did not acknowledge` | Yes, no sensor is connected |

`benchtools pico2 -r COM14 info`, and each `rd <option>` through the driver's
command line, returned the same values. `ecureset` through the driver rebooted
the Pico, and it came back answering `rd sha = 5c80ae7`. The raw `ok` reply to
`ecureset` was not captured separately.

After #127 was merged into this branch, `flash` confirms the build by `rd`
(§13A.6). `benchtools pico2 -r COM14 flash pico2_test_board.uf2`, with the same
image, reported `ok`, method `bootsel`, and its checks `name`, `version`
(`V1.00.0000`) and `sha` (`5c80ae7`) all passed.

### 13A.8 Indicator LEDs (#328, 2026-11-12)

#328 adds three indicator LEDs to the thermometer - red on GP18, yellow on GP19
and green on GP20 - with the `wr` command to switch them and the LED options of
`rd` to read them back (PICO-FR-008, -009, -011, -049, -050, -061, -062). The
firmware version is `V1.01.0000` and the protocol version 2.1.

**Host unit tests.** The firmware unit tests were built and run on the bench PC
with clang 21 on Windows, in the configuration of §13A.1. All three suites
passed:

| Suite | File | Cases | Result |
|---|---|---|---|
| text | `test/test_text.c` | 15 | Pass |
| sht30 | `test/test_sht30.c` | 22 | Pass |
| cmd_parser | `test/test_cmd_parser.c` | 55 | Pass, 0 failures |
| **Total** | | **92** | **Pass** |

`cmd_parser` gains nine cases against §13A.1: the LEDs are off until written;
`wr led-red on` and `off`; each LED drives only its own pin; `wr on` twice stays
on; `rd` and `wr` of an LED do not touch the sensor; an unknown option is a
`NAK`; a bad value is a `NAK` and changes nothing; `wr` needs an option and a
value (`err 2`); and the longest option is echoed whole.

The Python tests of `tests/instruments/pico2_test_board` - 172 cases - all passed on
the same day (`python -m pytest tests/instruments/pico2_test_board`), as did
`tests/runner` and `tests/test_publish_docs.py`. Against §5's counts,
SWE4-UT-PICO goes from 44 to 54 cases (`TestLeds`), SWE4-UT-PICOSIM from 36 to
45 (the simulated LEDs) and SWE4-UT-PICOCLI from 16 to 29 (`wr`, and `rd` of
each LED); SWE4-UT-PICOFLASH (35) and SWE4-UT-PICOFWPROTO (9) are unchanged. §5
is not re-run here.

**On the bench.** The firmware was built on the bench PC with Arm GNU 14.2.1 and
Pico SDK 2.1.1 into a UF2 image of 59 904 bytes, and flashed onto the Pico 2 on
COM14 with `benchtools pico2 -r COM14 flash`; its checks of `name`, `version`
(`V1.01.0000`) and `sha` all passed. Over the serial link:

| Sent | Reply | Expected? |
|---|---|---|
| `wr led-red on`, `wr led-yellow on`, `wr led-green on` | `ACK wr led-<colour> = on` | Yes |
| `wr led-red off`, `wr led-yellow off`, `wr led-green off` | `ACK wr led-<colour> = off` | Yes |
| `rd led-<colour>` after each write | the state just written | Yes |
| `wr led-blue on` | `NAK` | Yes, unknown option |
| `wr led-red 1` | `NAK` | Yes, value other than `on` or `off` |
| `wr led-red` | `err 2` | Yes, no value |
| `rd led-purple` | `NAK` | Yes, unknown option |

The owner watched the board and confirmed that red, then yellow, then green lit
one at a time, and then all three together. On the same day the SHT30-D module
was connected (SDA on GP4, SCL on GP5), and the thermometer read about 23 °C.

### 13A.9 The frequency generator merged with the LEDs (#202, 2026-11-12)

#202 adds a frequency generator to the Pico 2 (PICO-FR-080 … -089). It was
written alongside #328, and both claimed protocol 2.1 and firmware
`V1.01.0000`. With `develop` (holding #328) merged into #202, the generator is
protocol 2.2 and firmware `V1.02.0000`, and one `wr` command serves both: an
LED takes exactly an option and a value, and any other option goes to the
generator, which refuses one it does not know with `NAK`.

**Host unit tests.** The firmware unit tests were built and run with clang 21
on Windows, in the configuration of §13A.1, with AddressSanitizer and
UndefinedBehaviorSanitizer. All four suites passed:

| Suite | File | Cases | Result |
|---|---|---|---|
| text | `test/test_text.c` | 15 | Pass |
| sht30 | `test/test_sht30.c` | 22 | Pass |
| cmd_parser | `test/test_cmd_parser.c` | 55 | Pass |
| fgen | `test/test_fgen.c` | 48 | Pass |
| **Total** | | **140** | **Pass** |

The Python tests of `tests/instruments/pico2_test_board` - 242 cases - all passed
on the same day with Python 3.11 on Windows: SWE4-UT-PICO 58,
SWE4-UT-PICOSIM 45, SWE4-UT-PICOCLI 29, SWE4-UT-PICOFLASH 35,
SWE4-UT-PICOFWPROTO 9 and SWE4-UT-PICOFGEN 66. §5 is not re-run here.

**On the bench.** On 2026-11-12 the merged firmware (`V1.02.0000`, protocol 2.2) was built with no warnings, flashed to the bench Pico 2 on COM14 with `benchtools pico2 flash` (name, version and SHA checks passed) and its commands run over the serial link: the LEDs, `wr led-red 2 on` answered `err 2`, `wr led-blue on` a `NAK`; `wr freq 1k`, `wr wave sine`, `wr amp 50`, `wr cycles 0` and `wr freq 3 500` acknowledged and read back; `routine freq start` on channels 1 and 3 reported `Running, sine, 1000.00 Hz` and `Running, square, 500.00 Hz`; `routine all abort` left 1 and 3 `Aborted` and 2 `Not Started`. The analogue outputs were not observed: no scope or meter was on the DAC or GP15, so nothing about the waveforms, levels or frequency accuracy is confirmed. PICO-OPEN-07 stays open. The DAC module's wiring was corrected on 2026-11-12 to the
bench as the owner stated it: DIN on GP9, BCLK on GP10, WSEL on GP11, VIN on
VBUS (5 V) and `MUTE` not connected.

**On the bench, 2026-11-13.** The DAC board was identified as an Adafruit
UDA1334A, not a CJMCU-1334. It pulls `PLL`, `SF0` and `SF1` low (audio mode,
I2S format) and its `SCLK` is low, which selects the UDA1334A's 16 to 50 kHz
sample-rate range; at the 97 656.25 Hz of the 2026-11-12 firmware the outputs
were silent. The owner rewired the I2S lines to DIN on GP6 (pin 9), BCLK on GP7
(pin 10) and WSEL on GP8 (pin 11), and the firmware's defaults became those
pins with `BOARD_DAC_PIO_DIVIDER` 24: 150 MHz / 24 / 2 / 64 = 48 828.125 Hz,
a 3.125 MHz bit clock. With that firmware the owner saw on a scope a continuous
1 kHz sine on channel 1 (left) and a 2 kHz sine on channel 2 (right), both at
amplitude 100: the first observation of the DAC's analogue output. Levels, each
waveform, frequency accuracy against the TTi 1604, cycle counts, channel 3 on
GP15, the outputs at power-up and silence after `routine all abort` are still
not observed. PICO-OPEN-07 stays open, confirmed in part.

## 13B. TTi 1604 multimeter verification results (#115)

No TTi 1604 was attached to the build environment (CON-10). The driver was
verified against its simulator, over pyserial's `loop://` - a real serial
object, which never signals end-of-message - and against frames built from the
manufacturer's remote-control note.

### 13B.1 The driver could not read a real serial port

Reproduced on `develop` @ `337ad10` before the fix, and fixed (D-43):

| Step, `develop` before #115 | Result |
|---|---|
| `SerialTransport("loop://").read_raw()` with 11 bytes waiting | `TransportTimeoutError` after the timeout; all 11 bytes left in the buffer |
| `Tti1604(SerialTransport("loop://")).initialise()` | `InstrumentError: the 1604 did not echo 'u' after 3 attempts … check that DTR is asserted` |
| The same, after #115 | Remote mode acknowledged; frames written to the port decode (`TestTheSerialLink`) |

The unit tests had passed throughout, because the mock transport signals
end-of-message after every reply and a serial port never does.

### 13B.2 What a key press now has to prove

| Condition | Result |
|---|---|
| Every `select_*`, through the simulator | Returns the reading that shows the change |
| A key the meter echoes but does not act on | `InstrumentError` naming the function and range the readings show |
| A key lost while every frame carries `0x66`, the Volts key's character | Resent; the echo is never taken from inside a frame |
| AC or DC on resistance | Refused before any key is sent |
| `select_auto_range` on a meter already auto-ranging | Nothing pressed (it used to toggle) |
| `set_range(400)`, `set_range(4e-3)` | Each step confirmed; a full scale the function lacks is refused with the list |
| `set_range(4000)` measuring frequency | Waits for the 10 s gate (≥ 10 s of virtual time) and confirms it |

### 13B.3 Decoding against the manufacturer's note

The note's worked example, `96 219 242 102 182` = `12.345`, decodes exactly.
Touch-Hold at bit 1 of the function byte and auto-range-set at bit 1 of the
status byte decode as the note gives them (D-44). The resistance multiplier is
derived, and reads 1 234.5 Ω from both `1.2345` and `1234.5` on the 4 kΩ range
and 1.2345 MΩ from both `1.2345` and `1234.5` on the 4 MΩ range; a display that
fits no multiplier carries no value.

### 13B.4 The bench test and the front-panel check

`tests/bench/tti1604` (SWE4-UT-DMMBENCH, outside the default run) was dry-run
against the simulator: 10 passed and 4 skipped (the reference tests) with no
reference, and with each of DC volts, resistance, DC current on each socket and
frequency named in turn the reference test ran and passed and the open-input
test stood aside. The front-panel check, `examples/12_dmm_front_panel_check.py`,
runs all twelve steps against the simulator and is itself unit-tested
(SWE4-UT-DMMPANEL). Neither has yet been run against a meter: that is
DMM-OPEN-01 … -08.

### 13B.5 Bench confirmation items

DMM-OPEN-01 … -08, `docs/dmm/TTi1604_Notes.md` §5. None blocks use of the
driver: each is accepted either way, refused rather than guessed, or confined
to a function the driver does not select.

## 13C. PicoScope 3000D MSO verification results (#200)

### 13C.1 Unit tests

`tests/instruments/picoscope3000` was run on the `feature/200-picoscope` branch
on 2026-11-13 (Windows, Python 3.14.7): 65 passed, none failed or skipped -
SWE4-UT-PSCOPE 18, SWE4-UT-PSCOPECONST 34, SWE4-UT-PSCOPESDK 7 and
SWE4-UT-PSCOPECLI 6. They run against the simulated unit and, for the `ctypes`
seam, a fake library; none needs the PicoScope or the `ps3000a` library. The
section 5 total is still the 1.32 whole-suite run's.

### 13C.2 On the bench unit, 2026-11-13

The bench's PicoScope 3405D MSO (serial HT415/0202), on USB to the bench PC,
through `ps3000a.dll` from PicoScope 7 T&M Stable (driver version
2.2.160.7569). These are the observations the requirements and the simulator
were built from (ETB-SWE1-001 §17); they were made during development of the
driver, not by a recorded test run, and no evidence folder is kept for them.

| What | Observed | Requirement |
|---|---|---|
| Open, close and identity | The unit opened, identified itself as a 3405D MSO with its serial, and closed | PSCOPE-FR-001, -002 |
| Full-scale code | `ps3000aMaximumValue` 32 512 | PSCOPE-FR-011 |
| Ranges | Range indices 1 to 10 (±20 mV to ±20 V) accepted; 0 and 11 refused with status 0x0F | PSCOPE-FR-003 |
| Offset limits | ±0.25 V on the 20 to 200 mV ranges, ±2.5 V on 0.5 to 2 V, ±20 V on 5 to 20 V | PSCOPE-FR-004 |
| Timebases | 2^n ns below 3, (n − 2) × 8 ns from 3 (n = 0 to 5, 10, 127, 252); 0 refused with 2 channels, 1 with 4, 2 with 4 and a digital port (status 0x0E) | PSCOPE-FR-005, -006 |
| Memory | 268 435 200 samples with one channel, halving with two and with four, 33 554 400 with four channels and a digital port; 500 000 segments; AWG buffer 32 768 | PSCOPE-FR-006 |
| One block, analogue and digital | Four analogue channels and both digital ports captured in one block at 8 ns (timebase 3), with no signal connected to the inputs | PSCOPE-FR-011, -012 (in part) |
| A known analogue signal | A 1 kHz sine of about 1.94 V peak-to-peak captured on channel A | PSCOPE-FR-011 |
| A known signal, swept | Channel A is wired to the PICO2 Test Board's generator channel 1. 32 settings (sine, `sine2`, square, PWM at 10 to 90 % duty, triangle, sawtooth; 10 Hz to 12 kHz; `amp` 10 to 100 %) captured through the driver, each auto-ranged: every frequency within ±40 ppm of the frequency the board reported, every duty within 0.5 points of its setting. Evidence: `docs/pico2_test_board/measurements/2026-11-13_generator_sweep/`; results in ETB-PICO-002 §5.3 | PSCOPE-FR-003, -005, -008, -011 |
| Analogue trigger | `RISE`: the trace crossed upwards at t = 0 | PSCOPE-FR-008 (in part) |

### 13C.3 Not yet confirmed on hardware

| ID | Item |
|---|---|
| PSCOPE-OPEN-01 | The digital bits decoded against a real logic signal: which bit of a port's code is which input, and the threshold. The block of 13C.2 had nothing connected. |
| PSCOPE-OPEN-02 | The digital trigger (PSCOPE-FR-009) on the unit. |
| PSCOPE-OPEN-03 | The signal generator's output (PSCOPE-FR-016, -017): waveform, frequency, amplitude and offset, measured on an analogue channel. |
| PSCOPE-OPEN-04 | The acceptance of #200: four analogue channels and the digital channels captured in one block, against a known signal on each. |
| PSCOPE-OPEN-05 | The SDK values taken from the header and marked unverified in `constants.py`: the analogue trigger directions other than `RISE`, the digital directions, the wave types and the power-source statuses. |

## 13D. Nordic PPK2 verification results (#342)

### 13D.1 Unit tests

`tests/instruments/ppk2` was run on the `feature/342-ppk2` branch on
2026-11-14 (Windows, Python 3.11.1), after review round 1: 89 passed, none
failed or skipped - SWE4-UT-PPK 38, SWE4-UT-PPKPROTO 23, SWE4-UT-PPKMEAS 15
and SWE4-UT-PPKCLI 13.
They run against the simulated kit; none needs a PPK2. The section 5 total is
still the 1.32 whole-suite run's.

### 13D.2 On the bench kit, 2026-11-14

The bench's PPK2, USB serial number D527E1DA8DBA (hardware 59726), on COM5.
The owner stated that nothing was wired to its VOUT, VIN, GND or logic inputs.
The script and its record are in `docs/ppk2/2026-11-14_bench_check/`.

| What | Observed | Requirement |
|---|---|---|
| Found and opened | `ppk2://D527E1DA8DBA` resolved to COM5 by USB identity and serial number | PPK-FR-001 |
| Metadata | 517 bytes ending `END`: the calibration of the five ranges, `VDD: 4000`, `HW: 59726`, `mode: 2`, `Calibrated: 0`, `IA: 56` | PPK-FR-002, -003 |
| Metadata asked twice | The first request after opening was answered; a second in the same open was not, while the kit went on streaming samples when asked | PPK-FR-002 |
| Closing the port | The kit went off USB for about 0.7 s and came back; a voltage set before closing (1.8 V) was still set after reopening. The driver's reopening took 0.9 to 1.0 s | PPK-FR-001 |
| Sampling | 0.1 s, 1.0 s and 5.0 s measured: exactly 10 000, 100 000 and 500 000 samples, none lost by the counter; a 5 s measurement took 6.0 s to record and decode | PPK-FR-003, -006 |
| Current with nothing wired | About 0.16 µA in source mode at 4.0 V, DUT power as found; within ±1 µA in every later step but one | PPK-FR-003 |
| Mode and voltage | Source at 1.8 V, then 3.0 V, then ammeter: each read back from the kit's metadata after reopening (`mode` 2, `VDD` 1800; 2, 3000; 1, 3000) | PPK-FR-005 |
| The voltage limit | 3.4 V refused with the limit at 3.3 V, before anything was sent | PPK-FR-005 |
| DUT power | Switched on and off in both modes. Switching on at 1.8 V with VOUT open drew a peak of 0.72 mA over the first second, taken to be the output's capacitance charging | PPK-FR-005 |
| Logic inputs | 255 in every sample: all eight inputs read high with nothing connected | PPK-FR-003 |
| Restored | Source mode, 4.0 V, DUT power off; read back as `mode` 2, `VDD` 4000 | - |

### 13D.3 Not yet confirmed on hardware

| ID | Item |
|---|---|
| PPK-OPEN-01 | A current through a real load, against a reference meter, in each range: the calibration and the spike filter as the driver applies them. |
| PPK-OPEN-02 | The pulse figures (PPK-FR-008) on a real device's current. |
| PPK-OPEN-03 | The logic inputs driven by a signal: which bit is which input, and their threshold. The DUT power state cannot be read back, so whether it is on is shown only by a current through a load. |

---

## 13E. Shaker verification results (#246)

### 13E.1 Unit tests

`tests/instruments/shaker` was run on the `feature/246-shaker-driver` branch on
2026-12-09 (Windows, Python 3.14), after the owner's approval with changes
and the fourth review (pre-push): 256 passed, none failed or skipped -
SWE4-UT-SHAKER 117, SWE4-UT-SHAKERVIB 17, SWE4-UT-SHAKERCAL 89,
SWE4-UT-SHAKERKEP 15 and SWE4-UT-SHAKERCLI 18. They run against the simulated
board, exciter and reference, and a scripted dongle; none needs hardware. The
section 5 total is still the `v0.04.0000` run's.

### 13E.2 On the bench PC, 2026-12-09: the two modes

The owner's design of 2026-12-09: the shaker holds one sensor, calibrated with
the reference and used open loop with the device under test. The PICO2 Test
Board on COM14, generator channel 2; Kepler sensor 5C314E on the exciter, Z
axis, through the dongle on COM10, first as the reference (calibration mode),
then as a check only (use mode). Run through the driver's API by
`docs/aspice/qualification/2026-12-09/246_shaker_modes/bench_check.py`, with
`amp_max_pct` 80; the record is beside it.

| What | Observed | Requirement |
|---|---|---|
| Calibration | 32 measurements: 10 Hz at 20 % to 70 %, 50 Hz at 10 % to 50 %, 159.2 Hz at 40 % to 80 %, two passes; saved to `benches/calibration/bench_pc_shaker.json` with the date, board, channel, exciter and reference; mass and reference uncertainty not known, and said so. Against 5C314E, not traceable. First saved with SHA-256 `af6b59b4…`; after the first review recomputed from the stored points, `reference.traceable` false and the mains note added: SHA-256 `27cfd539…`, the evidence copy identical | SHAKER-FR-009 |
| Uncertainty (95 %, Student's t) | 10 Hz 8.7 % (repeatability 2.3 % with 6 dof, largest interpolation 3.3 %, k = 2.03); 159.2 Hz 3.5 % (k = 2.02); 50 Hz 97 % (k = 2.14; the passes disagreed by up to 2.3 times), then not calibrated for use (since the owner's approval, set with warnings). First stated with k = 2 and an RMS interpolation term: 6.1 %, 3.0 %, 67.7 % | SHAKER-FR-009 |
| Use mode, valid | `calibration_status`: valid, age 0.01 days | SHAKER-FR-007 |
| 10 Hz, 5 mm/s, open loop | amp 61.46 %, ±6.1 % then (±8.7 % recomputed); the check read 5.067 mm/s (+1.3 %), and 4.90 to 5.10 mm/s over 64.8 s (worst -2.0 %) | SHAKER-FR-007 |
| 159.2 Hz, 1 mm/s, open loop | amp 69.02 %, ±3.0 % then (±3.5 % recomputed); the check read 0.995 mm/s (-0.6 %), and within 1.3 % over 78.6 s | SHAKER-FR-007 |
| Refused | 5 mm/s at 159.2 Hz (outside 0.58 to 1.16 mm/s) and 20 Hz (not calibrated), nothing sent | SHAKER-FR-007 |
| Mass warning | Every setting warned that neither mass is known | SHAKER-FR-007 |
| Requests to the sensor | Only `RD` and `ROUTINE SCREEN START` / `RESULTS`, counted from the BLE logs | SHAKER-FR-012 |
| 48, 50 and 52 Hz (after the first review) | Calibration mode, 10 % to 50 %, two passes: repeatability 1.1 % at 48 Hz and 1.3 % at 52 Hz, 38 % at 50 Hz; the scatter is at mains alone. Each frequency noted as within 2 Hz of mains | SHAKER-FR-009 |
| Restored | `RD SCREEN-SETTINGS` back to `400,16384`, as found | - |

The refusals above (20 Hz; 50 Hz) were the use mode's first form. Since the
owner's approval with changes (2026-12-09) every frequency within the bench's
limits is set, with warnings; 5 mm/s at 159.2 Hz is still refused, as beyond
`amp_max_pct`. This check's calibration was the bench calibration until the
sweep (§13E.2A) replaced it.

### 13E.2A On the bench PC, 2026-12-09: the calibration sweep

After the owner's approval with changes. The same bench, 5C314E held on the
exciter by a strong industrial magnet (recorded as `mounting`), the
calibration mode at 10, 15, 20, 25, 30, 40, 48, 50, 52, 60, 80, 100, 120,
159.2 and 200 Hz, `amp` 20 % to 80 % in six steps, two passes, 180
measurements, 15:55 to 16:45 UTC, by
`docs/aspice/qualification/2026-12-09/246_shaker_sweep/bench_check.py`; the
record is beside it. Saved as the bench calibration
`benches/calibration/bench_pc_shaker.json`, SHA-256 `a12d29563ef55c0ee74ae4b58f50930bce98888f079e4a192b6af5b65e082808`,
byte-identical to the copy in the record.

| Frequency | Repeatability between passes | U (95 %) | k | Velocity at 80 % (mm/s) | Leave-one-out error | Tone frequency, largest deviation |
|---|---|---|---|---|---|---|
| 10 Hz | 1.9 % | 7.0 % | 2.05 | 6.59 | (end) | 0.035 % |
| 15 Hz | 1.0 % | 3.7 % | 2.04 | 17.55 | 16.3 % | 0.013 % |
| 20 Hz | 0.9 % | 4.1 % | 2.00 | 25.96 | 45.2 % | 0.009 % |
| 25 Hz | **46.6 %** | **181 %** | 2.03 | 19.35 | 26.9 % | 0.086 % |
| 30 Hz | 0.9 % | 3.1 % | 2.06 | 10.69 | 25.9 % | 0.007 % |
| 40 Hz | 0.9 % | 2.8 % | 2.21 | 6.33 | 5.8 % | 0.004 % |
| 48 Hz | 0.9 % | 5.3 % | 1.97 | 4.91 | 13.7 % | 0.004 % |
| 50 Hz | **27.0 %** | **82 %** | 2.29 | 4.88 | 14.7 % | 0.068 % |
| 52 Hz | 1.3 % | 5.2 % | 2.02 | 4.36 | 13.8 % | 0.004 % |
| 60 Hz | 1.2 % | 3.9 % | 2.22 | 3.59 | 3.6 % | 0.002 % |
| 80 Hz | 1.1 % | 3.2 % | 2.24 | 2.49 | 11.2 % | 0.002 % |
| 100 Hz | 4.2 % | **21 %** | 1.98 | 1.97 | 16.8 % | 0.032 % |
| 120 Hz | 0.8 % | 2.7 % | 2.06 | 1.63 | 14.7 % | 0.001 % |
| 159.2 Hz | 1.2 % | 4.1 % | 2.09 | 1.22 | 1.2 % | 0.001 % |
| 200 Hz | 2.0 % | 6.4 % | 2.13 | 0.94 | (end) | 0.008 % |

| What | Observed | Requirement |
|---|---|---|
| Between calibrated frequencies | The expected deviation, from the file: 12 Hz 34.5 %, 35 Hz 52.0 %, 45 Hz 28.0 %, 49 Hz 85.5 %, 70 Hz 22.2 %, 90 Hz 39.1 %, 140 Hz 29.0 %, 180 Hz 6.8 % (each at 1 mm/s) | SHAKER-FR-013 |
| 50 Hz, 2 mm/s | Set at 39.1 %, U 82 %, with the warnings that U is above `max_uncertainty_pct` and that 50 Hz is mains | SHAKER-FR-007 |
| Against the earlier calibration | 5 mm/s at 10 Hz: 61.38 % (61.46 % then); 1 mm/s at 159.2 Hz: 65.9 % (69.0 % then). The 159.2 Hz curve is +4.3 % to +6.9 % higher at the common settings, beyond either U; 10 Hz within 1 %. U is within one mounting and every result says so (SHAKER-OPEN-06) | SHAKER-FR-009 |
| Review round 3 | With 25, 50 and 100 Hz passed over as predictors: 35 Hz 23.2 % (52.0 % before), 70 Hz 10.5 % (22.2 %), 95 and 105 Hz 39.1 %, 140 Hz 8.5 % (29.0 %), each at 1 mm/s | SHAKER-FR-013 |
| Review round 4 | Nor as brackets more than 2 Hz away: 22 Hz 155 % (from 20 and 30 Hz; 220 % before), 24 Hz 263 % and 26 Hz 227 % (within 2 Hz of 25 Hz), 49 Hz 85.5 % and 51 Hz 85.3 % (within 2 Hz of 50 Hz), 90, 95 and 105 Hz 10.3 % (from 80 and 120 Hz; 39.1 % before), each at 1 mm/s; at 22 to 26 Hz 1 mm/s is below the velocities measured | SHAKER-FR-013 |
| Requests to the sensor | Only `RD` (ID, VERSION, SHA, MODE, SCREEN-SETTINGS, LIVEDATA-SAMP-SCALE, LIVEDATA-Z, SCREEN-VEL-RMS) and `ROUTINE SCREEN START` / `RESULTS` (180 each), counted from the BLE logs | SHAKER-FR-012 |
| Restored | `RD SCREEN-SETTINGS` back to `400,16384`, as found; the generator stopped | - |

### 13E.3 On the bench PC, 2026-12-09: the closed loop (first design)

Earlier the same day, before the two-mode decision, the closed loop was run
with the reference in use.

The PICO2 Test Board on COM14 (firmware V1.00.0000), generator channel 2,
driving the exciter; Kepler sensor 5C314E (`V11.05.0000-95-G2F34CCD99`) on the
exciter as the reference, Z axis, through the dongle on COM10. Run through the
driver's API by `docs/aspice/qualification/2026-12-09/246_shaker/bench_check.py`,
with `amp_max_pct` 80 and a tolerance of 5 %; the record and the calibration
are beside it.

| What | Observed | Requirement |
|---|---|---|
| Opened and identified | `Shaker on Pico 2/SHT30 V1.00.0000 (9955ed5) channel 2`, with the sensor's identity as the reference | SHAKER-FR-001, -012 |
| Requests to the sensor | Only `RD` (ID, VERSION, SHA, MODE, SCREEN-SETTINGS, LIVEDATA-SAMP-SCALE, LIVEDATA-Z, SCREEN-VEL-RMS) and `ROUTINE SCREEN START` / `RESULTS`, counted from the BLE logs | SHAKER-FR-012 |
| Calibration | 20 points, 10 % to 50 % at 10 Hz, 50 Hz and 159.2 Hz, extended to 70 % at 10 Hz and 80 % at 159.2 Hz where the targets needed it; saved | SHAKER-FR-009 |
| 10 Hz, 5 mm/s | From no calibration: reached in 3 measurements, 5.062 mm/s at 61.4 %. From the calibration: reached in 1, 4.931 mm/s at 60.1 %, and held for 64.5 s, 7 measurements, 4.819 to 4.972 mm/s, worst -3.6 % | SHAKER-FR-007, -008 |
| 159.2 Hz, 1 mm/s | From the calibration: reached in 1, 1.019 mm/s at 69.2 %; held for 78.5 s within 0.7 % | SHAKER-FR-007, -008 |
| 159.2 Hz, 5 and 10 mm/s | Stopped at the 80 % limit, 1.16 mm/s, not reached; the shaker switched off | SHAKER-FR-002, -004, -007 |
| 50 Hz, 2 mm/s | Not reached after 8 measurements: the exciter's response did not repeat (2.743 mm/s at 37.9 %, 1.860 mm/s at 38.0 %); the shaker switched off | SHAKER-FR-007 |
| Stopped | The channel stopped after each frequency, loop and hold and on closing | SHAKER-FR-004 |
| The band against the sensor | The driver's band velocity agreed with the sensor's own `RD SCREEN-VEL-RMS`, for example 5.122 and 5.11 mm/s at 10 Hz and 50 % | SHAKER-FR-006 |
| Restored | `RD SCREEN-SETTINGS` back to `400,16384`, as found | - |

### 13E.4 Not yet confirmed on hardware

| ID | Item |
|---|---|
| SHAKER-OPEN-01 | Closed, not planned (the owner, 2026-12-09: too expensive). Calibrations stay against 5C314E, not traceable. |
| SHAKER-OPEN-02 | V10-D's 5 and 10 mm/s at 159.2 Hz and 10 mm/s at 10 Hz: beyond this exciter within 80 % of the generator. |
| SHAKER-OPEN-03 | `specs/shaker.yaml` run on real instruments, with the engineer's acknowledgement (QS-19). |
| SHAKER-OPEN-04 | The exciter's unrepeatable response at 25, 50 and 100 Hz, likely mains beating (48 and 52 Hz repeat); the path of the pick-up; whether the magnet mount adds to it (a hypothesis, untested). |
| SHAKER-OPEN-05 | The calibration's hold on a device of another mass or mounting. |
| SHAKER-OPEN-06 | The reproducibility between calibrations (remount, magnet, day to day): N calibrations with a remount between each, then a reproducibility term. |
| SHAKER-OPEN-07 | A 24/26 Hz repeat, before any half-mains rule. |

## 14. Runner verification results

| Check | Result |
|---|---|
| A measurement outside its limit is reported as a failure, not an error | Pass |
| An unexecutable step is reported as an error, not a failure | Pass |
| JUnit XML keeps `<failure>` and `<error>` distinct | Pass |
| A setup failure aborts the suite and runs no test | Pass |
| Teardown runs after a failure | Pass |
| A test failure does not stop later tests; `--stop-on-error` does | Pass |
| A specification cannot invoke private driver methods | Pass |
| A missing bench instrument is reported before anything executes | Pass |
| A simulated run is disclosed in every report | Pass |
| Exit status 0 / 1 / 2 for pass / problem / usage | Pass |
| Every shipped `specs/*.yaml` runs against `benches/simulated_bench.yaml`: 38 cases, all pass | Pass |
| A value saved by one step is usable by a later one, as an argument and as a limit | Pass |
| A reference to a name nothing has saved is an error, naming what has been saved | Pass |
| A limit stated as text compares as text, and the report shows the text | Pass |
| A value reported through a format reads as the part does, and the number stays in the record | Pass |

### 14.1 A chained test, run end to end

`specs/sensor_bringup.yaml` is the first test of a bench session and the first
shipped specification that is a **chain** rather than a list: what one step
establishes decides what the next one does.

| Step | Establishes | Used by |
|---|---|---|
| `psu.configure_channel`, `psu.read_channel` | the board is powered at 3.2 V and not in current limit | everything after it |
| `dongle.ensure_firmware` | the instrument that will measure the board is the build it should be | the radio steps |
| `probe.flash` | the image is on the part and verifies | — |
| `probe.image_build` | what the build system recorded about that image | the version comparison |
| `probe.read_u8`, `probe.read_integer` at UICR `CUSTOMER[0]` | that the identity record is valid, and which board this is - reported as `0A1B2C`, as it reads on the board | the scan and the selection |
| `probe.reset(halt=false)`, `probe.rtt_lines_within` | it started and is running | — |
| `dongle.scan`, `select`, `open_link` | that board, found over the air **by its own identifier** | the command |
| `dongle.command("rd version")` | what the running firmware says it is | compared with the manifest |

Run on the simulated bench, all seven cases pass and the record is marked
simulated. The run is not the interesting part, though: a specification that
passes whatever the bench does reads as evidence and is worse than none. So each
fact it claims to establish was broken in turn (`SWE4-UT-BRINGUP`):

| Broken | Result |
|---|---|
| The build manifest says 9.9.9, the board says 1.4.2 | **FAIL** on `reported_version`, with both versions in the record - not an error |
| The identity record is 0xFFFFFFFF (never programmed), or its validity byte is not zero | **FAIL** where it is read, rather than three steps later as "no sensor found" |
| The record is valid but the identifier is zero | **FAIL**: the scan would otherwise go looking for board 000000 |
| The board is started and says nothing on RTT | **FAIL** on a count of zero lines, rather than a timeout raised as an error |

The last three are the reason two of the steps are shaped as they are. Checking
the validity byte before reading the identifier, and bounding the identifier
itself, puts the failure where the fault is. Counting RTT lines rather than waiting for a pattern makes a silent board a
failed test rather than a broken bench, which is the distinction of RUN-FR-031
applied to a liveness check.

The manifests the simulated bench reads are fixtures, not build output, and
three tests assert they say what the simulators say - otherwise a simulated run
would fail for reasons that are about the fixture rather than about the
specification.

### 14.2 A command set tested against its own document

`specs/sensor_commands.md` is the sensor's command set written as a document -
a heading per test, a row per step - and `specs/sensor_commands.yaml` runs it.
The suite holds no commands: it powers the board, programs it, starts both logs,
finds the board by its identifier, and hands the document to the driver.

Run against the simulated sensor, the document produces 11 step results:

| | Steps | |
|---|---|---|
| Passed | 8 | a reply that matched what the document says |
| Failed | 0 | |
| Skipped | 3 | one delay, and two commands the document promises nothing for |

and the run passes, because no step failed. The report has the row the
specification asked for - test, step, command, response, expected response, the
exchange time, the result - with `measure` showing 0.10 s against the simulated
sensor's 95 ms, quoted at the 10 ms resolution the report states.

The interesting part is what the tests do to that. `SWE4-UT-BLESCRIPT` asserts
the shipped document parses **and passes**, so the worked example cannot rot;
twelve refusals, each naming the line, because a row read wrongly is a command
nobody tested and nobody missed; and three properties a report of this shape can
get quietly wrong:

- **A skipped step must never read as a passed one.** A document of delays
  passes while checking nothing, so a run reports skipped beside passed and
  failed, and `CommandScript.checks` says how many rows make a claim at all.
- **A step that promised a reply and got none must fail**, not be skipped as
  though nothing was asked. A step that promised nothing must be skipped whether
  or not something arrives.
- **The time must carry its clock.** The dongle's microsecond figure is what is
  measured and 10 ms is what is quoted; both are in the record (BLE-NFR-005).

### 14.3 Every shipped specification, from outside the checkout (#116)

Each of the 14 specifications in `specs/` was run with `benchtools run` from the
checkout and from an empty directory outside it, with `--simulate` and with
`--bench benches/simulated_bench.yaml --simulate`: 56 runs. Reproduced on
`develop` @ `69d76d7` before the fix (D-45):

| Specification | Mode | Inside, before and after | Outside, before | Outside, after |
|---|---|---|---|---|
| `radio_link.yaml` | `--simulate` | PASS 7 | ERROR: register file not found | PASS 7 |
| `sensor_commands.yaml` | `--simulate` | PASS 2 | ERROR: `specs/sensor_commands.md` not found | PASS 2 |
| `bench_self_check.yaml` | simulated bench | PASS 5 | ERROR 1 of 5: dongle build not found | PASS 5 |
| `dongle_firmware.yaml` | simulated bench | PASS 3 | ERROR 3 of 3: dongle build not found | PASS 3 |
| `radio_link.yaml` | simulated bench | PASS 7 | ERROR: register file not found | PASS 7 |
| `sensor_ble.yaml` | simulated bench | PASS 4 | ERROR: dongle build not found | PASS 4 |
| `sensor_bringup.yaml` | simulated bench | PASS 7 | ERROR 4 of 7: sensor and dongle builds not found | PASS 7 |
| `sensor_commands.yaml` | simulated bench | PASS 2 | ERROR: dongle build not found | PASS 2 |
| `sensor_power_signal_and_link.yaml` | simulated bench | PASS 5 | ERROR: dongle build not found | PASS 5 |
| `kepler_*.yaml` (4) | both | ERROR: `dongle.select` refused by the simulated dongle; `kepler_temperature.yaml` on the simulated bench: the bench has no `rtt` instrument | ERROR: register file not found (7 of 8 runs; the eighth as inside) | ERROR, as inside |
| the other 18 runs | both | unchanged | same as inside | same as inside |

After the fix all 56 runs give the same outcome inside and outside the
checkout, and no run inside it changed. The four Kepler specifications error in
both places on `dongle.select`, because the simulated dongle does not model a
Kepler sensor, and `kepler_temperature.yaml` cannot run on the simulated bench,
which defines no `rtt` instrument. Neither is a path fault, and both are outside
#116. The second was fixed by #120: the simulated bench now defines `rtt`, and
`kepler_temperature.yaml` gets past `rtt.rtt_start` and stops at `dongle.select`
as the other three do. The simulated Kepler sensor is #121 and #122. Before the fix they
errored outside the checkout one step earlier, on the register file, and that
step now succeeds. `--simulate` without a bench gives the dongle and probe no
firmware build, so `dongle_firmware.yaml`, `sensor_bringup.yaml` and
`sensor_power_signal_and_link.yaml` fail or error in that mode from either
directory, as before.

The comparison is held in the suite as
`test_a_shipped_specification_runs_the_same_from_outside_the_checkout`, one case
per specification on the simulated bench. Without the fix in `runner/` it fails
for 10 of the 14, along with 6 of the 7 other `test_input_paths.py` tests.

### 14.4 The Kepler specifications' BLE side, simulated (#121)

The simulated bench now has the Kepler sensor 5C1712 behind its dongle, supply
and probe (BLE-DD-KEPLERSIM, BLE-DD-SIMWORLD). Its radio is not simulated yet
(#122), so `test_kepler_simulated.py` stands in for the S2-LP steps with ones
that fail at once, and shortens `settle_s` and `interval_s`. Run on
`feature/simulated-kepler-sensor`, 2026-10-22, simulated:

| Specification | Setup | BLE, RTT, supply and sleep steps in tests | Their measurements | S2-LP steps |
|---|---|---|---|---|
| `kepler_version.yaml` | passed | 6 PASS | 2 PASS | 1 ERROR (#122) |
| `kepler_battery.yaml` | passed | 20 PASS | 20 PASS | 4 ERROR (#122) |
| `kepler_preamble.yaml` | passed | 8 PASS | none checked | 2 ERROR (#122) |
| `kepler_temperature.yaml` | passed | 2 PASS | 5 PASS | 1 ERROR (#122) |

Each fact the specifications check over BLE or RTT was then made false in the
simulated sensor, and each was noticed: a battery reading 3000 mV at a 3.3 V
setting (`ble_lowest` FAIL), an alive period refused as out of range (setup
stops on `alive_period_set`), a machine temperature rising 1.5 C a reading
(`machine_spread` FAIL), an MCU 6 C above it (`mcu_highest_from_machine` FAIL),
a reset answered `NACK` (`reset_acknowledged` FAIL), a loaded-battery reply in
volts (the sample step errors: no number), and an RTT log with no MCU line
(`readings` FAIL). 11 tests, about 15 s.

With the sensor present the Kepler specifications no longer stop at
`dongle.select`, and their S2-LP steps would wait out 60 to 180 s receive
timeouts on the silent simulated air. §14.3's comparison therefore runs their
setup and teardown only, which is where their paths are; it takes 20 s again.
§14.5 replaces this: the air is no longer silent.

### 14.5 The Kepler specifications' radio side, simulated (#122)

The simulated Kepler sensor now transmits, and the simulated S2-LP kit hears it
when the simulated bench wires the two together (`simulated_targets:
[kepler-5C1712]`) and its registers are set up for the sensor's 433 MHz
transmitter (BLE-DD-KEPLERSIM, BLE-DD-SIMWORLD, S2LP-DD-SIM). The frames were
decoded by the Kepler plugin's decoder. Against the ALIVE copies 5C1712 sent in
`293_kepler_frame_gap/results.json`: the first copy matches in every byte but
the BLE-connected flag (byte 33: 1 captured, 0 simulated) and the values the
sensor measured or counted, battery (byte 11) and ticks (bytes 12-13). The second and third
copies also differ in the "SI updated" bit (byte 34), which that capture sets
in every copy and the model, following #95, in the first only. Which firmware
5C1712 ran on 2026-10-25 is not recorded; BLE-DD-KEPLERSIM lists it as an open
item.
Run on `fix/122-simulated-s2lp-kepler-frames`, 2026-10-27, simulated, with
`settle_s` and `interval_s` shortened:

| Specification | Setup | Tests | Steps | Time |
|---|---|---|---|---|
| `kepler_version.yaml` | passed | 1 PASS | all PASS | 0.2 s |
| `kepler_battery.yaml` | passed | 4 PASS | all PASS | 0.5 s |
| `kepler_preamble.yaml` | passed | 2 PASS | all PASS | under 0.1 s |
| `kepler_temperature.yaml` | passed | 3 PASS | all PASS | 5.1 s (the RTT line comes once a second) |

The air keeps its own clock, moved on to the next transmission whenever a
receive waits, so a 10 s alive period takes no time.

Each fact the specifications check over the air was then made false in the
simulated sensor, and each was noticed: the frame's version with the SHA
appended, as the captured V11.00.0000-95 build sends it (`version_as_rd_version`
FAIL, `sha_as_start_of_rd_sha` PASS); another SHA (`sha_as_start_of_rd_sha`
FAIL); reset reason 1 (`reset_reason` FAIL); PCB code 4 (`pcb_version` FAIL); a
loaded battery of 3000 mV against 3280 mV over BLE
(`battery_loaded_as_rd_battery_loaded` FAIL); no VERSION frame after the reset,
and frames from 5D1712 only (`s2lp.dut_frame` ERROR: no VERSION frame from
5C1712); a register file with another SYNT0, MOD3 or secondary sync word
(`frames` FAIL: nothing heard); an ALIVE battery stuck at 3.3 V (the 3.3 V case
passes, `alive_lowest_from_ble` FAILs at 3.0 V); a sensor that sends nothing
(`alive_frames` FAIL); an ALIVE temperature of 22.3 C against 21.2 C
(`alive_highest_from_ble` FAIL); a preamble setting the radio does not take at
the reset (`preamble_as_set` and `best_pqi` FAIL at 48 pairs); and a preamble 4
pairs longer than set (`preamble_as_set` FAIL). With the 7 BLE and RTT cases of
§14.4 and one run of each specification, 26 tests, 22 s, all passed.

`test_simulated_air.py` holds the same parts at unit level, 97 tests: the
Kepler register file hears the sensor and the reset values do not; every bit a
receiver must match, 80 of them, listed in the test independently of
`KEPLER_433_TRANSMITTER`, is flipped in turn and the frame is not heard, and so
for `SECOND_SYNC_SEL`. Mutations checked on this branch: with the
`SECOND_SYNC_SEL` check removed from `_hears`, with PCKTCTRL4's, PCKTCTRL2's,
PCKTCTRL3's or PCKTCTRL6's mask narrowed to what it was before review, or with
a reset that does not clear `ticks`, tests fail; the sensor's
sync word set as the primary is heard; PQI reads 63 for 32 pairs; the board
timer moves 100 ms between two copies; the air takes the earliest sensor's
frame and moves its clock; every copy carries the same ticks, 1 after a reset;
a preamble written without a reset is not sent; and `simulated_targets` wires
the kit, refusing an unknown target. 123 tests in the two files, all passed.

§14.3's comparison now runs the four Kepler specifications whole, inside and
outside the checkout, and requires them to pass in both. Their `settle_s` and
`interval_s` are shortened there as here; neither holds a path.
`test_input_paths.py`: 22 passed on this branch, the longest case
`kepler_temperature.yaml` at 10 s, waiting on the once-a-second RTT line.

## 14A. Hardware confirmation of #124 and #126 (#129, 2026-10-04)

#124 (choosing a sensor by part of its name, D-46) and #126 (per-instrument
event-log names, D-47) were closed on simulator evidence. This section records
the same behaviour on the bench PC: Windows 10, Python 3.11.

**Hardware used:**
- Nordic PCA10059 dongle, USB serial `D7FA0F34C85A`, on COM10. Firmware 1.4.0, built `local:Sep-29-2026T11:41:48`.
- Sensor 5C1712, `D1:8D:3B:4C:19:96`. It advertised as `KAPPA_5C1712_V11.00.000` and answered `RD VERSION` with `V11.00.0000-95-gc051f3665`.
- Raspberry Pi Pico 2, USB serial `AC5483CD0798FB0B`, on COM14. Firmware `V1.00.0000` (`5c80ae7`). **No SHT30-D module was connected.**

### 14A.1 Choosing a sensor on the BLE command line (#124)

Each command was `benchtools ble -r COM10 -t 45 --log <file> cmd "RD VERSION" <selection>`.

| Selection | Exit | Reply | `> scan start` lines in the log | Expected? |
|---|---|---|---|---|
| `--select 5C1712` | 0 | `ACK RD VERSION = V11.00.0000-95-gc051f3665`, 58.8 ms | 1 | Yes |
| `--select kappa_5c17` | 0 | The same, 58.9 ms | 2 | Yes. The filtered scan (`name=kappa_5c17`) found nothing in the advertised case, and the unfiltered rescan selected `D1:8D:3B:4C:19:96` |
| `--addr D1:8D:3B:4C:19:96` | 0 | The same, 58.9 ms | 0 | Yes. No scan, connected directly |
| `--addr D1:8D:3B:4C:19:96 --select 5C1712` | 2 | `argument --select: not allowed with argument --addr` | none | Yes |

### 14A.2 Thermometer records in the event log (#126)

`benches/lab1.yaml` now gives `temp` the Pico 2's real port, `COM14`. The
`test_no_two_instruments_share_a_port` test passes with it. A three-step
specification (`temp.name`, `temp.version`, `temp.read`) was run with
`benchtools run <spec> --bench benches/lab1.yaml --event-log events.jsonl --markdown report.md`.

- **27 records in total:**
  - 13 `TEMP`: every line from the thermometer, from `resource 'serial://COM14' resolved to serial COM14` to `closed serial COM14`.
  - 14 `TEST`: the runner's own records, including `connecting temp (pico-sht30) at COM14`.
  - None `BENCH`.
- **Report:** the Instruments table reads `temp | TEMP | Pico2TestBoard | Pico 2/SHT30 | V1.00.0000 (5c80ae7) | COM14`.
- **Embedded Test Bench monitor:** given the log with `--event-log`, the Events page shows the `TEMP` records in their own colour (`#ff8a65`), with a `TEMP` filter.
- **Step results:** `temp.name` and `temp.version` passed. `temp.read` errored with `NoReadingError` (`ACK rd temperature = Error`), as expected with no module connected. A real reading remains PICO-OPEN-02.

## 15. Defects found, and their disposition

| ID | Severity | Status | Regression test |
|---|---|---|---|
| D-01 — IEEE 488.2 payload re-parsed as a block header | **Major** (silent, data-dependent corruption) | **Closed** | `test_payload_containing_a_hash_byte_is_not_re_parsed`, `test_from_payload_does_not_re_parse_a_header`, `test_from_block_and_from_payload_agree`, `test_ascii_encoding_matches_binary`, `test_every_position_transfers_intact` |
| D-02 — inconsistent `absolute_threshold` parameter name | Minor (API usability) | **Closed** | `test_absolute_threshold_overrides_percent` |
| D-03 — 2 s shutdown latency in the test servers | Minor (test efficiency) | **Closed** | Verified by `--durations` |
| D-04 — core transport depended on the oscilloscope simulator | **Major** (architectural; blocked reuse) | **Closed** | `test_core_never_references_an_instrument`, `test_core_is_importable_on_its_own`, `test_layer_dependencies_point_one_way` |
| D-05 — simulator identity string not read by the base class | Minor (wrong `*IDN?` under `sim://`) | **Closed** | `test_bare_sim_resource_uses_the_driver_simulator` |
| D-06 — an all-simulated bench was not reported as simulated | **Major** (evidence integrity) | **Closed** | `test_all_sim_resources_count_as_simulated`, `test_a_mixed_bench_is_not_simulated`, `test_simulation_is_disclosed`, `test_properties_record_the_bench` |
| D-07 — a scope CLI test asked for a plot without guarding on `matplotlib`, so the suite did not in fact pass with the optional extras absent (a **test** defect, not a product defect) | Minor | **Closed** | The test now skips without the extra; verified by the extras-blocked run in §1 |

| ID | Severity | Status | Regression test |
|---|---|---|---|
| D-08 — `TimingResult` reported no resolution for the `TARGET_TIMER` method, and an unknown resolution was treated as trustworthy. A target-timer figure below one tick of the firmware's timer would have been presented as a measurement | **Major** (evidence integrity; JLINK-FR-065, JLINK-NFR-004) | **Closed** | `TestResolutionIsAlwaysReported` (6), notably `test_the_target_timer_resolves_its_own_rate_not_the_core_clock`, `test_an_unknown_resolution_is_not_trusted`, `test_every_method_reports_a_resolution_through_the_probe` |
| D-09 — the ITM decoder classified a source packet by bit 0 of its header instead of the two-bit size field, so every 16-bit ITM write was read as a protocol packet and silently dropped | **Major** (silent data loss on hardware) | **Closed** | `TestSourcePackets` — the 1-, 2- and 4-byte cases |
| D-10 — `RttClient.history` returned only the lines not yet consumed by a read, while documented and used as the complete log. An RTT log would have been missing exactly the lines a test had examined | **Major** (evidence integrity) | **Closed** | `test_history_survives_consuming_reads`, `test_pending_count` |
| D-11 — the simulated probe split `-break-insert` arguments on whitespace, truncating a condition such as `sensor_count > 3` to `sensor_count`, so conditional breakpoints appeared to work while ignoring their condition | Minor (**test double** defect; would have masked a driver defect) | **Closed** | `test_conditional_breakpoint` |
| D-12 — the simulated probe reported `type="breakpoint"` for hardware breakpoints as well as software ones, so the driver's hardware count was always zero and the probe's four-breakpoint envelope could never be enforced | Minor (**test double** defect; disabled a real check) | **Closed** | `test_hardware_breakpoint_limit_is_enforced` |
| D-13 — `--simulate` gave every alias in a bench the oscilloscope driver, so a specification needing a probe failed several steps later on a missing method instead of at once | Minor (diagnosis quality) | **Closed** | `test_simulated_from_a_mapping_uses_the_right_driver`, `test_the_wrong_kind_of_instrument_is_reported` |
| D-14 — `jlink/server.py` had no tests at all: JLINK-FR-003 to -005 were implemented and traced but unverified, and three test names cited in the traceability matrix did not exist | Minor (**verification gap**, found by checking the matrix against the suite) | **Closed** | `SWE4-UT-JLINKSERVER` (32 tests) |

| ID | Defect | Severity | Status | Regression test |
|---|---|---|---|---|
| D-15 | `AdvertisingProfile.intervals` subtracted two floats, so an exactly nominal 100 ms interval came out as 0.09999999999999998 and failed a limit written as ">= 0.1" | **Major** (a conforming sensor failed by floating-point representation rather than by behaviour). Found by `test_a_conforming_sensor_is_within_specification`, whose last interval is exactly nominal | **Closed** — intervals are subtracted as integer microseconds and converted once | `test_exactly_nominal_intervals_are_exact`, `test_a_conforming_sensor_is_within_specification` |
| D-16 | An advertising capture was bounded by the host's wall clock, so against a simulator - whose clock advances as fast as it is read - a two second capture collected 430 seconds of events and overflowed the event backlog | Minor (simulation only; on hardware the two clocks agree). Found by reading the first profile the driver produced | **Closed** — `DongleSession.collect` takes a `stop` predicate, and the capture is bounded by the **dongle's** clock with the wall clock as a backstop | `test_collect_stops_early_when_asked`, `test_the_capture_covers_the_window_asked_for` |
| D-17 | `AdvertisingProfile.as_dict` was documented to survive a capture too short for statistics, but `expected_events` reached the interval arithmetic outside the guard and raised | Minor (a failing capture produced an exception instead of a report, which is when a report is most needed) | **Closed** — `expected_events` and `gaps` fall back when there is no interval to reason with | `test_as_dict_survives_too_few_events` |
| D-18 | The simulated dongle rolled an advertising event scheduled for the *current* instant forward by a whole interval, so whenever two sensors coincided the quieter one was never heard | Minor (**test double** defect; a scan silently found fewer sensors than it should) | **Closed** — only a schedule strictly in the past is rolled forward | `test_scan_finds_the_sensors`, `test_scanning_finds_sensors` |
| D-19 | The serial transport reported a write the far end would not take as a connection failure | Minor (diagnosis quality: it sends the reader to look at the cable when the port is fine and flow control is asserted) | **Closed** — reported as a timeout naming flow control | `test_a_write_the_far_end_will_not_take_is_a_timeout` |

| ID | Defect | Severity | Status | Regression test |
|---|---|---|---|---|
| D-20 | `ble_scanner.h` declared functions taking `ble_evt_t` but included only `ble_gap.h`, which does not define it | Minor (would not compile) | **Closed** — includes `ble.h` | `compile_check.sh`: `ble_scanner.c` |
| D-21 | The scan filter policy was written `BLE_GAP_SCAN_FILTER_POLICY_ACCEPT_ALL`; no SoftDevice header has ever spelled it that way (`BLE_GAP_SCAN_FP_ACCEPT_ALL`) | Minor (would not compile) | **Closed** | `compile_check.sh`: `ble_scanner.c`, `nus_client.c` |
| D-22 | `command_list` declared a local `count` shadowing the parameter of the same name, left behind when the handlers were given a uniform signature | Minor (would not compile) | **Closed** — renamed to `found` | `compile_check.sh`: `cmd_parser.c` |
| D-23 | `tx_pump` called `CRITICAL_REGION_EXIT()` inside an early return. The SDK's macro pair opens and closes a *brace*, so the region was structurally unbalanced — and the intent, returning from inside a critical region, is wrong regardless | **Major** (would not compile; and the pattern, had it compiled, leaves interrupts disabled on one path) | **Closed** — the decision is taken inside the region and acted on outside it | `compile_check.sh`: `cdc_acm.c` |
| D-24 | `APP_USBD_STRINGS_USER` was defined as a string descriptor. It is an X-macro *list*, so the definition broke `app_usbd_string_desc.h` itself | Minor (would not compile; the error appeared inside an SDK header, several levels from the cause) | **Closed** — no user strings are declared | `compile_check.sh`: `cdc_acm.c` |
| D-25 | `sdk_config.h` defined `BLE_DB_DISCOVERY_BLE_OBSERVER_PRIO`; the SDK's header reads `BLE_DB_DISC_BLE_OBSERVER_PRIO` | Minor, and the worst kind of configuration error: **the wrong name compiles and does nothing**, so the module would have registered its observer at an unintended priority had the header not asserted | **Closed** | `compile_check.sh`: `main.c` |
| D-26 | SDK 17's `ble_nus_c` and `ble_db_discovery` submit GATT operations through a queue (`nrf_ble_gq`); the firmware created none and passed `NULL` | **Major** (would have compiled and then failed at run time, on the first characteristic discovery) | **Closed** — `main.c` owns one queue and hands it to both, per Nordic's own central examples | Found by the version delta, since SDK 15.2 has no queue at all; verified by inspection against the SDK 17 API |

Missing SES project entries were corrected with them: `nrf_sortlist.c` and
`nrf_atflags.c` (required by `app_timer` v2 and `ble_conn_state`), `nrf_ble_gq.c`,
and the include paths for `sortlist`, `atomic_flags`, `nrf_ble_gq` and
`ble_link_ctx_manager`.

| ID | Defect | Severity | Status | Regression test |
|---|---|---|---|---|
| D-27 | An advertising line the transmit queue **refused** was still counted as reported, so the firmware's "reported" and "received" counters always agreed | **Major** (evidence integrity): the host compares those counters to tell a lossy link from a quiet sensor, and this made `AdvertisingProfile.is_complete` incapable of ever being false for a firmware-side drop | **Closed** — counted only when the queue accepts the line | `test_a_dropped_line_is_counted_as_not_reported` |
| D-28 | After an over-long command the receiver started a **new** line where the buffer overflowed, instead of discarding to the terminator. The tail of a truncated command therefore became a command: `xxx…xxxreset` would have executed `reset` | **Major** (a command nobody sent) | **Closed** — bytes are discarded until the terminator | `test_the_tail_of_an_over_long_command_is_not_a_command` |
| D-29 | The driver refused to connect to a dongle whose protocol version differed from its own. Since refreshing the firmware runs **over that connection**, an out-of-date dongle could not be reached to be fixed - the check made the recovery path impossible | **Major** (the fault excluded its own remedy) | **Closed** — only a *major* version difference is fatal, a minor one warns, and `update_firmware=True` suspends the check | `test_an_incompatible_dongle_can_still_be_reached_to_update_it`, `test_a_different_minor_version_is_survivable` |

Two smaller corrections came with them: `cmd_parser_init` now clears the
selection, so the module can be brought back to a known state (the target wants
that after a soft restart as much as the tests do); and the sources that use
`UNUSED_PARAMETER` now include `app_util_platform.h` rather than relying on the
SDK to provide it transitively.

| ID | Defect | Severity | Status | Regression test |
|---|---|---|---|---|
| D-30 | The driver treated the supply's **global** output switch as the state of each channel. Connecting to a supply whose output was off therefore marked both channels off, after which `set_voltage` parked the value instead of sending it - and the supply was never programmed at all | **Major**: `configure_channel` then `output_on` would energise a rail at the *previous* setpoint, silently, and every subsequent reading would be consistent with it | **Closed** — a channel is parked if and only if the driver parked it; there is now one fact where there were two that could disagree | `test_configure_sets_the_limit_before_the_voltage`, `TestReset` (3), `test_it_can_be_turned_on` |
| D-31 | The simulated supply's command pattern allowed only a channel digit, so `OUT0` matched nothing and was silently refused. Every "switch off" in a simulated test appeared to succeed while the model stayed on | **Major** (in the test double, so the whole class of switching tests was vacuous — see the note on D-11 and D-12 below) | **Closed** — the digit position is parsed as a digit, and a channel that does not exist is refused explicitly rather than by failing to parse | `test_out0_is_understood`, `test_a_channel_that_does_not_exist_is_refused` |

| ID | Defect | Severity | Status | Regression test |
|---|---|---|---|---|
| D-32 | The S2-LP driver read the firmware's ``{rssi:D4}`` tag as decimal. ST's firmware writes that tag with its ``%x`` specifier, so it carries **bare hex**: ``D4`` read as decimal is 4, and the driver reported -144 dBm for a signal at -40 dBm | **Major** (evidence integrity): a plausible number, wrong by 104 dB, in every received packet and in the packet log | **Closed** — tags the firmware writes in hex are read in hex, explicitly, by `Reply.hex_number` | `test_a_hex_tag_has_no_0x_in_front_of_it`, `test_the_rssi_is_the_one_the_board_reported` |
| D-33 | The reply parser's number pattern had no sign, so a negative value arrived positive. `S2LPQiGetRssidBm` answers in dBm: -110 dBm was read as +110 dBm | **Major**, and of the worst kind: the result is not merely wrong but physically impossible, and nothing downstream would have questioned it | **Closed** — the pattern accepts a leading minus, and the driver's RSSI test asserts the sign | `test_rssi_is_read_in_dbm`, `TestNumbers` |
| D-34 | A polled capture counted a re-arm per iteration with no bound on iterations. Against a radio that answers "nothing" immediately it spent the whole timeout re-arming - 35 006 times in two seconds - and reported that as a capture | **Minor** on hardware, where each arm blocks; **major** as a measurement claim, because the gap count is what tells a reader whether a capture was continuous | **Closed** — the polled path is bounded by an attempt count as well as by time, and reports `stopped_early` | `test_a_polled_capture_is_bounded_by_attempts` |

| ID | Defect | Severity | Status | Regression test |
|---|---|---|---|---|
| D-35 | The simulated kit modelled the **SRES strobe as restoring register defaults**. ST's own command header calls it a "reset of all digital part, except SPI registers", and the driver's own docstring said so - but the simulator disagreed, and the test asserting `reset()` restored defaults passed against it | **Major** (in the test double, so the error was invisible): a driver using `reset()` to reach a known state would have passed every test here and left every register exactly as it was on the bench, with a configuration file then applied on top of an unknown state | **Closed** — SRES empties the FIFOs and leaves the register file; `SdkEvalSdn` (shutdown and back) is modelled as the power-on reset, which on the part is the only thing that restores defaults. `power_cycle()` added, and `apply_configuration(reset=...)` uses it | `test_the_reset_strobe_does_not_restore_register_defaults`, `test_the_reset_strobe_leaves_the_register_file_alone`, `test_a_power_cycle_does` |

| ID | Defect | Severity | Status | Regression test |
|---|---|---|---|---|
| D-36 | The dongle's GATT queue was left at the SDK's default write size of 20 bytes while the host protocol sends commands up to `PROTO_MAX_PAYLOAD` (96). `nrf_ble_gq` refuses a longer write with `NRF_ERROR_DATA_SIZE` | **Major**, and invisible to every check that had been run: it compiles, links and passes the host-side tests, and fails only on the part, on any command over 20 bytes | **Closed** — `NRF_BLE_GQ_DATAPOOL_ELEMENT_SIZE` and `NRF_BLE_GQ_GATTC_WRITE_MAX_DATA_LEN` are taken from `protocol.h`, so the queue is sized from the protocol rather than alongside it | Structural: `sdk_config.h` includes `protocol.h`; the sizes cannot now disagree |
| D-37 | The Makefile's source list had never been exercised against a real SDK tree. It named `nrfx_power_clock.c`, which does not exist in nrfx 2.x, and omitted `nrf_section_iter.c`, `nrf_drv_power.c` and `utf.c`, which were on the include path but never compiled. Nordic's `Makefile.common` only **warns** about a source it cannot find | **Major**: the firmware could not be built as delivered — the first three faults are compile or link failures, and the warning meant the cause was in the middle of the output rather than at the end | **Closed** — the source list is corrected, and the Makefile now stops with the list of names it cannot find and what to check, rather than warning | The `firmware` workflow: a missing source is a hard error, so a recurrence cannot reach a green build |
| D-38 | `sdk_config.h`, written by hand, was missing seven keys the SDK's own modules expand into static assertions (`NRF_SORTLIST_CONFIG_LOG_ENABLED` and `_LOG_LEVEL`, `POWER_CONFIG_SOC_OBSERVER_PRIO`, `POWER_CONFIG_STATE_OBSERVER_PRIO`, the `APP_USBD_STRING_ID_*` and string descriptors, `NRF_SDH_BLE_GAP_DATA_LENGTH`) | **Major** as a build fault, and awkward to diagnose: the error surfaces in an unrelated SDK file, and `nrf_sortlist.h` needs its logging key present even with logging off because it expands the name through a **ternary in C code**, not through the preprocessor | **Closed** — every key is present, each with the comment saying which module asserts on it and why | The `firmware` workflow, which compiles every unit against the real SDK headers |

| ID | Defect | Severity | Status | Regression test |
|---|---|---|---|---|
| D-39 | The simulated target modelled **reset-and-run as reset-and-halt**: `monitor reset 0` left the core halted and silent. Writing the bring-up specification is what found it - the board was started and never said anything | **Major in the model** (the class of D-31 and D-35): the simulator contradicted the thing it stands for, so "start the firmware and check it is running" could not be demonstrated, and any test of it would have been measuring the simulator | **Closed** — a reset with the run argument resets and then runs, emitting whatever the firmware emits along its flow, exactly as a resume does. **Replaced by D-48** (2026-10-05): on a real probe `monitor reset 0` leaves the core halted, so this model was itself wrong and hid a driver defect | `test_a_running_target_produces_lines`, `test_a_halted_target_produces_none`, `TestItPasses` |

| ID | Defect | Severity | Status | Regression test |
|---|---|---|---|---|
| D-40 | `DEFAULT_SENSORS` is a module-level tuple of dataclasses holding mutable dicts, and every `SimulatedDongle` shared them. A test that changed one sensor's replies changed them for every simulator built afterwards | **Major in the test double**, and of the worst kind to diagnose: the tests it broke were in other files, and the failures described the sensor rather than the test that had altered it. Found by writing a test that silenced a sensor and watching six unrelated tests fail | **Closed** — a simulated dongle deep-copies the sensors it is given, so one simulator cannot poison another. The test that found it now models silence with a stub instead, which is the honest way to model a sensor the simulator does not have | `test_the_default_population_is_not_shared_between_simulators`, `TestASensorThatDoesNotAnswer` (4) |

| ID | Defect | Severity | Status | Regression test |
|---|---|---|---|---|
| D-42 | `RttClient._pump()` runs on the background reader thread and on the caller's thread (from `read()` and `read_lines()`), and it called `self._backend.rtt_poll()` **before** taking `self._lock`. Two pumps could therefore poll at once. The simulator's drain is check-then-pop, and on Python 3.9 CI it raised `IndexError: pop from an empty deque` in `test_a_line_already_waiting_is_not_a_reading` (PR #105, run 36668656206) | **Minor on hardware**, where two polls at once could split one RTT line between two callers; **major as a test-suite fault**, because it failed an unrelated PR's CI intermittently and looked like a flake. Found by reading that failure to its cause instead of re-running it | **Closed** — the poll is now taken under the client's lock with the rest of the pump. A deterministic test replaces the scheduler's luck: a backend that detects overlapping polls, driven from four threads; it counted 99 overlaps before the fix and 0 after | `TestConcurrency.test_the_backend_is_never_polled_twice_at_once` |
| D-43 | The TTi 1604 driver read the link with `Transport.read_raw()`, which waits for an end-of-message that a serial port never signals. On a real port every read timed out with the received bytes left in the transport's buffer, so connecting always failed - and the error blamed DTR and RTS. The unit tests passed because the mock transport signals end-of-message after every reply | **Critical** - the driver could not talk to any real meter. Found by comparing it with the reverted #106 driver and reproduced over pyserial's `loop://` (#115) | **Closed** - `Transport.read_available()` and `discard_input()` (CORE-FR-061); the driver reads with a fixed short poll it never varies (LL-07) and loops to its own deadline. A virtual-clock simulator is now given the read timeout (CORE-FR-062), and the simulator keeps the meter's reading rate, so a wait shorter than the meter's fails in the tests. The frequency gate, which the old 2 s settling time could not wait for, is allowed for (DMM-FR-032) | `TestTheSerialLink` (2), `TestStreamReading` (7), `test_the_ten_second_gate_is_waited_for`, `test_a_read_shorter_than_the_measurement_times_out` |
| D-44 | Two annunciator bits were at the wrong positions: Touch-Hold at bit 0 of the function byte and auto-range-set at bit 2 of the status byte, from a summary, where the manufacturer's note gives bit 1 for both. A Touch-Hold display was not reported as held | **Major** - a frozen reading could pass as live. Found by reading the manufacturer's note, now in `docs/dmm/reference/` | **Closed** - both moved to bit 1 | `TestTheManufacturersNote` (4) |
| D-45 | Every driver opened an input file named by a relative path - an S2-LP register file, a command document, a firmware build, an ELF image - relative to the working directory, and nothing resolved it against the specification or bench file that named it. Started outside the TestTools checkout, the normal case, 12 of 28 specification runs on the simulated bench errored before measuring anything (§14.3) | **Major** - a test errored for a reason unrelated to the thing under test, and only in the directory it is meant to be used from. Every test passed because each was run from the checkout | **Closed** - drivers declare their input files; the runner and bench resolve them beside the declaring file, then the working directory, then the checkout (AD-27, #116) | `test_a_shipped_specification_runs_the_same_from_outside_the_checkout` (14), `TestStepArguments` (3), `TestBenchOptions` (4) |
| D-46 | On the BLE command line, `--select` with anything but the exact advertised name failed: the scan's firmware filter matched by containment, then `select()` matched the name exactly, found nothing and parsed the text as an address - "not a BLE address". `cmd --addr` was accepted and never read. Found on hardware with sensor 5C1712 during #73, ticketed as #124 | **Major** - the advertised name carries the firmware version, so the name an operator knows never matched; the only working form was an address | **Closed** - `select` and `--select` resolve an address, a name or part of one through `select_by_name`, with an unfiltered rescan for another case; `cmd --addr` selects; `--addr` with `--select` exits 2 Confirmed on hardware 2026-10-04 (§14A, #129). | `TestChoosingASensor` (16; 13 fail before the fix) |
| D-47 | The event log named a record's source from a fixed table of driver packages. The Pico 2 thermometer was not in it, so its records read `bench`; the shared transports' lines read `bench` whatever instrument they carried; and two instruments of one driver - `probe` and `rtt` - were indistinguishable. Found in #126 | **Major** for a log whose purpose is to say which part of the bench did what: a supply's and a thermometer's lines could not be told apart, nor two J-Link links | **Closed** - each instrument carries a name, allocated by the specification and the bench, the specification winning, defaults per driver including `TEMP`; everything an instrument owns logs under it; clashes refused before connecting (AD-28) Confirmed on hardware 2026-10-04 (§14A, #129). | `SWE4-UT-EVENTNAMES` (21), `TestPerInstrumentNames` (15), `TestSourceNames` (18) |
| D-48 | `JLinkProbe.reset(halt=False)` sent `monitor reset 0` and recorded the target as running, but the J-Link GDB Server halts the core after `monitor reset` whatever the reset type, and nothing resumed it. Found on the bench in the hardware qualification (#176), ticketed as #177. The simulator hid it: D-39 had modelled `monitor reset 0` as reset-and-run | **Major**: a test that resets the target "running" and then talks to it finds a halted target, and the failure points at the radio, not the probe | **Closed** - `reset(halt=False)` resumes with `run()` (`-exec-continue`) after the reset; the simulator leaves the core halted after every reset type. Confirmed on hardware 2026-10-05 (§9.3) | `test_a_reset_without_halting_resumes_the_core`, `test_every_reset_type_leaves_the_core_halted` (2), `TestIsItRunning` |
| D-49 | Registers read straight after `JLinkProbe.reset()` were the ones GDB had cached before the reset. `monitor reset` and `monitor halt` go to the GDB Server, and GDB never sees them change the core. Found in the hardware qualification (#176, QS-01b, where the first PC read was `0x00000000`), ticketed as #178. The simulator hid it: it answered every register read from the core | **Major**: a register read after a reset, a common first step of a debug test, returned a value the core did not hold (ETB-SYS2-004) | **Closed** - `reset` sends `maintenance flush register-cache` after the reset; the simulator models GDB's register cache. Cause and fix confirmed on hardware 2026-10-05 (§9.4) | `test_registers_read_after_a_reset_are_the_reset_s`, `test_a_reset_flushes_gdb_s_register_cache`, `test_gdb_s_registers_are_stale_after_a_monitor_reset`, `test_gdb_reads_the_registers_again_when_the_target_stops` |
| D-50 | `NordicDongle.sample_command` timed its interval with `time.monotonic()`, which before Python 3.13 on Windows is `GetTickCount64()` at 15.6 ms. A command could be sent up to one tick before it was due and the recorded times were quantised to a tick. Found by `test_readings_are_spaced_by_the_interval` failing intermittently on the bench PC (CPython 3.11.1), ticketed as #214 | **Minor**: commands spaced up to 15.6 ms closer than the `interval` documented as the minimum, and times coarser than they appear | **Closed** - timed with `time.perf_counter()`, and the sleep repeated until the command is due (§10.4) | `test_readings_are_spaced_by_the_interval`, `test_no_command_is_sent_before_it_is_due_when_a_sleep_ends_early` |
| D-51 | `NordicDongle.open_link` made one attempt. A link the dongle ended with HCI reason 0x3E ("connection failed to be established") errored the step, although a command document's `connect` step tried the link up to three times. Found in the hardware qualification (#176): 2 of about 10 `open_link` calls failed so, each within a minute of `ECURESET HARD`, and the next attempt linked each time. Ticketed as #180 | **Minor**: a rerun succeeds, but a specification step errors for a reason that has nothing to do with the target | **Closed** in the simulator - `open_link` tries a link that fails to establish again, up to `CONNECT_ATTEMPTS` (3) in all, logging each failed attempt as a warning and a `ble_connect_attempt` record and in the session log; no other failure is retried; a `connect` step asks for one attempt per try, so the two retries do not multiply, and logs each failed try. `SimulatedSensor.not_established` reproduces the failure. Confirmed on hardware 2026-10-06 (§10.5): 6 of 18 links made just after `ECURESET HARD` ended with 0x3E, and each linked on the next attempt | `TestLinkNotEstablished` (7), `test_each_failed_connect_attempt_is_logged`, `test_a_connect_step_makes_no_more_attempts_than_it_is_allowed` |
| D-52 | `send_package` read an object's CRC only after writing all of it, and on a mismatch raised. 5C1712's SDK 15.2 bootloader, at a 30 ms interval with 20-byte pieces, lost one piece of each image's first data object, said so in its next Packet Receipt Notification (offset 0, CRC 0), and refused the object created again. Found in Kepler TX-1184 on bootloader V1.01.0000, which every V10 field unit runs. Ticketed as #271 | **Major**: no package could be sent to a V10 unit, so Kepler's field-upgrade test could not pass | **Closed** on hardware (§10.7) - every receipt is checked; at the first loss the image is sent again from its init packet, 0.15 s after each data create, doubled on each retry, up to 3 retries, each logged | `test_dfu.py` (`TestLostData`) |
| D-53 | `send_package` opened each bootloader link with one attempt, so a link the dongle ended with HCI 0x3E (failed to establish) errored the step; `open_link` had retried that since D-51 (#180), and #244 added the DFU link without it. Found in Kepler TX-1184 on `v0.02.0001`: both bootloader links in one run linked and were lost with 0x3E 0.15 s later. Ticketed as #275 | **Major**: an intermittent link failure ended a firmware update before any data was sent | **Closed** - each bootloader link that fails to establish is tried again through the loop `open_link` uses, up to `CONNECT_ATTEMPTS` (3), each attempt logged; a regression run on hardware (§10.8), where no bootloader link happened to fail | `test_a_bootloader_link_that_fails_to_establish_is_tried_again`, `test_each_failed_bootloader_link_is_in_the_session_log`, `test_a_bootloader_link_gives_up_after_the_attempts_allowed` (`test_dfu.py`, `TestSendPackage`) |

No open defects.

Notes on process effectiveness:

- **D-01 was not caught by the 237-test suite as it then stood**, because the
  vertical positions used in the fixtures happened never to produce the digitiser
  code that triggers it. It was caught by running the worked examples, which is
  why the examples are executed as part of the release check and not treated as
  documentation only.
- **D-06 would have survived any amount of functional testing**, because every
  function behaved correctly; only the report's claim about provenance was wrong.
  It was caught by writing a test that asked what the report *says*, not what the
  code *does*.
- **D-07 was found by actually running the suite with the extras removed**, rather
  than assuming the skip markers were complete. CORE-NFR-001 and CORE-NFR-003 are
  claims about a configuration nobody develops in, so they are only credible if
  that configuration is exercised. It now is, and the figures are in §4.1. The same
  reasoning produced the parsed check described in §7.2, since the extras-blocked
  run cannot see a module no test imports.
- **D-08, D-09 and D-10 are the same defect in three places**: a figure or a log
  that is wrong in a way nothing visibly fails on. Each was caught by writing the
  test that asks what is *reported*, not whether the code runs. D-09 in particular
  would have dropped every 16-bit trace write on real hardware while passing every
  functional test, because the simulator and the decoder agreed with each other.
- **D-11 and D-12 were defects in the test double, not the product.** Both made a
  real check vacuous: a condition that was ignored, and an envelope that could
  never trip. A simulator that is too permissive is worse than no simulator,
  because the suite reports success. They are recorded here as defects for that
  reason, and each now has a test asserting the behaviour the driver depends on.
- **Unit tests found what compiling could not.** D-27 and D-28 both compile
  perfectly. One made a loss-detection counter incapable of detecting loss; the
  other would have executed the tail of a truncated command. Neither is visible
  by reading, and neither would have been found by a bench session that did not
  happen to overflow a buffer or a queue. This is the argument for testing
  firmware logic on a host: the cases that matter are the ones that are awkward
  to provoke on the part.
- **Compiling found in twenty minutes what review had not found at all.** Seven
  defects, five of which stop the build outright, in code that had been read
  carefully twice. Two are worth singling out: D-23, where the SDK's
  critical-region macros are a brace pair and cannot contain a `return` - a rule
  invisible unless you have read the macro or the compiler tells you; and D-26,
  where the code would have compiled and failed on the first GATT discovery,
  which is the failure a bench engineer would have spent an afternoon on. The
  lesson is not subtle: **source that has never been near a compiler should be
  described as such, and getting it to a compiler is worth real effort.**
- **The version gap was informative rather than an obstacle.** SDK 15.2 lacking
  the GATT queue is precisely what exposed D-26: the compiler's complaint that a
  member did not exist prompted the question of what it is *for* in SDK 17.
- **D-15 is the defect this element was most likely to produce**, and the least
  likely to be noticed: a sensor advertising exactly to specification, failed by
  a limit it meets, because of the last bit of a double. It was found by a test
  written to assert that *correct* behaviour passes - the case that is easy to
  leave untested, since a suite full of deliberately wrong inputs never
  exercises it.
- **D-18 is the same lesson as D-11 and D-12 in the previous revision**: a test
  double that is quietly wrong makes a real check vacuous. Here a scan found two
  sensors instead of three, and every test that asserted "the sensors I expect
  are present" still passed, because they asserted on the two.
- **D-14 was found by checking the traceability matrix against the suite** — the
  matrix cited three tests that did not exist, because a module had been written
  and traced but never tested. The consistency checks of §4.1 do not catch that
  (they check identifiers, not test names), so this one was a manual cross-check;
  it is worth repeating per release.

## 16. Verdict against the pass criteria

| ID | Criterion | Result |
|---|---|---|
| PC-1 | All tests pass | **Pass** for `v0.05.0000`, from CI at `d267d95`, the release branch's base: 5 331 of 5 333 passed on each Linux leg and 5 333 of 5 333 on the Windows leg, 0 failed. The 2 Linux skips are the Windows-only tests named in §4.0.1. Every firmware CTest binary passed: 8 dongle, 4 PICO2 Test Board, 3 S2-LP kit (§4.0.1). At `v0.04.0000`: 4 750 of 4 752 on each Linux leg and 4 752 of 4 752 on the Windows leg (§4.0.2). At `v0.03.0000`: 4 555 of 4 557 on each leg (§4.0.3) |
| PC-2 | Statement coverage ≥ 90% | **Pass** for `v0.05.0000`: 95.52 % to 95.53 % across the four legs (§4.0.1). At `v0.04.0000`: 95.33 % to 95.36 % (§4.0.2). At `v0.03.0000`: 95.25 % to 95.31 % (§4.0.3) |
| PC-3 | Every requirement covered | **Pass**: see ETB-RTM-001 §18 |
| PC-4 | Injected skews recovered to < 0.1 sample interval | **Pass** — worst case 0.055 |
| PC-5 | Layering constraints hold | **Pass** |
| PC-6 | Work-product consistency checks hold | **Pass** |
| PC-7 | Every timing method recovers the injected 1.000 ms interval, except the host clock, which flags itself | **Pass** — §9.1 |
| PC-8 | No test requires a probe, target, debugger or GDB server | **Pass** for the default suite (§4.0.1 to §4.0.3, §4.1). The opt-in bench tests under `tests/bench` (SWE4-UT-DMMBENCH) need a meter and are outside it, by design |
| PC-9 | No module imports a third-party package at module level | **Pass** — §7.2 |
| PC-10 | Firmware and driver agree; firmware hygiene holds | **Pass** — §7.3 |
| PC-12 | Firmware unit tests pass; the firmware still compiles | **Pass** — §7.4 (8 of 8 dongle CTest binaries, `firmware.yml` run 47325489781; 8 of 8 again in run 48359489869 for `v0.05.0000`, §4.0.1), §7.5 |
| PC-11 | A simulated 100 ms sensor reads as 105 ms mean, 10 ms spread; a sensor that skips beacons is reported as missing them | **Pass** — §10.1 |

**Overall verdict: PASS**, subject to the bench confirmation items that cannot be
discharged without physical hardware:

- the VISA determination report §5.1, for the oscilloscope;
- `docs/jlink/JLink_Integration_Notes.md` §4, for the probe (JLINK-OPEN-01 to
  -04, of which the SWO timestamp scaling is the one that could change a
  reported figure);
- `docs/dmm/TTi1604_Notes.md` §5, for the multimeter (DMM-OPEN-01 … -08), by
  running `tests/bench/tti1604` and the front-panel check with a meter attached;
- `docs/ble/BLE_Dongle_Notes.md` §5, for the dongle. The firmware has unit
  tests (§7.4), **compiles** against real SDK headers (§7.5), and **builds,
  links and packages** against nRF5 SDK 17.1.0 in CI (§7.6). Since 2026-10-04 it
  has also **run on the bench dongle**: QS-01 over BLE (ETB-SYS5-002 §6.1), and
  the bench runs in §10.5 to §10.8. The items still open on silicon are those in
  the notes' §5.

## 17. Supplementary checks performed

These checks were made by hand on earlier revisions, up to 1.32. Their results
are those of that time, and they were not repeated for `v0.03.0000`,
`v0.04.0000` or `v0.05.0000`. The releases' results are in §4.0 and §5. The
extras-blocked run, for example, last gave 1 807 passed with the suite of that
time; the suite at `v0.03.0000` had 4 557 tests (§4.0.3), at `v0.04.0000`
4 752 (§4.0.2), and at `v0.05.0000` 5 333 (§4.0.1).

| Check | Result |
|---|---|
| `examples/01_capture_and_plot.py` | Runs; produces CSV, plot and hardcopy |
| `examples/02_channel_spread.py` | Runs; host-side skews match instrument-side delay on all pairs |
| `examples/03_period_and_jitter.py` | Runs; host and instrument period agree |
| `examples/04_run_bench_suite.py` | Runs; drives the shipped specification and writes a markdown report |
| `examples/05_jlink_firmware.py` | Runs against the simulated probe; flashes, verifies, reads RTT, variables and the call stack, and reports all four timing methods |
| `examples/06_ble_sensor.py` | Runs against the simulated dongle; scans, profiles advertising, connects and times replies on both clocks |
| `benchtools run specs/clock_skew.yaml --simulate` | 5 tests, all pass |
| `benchtools run specs/firmware_timing.yaml --simulate` | 6 tests, all pass in 1.01 s |
| The same against `benches/simulated.yaml --markdown` | Report written; FW-REQ-010/011/020/021 all pass, and the run is disclosed as simulated |
| The same against a bench whose `probe` alias is an oscilloscope | Exits 1 with `ERROR`: "the specification wants instrument 'probe' to be a JLinkProbe, but bench 'wrong' provides a Tek3014B" |
| `benchtools jlink info --resource sim://` and every other sub-command | All run; JSON on stdout |
| `benchtools run specs/sensor_ble.yaml --simulate` | 4 tests, all pass; measured 105 ms mean interval, 0 missed, 95 ms response |
| `benchtools ble --resource sim://` with every sub-command | All run; JSON on stdout, session log written |
| The same with a deliberately tightened limit | Exits 1, names the failing measurement and by how much |
| `benchtools` sub-commands `run`, `scope`, `drivers`, `backends` | All run |
| `python -m benchtools` | Runs |
| `benchtools` console script after `pip install -e .` | Installs and runs |
| Full suite with `matplotlib`, `pyvisa`, `pyyaml` and `pyserial` blocked | 1 807 passed, 40 skipped, 0 failed |
| `firmware/nordic_dongle/scripts/compile_check.sh` in `canembed/canembed-arm` | All six firmware units compile, 0 warnings, apart from four listed SDK 17-only lines (§7.5) |
| `ctest --test-dir build/firmware-tests` | 5 binaries, 131 cases, all pass in 0.01 s |
| `make SDK_ROOT=…` against SDK 15.2 | Drives a real build to the compile stage; stops only on files SDK 15.2 places elsewhere or lacks, which is the expected result for an SDK 17 project |
| Import with those extras blocked | Package imports; only the plot, VISA and YAML paths raise, each naming its extra |

---

## 18. Review & Approval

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
