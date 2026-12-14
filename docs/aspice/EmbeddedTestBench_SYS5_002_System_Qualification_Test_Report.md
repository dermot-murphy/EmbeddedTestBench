<img src="../../assets/brand/svg/logos/embeddedtestbench-logo-compact.svg" alt="Embedded Test Bench" width="240">

# System Qualification Test Report

*Automotive SPICE® PAM v4.0 | SYS.5 — System Qualification Test*

---

## 1. Document Identification & Control

| Field | Value | Field | Value |
|---|---|---|---|
| **Document ID** | ETB-SYS5-002 | **Version** | [latest, §2](#2-revision-history) |
| **Project** | Embedded Test Bench | **Date** | [latest, §2](#2-revision-history) |
| **Status** | [by location, ETB-SUP1-001 §6.3](EmbeddedTestBench_SUP1_Quality_Assurance_Plan.md#63-document-status) | **Classification** | Internal |
| **Author** | Claude | **Reviewer** | Dermot Murphy |
| **Approver** | Dermot Murphy | **Related Process** | SYS.5 |

> Reviewer and Approver are the same person; see ETB-DEV-002. The author is an
> AI assistant; see ETB-DEV-001.

---

## 2. Revision History

| Version | Date | Author | Description of Change |
|---|---|---|---|
| 1.0 | 2026-10-04 | Claude | #176: first hardware qualification campaign of the bench, run on the Windows bench PC. |
| 1.1 | 2026-10-04 | Claude | #183: product renamed to Embedded Test Bench - document file name prefix `EmbeddedTestBench_`, identifier prefix `ETB-` (was `TB-`), product name in prose. Earlier revision rows keep the names in use when they were written. |
| 1.2 | 2026-10-05 | Claude | #204: Review & Approval table points to the merge of the pull request that last changed the document, which is the review and approval (ETB-SUP8-001 §5.7); no per-change signatures or dates. |
| 1.3 | 2026-10-05 | Claude | #194: the compact brand logo added above the title, the same line in every controlled document (ETB-SUP8-001 §6.3). |
| 1.4 | 2026-10-25 | Claude | #210: Version and Date in the identification table are links to the last revision history row, which holds them (ETB-SUP8-001 §6.2). |
| 1.5 | 2026-11-17 | Claude | #371: the Status cell links to the status rule, ETB-SUP1-001 §6.3. A document's status follows from where it is in the repository (Released, Agreed, In review, In work) and is not written in by hand. |
| 1.6 | 2026-11-17 | Claude | #377: Referenced Documents cite each controlled document at the version of its last numbered revision row, kept by `scripts/doc_versions.py` (ETB-SUP8-001 §6.2). |
| 1.7 | 2026-11-17 | Claude | #363: §12 added: status at `v0.03.0000` against the 68 requirements of today. It lists the four added since the campaign, the hardware runs since and the requirements they bear on, and the fixes not yet requalified, and summarises the release. Review & Approval is now §13. |
| 1.8 | 2026-11-17 | Claude | #363, review round 1 (PR #399): §12.2 - the 2026-10-28 TTi run bears on -051 and -053, not -052; the 2026-11-16 row drops -073, which its README does not show. |
| 1.9 | 2026-12-02 | Claude | #380: §7 - the ETB-SYS2-095 row notes that ETB-RTM-001 §20, §21 and §23 to §25 now trace every system requirement; the campaign result is unchanged. §12 - 73 requirements: the nine added since the campaign (-017, -018, -026, -037, -054, -055, -065, -085, -086) have never been qualified (ETB-DEV-004). §12.5 records the selection for `v0.03.0000`: no scenario on hardware, and in simulation the CI runs on the tag. §12.1 - ETB-SYS2-037 has no hardware evidence: #247 was not tried on hardware. |
| 1.10 | 2026-12-07 | Claude | #410: §13 adds the qualification summary for `v0.04.0000` (ETB-SYS5-001 §4.1): no scenario run on hardware (ETB-DEV-004), the simulated runs, the requirements and elements changed since `v0.03.0000`, and the 73 requirements: 43 qualified and 4 partly qualified by results carried from the 2026-10-04 campaign (ETB-SYS2-047 now partly, its text having changed), 17 not qualified, 9 never assessed; none with a hardware result for the release. Review & Approval is now §14. |
| 1.11 | 2026-12-07 | Claude | #410, review round 1 (PR #453): F4 - §13.3 says what each figure counts and makes them add up to 73: 43 qualified, 4 partly qualified, 17 in the campaign and not qualified, 9 never assessed; 26 never qualified, not 29; the 20 of §12.4 explained. F17 - §13.4 shows ETB-DEV-004 §6 items 4 and 5 met. §13.4 item 5 cites the TDS3014B to the README and §3.3 only, and ETB-SVD-001 §7.1 item 4 for the PPK2 and serial capture only. F19 - §13.2, the dongle row adds #368 (1c020d5) and #427 (6536a27). §3.2 adds the documents §13 cites. |
| 1.12 | 2026-12-09 | Claude | #239: §3.1 - a release's qualification summary is headed ``Qualification Summary for `v<version>` ``, and from `v0.05.0000` holds `Kepler Reference Run`, the release record RR11 of ETB-SUP8-001 §5.6, with what it records; a hotfix makes no RR11. |
| 1.13 | 2026-12-09 | Claude | #239, review round 1 (pre-push): §3.1 - the `Kepler Reference Run` heading need only start with that text, and RR11 is the run of `specs/qualification/kepler_reference.yaml`, checked once it exists. §3.2 - ETB-SUP8-001 added. |
| 1.14 | 2026-12-09 | Claude | #239, review round 2 (pre-push): §3.1 - a missing Kepler reference specification fails RR11 once a release from `v0.05.0000` is tagged. |
| 1.15 | 2026-12-09 | Claude | #239, part 3: §3.1 - RR11 is checked for every release from `v0.05.0000`, with no wait for the specification; it records the run of `scripts/kepler_reference.py` (QS-20) on the J-Link sensor (5C168B since 2026-12-04, #471), with each item of the Kepler subset. |
| 1.16 | 2026-12-10 | Claude | #471: §3.1, §4.2 - the J-Link moved to 5C168B on 2026-12-04; the approval for destructive tests goes with the J-Link unit, by role (owner, 2026-12-10). The campaign's record is unchanged. |
| 1.17 | 2026-12-14 | Claude | #488: §14 adds the qualification summary for `v0.05.0000` (ETB-SYS5-001 §4.1). No scenario is run on hardware but QS-20, the Kepler reference run (§14.6, RR11): ETB-DEV-004 is extended to `v0.06.0000` (owner, 2026-12-13). It records the simulated runs, the requirements and elements changed since `v0.04.0000`, and the ten bench runs since, as evidence. QS-04 and QS-13 cannot be run on this bench (owner, 2026-12-13). It counts the 74 requirements: 42 qualified and 4 partly qualified by results carried from the 2026-10-04 campaign (ETB-SYS2-093 no longer counted qualified: #489), 18 assessed and not qualified, 10 never assessed (ETB-SYS2-066 added); none has a hardware result for the release. Review & Approval is now §15. |
| 1.18 | 2026-12-14 | Claude | #488, local review round 1: §14.3 excludes this release's RR11 folder from its list; §14.6 gives the dongle firmware, the other sensors CH2 powered, and that accepting attempt 2 is the record's judgement |
| 1.19 | 2026-12-14 | Claude | #488: §14.4 - ETB-DEV-004 §7 is narrowed to the instruments the bench has (owner, 2026-12-14). |

---

## 3. Purpose & Scope

### 3.1 Purpose

This report records the first run of ETB-SYS5-001's qualification scenarios on
real hardware. For each of the 64 requirements in ETB-SYS2-001 it states
whether the requirement is **qualified**, and on what evidence. ETB-SYS5-001
says how qualification is done; this report says what happened when it was.

Each release adds its qualification summary (ETB-SYS5-001 §4.1) as a section
headed ``Qualification Summary for `v<version>` ``. From `v0.05.0000`, that
section holds a heading that starts with `Kepler Reference Run`, so that it
can carry the verdict (for example `Kepler Reference Run: **PASS**`): the
release record RR11 of ETB-SUP8-001 §5.6 (#239). It records the run of
`scripts/kepler_reference.py` (QS-20 of ETB-SYS5-001) on the bench's J-Link
sensor (5C168B since 2026-12-04, #471), backed up before and restored after:
the Kepler firmware named for the release and its SHA-256, the
innovateuk-sensor ref, the plugin ref, the `benchtools` version, the run's
folder under `docs/aspice/qualification/`, the result of each item of the
Kepler subset, and the restore check. `scripts/release_records.py` looks for
both headings on the release pull request of every release from
`v0.05.0000`, and fails RR11 if `specs/qualification/kepler_reference.yaml`
is missing. A hotfix makes no RR11.

### 3.2 Referenced Documents

| Document ID | Title | Version |
|---|---|---|
| ETB-SYS2-001 | Embedded Test Bench System Requirements Specification | 0.22 |
| ETB-SYS5-001 | Embedded Test Bench System Qualification Test | 0.21 |
| ETB-SWE4-002 | Embedded Test Bench Unit Verification Report | 1.122 |
| ETB-SUP9-001 | Embedded Test Bench Problem Resolution Management Plan | 0.19 |
| ETB-DEV-004 | Embedded Test Bench Deviation Record — System Integration and Qualification on Hardware | 0.7 |
| ETB-MAN3-002 | Embedded Test Bench Release Progress and Risk Review Record | 0.12 |
| ETB-MAN5-001 | Embedded Test Bench Risk Management Plan | 0.22 |
| ETB-SVD-001 | Embedded Test Bench Software Version Description | 0.17 |
| ETB-SUP8-001 | Embedded Test Bench Configuration Management Plan | 0.45 |
| ETB-SYS4-001 | Embedded Test Bench System Integration & Integration Test | 0.20 |
| `specs/qualification/README.md` | Hardware qualification procedure | — |

### 3.3 Scope

**In scope:** the assembled bench on the Windows bench PC:
- the Nordic PCA10059 BLE dongle;
- the S2-LP kit;
- the GPD-3303D supply;
- the TTi 1604 multimeter;
- the J-Link on Kepler sensor 5C1712 (5C168B since 2026-12-04, #471);
- the Raspberry Pi Pico 2 thermometer (identity only);
- the runner and the reports it writes.

**Out of scope**, by the owner's ruling on 2026-10-04 (#176):

| Excluded | Why | Affects |
|---|---|---|
| Oscilloscope, TDS3014B | Not yet live on the bench | QS-04; ETB-SYS2-060 to -064; OPEN-01, OPEN-02 |
| SHT30-D temperature measurement | The module is not yet wired | PICO-OPEN-02, -03 |
| The content of the Kepler sensor's radio frames | Sensor firmware behaviour, not the bench's | `specs/kepler_version.yaml`, which fails against firmware V11.00.0000-95 because the VERSION frame appends the SHA to the version |

---

## 4. Test Environment and Configuration

### 4.1 Bench

`benches/bench_pc.yaml`. The ports were matched to USB serial numbers before
the first run.

| Alias | Instrument | Identity recorded in the reports | Resource |
|---|---|---|---|
| `probe` | SEGGER J-Link OB-SAM3U128-V2-NordicSem | S/N 682395790, firmware "J-Link ARM V8 compiled Nov 28 2014", hardware V8.00 | `jlink://` (GDB Server V9.42) |
| `dongle` | Nordic PCA10059 | firmware 1.4.0, built local:Sep-29-2026T11:41:48, protocol 1.4 | COM10, USB `D7FA0F34C85A` |
| `psu` | GW Instek GPD-3303D | SN GER916893, firmware V1.09 | COM11, FTDI `A105X5XCA` |
| `dmm` | TTi 1604 | (the meter reports no identity) | COM13, FTDI `A9LQ0R81A` |
| `s2lp` | NUCLEO-L053R8 with STEVAL-FKI433V2, ST CLI firmware | board STEVAL-FKI433V2, firmware 80 | COM4, ST-LINK `066CFF515055657867182645` |
| `temp` | Raspberry Pi Pico 2, `firmware/pico2_test_board` | V1.00.0000 (5c80ae7) | COM14, USB `AC5483CD0798FB0B` |

### 4.2 Target

Kepler sensor **5C1712**, nRF52840 AAD0, BLE address `D1:8D:3B:4C:19:96`. It
was the sensor approved for destructive tests then: the J-Link unit. The
J-Link moved to 5C168B on 2026-12-04 (Kepler TX-1255), and the approval goes
with it, by role (owner, 2026-12-10, #471). Its firmware on arrival was
`V11.00.0000-95-gc051f3665`.

Before QS-01 the whole code flash and UICR were read back with nrfjprog
(SHA-256 `9b2b5406…dc1d`). After QS-01b they were restored from that backup,
and the readback was compared byte for byte with it: **identical**. The sensor
then answered `RD VERSION` with `V11.00.0000-95-gc051f3665` again.

| Image | Used by | Manifest |
|---|---|---|
| `KAPPAX_PCB_V4X_Production_APP_PLUS_SD_V10.01.2000.hex` (archive) | QS-01 | `specs/qualification/firmware/v10.01.2000` |
| `KAPPAX_APP_SDK17_PCB_V4X_RELEASE-plus-bl-and-softdevice.hex`, `V11.00.0000-96-g25a54b97a`, with its ELF | QS-01b | `specs/qualification/firmware/v11.00.0000-96` |

### 4.3 Host and software

| Item | Value |
|---|---|
| Host | Windows 10 Pro 10.0.19045, bench PC |
| Python | 3.11 (`C:\compilers\python\python311`) |
| benchtools | `develop` at 8745599, plus the qualification specifications of #176 |
| GDB | Arm GNU Toolchain 14.2 `arm-none-eabi-gdb` |
| J-Link software / nrfjprog | V9.42 / 10.24.2 |

### 4.4 Constraints imposed during the campaign

Kepler sensor 5C1712 is wired to the supply's outputs, so the owner set these
limits:
- no supply output is switched on;
- the supply stays in INDEPENDENT tracking;
- every setpoint stays between 2.8 V and 3.3 V.

The limits were first stated as "no output energised", before QS-01. The
tracking and setpoint limits followed during QS-03, when the owner stopped a
request to set series tracking. One earlier QS-03 run had written 1.5 V,
2.5 V and 0 V setpoints, all with the outputs off. It is kept as
`attempts/qs03_attempt1_outofrange_setpoints.*` and is **not** used as
evidence. The supply was left at CH1 3.3 V and CH2 3.0 V, outputs off, as the
owner asked.

---

## 5. Verification Measures

### 5.1 Strategy

As ETB-SYS5-001 §4: end-to-end scenarios, each qualifying several requirements.
A requirement is qualified only by the hardware configuration. Requirements
whose method in ETB-SYS2-001 is Inspection (I) or Analysis (A) are qualified by
that method, recorded in §7.

Where a requirement is that the bench **refuses**, the test is written to end
in ERROR, and its name says "(expected ERROR)". Such an ERROR, with a message
naming what was asked and why, is the pass. A specification cannot assert
"this step errors", so §6 reads each one.

### 5.2 Scenarios run

QS-01b, QS-09 and QS-10 are new; ETB-SYS5-001 version 0.3 adds them. QS-01b
was added because QS-01's image has no ELF. QS-09 was added because no
scenario covered the multimeter. QS-10 was added because no scenario recorded
every instrument's identity in one report.

| Scenario | Specification | Configuration |
|---|---|---|
| QS-01 Sensor bring-up | `specs/qualification/qs01_bringup.yaml` | Hardware |
| QS-01b Debug control and firmware state | `specs/qualification/qs01b_debug.yaml` | Hardware |
| QS-02 BLE command document | `specs/qualification/qs02_kepler_commands.yaml` and `.md` | Hardware |
| QS-03 Supply state and safe state | `specs/qualification/qs03_supply.yaml` | Hardware, independent only (§4.4) |
| QS-04 Scope measurement | — | Out of scope (§3.3) |
| QS-05 Evidence sufficiency | — | Not performed (§6.6) |
| QS-06 Refuse rather than invent | `qs06a_missing_instrument.yaml`, `qs06b_refusals.yaml` | Hardware |
| QS-07 Sub-GHz link | `specs/qualification/qs07_subghz_link.yaml` | Hardware |
| QS-08 Build and standards | CI, `.github/workflows/` | CI on `develop` |
| QS-09 Multimeter | `tests/bench/tti1604` (opt-in bench test, DMM-FR-080) | Hardware, inputs open |
| QS-10 Bench identity | `specs/qualification/qs10_bench_identity.yaml` | Hardware **and** simulated |

### 5.3 Evidence

Everything is in `docs/aspice/qualification/2026-10-04/`. For each run there
are an event log (`.events.jsonl`), a markdown report (`.md`), JSON (`.json`)
and JUnit XML (`.junit.xml`). Runs that were repeated keep their earlier
attempts under `attempts/`, with the reason in §6. The JSON `started` times are
UTC; the campaign ran from 17:35 to 19:56 BST.

---

## 6. Results by Scenario

### 6.1 QS-01 — Sensor bring-up: **PASS** (7 of 7)

Evidence: `qs01.*`.

| Measurement | Value | Limit |
|---|---|---|
| Identity valid before erase | 0 | = 0 |
| Sensor ID, read from UICR | 5C1712 | 000001 to FFFFFE |
| Validity byte after chip erase | 255 | = 255 (an invalid record, ETB-SYS2-049) |
| Image verified after flashing | 1 | = 1 (flash 14.7 s) |
| Sensor ID after restoring the record | 5C1712 | = 5C1712 |
| RTT lines within 20 s of reset and run | ≥ 1 (V10 banner, "VERSION: V10.01.2000 (08ba964c)") | ≥ 1 |
| Boards advertising that ID | 1 (`KAPPA_5C1712_V10.01.200`) | = 1 |
| `RD VERSION` over BLE | `V10.01.2000` | = manifest `V10.01.2000` |

**Attempts 1 to 3** (`attempts/qs01_attempt1..3.*`) ended in ERROR: nothing
was found on the air. Erase, flash, verify, identity restore and RTT passed
each time. With a 5 s, then 30 s, then 90 s scan, nothing advertised, though
RTT showed the sensor booting and then going quiet. An experiment
(`attempts/exp177_reset_run.*`) showed the cause:
- `probe.reset {halt: false}` leaves the core **halted** on a real J-Link;
- reset-and-halt followed by `probe.run` keeps it running: 28 RTT lines, and
  found by the scan with the probe still attached.

This is defect **#177**. The final QS-01 resets halted and then runs, a
workaround recorded in the specification.

### 6.2 QS-01b — Debug control and firmware state: **FAIL** (4 of 5; 12 of 13 measurements)

Evidence: `qs01b.*`.

| Measurement | Value | Limit | Result |
|---|---|---|---|
| Image verified | 1 (flash 17.0 s) | = 1 | PASS |
| Identity record kept | 0x12175C00 | as before | PASS |
| PC after `reset {halt: true}` | **0x00000000** | flash range | PASS (but wrong, see below) |
| PC after one instruction step | 0x00000A82 | reset PC ± 4 | **FAIL** |
| Halt at breakpoint on `main` | `main` | = main | PASS |
| Call stack: frames, innermost | 1, `main` | ≥ 1, `main` | PASS |
| `SystemCoreClock`, read by name | 64 000 000 Hz | = 64 000 000 | PASS |
| `SystemInit` to `main`, cycle counter | 22.359 ms, 1 430 990 cycles | 0.1 µs to 1 s | PASS |
| Resolution stated | 15.625 ns (one cycle at 64 MHz) | 1 ns to 1 µs | PASS |
| Found on the air after run | 1 | = 1 | PASS |
| `RD VERSION` over BLE | `V11.00.0000-96-g25a54b97a` | = manifest | PASS |

The reset vector in flash is `0x00000A81`. So the core's PC after reset is
0x00000A80, and the step to 0x00000A82 is correct. The first read, 0x00000000,
is stale: defect **#178**. The test is right to fail, and the failure is the
bench's. `attempts/qs01b_attempt1.*` passed only because it did not yet check
the PC.

### 6.3 QS-02 — BLE command document: **PASS**

Evidence: `qs02.*`, and the document's own report `qs02_document_report.md`.

The document returned 8 passed, 0 failed, 0 errors and 5 skipped. The skips
were one delay, two connects, one disconnect and one command with nothing
expected; each is recorded as skipped, not passed.

| Step | Result | Time (10 ms) |
|---|---|---|
| `RD VERSION`, `RD ID`, `RD SHA` | PASS | 40, 40, 30 ms |
| `RD TEMPERATURE`, `RD BATTERY` | PASS | 60, 90 ms |
| `RD BATTERY`, nothing expected, its own 2 s timeout | SKIP, reply recorded | 90 ms |
| `RD NO-SUCH-ITEM` | PASS (`NACK Invalid Command`) | 40 ms |
| `ECURESET HARD` → `<disconnect>` | PASS, drop timed | 4 120 ms |
| Reconnect, `RD VERSION` | PASS | 40 ms |

`attempts/qs02_attempt1.*` failed one check, `steps_skipped`, because the
specification expected six skips where the document has five: an error in
the specification, corrected before the final run.

### 6.4 QS-03 — Supply: **PASS** (4 of 4), independent tracking only

Evidence: `qs03.*`.

Every setpoint was read back from the supply itself (`VSET?` and `ISET?`), not
from the driver's memory. The only settings sent were `ISET1:0.100`,
`VSET1:2.800`, `VSET1:3.300`, `ISET2:0.200`, `VSET2:2.800`, `VSET2:3.000` and
`OUT0`.

| Check | Value |
|---|---|
| Tracking in force, read from `STATUS?` | independent |
| Output switch | off throughout |
| CH1: 2.8 V then 3.3 V, limit 0.1 A, read back | 2.8 V, 3.3 V, 0.10 A |
| CH2: 2.8 V then 3.0 V, limit 0.2 A, read back | 2.8 V, 3.0 V, 0.20 A |
| Output voltage and current, both channels | 0.0 V, 0.00 A (outputs off) |
| Safe state: output switch open, still independent | yes |

**Not performed, by owner decision (§4.4):** the series and parallel
refusals; the safe state reached from each tracking mode; switching an output
on.

### 6.5 QS-04 — Scope measurement: **out of scope** (§3.3)

### 6.6 QS-05 — Evidence sufficiency: **not performed**

This scenario needs someone who was not present to reproduce a run from its
report alone. No such person was available during the campaign. The
material for it exists: the QS-01 report names the specification, the bench,
every parameter, the image and manifest paths, and each instrument's identity,
and `specs/qualification/README.md` gives the procedure.

### 6.7 QS-06 — Refuse rather than invent: **PASS** (every outcome as required)

Evidence: `qs06a.*`, `qs06b.*`.

| Provocation | Outcome | Message (abridged) |
|---|---|---|
| A specification using `scope`, which the bench lacks | ERROR at setup, no step run | "uses instrument(s) 'scope', which the bench 'Bench PC (Windows)' does not define; it provides dmm, dongle, probe, psu, rtt, s2lp, temp" |
| The multimeter returned to local mode mid-session, then read | ERROR, no value | "no measurement from the 1604 within 3.0 s…" |
| `read_integer` of 16 bytes | ERROR | "read_integer takes 1 to 8 bytes, not 16" |
| `read_integer` with byte order `middle` | ERROR | "byteorder must be 'little' or 'big', not 'middle'" |
| Dongle firmware against a manifest saying 9.9.9, updating forbidden | ERROR | "not running the expected firmware and updating was not permitted: dongle runs 1.4.0…; the build is 9.9.9" |
| The same mismatch, compared and asserted | **FAIL**, not ERROR | `dongle_matches_manifest: 0 != required 1` (ETB-SYS2-003) |
| An RTT command nothing answers | ERROR | "RTT did not produce '^NEVER-ANSWERED$' within 3.0 s. Received: …" |

`attempts/qs06b_attempt1.*` had an argument name wrong in the specification:
`expected=` for `firmware=`. The bench refused it with a clear message
("could not be called as specified"). Corrected.

After QS-06b detached the probe, the sensor stopped advertising until
`nrfjprog --reset`. #95 already recorded this behaviour of a GDB attach to a
SoftDevice target. The procedure now ends any run that attaches the probe with
a reset.

### 6.8 QS-07 — Sub-GHz link: **ERROR** (4 of 5)

Evidence: `qs07.*`, `attempts/qs07_rx_only.*`.

| Check | Value | Result |
|---|---|---|
| Register file applied with reset to defaults, verified | 28 checked, 0 mismatched | PASS |
| Every register read | 123 registers | PASS |
| `SYNC0` written, read back, restored | 0x4E → 0x5A → 0x4E | PASS |
| Packet transmitted | 17 bytes, firmware error 0 | PASS |
| Receive after the transmit | ERROR: GPIO3 reads 0 after clearing IRQ_STATUS | **ERROR** |
| Receive alone (`--test`, no transmit first) | VERSION frame from 5C1712 | PASS |

The receive failure repeats whenever a transmit has come first: defect
**#179**. The two attempts that ended in a BLE connect error (reason 0x3E,
`attempts/qs07_attempt2.*` and `attempts/qs07_rx_only_attempt1.*`) are defect
**#180**: `open_link` makes a single attempt.

There is one S2-LP kit on the bench. The transmitted packet is shown to be
sent and logged, **not to arrive**: no second receiver was available.

### 6.9 QS-08 — Build and standards: **PASS**

GitHub Actions on `develop` at 8745599 (2026-10-04): `firmware`, `style`,
`lint`, `tests` and `bench` all succeeded. The `firmware` workflow also
succeeded on `main` at 7079bed.

### 6.10 QS-09 — Multimeter: **FAIL**

Evidence: `qs09.junit.xml`, `qs09_tti1604_bench_findings.md`, `attempts/qs09_*`.
Inputs were open; no references were wired, so the four reference tests
skipped.

| Run | Passed | Failed |
|---|---|---|
| 1 | 6: link, keys acknowledged, frames decode, reading rate, raw stream, local/remote | 4: function tour (frequency), every DC range, frequency gate, open ohms |
| 2, after a power cycle | 3: reading rate, raw stream, local/remote | 7 |

**Confirmed:**
- 0.398 s between readings;
- 10-byte frames between carriage returns;
- no NUL after a frame;
- remote and local mode behave as documented;
- keys echoed promptly in run 1, so the converter powers the interface.

**Failed:**
- The driver did not recognise the frequency function, though the meter's
  panel showed AC V Hz.
- After that the meter went silent or stopped echoing keys for the rest of
  the session.
- An open input on ohms was decoded as a blank display (`.`), not as
  overrange.

Defect **#181**.

### 6.11 QS-10 — Bench identity: **PASS** on hardware and simulated

Evidence: `qs10.*`, `qs10_simulated.*`.

The same specification ran on both benches. In the hardware report every
connected instrument is identified (§4.1). The simulated run is labelled
"(simulated)", with "Run against simulated instruments…" in markdown,
`"simulated": true` in JSON and the label in JUnit.
`attempts/qs10_attempt1..2.*` failed on two expectations of mine that were
wrong: a result path, and a frequency band expected of a radio with no receive
setup. Both corrected; the instruments were not at fault.

---

## 7. Results by Requirement

Results:
- **Q**: qualified.
- **P**: partially qualified; what is missing is stated.
- **NQ**: not qualified.
- **NP**: not performed.
- **OOS**: out of scope.

| Requirement | Method | Result | Evidence | Note |
|---|---|---|---|---|
| ETB-SYS2-001 | D | NQ | QS-01, QS-05 | Describe once and run: shown. Reproduction by another engineer (QS-05) not performed |
| ETB-SYS2-002 | T | Q | QS-01, QS-01b | RTT, memory and a named variable asserted in the same run as BLE results |
| ETB-SYS2-003 | T | Q | QS-06b, QS-02 | The same firmware mismatch is ERROR when refused, FAIL when asserted |
| ETB-SYS2-004 | T | NQ | QS-06b; #178 | Silence errors rather than repeating a value. But a stale PC was reported as read (#178) |
| ETB-SYS2-010 | T | NQ | QS-10 | Every listed instrument but the oscilloscope is on the bench and works |
| ETB-SYS2-011 | T | Q | QS-06a, all | Each run used a subset; a missing instrument stopped the run naming it |
| ETB-SYS2-012 | T | Q | QS-10 simulated; QS-01, QS-01b dry runs | |
| ETB-SYS2-013 | I | Q | `gpd3303d/simulator.py` | Models tracking and its refusals. Observation O1 |
| ETB-SYS2-014 | I | Q | `benches/bench_pc.yaml` | |
| ETB-SYS2-015 | T | Q | QS-10, QS-01 JSON | Model, serial number and firmware where reported. Observation O2 |
| ETB-SYS2-016 | T | Q | QS-10 simulated | Labelled in markdown, JSON and JUnit |
| ETB-SYS2-020 | T | NQ | QS-03 | Voltage and current limit set and read back. Switching an output on not exercised (owner, §4.4) |
| ETB-SYS2-021 | T | Q | QS-03 | Output voltage and current read back. 0 V, 0 A with outputs off |
| ETB-SYS2-022 | T | P | QS-03 | CC/CV and independent tracking read. Series and parallel decode unconfirmed (PSU-OPEN-06) |
| ETB-SYS2-023 | T | NP | — | Needs series or parallel tracking (owner, §4.4) |
| ETB-SYS2-024 | T | P | QS-03 | Safe state (output off) reached in independent. Not from the other modes, and not the 0 V setpoints of `reset()` |
| ETB-SYS2-025 | I | Q | `gpd3303d/psu.py` | Channels 1 and 2 only. Any other channel is refused |
| ETB-SYS2-030 | T | Q | QS-01, QS-01b | Two images programmed and verified |
| ETB-SYS2-031 | T | NQ | QS-01, QS-01b; #177, #178 | Halt, step, breakpoint and run work. Reset without halting leaves the core halted (#177). Registers read just after a reset are stale (#178) |
| ETB-SYS2-032 | T | Q | QS-01, QS-06b | Read and written by address, width and byte order. Bad width and order refused |
| ETB-SYS2-033 | T | Q | QS-01b | `SystemCoreClock` by name; call stack at `main` |
| ETB-SYS2-034 | T | Q | QS-01, QS-06b | RTT read and written. RTT lines logged in the run's event log |
| ETB-SYS2-035 | T | Q | QS-01b | 22.359 ms on the cycle counter, resolution 15.6 ns |
| ETB-SYS2-036 | T | Q | QS-01, QS-01b, QS-06b | Two images against their manifests, and a mismatch refused |
| ETB-SYS2-040 | T | P | QS-01, QS-10 | Address and name reported. Advertising data not part of the scan result in this campaign |
| ETB-SYS2-041 | T | Q | QS-01, QS-01b, QS-02 | |
| ETB-SYS2-042 | T | Q | QS-02 | |
| ETB-SYS2-043 | T | Q | QS-01 JSON | `dongle_us` with `host_us` kept |
| ETB-SYS2-044 | T | Q | QS-02 | Session in the event log and the document report |
| ETB-SYS2-045 | T | Q | QS-01 | Scanned for the ID read from UICR. Exactly one board |
| ETB-SYS2-046 | T | NQ | QS-07; #179 | Registers programmed, read and written; transmit sent; receive works alone. Receive after transmit fails (#179). Transmit not received (one kit) |
| ETB-SYS2-047 | I | Q | QS-07, QS-10 | The kit runs ST's CLI firmware; the bench never programmes it |
| ETB-SYS2-048 | T | Q | QS-01 | |
| ETB-SYS2-049 | T | Q | QS-01; ETB-SWE4-002 | An erased part reads 0xFF. Its rejection is unit-verified |
| ETB-SYS2-050 | T | Q | QS-01 | `5C1712` |
| ETB-SYS2-051 | T | NQ | QS-09; #181 | Volts in SI. Frequency failed; current and resistance not referenced |
| ETB-SYS2-052 | T | NP | — | Needs the front-panel Hold key with the meter in remote (DMM-OPEN-05) |
| ETB-SYS2-053 | T | NQ | QS-09; #181 | An open input on ohms read as blank, not overrange |
| ETB-SYS2-060 to -064 | T | OOS | — | Oscilloscope not live |
| ETB-SYS2-070 | T | Q | QS-10 | One specification, hardware and simulated benches |
| ETB-SYS2-071 | T | Q | QS-01 | Sensor ID read in one step, scanned for in a later one |
| ETB-SYS2-072 | T | Q | QS-01, QS-03 | Limit, tolerance and exact text, each shown as such |
| ETB-SYS2-073 | T | Q | QS-02 | |
| ETB-SYS2-074 | T | Q | QS-02 | 5 skipped, none counted as passed |
| ETB-SYS2-075 | T | Q | QS-02, QS-06b, QS-07 | PASS, FAIL and ERROR runs each as the rule says |
| ETB-SYS2-076 | T | Q | QS-02 document report | |
| ETB-SYS2-077 | T | Q | QS-02 | 10 ms in the report; microseconds in the event log |
| ETB-SYS2-078 | T | Q | all | Specification and bench named. Written to file |
| ETB-SYS2-079 | T | Q | all `.junit.xml` | |
| ETB-SYS2-080 | T | Q | QS-02 | |
| ETB-SYS2-081 | T | Q | QS-02 | `SENSOR_ID` variable; connect and disconnect as steps |
| ETB-SYS2-082 | T | Q | QS-02 | 2 s and 60 s step timeouts |
| ETB-SYS2-083 | T | Q | QS-02 | Disconnection after `ECURESET HARD` timed at 4.12 s |
| ETB-SYS2-084 | T | Q | all `.events.jsonl` | |
| ETB-SYS2-090 | A | NQ | §4.3 | Windows shown. Linux and a container on hardware not attempted |
| ETB-SYS2-091 | T | Q | QS-08 | |
| ETB-SYS2-092 | T | Q | QS-08 | |
| ETB-SYS2-093 | I | Q | header scan | No vendor copyright header in tracked source outside `docs/` |
| ETB-SYS2-094 | T | Q | QS-06 | Every refusal named what was asked and why |
| ETB-SYS2-095 | A | NQ | ETB-SYS2-001 §14; ETB-RTM-001 | Downward trace is by requirement group, not per requirement. ETB-RTM-001 has no ETB-SYS2 rows. This table is the first per-requirement trace to tests. *Since 2026-11-17 ETB-RTM-001 traces every system requirement: §20 to integration cases (#362), §21 to qualification scenarios (#363), and §23 to §25 to stakeholder needs, elements and software requirements (#364), checked by `tests/test_traceability.py`. The result recorded here is the campaign's; -095 has not been qualified again since (§12)* |

### 7.1 Summary

| Result | Count |
|---|---|
| Qualified | **44** |
| Partially qualified | 3 |
| Not qualified | 10 |
| Not performed | 2 |
| Out of scope | 5 |
| **Total** | **64** |

Before this campaign, 2 were qualified (ETB-SYS2-091 and -092).

---

## 8. Problems Found

Each problem is raised for resolution under ETB-SUP9-001.

| Issue | Severity | Problem | Blocks |
|---|---|---|---|
| #177 | Major | J-Link: `reset(halt=False)` leaves the target halted | ETB-SYS2-031 |
| #178 | Major | J-Link: registers read just after `reset(halt=True)` are stale (PC reads 0) | ETB-SYS2-004, -031 |
| #179 | Major | S2-LP: receive refused after a transmit in the same session (GPIO3 reads 0) | ETB-SYS2-046 |
| #180 | Minor | BLE dongle: `open_link` does not retry a link that fails to establish (0x3E) | — |
| #181 | Major | TTi 1604: frequency not recognised, meter lost afterwards, open ohms not reported as overrange | ETB-SYS2-051, -053 |

**Observations**, not raised as issues:
- **O1.** The simulated probe models neither defect #177 nor #178, and its
  chip erase does not clear UICR (QS-01 dry run). A simulator that does not
  share a real fault cannot catch it. This is how #177 and #178 passed SWE.4.
- **O2.** The markdown report's Instruments table has no serial-number column,
  though the JSON records the serial numbers (the J-Link's 682395790, the
  supply's GER916893).
- **O3.** Kepler sensor firmware V11.00.0000-95 appends its SHA to the version
  in the VERSION frame (§3.3). This is a finding for the sensor project, not
  the bench.

---

## 9. Bench-Confirmation Items Answered

Updated in each element's notes:

| Item | Before | After this campaign |
|---|---|---|
| JLINK-OPEN-01, Windows execution | Open | **Closed**: every probe scenario ran on Windows 10 |
| JLINK-OPEN-02, GDB/MI of the installed GDB | Open | **Closed**: `info`, stack, variable, breakpoint and step parsed from GDB 14.2 against a real target |
| JLINK-OPEN-04, RTT discovery and flash timing | Open | **Figures recorded**: flash and verify 14.7 s (V10) and 17.0 s (V11-96); chip erase 0.6 s; RTT output within 20 s of reset |
| BLE-OPEN-04, connection parameters | Open | **Closed**: `interval_us=30000` agreed with 5C1712 |
| DMM-OPEN-01, frame and terminator | Open | **Partly**: 10-byte frames between CRs, no NUL. Segment patterns beyond the digits still open (#181) |
| DMM-OPEN-07, the converter powers the interface | Open | **Closed**: keys acknowledged promptly (run 1) |
| PSU-OPEN-05, -06, series and parallel | Open | Not performed (owner, §4.4) |

---

## 10. Exit Criteria (ETB-SYS5-001 §8)

| # | Criterion | State |
|---|---|---|
| X1 | Every scenario in §5 passes in the hardware configuration | **Not met.** QS-01, -02, -03 (independent), -06, -08 and -10 pass. QS-01b, -07 and -09 do not. QS-04 is out of scope and QS-05 was not performed |
| X2 | Every system requirement traces to a passing scenario | **Not met.** 44 of 64 qualified (§7.1) |
| X3 | Every item in §7 is closed by a recorded run | **Not met.** 4 closed, 2 partly answered (§9) |
| X4 | No open Critical or Major problem against a qualified requirement | **Met.** The four Major problems block requirements that are recorded as not qualified (§8) |

## 11. Conclusion

The bench is qualified on hardware for:
- test definition, execution and evidence;
- programming, identifying and talking to a target over BLE;
- reading and setting the supply within the owner's limits;
- refusing what it cannot do.

It is **not yet qualified** for:
- reset-dependent probe control (#177, #178);
- transmit-then-receive on the S2-LP (#179);
- the multimeter beyond DC volts (#181).

Also outstanding:
- the scope and the SHT30, when they are live;
- the series and parallel supply checks, when the sensor is not wired to it;
- reproduction by an independent engineer (QS-05).

Once #177, #178, #179 and #181 are fixed, rerun QS-01b, QS-07 and QS-09 to
close their requirements.

---

## 12. Status at `v0.03.0000` Against the Current Requirements (#363)

Added 2026-11-17. This report records the campaign of 2026-10-04 against the 64
system requirements of that date. At `v0.03.0000` ETB-SYS2-001 holds 67. After
the release, #365 added ETB-SYS2-017 and #364 added -018, -054, -055, -085 and
-086, so the set now has 73. This section states where each change leaves the
qualification. It is the qualification summary for `v0.03.0000` (SYS.5.BP5),
brought up to date on 2026-12-02 (#380).

### 12.1 Requirements Added Since the Campaign

| Requirement | Added | Qualification run | Other hardware evidence |
|---|---|---|---|
| ETB-SYS2-017 (PICO2 Test Board) | #365, 2026-11-17 | None (QS-15) | The board has run on the bench since 2026-10-03 (ETB-SWE1-001 CON-09) |
| ETB-SYS2-018 (device plugins) | #364, 2026-11-17 | None (QS-18) | Kepler's decoders and register files loaded through the plugin interface in the run of 2026-11-15 to 2026-11-16 (§12.2) |
| ETB-SYS2-026 (current, PPK2) | #342, 2026-11-14 | None (QS-12) | The #342 bench check, 2026-11-14, nothing wired (`docs/ppk2/2026-11-14_bench_check`) |
| ETB-SYS2-037 (serial capture) | #247, 2026-10-28 | None (QS-13) | None. #247 was not tried on hardware: no USB serial adapter or device UART was connected (its closing comment, 2026-10-29) |
| ETB-SYS2-054 (advertising profile) | #364, 2026-11-17 | None (QS-16) | None recorded |
| ETB-SYS2-055 (firmware update over BLE) | #364, 2026-11-17 | None (QS-16) | The DFU runs of 2026-10-23 and 2026-10-28 (§12.2) |
| ETB-SYS2-065 (analogue and logic) | #200, 2026-11-13 | None (QS-14) | The #200 bench check, 2026-11-13 (ETB-SWE1-001 CON-11) |
| ETB-SYS2-085 (watch and control a run) | #364, 2026-11-17 | None (QS-17) | None recorded |
| ETB-SYS2-086 (safety warning) | #364, 2026-11-17 | None (QS-17) | None recorded |

None of these nine requirements has ever been qualified. Their qualification on
hardware is deferred to `v0.05.0000` by ETB-DEV-004.

### 12.2 Hardware Runs Since the Campaign

These runs were made to confirm defect fixes or new drivers, not as
qualification scenarios. They are evidence for the requirements named, not a
qualification of them. Each folder under `docs/aspice/qualification/` holds the
run's own records.

| Date | Folder | What ran | Requirements it bears on |
|---|---|---|---|
| 2026-10-06 | `2026-10-06/180_open_link_retry`, `60_prefix_timeouts` | The dongle's link retry (#180), timeouts by command prefix (#60) | ETB-SYS2-041, -082 |
| 2026-10-23 | `2026-10-23/` | DFU over BLE to an SDK 15.2 bootloader (#271, #275) | ETB-SYS2-041 |
| 2026-10-25, 2026-10-27 | `2026-10-25/`, `2026-10-27/` | S2-LP frames between receives (#293, #299) | ETB-SYS2-046 |
| 2026-10-28 | `2026-10-28/181_tti1604`, `274_dfu_piece_mtu` | The TTi 1604 after #181; DFU at minimum MTU | ETB-SYS2-051, -053, -041 |
| 2026-11-14 | `2026-11-14/` | The S2-LP kit's own firmware (#84); Kepler V10 frames (#335) | ETB-SYS2-046, -047 |
| 2026-11-15 | `2026-11-15/` | J-Link attach and halt (#349), a variable at address 0 (#352), J-Link from the container (#70) | ETB-SYS2-031, -033, -090 |
| 2026-11-15 to 2026-11-16 | `2026-11-16/325_kepler_v11_03` | The release regression run of Kepler's bench specifications on Kepler V11.03.0000 (#325). Its run folders are held in innovateuk-sensor; the README here records what ran | ETB-SYS2-041, -044, -046 |

### 12.3 Fixes Not Yet Requalified

The defects that failed QS-01b (#178), QS-07 (#179) and QS-09 (#181) are fixed
and merged, and the runs in §12.2 exercised the fixes. The scenarios themselves
have not been rerun. They are requalified at `v0.05.0000`, under ETB-DEV-004.

### 12.4 Summary for `v0.03.0000`

| Measure | Count |
|---|---|
| System requirements | 73 |
| Qualified on hardware in the 2026-10-04 campaign | 44 (§7) |
| Added since, never qualified | 9 (§12.1) |
| Not qualified for another reason | 20 (§7) |

The hardware qualification of all 73 is deferred to `v0.05.0000` by the owner's
decision (ETB-DEV-004).

ETB-SYS2-095 is among the 20. Its campaign note, that ETB-RTM-001 had no
ETB-SYS2 rows, no longer holds: ETB-RTM-001 §20, §21 and §23 to §25 now trace
every system requirement (§7). It has not been qualified again since.

### 12.5 Selection for `v0.03.0000`

ETB-SYS5-001 §4.1 has this report record the scenarios selected for each
release. The rule was written on 2026-11-17 by #363, after `v0.03.0000` was
tagged that morning, so it was not applied in advance. What was done for the
release:

| Configuration | Scenarios run for `v0.03.0000` |
|---|---|
| Hardware | None. No qualification scenario was run on hardware for this release; the runs in §12.2 were checks of defect fixes and new drivers, not scenario runs |
| Simulated | The CI runs on the tag push, 2026-11-17, all successful: `bench` (run 44057132025) ran `specs/sensor_bringup.yaml` and `specs/sensor_commands.yaml`, the specifications of QS-01 and QS-02, on `benches/simulated_bench.yaml`; `tests` (run 44057132180) ran the suite. The specifications in `specs/qualification/` were not run |

---

## 13. Qualification Summary for `v0.04.0000` (#410)

Added 2026-12-07. This is the per-release qualification summary that
ETB-SYS5-001 §4.1 requires, for `v0.04.0000`. The release is made under
ETB-DEV-004: no qualification scenario is run on hardware for it, by the owner's
decision of 2026-11-17 for the audit closure, "documents and a deviation only;
no hardware execution" (#380).

### 13.1 Selection for `v0.04.0000`

| Configuration | Scenarios run for `v0.04.0000` |
|---|---|
| Hardware | None. ETB-SYS5-001 §4.1: "Under ETB-DEV-004, `v0.04.0000` performs none in hardware". The one hardware run in the release interval is the #396 check of 2026-11-17 (`docs/aspice/qualification/2026-11-17/396_dongle_drop/`), made after the `v0.03.0000` tag to confirm a defect fix, on dongle firmware 1.9.0 from the fix branch; the release has 1.9.1. It is a check, not a scenario run. No other folder under `docs/aspice/qualification/` is dated after 2026-11-17 |
| Simulated | The CI runs on the push of `develop` at 3116450, from which `release/v0.04.0000` was branched, 2026-12-04, all successful: `bench` (run 47395406922, job `Simulated bench`) ran `specs/sensor_bringup.yaml` and `specs/sensor_commands.yaml`, the specifications of QS-01 and QS-02, on `benches/simulated_bench.yaml`; `tests` (run 47395407280) ran the suite; `lint` (run 47395406774) and `style` (run 47395407307) passed. The release branch adds to 3116450 only the version number and documents. The specifications in `specs/qualification/` were not run |

### 13.2 What Changed Since `v0.03.0000`

The requirements, read from ETB-SYS2-001 at the tag and at the release branch
head:

| Change | Requirements | Effect on the carried result |
|---|---|---|
| Added | ETB-SYS2-017, -018, -054, -055, -085, -086 | Never qualified (§12.1) |
| Text changed | ETB-SYS2-010: the bench now lists the PicoScope, PPK2, TTi 1604, PICO2 Test Board and a target's serial port; method I to T (#365) | None: it was not qualified (§7) |
| Text changed | ETB-SYS2-047: the kit runs either ST's CLI firmware or this project's kit firmware (#84), and the bench identifies which (#365) | The campaign's result covers ST's CLI firmware only. -047 is counted as partly qualified from this release. The kit firmware has run on the bench (2026-11-14, #84, §12.2), but no scenario has |
| Removed | None | — |

The elements on which the carried results rest, from
`git log v0.03.0000..HEAD` on each driver's and firmware's directory:

| Element | Changes | Carried results that rest on it |
|---|---|---|
| J-Link driver | #379 (pylint findings), #396 (GDB register view after `monitor`), #427 (documentation), #428 (`halt()` reports a buffered breakpoint stop; `monitor("go")` refused) | QS-01, QS-01b, QS-06b: -002, -030, -032 to -036, -048 to -050 |
| Dongle firmware 1.8.0 to 1.9.1, and its driver | #379 (lint and MISRA), #396 (`+drop` for lines the dongle could not send), #415 and #430 (advertised names holding a space), #425 (error codes renamed), #429 (simulator only), #368 (header trace lines of `cmd_args.c` and `script_run.py`, commit 1c020d5), #427 (trace lines of `cdc_acm.c` and `cdc_acm.h`, and the simulator's default build date, commit 6536a27) | QS-01, QS-01b, QS-02, QS-06b, QS-10: -003, -041 to -045, -073 to -083 |
| GPD-3303D driver | #379 (pylint findings) | QS-03: -021, -025 |
| S2-LP driver and kit firmware V1.00.0001 | #379 (pylint and MISRA findings), #368 (header lines) | QS-07: -047 |
| Runner | #379 (pylint findings), #431 (the console summary line says a run was simulated) | Every scenario: -011, -012, -016, -070 to -084 |
| TTi 1604 driver | None | — |

By the commit and issue descriptions, none of these changes removes or alters a
behaviour a carried result shows: #428, #415 and #430 correct cases the campaign
did not exercise (a buffered breakpoint stop, an advertised name holding a
space), #396 and #431 add output, and the others are lint, renames and header
lines. None has been run on hardware as a scenario. Each carried result is
therefore a result of the 2026-10-04 configuration (§4.3: `develop` at 8745599,
dongle firmware 1.4.0), not of `v0.04.0000`.

### 13.3 The 73 Requirements at `v0.04.0000`

| Status | Count | Requirements | Evidence |
|---|---|---|---|
| Qualified on hardware, result carried from the 2026-10-04 campaign | 43 | ETB-SYS2-002, -003, -011 to -016, -021, -025, -030, -032 to -036, -041 to -045, -048 to -050, -070 to -084, -091 to -094 | The scenario named for each in §7: QS-01, QS-01b, QS-02, QS-03, QS-06, QS-08 and QS-10, and the inspections of -013, -014, -025 and -093 |
| Partly qualified, result carried | 4 | ETB-SYS2-022, -024, -040 (§7); -047 (§13.2) | §7, QS-03, QS-01, QS-10 and QS-07 |
| Not qualified: assessed in the campaign and failed or incomplete | 10 | ETB-SYS2-001, -004, -010, -020, -031, -046, -051, -053, -090, -095 | §7. The fixes for #178, #179 and #181 are merged but the scenarios have not been rerun (§12.3) |
| Not qualified: in the campaign, not performed | 2 | ETB-SYS2-023, -052 | §7 |
| Not qualified: in the campaign, out of scope | 5 | ETB-SYS2-060 to -064 | §3.3: the TDS3014B is not on the bench |
| Never assessed: added since the campaign | 9 | ETB-SYS2-017, -018, -026, -037, -054, -055, -065, -085, -086 | §12.1 |
| **Total** | **73** | | |

**No hardware result for this release (ETB-DEV-004 §6 item 1): all 73.** No
scenario was run on hardware for `v0.04.0000` (§13.1).

**No hardware qualification result at all: 16.** The nine never assessed, the
two not performed and the five out of scope. Of the nine, five have other
hardware evidence that is not a qualification (-017, -018, -026, -055 and -065,
§12.1); -037, -054, -085 and -086 have none.

**Never qualified, even in part: 26 of 73.** The 17 that were in the campaign
and not qualified (10 failed or incomplete, 2 not performed, 5 out of scope)
and the 9 never assessed. With the 43 qualified and the 4 partly qualified
they make the 73: 43 + 4 + 17 + 9. ETB-DEV-004 §4 and #380 count 9 of 73: those
are only the requirements never assessed. §12.4 counted 20 not qualified at
`v0.03.0000`: those were the 17 and the 3 requirements then partly qualified
(-022, -024, -040), out of the 64 the campaign covered.

### 13.4 Release Verdict

`v0.04.0000` does **not** make the qualification claim. ETB-SYS5-001 §4.1 makes
that claim from `v0.05.0000`. Under ETB-DEV-004 the release is accepted without
a hardware qualification run, on these grounds:

| Condition of ETB-DEV-004 | State at `v0.04.0000` |
|---|---|
| §6 item 1: the report states which requirements have no hardware result for the release | Met: §13.3 |
| §6 item 2: a bench result used as evidence is cited with its date and run, not as a scenario performed | Met: §12.2, §13.1 |
| §6 item 3: the simulated qualification and the unit verification run on every change | Met for the release branch point: the CI runs in §13.1 |
| §6 item 4: ETB-RISK-001 stays open, and is reviewed at each release | Met. ETB-RISK-001 is Open in the register, ETB-MAN5-001 §6, and was reviewed at this release's risk review, ETB-MAN3-002 §6.7 (RR3), on 2026-12-07 |
| §6 item 5: a driver whose instrument is not on the bench says so in its documents, and no bench result is claimed for it | Met. The instruments not on the bench as the cases need them are the TDS3014B, the PPK2 with a load and a USB serial adapter (ETB-DEV-004 §4). Their documents say so: the README's instrument table gives the TDS3014B and the serial capture instrument as "Simulated only" and the PPK2 as checked with nothing wired to it; §3.3 of this report gives the TDS3014B as not yet live on the bench; ETB-SVD-001 §7.1 item 4 gives the PPK2 and the serial capture instrument as the record shows them, and does not name the TDS3014B, so the TDS3014B rests on the README and §3.3 only. No result is claimed for them: ETB-SYS2-060 to -064, which need the TDS3014B, are not qualified (§13.3), and ETB-SIT-01, -02, -15, -20 and -23 are not performed, as none of the 24 cases is (ETB-SYS4-001 §8.2) |
| Disposition: accepted, time-limited to `v0.05.0000`, planned for 2027-01-19 | In force. The hardware qualification of all 73 is #421 |

Exit criteria of ETB-SYS5-001 §8 at `v0.04.0000`: X1, X2 and X3 not met; X4
met. The only open problem on 2026-12-07 is #452 (severity S3, Dependabot still
ignores CStyleCheck), which is against no system requirement
(`gh issue list --state open --label bug`). #177 to #181 (§8) are closed.

---

## 14. Qualification Summary for `v0.05.0000` (#488)

Added 2026-12-14. This is the per-release qualification summary that
ETB-SYS5-001 §4.1 requires, for `v0.05.0000`. ETB-SYS5-001 §4.1 makes the
qualification claim from `v0.05.0000`. This release does not make it. The
owner decided on 2026-12-13, "Release v0.05.0000 now" (#488): #421, the
hardware campaign of SYS.4 and SYS.5, stays open and moves to the next release,
and ETB-DEV-004 is extended to `v0.06.0000`, tied to the next minor release
rather than to a date. No qualification scenario is run on hardware for this
release except QS-20, the Kepler reference run. ETB-SYS5-001 §4.1 selects it for
every release from `v0.05.0000`, as the release record RR11 (§14.6).

### 14.1 Selection for `v0.05.0000`

| Configuration | Scenarios run for `v0.05.0000` |
|---|---|
| Hardware | QS-20 only, the Kepler reference run (§14.6). It qualifies no system requirement of its own (ETB-SYS5-001 QS-20). No other scenario: ETB-DEV-004, extended to `v0.06.0000`. The ten bench runs of the release interval (§14.3) checked new drivers and defect fixes; none is a scenario run. QS-04 and QS-13 cannot be run on this bench (§14.4), and QS-05 cannot be performed: no independent engineer is available (owner, 2026-12-13, #488) |
| Simulated | The CI runs on the push of `develop` at d267d95, from which `release/v0.05.0000` was branched, 2026-12-13, all successful. `bench` (run 49153803941, job `Simulated bench`) ran `specs/sensor_bringup.yaml` and `specs/sensor_commands.yaml`, the specifications of QS-01 and QS-02, on `benches/simulated_bench.yaml`. `tests` (run 49153803832) ran the suite on Python 3.8, 3.9, 3.12 and 3.14 (Windows). `lint` (run 49153804005) and `style` (run 49153803908) passed. The release branch adds to d267d95 only the version number and documents. The specifications in `specs/qualification/` were not run as scenarios; the suite runs `scripts/kepler_reference.py` on the simulated bench (`tests/test_kepler_reference.py`) |

### 14.2 What Changed Since `v0.04.0000`

The requirements, read from ETB-SYS2-001 at the tag and at d267d95 (74, against
73 at `v0.04.0000`):

| Change | Requirements | Effect on the carried result |
|---|---|---|
| Added | ETB-SYS2-066, the shaker (#246), first release `v0.05.0000` | Never qualified: QS-19 has not been run. Other hardware evidence in §14.3 |
| Text changed | ETB-SYS2-047: the project's kit firmware also transmits single packets, from its line protocol 2 (#463) | None to the count: -047 was already partly qualified (§13.2), the campaign's result covering ST's CLI firmware only. QS-07 now has a run on the kit firmware (`qs07b_kit_firmware.yaml`, #457), not yet run as a scenario |
| Removed | None | — |

The elements on which the carried results rest, from
`git log v0.04.0000..d267d95` on each driver's and firmware's directory and on
`specs/qualification/`. The pull request is the one that merged the change into
`develop`:

| Element | Changes | Carried results that rest on it |
|---|---|---|
| J-Link driver | #239: backup of flash and UICR, and restore from a backup (PR #467); the `gdb` backend halts a running core to read or write memory (PR #475); hex addresses in the event log (PR #477). #471: the J-Link unit by role, and the simulator's UICR identifier (PR #478). #472: the logged flash time includes the programming (PR #479) | QS-01, QS-01b, QS-06b: -002, -030, -032 to -036, -048 to -050 |
| Dongle firmware 1.9.1, unchanged, and its driver | #481: a sensor's text reply is logged as text, with its hex beside it (PR #482) | QS-01, QS-01b, QS-02, QS-06b, QS-10: -003, -041 to -045, -073 to -083 |
| GPD-3303D driver | None | QS-03: -021, -025 |
| S2-LP driver and kit firmware V1.00.0001 to V1.01.0000 | #463: the firmware transmits with `tx`, and the driver on it (PR #469). #454: the build writes a firmware manifest (PR #462). #465 and #483: the kit probe after ST's banner and after ST's receive loop (PRs #484, #485). #239: addresses in hex (PR #477) | QS-07: -047, partly |
| Runner and `benchtools/core` | #239: `requires: {benchtools: ...}` and the `benchtools` version in every report (PR #466); addresses in hex (PR #477). #246: the shaker driver registered, and the plugin hook for a reference accelerometer (PR #470). #481: text replies in the event log (PR #482) | Every scenario: -011, -012, -016, -070 to -084 |
| Qualification specifications (`specs/qualification/`) | #457: QS-07 first checks which firmware the kit runs, and `qs07b_kit_firmware.yaml` is added (PR #461), with its transmit test from #463 (PR #469). #239: QS-20's files (PRs #474, #475, #477). #471: QS-01 and QS-01b compare the probe's UICR identifier with `sensor_id`, now 0x5C168B (PR #478) | QS-01, QS-01b and QS-07 |
| TTi 1604 driver | None | — |

By the commit and issue descriptions, two of these changes touch a behaviour a
carried result shows. #475 changes -032 on a running core: a memory read or
write now halts the core first, where GDB refused it before (the first run of
2026-12-10, §14.3). #471 makes QS-01 and QS-01b check, before anything is
programmed, that the probe is on the sensor they name, and moves that sensor
from 5C1712 to 5C168B. The others add output (#466, #472, #477, #481), add the
kit's transmit (#463; -047 is partly qualified) or correct the kit probe (#465,
#483). None has been run on hardware as a scenario. Each carried result is
therefore a result of the 2026-10-04 configuration (§4.3: `develop` at 8745599,
dongle firmware 1.4.0), not of `v0.05.0000`.

### 14.3 Hardware Runs Since `v0.04.0000`

These runs were made to check new drivers or defect fixes, not as qualification
scenarios. They are evidence for the requirements named, not a qualification of
them (ETB-DEV-004 §6 item 2). They are every folder under
`docs/aspice/qualification/` dated after 2026-12-07, other than this release's
RR11 folder (§14.6); none is dated 2026-12-08 or later than 2026-12-12.

| Date | Folder | What ran | Requirements it bears on |
|---|---|---|---|
| 2026-12-09 | `2026-12-09/239_jlink_backup_restore` | J-Link backup of flash and UICR, and restore from it, on 5C168B, `gdb` and `segger` backends, each PASS 4 of 4 (#239, JLINK-OPEN-06) | ETB-SYS2-030, -032, -041, -048 |
| 2026-12-09 | `2026-12-09/246_shaker`, `246_shaker_modes`, `246_shaker_sweep` | The shaker driver: the closed loop, the two modes, and the calibration sweep that is the bench's calibration, with Kepler sensor 5C314E as the reference (#246) | ETB-SYS2-066, -017 (the generator channel), -018 (the Kepler plugin's reference) |
| 2026-12-09 | `2026-12-09/463_kit_tx` | Kit firmware V1.01.0000 transmitting, and receiving straight after a transmit; QS-07b's five kit tests passed, outside a campaign (#463). The radio reported each packet sent; reception of a kit packet is not shown | ETB-SYS2-046, -047 |
| 2026-12-10 | `2026-12-10/239_kepler_reference` | The first Kepler reference run (QS-20) on 5C168B, before this release: run 1 failed before anything was programmed (fixed by #475); run 2 passed, Kepler V11.05.0000 programmed, the Kepler subset run and the sensor restored (#239) | ETB-SYS2-018, -030, -041, -048, -050 |
| 2026-12-10 | `2026-12-10/465_kit_probe` | The S2-LP kit's first connection after flashing the kit firmware (#465) | ETB-SYS2-047 |
| 2026-12-10 | `2026-12-10/471_472_bench` | The UICR guard stopping a run whose sensor is not on the probe; backup, erase, restore and check on 5C1712, PASS 4 of 4 (#471, #472) | ETB-SYS2-030, -048, -050, -094 |
| 2026-12-11 | `2026-12-11/483_st_first_command` | The kit probe against a board left inside ST's receive loop (#483) | ETB-SYS2-046, -047 |
| 2026-12-12 | `2026-12-12/480_ppk2_cli_power` | The PPK2 in source mode at 3.3 V supplying 5C1712: the power is cut when the command line exits, and held while one process keeps the kit open, 3 000 000 samples with none lost (#480) | ETB-SYS2-026 |

Newly evidenced: ETB-SYS2-066, added in this release, has the #246 checks. The
evidence for ETB-SYS2-026 now includes a target supplied by the PPK2, where the
#342 check of 2026-11-14 had nothing wired; no known load has been measured
(#344). No run gives evidence for ETB-SYS2-037, -054, -085 or -086. The two runs
that state the dongle's firmware ran 1.8.0 (`239_jlink_backup_restore`,
`239_kepler_reference`); the release has 1.9.1.

### 14.4 Instruments Not on This Bench

The owner stated on 2026-12-13 that two of the instruments the bench supports
are not on it and are not planned:

- the USB serial adapter: "There is no usb serial device or relay.  They are
  not needed by kepler and not yet implemented here.";
- the oscilloscope: "The tds3014b is also unused by kepler".

So QS-13 (ETB-SYS2-037, serial capture) and QS-04 (ETB-SYS2-060 to -064, the
TDS3014B) cannot be run on this bench. Nor can the integration cases on those
instruments, ETB-SIT-23 and ETB-SIT-01, -02 and -15 (ETB-SYS4-001 §8.3). Their
requirements stay among the 74, counted in §14.5 as never assessed (-037) and
out of scope (-060 to -064). On 2026-12-14 the owner instructed: "Narrow ETB-DEV-004 §7 as needed" (#488). ETB-DEV-004 §7 no longer needs either instrument
to close: these cases and requirements are excepted, and each release's
reports name them as not performed.

### 14.5 The 74 Requirements at `v0.05.0000`

| Status | Count | Requirements | Evidence |
|---|---|---|---|
| Qualified on hardware, result carried from the 2026-10-04 campaign | 42 | ETB-SYS2-002, -003, -011 to -016, -021, -025, -030, -032 to -036, -041 to -045, -048 to -050, -070 to -084, -091, -092, -094 | The scenario named for each in §7: QS-01, QS-01b, QS-02, QS-03, QS-06, QS-08 and QS-10, and the inspections of -013, -014 and -025 |
| Partly qualified, result carried | 4 | ETB-SYS2-022, -024, -040 (§7); -047 (§13.2, §14.2) | §7, QS-03, QS-01, QS-10 and QS-07 |
| Not qualified: assessed in the campaign and failed or incomplete | 10 | ETB-SYS2-001, -004, -010, -020, -031, -046, -051, -053, -090, -095 | §7. The fixes for #178, #179 and #181 are merged but the scenarios have not been rerun (§12.3) |
| Not qualified: the carried result is contradicted by an open problem | 1 | ETB-SYS2-093 | #489 (S3, open), raised 2026-12-13 by the QS-11 inspection prepared for #421: five vendor PDF documents are tracked under `docs/`. The campaign's inspection scanned tracked source outside `docs/` (§7), and three of the five were already tracked then. Counted qualified at `v0.04.0000` (§13.3) |
| Not qualified: in the campaign, not performed | 2 | ETB-SYS2-023, -052 | §7 |
| Not qualified: in the campaign, out of scope | 5 | ETB-SYS2-060 to -064 | §3.3; and they cannot be run on this bench (§14.4) |
| Never assessed: added since the campaign | 10 | ETB-SYS2-017, -018, -026, -037, -054, -055, -065, -066, -085, -086 | §12.1; -066 §14.2 |
| **Total** | **74** | | |

**No hardware result for this release (ETB-DEV-004 §6 item 1): all 74.** No
scenario that qualifies a system requirement was run on hardware for
`v0.05.0000` (§14.1).

**No hardware qualification result at all: 17.** The ten never assessed, the
two not performed and the five out of scope. Of the ten, six have other hardware
evidence that is not a qualification (-017, -018, -026, -055 and -065, §12.1;
-066, §14.3); -037, -054, -085 and -086 have none.

**Never qualified, even in part: 28 of 74.** The 18 assessed and not qualified
(10 failed or incomplete, -093, 2 not performed, 5 out of scope) and the 10
never assessed. With the 42 qualified and the 4 partly qualified they make the
74: 42 + 4 + 18 + 10. The changes from §13.3 are -066, added and never assessed,
and -093, qualified at `v0.04.0000` and not counted qualified now (#489).

### 14.6 Kepler Reference Run: **PASS**, one item on its second attempt

The release record RR11 of ETB-SUP8-001 §5.6 (QS-20 of ETB-SYS5-001),
made on 2026-12-14 on the bench PC, with the owner at the bench. The run's
folder is `docs/aspice/qualification/2026-12-14/488_kepler_reference/`, whose
README gives the method, the owner's instructions and every step.

**A different method from the one §5.6 defines.** The J-Link was not on the
bench (owner, 2026-12-14: "The jlink is not present"), and `scripts/kepler_reference.py`
backs up, flashes and restores through it only. On the owner's instruction
("Automatic psu control plus dfu"; "5C168B, leave on V11.05.0000"), a one-off
driver kept in the run's folder reused the script's refusal checks and subset
commands, and replaced the J-Link steps: GPD-3303D CH2 switched on at 3.3 V
(CH1 at 0 V, INDEPENDENT), the release's application package sent by BLE DFU,
no backup and no restore, and the supply switched off at the end. The script
itself was not changed: a release branch takes no feature. So this RR11 has no
restore check, and the sensor stays on V11.05.0000.

| Item | Value |
|---|---|
| Firmware | Kepler V11.05.0000, PCB V4X, RELEASE (`specs/qualification/kepler_reference_run.yaml`, owner's decision of 2026-12-09 on #239). Sent as the application package `KAPPAX_APP_SDK17_PCB_V4X_RELEASE_OTA.zip`, SHA-256 `76771d1147b579e01617cd7d7508bf3f4fac3f7d37f16f4ff2ce6322e1b2cf4c`, the file of that name in the release's `KAPPAX_APP_SDK17_PCB_V4X_RELEASE.zip` (SHA-256 `b30ebd93...e39f`). The combined HEX of the run file, SHA-256 `75a14e8ebfbcf264c449beeaca5145dd1710c75b4b8eaf581bdeb2e9dde6a102`, was checked and not programmed |
| innovateuk-sensor | `Sensoteq/innovateuk-sensor` at V11.05.0000, commit `533434bb2ccc8b9d043af479c97b66f8dd50276a`, clean |
| Kepler plugin | `plugins/kepler` of this repository at d62a424 |
| `benchtools` | 0.05.0000 at d62a424, the release branch |
| Dongle | PCA10059 on COM10, firmware 1.8.0: not the release's 1.9.1 (ETB-SVD-001 §5.2), as for the runs in §14.3 |
| Sensor | 5C168B (`CE:CD:99:EE:91:C1`), on GPD-3303D CH2, no J-Link. Before: V11.05.0000-258-G2E6B4622B, `RD SHA` 2E6B4622B, FACTORY, bootloader V2.00.0000. After: V11.05.0000, `RD SHA` 533434BB2, ID 0x5C168B, bootloader V2.00.0000 |
| Restore check | None: no J-Link and no backup; the owner chose to leave the sensor on V11.05.0000 |

| Step | Run 1, 12:59 to 13:31 UTC | Attempt 2, 13:37 to 13:44 UTC |
|---|---|---|
| Supply on, BLE DFU, version | PASS, 4 of 4 (one DFU resend after data lost on the link) | - |
| `session_a_c.md` | PASS: 337 steps passed, 0 failed, 18 skipped | - |
| `session_e.md` | PASS: 69 passed, 0 failed, 36 skipped | - |
| `session_v10.md` | PASS: 120 passed, 0 failed, 10 skipped | - |
| `session_f_h_k.md` | FAIL: 19 passed, 1 failed, 8 skipped. OT-F-04e answered `WAIT_LORES`, not `FAILED` | PASS: 20 passed, 0 failed, 8 skipped, after the test gateway 5C4EE7 was put into NORMAL mode, and put back into TEST mode afterwards |
| TX-988 | PASS, 4 of 4 | - |
| TX-1289 | PASS, 3 of 3 | - |
| Supply off | PASS | PASS |

**Run 1's failure.** OT-F-04 checks a coordinated sync with no gateway
answering. The run file chose it because, with the supply off, the gateway on
CH2 is off; this method switched CH2 on, so the test gateway, in TEST mode,
was powered, and so were the sensors 5C1805 and 5C1705: the run file's "no
other sensor" did not hold for them either. On the owner's instruction ("Change the mode on tge gateway to
normal using wr mode normal   on completion of the test restore using wr mode
test"), attempt 2 put the gateway into NORMAL mode, ran the item alone, and
restored TEST mode (`RD MODE` TEST read back). The item passed. The failure is
attributed to the gateway answering, a condition of this method, not to the
sensor or the bench. Both attempts are kept.

**Verdict.** PASS: every item of the subset passed on the release's
firmware, `session_f_h_k.md` on its second attempt with the gateway out of
TEST mode. The record differs from §5.6 in the method above, and has no
restore check. SYS5-001 states no rule for a second attempt; accepting
attempt 2 as the verdict is this record's judgement, not the owner's. The
owner instructed the attempt and has not stated that it settles the verdict;
the merge of the release pull request is the owner's review of it
(ETB-SUP8-001 §5.7). The departure from §5.6 is in the deviation review,
ETB-MAN3-002 §7.8.

### 14.7 Release Verdict

`v0.05.0000` does **not** make the qualification claim that ETB-SYS5-001 §4.1
assigns from `v0.05.0000`. Under ETB-DEV-004, extended to `v0.06.0000` on the
owner's decision of 2026-12-13, the release is accepted without a hardware
qualification campaign, on these grounds:

| Condition of ETB-DEV-004 | State at `v0.05.0000` |
|---|---|
| §6 item 1: the report states which requirements have no hardware result for the release | Met: §14.5 |
| §6 item 2: a bench result used as evidence is cited with its date and run, not as a scenario performed | Met: §14.3, and ETB-SYS4-001 §8.3 |
| §6 item 3: the simulated qualification and the unit verification run on every change | Met for the release branch point: the CI runs in §14.1 |
| §6 item 4: ETB-RISK-001 stays open, and is reviewed at each release | ETB-RISK-001 is Open in the register, ETB-MAN5-001 §6. Its review at this release is the risk review RR3, in ETB-MAN3-002 under ``Review: `v0.05.0000` `` |
| §6 item 5: a driver whose instrument is not on the bench says so in its documents, and no bench result is claimed for it | The README's instrument table gives the TDS3014B and the serial capture instrument as "Simulated only", and §3.3 gives the TDS3014B as not yet live on the bench. No result is claimed for them: ETB-SYS2-037 and -060 to -064 are not qualified (§14.5), and ETB-SIT-01, -02, -15 and -23 are not performed (ETB-SYS4-001 §8.3) |
| Disposition | Extended to `v0.06.0000` by the owner's decision of 2026-12-13 (#488). The hardware qualification of all 74 is #421, open |

Exit criteria of ETB-SYS5-001 §8 at `v0.05.0000`: X1, X2 and X3 not met; X4
met. The only open problem on 2026-12-14 is #489 (severity S3, five vendor PDF
documents tracked under `docs/`), against ETB-SYS2-093, which §14.5 no longer
counts as qualified (`gh issue list --state open --label bug`).

---

## 15. Review & Approval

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
