<img src="../../assets/brand/svg/logos/embeddedtestbench-logo-compact.svg" alt="Embedded Test Bench" width="240">

# System Qualification Test

*Automotive SPICE® PAM v4.0 | SYS.5 — System Qualification Test*

---

## 1. Document Identification & Control

| Field | Value | Field | Value |
|---|---|---|---|
| **Document ID** | ETB-SYS5-001 | **Version** | [latest, §2](#2-revision-history) |
| **Project** | Embedded Test Bench | **Date** | [latest, §2](#2-revision-history) |
| **Status** | [by location, ETB-SUP1-001 §6.3](EmbeddedTestBench_SUP1_Quality_Assurance_Plan.md#63-document-status) | **Classification** | Internal |
| **Author** | Claude | **Reviewer** | Dermot Murphy |
| **Approver** | Dermot Murphy | **Related Process** | SYS.5 |

> Reviewer and Approver are the same person; see ETB-DEV-002.

---

## 2. Revision History

| Version | Date | Author | Description of Change |
|---|---|---|---|
| 0.1 | 2026-09-19 | Claude | Initial |
| 0.2 | 2026-09-23 | Claude | The multimeter replaces the deferred row in the bench-confirmation table, with open items DMM-OPEN-01…05. |
| 0.3 | 2026-10-04 | Claude | #176: first hardware campaign, reported in TB-SYS5-002. QS-01b, QS-09 and QS-10 added. §5.1 names the hardware specifications. §6 hardware column filled in. §7 and §8 updated from the results. |
| 0.4 | 2026-10-04 | Claude | #183: product renamed to Embedded Test Bench - document file name prefix `EmbeddedTestBench_`, identifier prefix `ETB-` (was `TB-`), product name in prose. Earlier revision rows keep the names in use when they were written. |
| 0.5 | 2026-10-05 | Claude | #204: Review & Approval table points to the merge of the pull request that last changed the document, which is the review and approval (ETB-SUP8-001 §5.7); no per-change signatures or dates. |
| 0.6 | 2026-10-05 | Claude | #194: the compact brand logo added above the title, the same line in every controlled document (ETB-SUP8-001 §6.3). |
| 0.7 | 2026-10-25 | Claude | #210: Version and Date in the identification table are links to the last revision history row, which holds them (ETB-SUP8-001 §6.2). |
| 0.8 | 2026-11-17 | Claude | #371: the Status cell links to the status rule, ETB-SUP1-001 §6.3. A document's status follows from where it is in the repository (Released, Agreed, In review, In work) and is not written in by hand. |
| 0.9 | 2026-11-17 | Claude | #377: Referenced Documents cite each controlled document at the version of its last numbered revision row, kept by `scripts/doc_versions.py` (ETB-SUP8-001 §6.2). |
| 0.10 | 2026-11-17 | Claude | #363: every system requirement is now named by a scenario. QS-01 adds -071 and -072; QS-02 adds -080 to -083; QS-08 adds -090. QS-11 (inspection: -013, -093, -095), QS-12 (PPK2, -026), QS-13 (serial capture, -037), QS-14 (PicoScope, -065) and QS-15 (PICO2 Test Board, -017) are added. QS-15 reads the temperature only: #131 removed humidity. §4.1 states the selection and regression rule. §8 records that the entry criterion was not met for the 2026-10-04 campaign. X2 counts against the 68 requirements. |
| 0.11 | 2026-11-17 | Claude | #364: QS-16 (advertising profile and firmware update over BLE: -054, -055), QS-17 (watch, control and warn: -085, -086) and QS-18 (a device plugin: -018) added for the system requirements #364 adds. |
| 0.12 | 2026-12-02 | Claude | #380: §5.1 names the scenarios whose hardware configuration is in `specs/qualification/`, and says where the others are or that they are not written yet. §6 lists QS-11 to QS-18, which have no recorded result in either configuration. §8 X2 counts against the 73 requirements: nine added since the campaign, never qualified. |
| 0.13 | 2026-12-04 | Claude | #445, review round 1 (PR #448): §7 BLE dongle row cites ETB-SWE4-002 §7.6, not §4.6. |
| 0.14 | 2026-12-08 | Claude | #457: QS-07 runs once on each firmware ETB-SYS2-047 allows on the S2-LP kit, and each run first checks which firmware the kit reports. On the project's kit firmware, the transmit must be refused by name. §5.1 names `qs07b_kit_firmware.yaml`; §6 records that the kit firmware run has no result. Found by the re-audit of `v0.04.0000` (#380, AUD-v0.04-06). |
| 0.15 | 2026-12-08 | Claude | #457, review round 1 (PR #461): F1 - QS-07: the kit firmware's transmit test cannot pass. It is met by an ERROR naming the firmware, and ends in FAIL if the transmit is reported as sent. |
| 0.16 | 2026-12-09 | Claude | #463: QS-07 - on the project's kit firmware the transmit must now be sent, as on ST's firmware: from V1.01.0000 (line protocol 2) the firmware transmits. The receive after it shows a receive after a transmit works (#179). |
| 0.17 | 2026-12-09 | Claude | #463, review round 1 (pre-push): QS-07 - the transmit test passes on the radio reporting the packet sent, not on its reception; the verdict row notes the kit tests passed on V1.01.0000 outside the campaign, partly verified (reception not shown). |
| 0.18 | 2026-12-09 | Claude | #246: QS-19 (the shaker: -066) added; §5.1 and §6 list it. Revised the same day for the owner's two-mode design (the shaker holds one sensor): QS-19 calibrates, then sets open loop and reads the reference against the stated uncertainty. |
| 0.19 | 2026-12-09 | Claude | #239: QS-20 (the Kepler reference run, release record RR11 of ETB-SUP8-001 §5.6) added: `scripts/kepler_reference.py` backs the J-Link sensor up, programs the Kepler firmware named for the release, runs a fixed subset of Kepler's automated set, restores the sensor and checks the restore. It qualifies no system requirement of its own. §4.1 selects it for every release from `v0.05.0000` and no hotfix; §5.1 and §6 list it. |
| 0.20 | 2026-12-09 | Claude | #239, review round 1 (PR #474): QS-20 - the probe's UICR ID and the sensor's `RD ID` are checked before anything is backed up or programmed. |
| 0.21 | 2026-12-14 | Claude | #488: §4.1, §6 and §8 - the qualification claim and the hardware campaign move to `v0.06.0000`, ETB-DEV-004 having been extended on the owner's decision of 2026-12-13; QS-20's first run was on 2026-12-10, its first as a release record is RR11 of `v0.05.0000`. |
| next | 2026-12-14 | Claude | #489: QS-11 inspects ETB-SYS2-093 as revised: every vendor file in the repository is listed in ETB-ACQ4-001 §4.6, and no ST source or documentation text is in it. |
| next | 2026-12-13 | Claude | #421, preparation only (owner, 2026-12-13: "Prep only now"): §5.1 lists the hardware specifications written for the `v0.05.0000` campaign (`qs12_ppk2_load.yaml`, `qs12b_ppk2_ammeter.yaml`, `qs14_picoscope.yaml`, `qs15_pico2_test_board.yaml`, `qs16_sensor_ble.yaml`, `qs16b_ble_dfu.yaml`, `qs17_watch_control.yaml`), `qs02_kepler_commands.yaml`'s `sensor_id` parameter, and the SYS.5 run sheet and `scripts/campaign.py`; §6 - QS-11 done at the desk on 2026-12-13 (-013 and -095 met, -093 not met: #489), QS-05 not performed: no independent engineer available (owner, 2026-12-13); QS-04 not performed: TDS3014B not used on this bench (owner, 2026-12-13: "The tds3014b is also unused by kepler"); QS-13 not performed: no USB serial device on the bench (owner, 2026-12-13: "There is no usb serial device or relay.  They are not needed by kepler and not yet implemented here."); §5.1 and §6 point QS-12 and QS-14 to QS-17 to the new specifications and their simulated outcomes, pinned in `tests/test_campaign.py`, and §5.1 states which of them are expected not to pass on the simulated bench. ETB-DEV-004 unchanged. |
| next | 2026-12-13 | Claude | #421, review round 1 (pre-push): §5 QS-12 to QS-17 name the new specifications; QS-13 not performed; §5.1 lists the specifications expected not to pass on the simulated bench, and why; §6 rows QS-12 and QS-15 to QS-17 point to their simulated outcomes. |
| next | 2026-12-16 | Claude | #421, merging `develop` after the `v0.05.0000` release: §5.1 and §6 - the campaign prepared is that of `v0.06.0000` (ETB-DEV-004 extended on 2026-12-13, #488). §6 QS-11: ETB-SYS2-093 inspected again on 2026-12-16 as revised by #489, met. |

---

## 3. Purpose & Scope

### 3.1 Purpose

This document says how the assembled bench is shown to meet the system
requirements of ETB-SYS2-001, and records what remains to be shown.

### 3.2 Referenced Documents

| Document ID | Title | Version |
|---|---|---|
| ETB-SYS2-001 | Embedded Test Bench System Requirements Specification | 0.22 |
| ETB-SYS3-001 | Embedded Test Bench System Architecture | 0.16 |
| ETB-SYS4-001 | Embedded Test Bench System Integration & Integration Test | 0.20 |
| ETB-SWE6-001 | Embedded Test Bench Software Qualification Test | 0.15 |
| ETB-SWE4-002 | Embedded Test Bench Unit Verification Report | 1.122 |
| ETB-TMPL-002 | Embedded Test Bench Test Case Specification — Template | 0.8 |
| ETB-RTM-001 | Embedded Test Bench Traceability Matrix | 1.118 |
| ETB-SYS5-002 | Embedded Test Bench System Qualification Test Report | 1.19 |

### 3.3 Scope

The whole bench, operated as an engineer operates it, against the requirements
of ETB-SYS2-001.

---

## 4. Qualification Strategy

Qualification is a set of **end-to-end scenarios**, each one a thing an engineer
would actually do, run on the bench and recorded. A scenario qualifies several
requirements at once, because that is how they are used.

Each scenario is run in two configurations:

| Configuration | What it shows | What it cannot show |
|---|---|---|
| **Simulated** — every instrument simulated | That the scenario is expressible, that the software executes it, that the report is complete | Anything about instrument behaviour |
| **Hardware** — real instruments and a real target | That the bench measures what it claims to | — |

A requirement is **qualified** only by the hardware configuration. The simulated
run is a precondition for attempting the hardware one, not a substitute for it.
§6 therefore reports two columns, and they do not currently agree.

Every system requirement is named by at least one scenario, and the scenario
that qualifies each one is listed in ETB-RTM-001, section "System Requirements to Qualification Scenarios" (#363).

### 4.1 Selection and Regression (SYS.5.BP2)

| When | Scenarios selected |
|---|---|
| A release that makes the qualification claim (from `v0.06.0000`; it was `v0.05.0000` until ETB-DEV-004 was extended on 2026-12-13) | Every scenario, in the hardware configuration, against the requirements as they stand at that release |
| Any other release | Every scenario in the simulated configuration (through the suite); in hardware, every scenario whose requirements, elements or instruments changed since the last hardware campaign. Under ETB-DEV-004, `v0.04.0000` and `v0.05.0000` perform none in hardware |
| A requirement added or changed | The scenario that names it, and a new scenario where none can show it (ETB-SUP10-001 §5, step 2) |
| Every release from `v0.05.0000`, not a hotfix | QS-20, the Kepler reference run, in hardware: the release record RR11 (ETB-SUP8-001 §5.6, #239) |

The selection for a release is recorded in its qualification report
(ETB-SYS5-002 or its successor).

---

## 5. Qualification Scenarios

### QS-01 — Sensor bring-up, end to end

The scenario in `specs/sensor_bringup.yaml`: power the target at 3.2 V with a
500 mA limit; check the dongle and refresh its firmware if needed; programme the
sensor firmware through the probe; read the sensor identifier from UICR
0x10001080 and render it as hex; start the sensor; confirm from RTT that it is
running; scan for BLE devices; connect to the one whose advertising name carries
that identifier; send `rd version`; confirm the version matches the manifest of
the image that was programmed.

*Qualifies:* ETB-SYS2-001, -002, -004, -015, -020, -021, -030, -031, -034, -036,
-040, -041, -045, -048, -049, -050, -070, -071, -072, -076, -078. The
specification carries the identifier read in one step into the scan and the
selection (-071), and states each expectation as a limit, a tolerance or an exact
text (-072).

### QS-02 — BLE command set as a document

Run `specs/sensor_commands.md` through `specs/sensor_commands.yaml`: each
heading a test, each row a step, delays and unasserted commands recorded as
skipped, timings at 10 ms resolution with the finer value retained, overall
pass only if no step failed.

*Qualifies:* ETB-SYS2-003, -042, -043, -044, -073, -074, -075, -076, -077, -080,
-081, -082, -083. The document's steps take each result in the order -080 sets,
take the sensor as a parameter and connect to it (-081), set their own timeouts
(-082), and expect a disconnection after `WR MODE` (-083).

### QS-03 — The supply refuses what it cannot honour

With the supply in each tracking mode in turn, attempt a per-channel write;
observe that the driver refuses, and that the supply's own behaviour on such a
write is what the simulator models. Then reset to the safe state from each mode.

*Qualifies:* ETB-SYS2-022, -023, -024, -025.

### QS-04 — A measurement with the scope

Configure channels, timebase and trigger; capture; measure period and the spread
in time of several channels crossing a threshold; compare against the same
quantity measured through the probe's timing methods.

*Qualifies:* ETB-SYS2-060, -061, -062, -063, -064.

### QS-05 — Evidence is sufficient to reproduce the run

Take a report produced by QS-01 on hardware, hand it to someone who was not
present, and have them reproduce the run from it alone.

*Qualifies:* ETB-SYS2-001, -015, -016, -078, -079.

### QS-06 — The bench refuses rather than invents

Provoke, in turn: an instrument missing from the bench; a transport that stops
answering mid-exchange; an unsupported memory width; a firmware version that
disagrees with its manifest; a command that gets no reply. Each must produce an
error naming what was asked and why it failed, and none must produce a value.

*Qualifies:* ETB-SYS2-003, -004, -032, -036, -094.

### QS-07 — Sub-GHz link

Programme and read back every S2-LP register, transmit and receive over the
link, and confirm that all data exchanged is logged.

Run it once for each firmware ETB-SYS2-047 allows on the kit, each run first
checking that the kit reports the firmware it was flashed with (#457):
- on ST's CLI firmware, the bench reports that the kit does not run the
  project's firmware, and every step above runs;
- on the project's kit firmware (`firmware/s2lp_kit`, at the version
  ETB-SVD-001 names), the bench reports that firmware by name and version,
  and that it can transmit. Every step above runs, as on ST's firmware: from
  V1.01.0000 (line protocol 2, #463) the firmware sends single packets. The
  receive comes after the transmit, so it also shows that a receive after a
  transmit works (#179). The transmit test passes when the radio reports the
  packet sent; that a receiver heard it is not part of it. Kit firmware V1.00 has no transmit; on it the
  transmit is refused by name and ends in ERROR, which does not meet this
  criterion.

*Qualifies:* ETB-SYS2-046, -047.

### QS-08 — Build and standards

The firmware builds from a clean checkout in CI with its flash and RAM figures
recorded, and the C source passes the coding-standard check.

*Qualifies:* ETB-SYS2-090, -091, -092. CI runs the host software on Linux, and
the bench PC runs it on Windows; the container is ETB-DOCK-001 (-090, by
analysis).

### QS-01b — Debug control and firmware state

Added in 0.3. QS-01's image may have no symbols, and without them there are no
variables by name and no source breakpoints. This scenario programmes an image
whose ELF is available, then:
- halts, steps and breaks at `main`;
- reads the call stack and a named variable;
- times start-up from `SystemInit` to `main` on the cycle counter, stating the
  resolution;
- checks the reported version against the manifest.

*Qualifies:* ETB-SYS2-002, -030, -031, -033, -035, -036, -041.

### QS-09 — Multimeter

Added in 0.3; no earlier scenario covered the multimeter. Run the opt-in bench
test `tests/bench/tti1604` (DMM-FR-080) against the real meter with its inputs
open: the link and key echo, frame decoding, the reading rate, the function and
range tour, the frequency gate, an open input on ohms as overrange, and local
and remote. Wire the references the test names to cover DC volts, resistance,
current and frequency against known values.

*Qualifies:* ETB-SYS2-051, -052, -053.

### QS-10 — Bench identity

Added in 0.3. Read every instrument once without changing anything, so one
report records each instrument's model, serial number and firmware. Run the
same specification again on the simulated bench.

*Qualifies:* ETB-SYS2-010, -011, -012, -014, -015, -016, -070, -078, -079, -084.

### QS-11 — Inspection and analysis of the bench as built

Inspect the repository and the simulators for the requirements a run cannot
show: the simulators model behaviour, not replies (ETB-SYS2-013, against
ETB-TMPL-001 T5 and the simulators' state); every vendor file in the
repository is listed in ETB-ACQ4-001 §4.6 and no ST source or documentation
text is in it (ETB-SYS2-093, against ETB-ACQ4-001 §4.2 and §4.6); every
system requirement traces to software requirements and to a test (ETB-SYS2-095,
by the traceability check and ETB-RTM-001).

*Qualifies:* ETB-SYS2-013, -093, -095.

### QS-12 — Current drawn by the target

Run `specs/qualification/qs12_ppk2_load.yaml` with the PPK2 supplying a known
load, and `qs12b_ppk2_ammeter.yaml` with the PPK2 in the line of an outside
supply: the average current over a window, the charge and the pulses,
against the load's known values; the voltage stays within the bench's
`voltage_limit`.

*Qualifies:* ETB-SYS2-026.

### QS-13 — A target's serial output

Not performed for `v0.06.0000`: there is no USB serial device on the bench
(owner, 2026-12-13). Where one is fitted, run `specs/serial_capture.yaml`
against a target printing on its UART through a USB serial adapter: every line is recorded in the run's evidence, the capture
ends at the expected pattern or at the window, and nothing is written to the
port.

*Qualifies:* ETB-SYS2-037.

### QS-14 — Analogue and logic together

Run `specs/qualification/qs14_picoscope.yaml`. With the PicoScope, capture a target's analogue signal and its logic lines in one
acquisition, and relate a logic edge to the analogue waveform on the one time
base; drive a stated stimulus from the signal generator into the target and
capture it.

*Qualifies:* ETB-SYS2-065.

### QS-15 — The reference test board

Run `specs/qualification/qs15_pico2_test_board.yaml` against the PICO2 Test Board: its identity,
its firmware version, its temperature against a reference, its LEDs set and read back,
and its generator's frequency measured by the PicoScope.

*Qualifies:* ETB-SYS2-017.

### QS-16 — Advertising profile and firmware update over BLE

Run `specs/qualification/qs16_sensor_ble.yaml` against a sensor on air: its advertising profile -
interval, spread, missed events - against the specified limits. Then update the
sensor's firmware over BLE from a DFU package through its bootloader
(`qs16b_ble_dfu.yaml`, the J-Link unit only), and confirm the version it
reports afterwards.

*Qualifies:* ETB-SYS2-054, -055.

### QS-17 — Watch, control and warn

Start `specs/qualification/qs17_watch_control.yaml` on real instruments: the safety warning is
shown before any instrument opens, and the run does not start without the
engineer's acknowledgement. Watch the run in the viewer, pause and resume it,
restart it from a chosen step, and abort it; teardown still runs, and every
request is in the event log.

*Qualifies:* ETB-SYS2-085, -086.

### QS-18 — A device plugin

Run `specs/kepler_version.yaml` with the Kepler plugin loaded from its folder:
the frames are decoded by the plugin's decoder, and the run record names the
plugin and its version.

*Qualifies:* ETB-SYS2-018.

### QS-19 — The shaker

Run `specs/shaker.yaml` with the shaker's exciter on the PICO2 Test Board's
generator and a reference accelerometer on it (`benches/bench_pc_shaker_calibrate.yaml`):
a calibration measured, valid and saved, then a stated velocity RMS at a
frequency set from it open loop and read by the reference within the
calibration's uncertainty; a setting beyond the bench's limits or the
calibration refused; the exciter stopped at the end. The warning needs the
engineer's acknowledgement. The use mode itself, with a device under test and
no reference (`benches/bench_pc_shaker.yaml`), has no independent measurement
to qualify against; the check is the calibration's uncertainty.

*Qualifies:* ETB-SYS2-066.

### QS-20 — The Kepler reference run

Run `scripts/kepler_reference.py` with the run file
`specs/qualification/kepler_reference_run.yaml` on the bench's J-Link sensor
(5C168B since 2026-12-04, #471): the firmware's SHA-256, the
innovateuk-sensor clone's commit and the sensor checked before anything is
opened; the ID word in the probe's UICR read and checked to be the sensor
named, and the sensor at the address named checked to answer `RD ID` with
it, both before anything is backed up or programmed; the sensor's `RD VERSION`, `RD SHA`, `RD ID` and `RD CONFIG`
recorded; the J-Link backup; the Kepler firmware named for the release
programmed with the sensor ID kept, and its version read back; a fixed subset
of Kepler's automated set run from the clone at the pinned ref; the sensor
restored from the backup whatever happened after it, and the four replies
checked against those recorded. The run's summary names the `benchtools`
version and commit, the Kepler plugin's ref, the innovateuk-sensor ref and
the firmware's SHA-256. The procedure is in `specs/qualification/README.md`.

*Qualifies:* no system requirement of its own: the qualification against the
product is a release record (RR11 of ETB-SUP8-001 §5.6), not a requirement of
ETB-SYS2-001 (#239's impact analysis). The run exercises what QS-01, QS-02
and QS-18 qualify, on the product's own tests.

### 5.1 Hardware specifications

The hardware configurations written so far are in `specs/qualification/`, run
against `benches/bench_pc.yaml`: QS-01 (`qs01_bringup.yaml`), QS-01b
(`qs01b_debug.yaml`), QS-02 (`qs02_kepler_commands.yaml` and `.md`), QS-03
(`qs03_supply.yaml`), QS-06 (`qs06a_missing_instrument.yaml`,
`qs06b_refusals.yaml`), QS-07 (`qs07_subghz_link.yaml` on ST's firmware,
`qs07b_kit_firmware.yaml` on the project's kit firmware), QS-10
(`qs10_bench_identity.yaml`) and QS-20 (`kepler_reference.yaml`,
`kepler_reference_restore.yaml` and `kepler_reference_run.yaml`, run by
`scripts/kepler_reference.py`). `specs/qualification/README.md` is the procedure,
including the owner's limits on the supply while a sensor is wired to it.

The other scenarios have no file there:
- QS-08 is the CI workflows in `.github/workflows/`, and QS-09 is the opt-in
  bench test `tests/bench/tti1604`;
- QS-11 is an inspection and has no specification;
- QS-18 and QS-19 name the specification in `specs/` they run, in their
  sections above;
- QS-05 is a reproduction by another engineer, and has no specification;
- QS-04 and QS-13 have none for this bench. The owner, 2026-12-13: "The tds3014b is also unused by kepler"
  and "There is no usb serial device or relay.  They are not needed by kepler and not yet implemented here.". Both are not performed in the `v0.06.0000` campaign.

For the hardware campaign of `v0.06.0000` (#421) these were added, each
checked on the simulated bench by `tests/test_campaign.py`: QS-12
(`qs12_ppk2_load.yaml`, the PPK2 supplying a known resistor with its pulses
marked on D0, and `qs12b_ppk2_ammeter.yaml`, the PPK2 in GPD-3303D CH1's line),
QS-14 (`qs14_picoscope.yaml`), QS-15
(`qs15_pico2_test_board.yaml`), QS-16 (`qs16_sensor_ble.yaml` and
`qs16b_ble_dfu.yaml`) and QS-17 (`qs17_watch_control.yaml`).
`qs02_kepler_commands.yaml` takes its sensor as the parameter `sensor_id`, so
that its `ECURESET HARD` goes to the J-Link unit only.

Four of them do not pass on the simulated bench, and are expected not to,
because the simulator's instruments are not the bench's wiring; the
hardware run is what judges them. `tests/test_campaign.py` pins each outcome:

- `qs12_ppk2_load.yaml`: ERROR. The simulated PPK2 draws its own profile
  (20 uA, with a 5 mA pulse of 5 ms every 100 ms), not a resistor's current,
  and has no limit to refuse 3.4 V against;
- `qs12b_ppk2_ammeter.yaml`: ERROR in setup. The simulated supply's CH2
  setpoint is 0 V, outside the window, so nothing is switched on;
- `qs16b_ble_dfu.yaml` as shipped: ERROR in setup. It names the J-Link unit,
  and the simulated sensor is 5C1712; with 5C1712's values it passes;
- `specs/integration/sit05_tracking.yaml` (ETB-SIT-05 and QS-03's tracking
  half): ERROR in setup. The simulated supply is in INDEPENDENT tracking with
  its output on.

The simulated run that §4 asks for before a hardware run is these outcomes,
not a pass.

The [SYS.5 run sheet](qualification/v0.06.0000_campaign/SYS5_Run_Sheet.md)
gives each scenario's wiring, steps, expected results, planned minutes, bench
day and safety notes, and `python scripts/campaign.py run <ID> --out <folder>`
performs it and keeps its evidence. Both come from
`specs/qualification/campaign_v0.06.0000.yaml`; the
[campaign's README](qualification/v0.06.0000_campaign/README.md) holds the
schedule and the decisions still open. Values the owner has still to decide
are TBD there, and the runner refuses a hardware run while one is.

---

## 6. Results

The hardware column is from the 2026-10-04 campaign; ETB-SYS5-002 has the
details and the evidence. QS-11 to QS-18 were added on 2026-11-17, after the
campaign, and have no recorded result in either configuration. Where the suite
runs a scenario's specification on the simulated bench, the table names the
test; that run is not recorded as a scenario result.

| Scenario | Simulated | Hardware (ETB-SYS5-002) |
|---|---|---|
| QS-01 Sensor bring-up | **Pass** | **Pass**, with a workaround for #177 |
| QS-01b Debug control | Expressible; the simulated target has no such symbols | **Fail**, 12 of 13 measurements: #178 |
| QS-02 BLE command document | **Pass** | **Pass** |
| QS-03 Supply | **Pass** | **Pass**, independent tracking only, outputs off (owner's limits) |
| QS-04 Scope measurement | **Pass** | Out of scope: the scope is not yet live. For `v0.06.0000`: not performed, TDS3014B not used on this bench (owner, 2026-12-13: "The tds3014b is also unused by kepler") |
| QS-05 Evidence sufficiency | Not applicable | Not performed: needs an engineer who was not present. For `v0.06.0000`: not performed, no independent engineer available (owner, 2026-12-13) |
| QS-06 Refuse rather than invent | **Pass** | **Pass** |
| QS-07 Sub-GHz link | **Pass** on ST's firmware. The run on the project's kit firmware (`qs07b_kit_firmware.yaml`, #457) has no recorded result. Its five kit tests passed on kit firmware V1.01.0000 on 2026-12-09, outside the campaign (`qualification/2026-12-09/463_kit_tx/`): partly verified, the radio reported the packet sent, and reception of a kit packet is not shown | **Error** on ST's firmware: receive after transmit (#179). The kit firmware run was added after the campaign and has no result (ETB-DEV-004) |
| QS-08 Build and standards | **Pass** | **Pass** |
| QS-09 Multimeter | Dry run only | **Fail** (#181) |
| QS-10 Bench identity | **Pass** | **Pass** |
| QS-11 Inspection and analysis | Not applicable: an inspection, with no run | Done at the desk for `v0.06.0000` (#421, [record](qualification/v0.06.0000_campaign/QS-11_Inspection.md)): -013 and -095 met on 2026-12-13; -093 met on 2026-12-16, as revised by #489 (not met on 2026-12-13, before the revision). The 2026-10-04 campaign's inspections of -013 and -093 are in ETB-SYS5-002 §7 |
| QS-12 Current drawn by the target | No scenario result recorded. `qs12_ppk2_load.yaml` and `qs12b_ppk2_ammeter.yaml` end in ERROR on the simulated bench, as expected (§5.1, `tests/test_campaign.py`) | Not performed: added after the campaign (ETB-DEV-004) |
| QS-13 Serial output | No scenario result recorded. The suite runs `specs/serial_capture.yaml` on the simulated bench (`tests/runner/test_integration_cases.py`) | Not performed: added after the campaign (ETB-DEV-004). For `v0.06.0000`: not performed, no USB serial device on the bench (owner, 2026-12-13: "There is no usb serial device or relay.  They are not needed by kepler and not yet implemented here.") |
| QS-14 Analogue and logic | No scenario result recorded. `qs14_picoscope.yaml` passes on the simulated bench (`tests/test_campaign.py`) | Not performed: added after the campaign (ETB-DEV-004) |
| QS-15 Reference test board | No scenario result recorded. `qs15_pico2_test_board.yaml` passes on the simulated bench (`tests/test_campaign.py`) | Not performed: added after the campaign (ETB-DEV-004) |
| QS-16 Advertising and update over BLE | No scenario result recorded. `qs16_sensor_ble.yaml` passes on the simulated bench, and `qs16b_ble_dfu.yaml` passes with the simulated sensor's values (`tests/test_campaign.py`) | Not performed: added after the campaign (ETB-DEV-004) |
| QS-17 Watch, control and warn | No scenario result recorded. `qs17_watch_control.yaml` passes on the simulated bench (`tests/test_campaign.py`) | Not performed: added after the campaign (ETB-DEV-004) |
| QS-18 A device plugin | No scenario result recorded. The suite runs `specs/kepler_version.yaml` with the Kepler plugin on the simulated bench (`tests/runner/test_kepler_simulated.py`) | Not performed: added after the campaign (ETB-DEV-004) |
| QS-19 The shaker | No scenario result recorded. The suite runs `specs/shaker.yaml` on the simulated bench (`tests/instruments/shaker/test_cli.py`) | Not performed: added after the campaign (#246). The driver's bench check of 2026-12-09 (`docs/aspice/qualification/2026-12-09/246_shaker/`) is evidence from another run, with a Kepler sensor as the reference |
| QS-20 Kepler reference run | No scenario result recorded. The suite runs `scripts/kepler_reference.py` on the simulated bench with a stand-in for the innovateuk-sensor clone (`tests/test_kepler_reference.py`) | Not performed in a campaign: added after the 2026-10-04 campaign (#239). First run on 2026-12-10 (`docs/aspice/qualification/2026-12-10/239_kepler_reference/`); the first as a release record is RR11 of `v0.05.0000` (ETB-SYS5-002) |

**44 of the 64 system requirements are qualified** (ETB-SYS5-002 §7). Before
this campaign, only ETB-SYS2-091 and -092 were.

---

## 7. Open Bench-Confirmation Items

Every item below must be closed by a recorded run against hardware before the
requirement it touches can be called qualified. They are held in each element's
own notes, where someone reading about that element sees them, and summarised
here.

| Group | Items | Held in | Touches |
|---|---|---|---|
| Oscilloscope | OPEN-01, OPEN-02 — VXI-11 device name, portmapper transport, hardcopy format, measurement settling, record length; SCPI spellings against the programmer manual | `docs/tek3014b/` VISA determination report §5.1 | ETB-SYS2-060…064 |
| J-Link | JLINK-OPEN-03 (OPEN-05) — SWO timestamp scaling. 01 and 02 closed and 04's figures recorded, 2026-10-04 (ETB-SYS5-002 §9) | `docs/jlink/JLink_Integration_Notes.md` §4 | ETB-SYS2-030…036 |
| BLE dongle | BLE-OPEN-02, -03 (OPEN-06) — behaviour under load, timestamp offset. BLE-OPEN-04 closed 2026-10-04 | ETB-SWE4-002 §7.6 | ETB-SYS2-040…045 |
| Power supply | PSU-OPEN-01…06 (OPEN-08) — `STATUS?` bit order and tracking bits, `ERR?` text, command interval, settling time, whether a slaved-channel setpoint is discarded silently | `docs/psu/GPD3303D_Notes.md` §5 | ETB-SYS2-020…025 |
| S2-LP | S2LP-OPEN-01…05 (OPEN-07) — the vendor firmware's reply text and error codes, board naming, register behaviour | `docs/s2lp/S2LP_Devkit_Notes.md` §7 | ETB-SYS2-046, -047 |
| Multimeter | DMM-OPEN-01…05 — the segment patterns beyond the ten digits, the continuity and diode reading formats, the echo's timing relative to the measurement stream, and whether a range change emits a frame taken under the previous setting | `docs/dmm/TTi1604_Notes.md` §5 | ETB-SYS2-051…053, ETB-SYS2-104 |

---

## 8. Entry and Exit Criteria

**Entry:** system integration complete per ETB-SYS4-001 §6, with every case in
ETB-SYS4-001 §5 performed and passed.

This entry criterion was **not met** when the 2026-10-04 campaign ran: no
integration case had been performed as one (ETB-SYS4-001 §8.1). The campaign ran
by the owner's decision of that time, and its results stand as recorded. They
were gathered with integration-level failures still possible, and three
scenarios did fail on integration-level defects (#178, #179, #181). From
`v0.06.0000` the criterion is met before the campaign, or a deviation is
recorded first (ETB-DEV-004 covers `v0.04.0000` and `v0.05.0000`).

**Exit:**

| # | Criterion | State |
|---|---|---|
| X1 | Every scenario in §5 passes in the hardware configuration | Not met. QS-01b, QS-07 and QS-09 fail on hardware; QS-04 is out of scope; QS-05 was not performed (ETB-SYS5-002 §10) |
| X2 | Every system requirement traces to a passing scenario | Not met. 44 of the 64 requirements of 2026-10-04 were qualified (ETB-SYS5-002 §7). ETB-SYS2-001 now holds 73: the nine added since the campaign (-017, -018, -026, -037, -054, -055, -065, -085, -086) have never been qualified (ETB-SYS5-002 §12, ETB-DEV-004) |
| X3 | Every item in §7 is closed by a recorded run | Not met |
| X4 | No open Critical or Major problem against a qualified requirement | Met |

This is milestone M6 in ETB-MAN3-001 §7, and it is the largest piece of work
remaining on the project.

---

## 9. Review & Approval

Review and approval of this document are not entered in this table. They are
given by the merge of the pull request that last changed the document, and that
merge is the record (ETB-SUP8-001 §5.7). The evidence is the pull request, its
CI result and its merge record: who merged it, when, and the merge commit. The
last row of the revision history names the issue, and the issue links the pull
request.

| Role | Name | Recorded by |
|---|---|---|
| Author | Claude | The commits in the pull request |
| Reviewer | Dermot Murphy | The merge of the pull request that last changed this document |
| Approver | Dermot Murphy | The merge of the pull request that last changed this document |
