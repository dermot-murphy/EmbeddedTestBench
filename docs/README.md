# Documentation index

Work products follow Automotive SPICE V4.0 at Capability Level 2. The software item is
**BenchTools**: the bench test tooling as a whole. Its elements - the shared core,
the analysis library, the instrument and debug-probe drivers, and the test runner -
are units within that item, so there is one coherent doc set rather than one per
driver.

Requirement identifiers are namespaced by element, so they stay unique as
instruments are added:

| Prefix | Element | Package |
|---|---|---|
| `CORE-` | Instrument-agnostic foundations | `benchtools.core` |
| `ANA-` | Analysis of captured records | `benchtools.analysis` |
| `INST-` | Instrument drivers, common requirements | `benchtools.instruments` |
| `SCOPE-` | Tektronix TDS3014B driver | `benchtools.instruments.tek3014b` |
| `PSCOPE-` | PicoScope 3000D MSO driver: four analogue, 16 digital, signal generator | `benchtools.instruments.picoscope3000` |
| `PPK-` | Nordic Power Profiler Kit II driver: current, charge and pulses | `benchtools.instruments.ppk2` |
| `SHAKER-` | The shaker: an exciter on a PICO2 Test Board generator channel, calibrated on a reference accelerometer from a device plugin, then set open loop | `benchtools.instruments.shaker` |
| `JLINK-` | SEGGER J-Link debug probe driver | `benchtools.instruments.jlink` |
| `BLE-` | Nordic BLE bench dongle: host driver **and** dongle firmware | `benchtools.instruments.nordic_dongle`, `firmware/nordic_dongle` |
| `PSU-` | GW Instek GPD-3303D bench supply | `benchtools.instruments.gpd3303d` |
| `S2LP-` | ST S2-LP development kit | `benchtools.instruments.s2lp` |
| `PICO-` | PICO2 Test Board (Pico 2 thermometer, LEDs and frequency generator): host driver **and** Pico firmware | `benchtools.instruments.pico2_test_board`, `firmware/pico2_test_board` |
| `SER-` | Serial capture instrument: a device's serial output, recorded | `benchtools.instruments.serial_capture` |
| `RUN-` | Bench test runner | `benchtools.runner` |

## Documents

All ASPICE work products live in [`aspice/`](aspice/). Each one's version is in
the last row of its revision history (ETB-SUP8-001 §6.2). Its status follows from
where it is: Released in a release tag, Agreed on `develop` since the last
release, In review on a branch with an open pull request (ETB-SUP1-001 §6.3).

### System level

| Document | Contents |
|---|---|
| [SYS.2 System Requirements](aspice/EmbeddedTestBench_SYS2_System_Requirements.md) | What the bench must do, including the parts that are not software |
| [SYS.3 System Architecture](aspice/EmbeddedTestBench_SYS3_System_Architecture.md) | Physical and logical elements, and the eleven interfaces between them |
| [SYS.4 System Integration & Integration Test](aspice/EmbeddedTestBench_SYS4_System_Integration_Test.md) | How the bench is assembled, and the sixteen cases that need hardware |
| [SYS.5 System Qualification Test](aspice/EmbeddedTestBench_SYS5_System_Qualification_Test.md) | Eight end-to-end scenarios, simulated and on hardware, and the open bench-confirmation items |

### Software level

| Document | Contents |
|---|---|
| [SWE.1 Software Requirements](aspice/EmbeddedTestBench_SWE1_SW_Requirements.md) | What the tooling must do, per element |
| [SWE.2 Software Architecture](aspice/EmbeddedTestBench_SWE2_SW_Architecture.md) | Layering, elements, and the architectural decisions |
| [SWE.3 Detailed Design](aspice/EmbeddedTestBench_SWE3_Detailed_Design.md) | Per-module design units |
| [SWE.3 GPD-3303D Driver Design](aspice/EmbeddedTestBench_SWE3_002_GPD3303D_Driver_Design.md) | The supply's driver as one component: structure, decisions, and the lessons learned bringing it up on hardware |
| [GPD-3303D Remote Control Interface](aspice/EmbeddedTestBench_IF001_GPD3303D_Remote_Control_Interface.md) | The supply's protocol as the instrument implements it, command by command, with captured replies |
| [PicoScope 3000D Driver Interface and Dependencies](aspice/EmbeddedTestBench_IF002_PicoScope3000_Driver_Interface.md) | How Embedded Test Bench drives the PicoScope through the `ps3000a` library, call by call, and every layer it depends on |
| [SWE.4 Unit Verification](aspice/EmbeddedTestBench_SWE4_Unit_Verification.md) | Verification strategy, test groups, pass criteria |
| [SWE.4 Unit Verification Report](aspice/EmbeddedTestBench_SWE4_Unit_Verification_Report.md) | Results, coverage, measured accuracy, defects found |
| [SWE.5 Integration & Integration Test](aspice/EmbeddedTestBench_SWE5_SW_Integration_Test.md) | How the units are joined, and the interface properties no unit test can show |
| [SWE.6 Qualification Test](aspice/EmbeddedTestBench_SWE6_SW_Qualification_Test.md) | Twenty qualification cases against the software requirements |
| [Traceability Matrix](aspice/EmbeddedTestBench_Traceability_Matrix.md) | Bidirectional trace, stakeholder need to test |

### Management and support

| Document | Contents |
|---|---|
| [MAN.3 Project Management Plan](aspice/EmbeddedTestBench_MAN3_Project_Management_Plan.md) | Objectives, roles, work packages, milestones, what is monitored |
| [MAN.5 Risk Management Plan](aspice/EmbeddedTestBench_MAN5_Risk_Management_Plan.md) | The process and the twelve risks currently carried |
| [SUP.1 Quality Assurance Plan](aspice/EmbeddedTestBench_SUP1_Quality_Assurance_Plan.md) | What is checked, by what, and the five rules this project will break a schedule over |
| [SUP.8 Configuration Management Plan](aspice/EmbeddedTestBench_SUP8_Configuration_Management_Plan.md) | Configuration items, versioning, baselines, status accounting |
| [SUP.9 Problem Resolution Plan](aspice/EmbeddedTestBench_SUP9_Problem_Resolution_Management_Plan.md) | What counts as a problem, and what may never close one |
| [SUP.10 Change Request Plan](aspice/EmbeddedTestBench_SUP10_Change_Request_Management_Plan.md) | When a change needs a request, and how its impact is analysed |
| [ACQ.4 Supplier Monitoring Plan](aspice/EmbeddedTestBench_ACQ4_Supplier_Monitoring_Plan.md) | What is depended on, what each dependency is trusted to do, and how a change would be noticed |
| [Software Version Description](aspice/EmbeddedTestBench_SVD_Software_Version_Description.md) | What the current baseline contains, and its known limitations |
| [Process Capability Records](aspice/EmbeddedTestBench_PA2_Capability_Records.md) | Level 2 generic practices, rated honestly |
| [Repository Analysis Report](aspice/EmbeddedTestBench_Analysis_Report.md) | A measured analysis of this repository, with prioritised actions |

### C coding standards

| Document | Contents |
|---|---|
| [Embedded C Coding Standard](aspice/EmbeddedTestBench_Embedded_C_Coding_Standard.md) | Behavioural rules for the firmware's C |
| [Embedded C Style Guide](aspice/EmbeddedTestBench_Embedded_C_Style_Guide.md) | Formatting, naming and layout, including which conventions are deliberately not adopted |
| [Industry Standards — Applicability](aspice/EmbeddedTestBench_STD_001_Industry_Standards_Comparison.md) | Where the rules come from, how deep the MISRA subset goes, and what is not claimed |

### Deviations and templates

| Document | Contents |
|---|---|
| [DEV-001 AI Authorship](aspice/EmbeddedTestBench_DEV001_AI_Authorship_Deviation.md) | The author is a model; what compensates for that |
| [DEV-002 Reviewer Independence](aspice/EmbeddedTestBench_DEV002_Independent_Review_Deviation.md) | Reviewer and approver are the same person |
| [Review Record Template](aspice/EmbeddedTestBench_Review_Template.md) | The form a work product review is recorded on |
| [Test Case Template](templates/ASPICE_CL2_Test_Case_Template_1.md) | The form a manually performed test case is written on |

### Guides

| Document | Contents |
|---|---|
| [User Manual](User_Manual.md) | Start here: installing, the first run on the simulated bench, the real bench and its safety limits, writing tests, viewing and reporting, the command-line tools, a section for Claude Code sessions, and troubleshooting |
| [Bench Runner Guide](Bench_Runner_Guide.md) | How to write a test specification and a bench configuration |
| [Bench Self-Check Setup](Bench_Self_Check_Setup.md) | Setting up a Windows or Linux machine to run the bench self-check against real instruments |
| [Robot Framework Keyword Catalogue](robot/Robot_Keyword_Catalogue.md) | Proposed keywords for the BLE dongle, the J-Link and the GPD-3303D, with the hardware behaviour that set each one's defaults. Nothing is implemented |
| [Bench Tools in a Container](docker/Bench_Container_Investigation.md) | ETB-DOCK-001 (#70). Whether benchtools and the ARM GDB should run in a Docker image: what moves and what stays on the host, how each instrument is reached, measured costs, the prototype `docker/bench/Dockerfile`, and the J-Link test plan |

### Product test setups

A product that is tested on the bench keeps its own bench test setup - its
bench file, test specifications, command documents and run evidence - in its
own repository, not here.

| Product | Where its setup lives | Bench it targets |
|---|---|---|
| Kepler (Sensoteq Kappa X), the J-Link unit 5C168B (5C1712 until 2026-12-04) and the other bench units | The Kepler project, `innovateuk-sensor`: `software/test/bench/`, which holds among others the bench file `bench_kepler.yaml`, `etb_env.sh` (the bench release Kepler pins), the units in `bench_units.yaml` and `bench_sensors.md`, one folder per feature under `features/` with its runs, the older per-ticket `tx_*` folders, and a `README.md` with the sensor's known behaviour. The sessions A to C command document of 2026-10 is archived in `software/documents/reviews/archive/` and is not the live setup | The release that `bench_kepler.yaml` names. The Kepler project updates it; it named `v0.03.0000` when checked on 2026-12-12 (#199) |

The Kepler bench file uses the instruments and ports of
[`benches/bench_pc.yaml`](../benches/bench_pc.yaml). A change to either should
be checked against the other.

The Kepler project moves to a new bench release on its own schedule, so its
setup can name an earlier release than the latest. From `v0.05.0000`, each
release checks the setup itself: the Kepler reference run (RR11 of
`ETB-SUP8-001 §5.6`, #239) runs a fixed subset of Kepler's automated set on the
release before it is made.

## Instrument-specific

| Document | Contents |
|---|---|
| [TDS3014B VISA Determination Report](tek3014b/VISA_Determination_Report.md) | Whether VISA is required to drive the oscilloscope over Ethernet, with evidence and bench confirmation items |
| [J-Link Integration Notes](jlink/JLink_Integration_Notes.md) | Why the GDB Server rather than the DLL, running it on Windows and in Docker, choosing a timing method, and the probe's bench confirmation items |
| [BLE Dongle Notes](ble/BLE_Dongle_Notes.md) | Why the dongle needs firmware of its own, the line protocol, building and flashing it, how to read an advertising profile and a response time, and the firmware's bench confirmation items |
| [S2-LP Devkit Notes](s2lp/S2LP_Devkit_Notes.md) | The ST S2-LP kit: why the vendor's firmware is used unchanged and what that decision costs, its CLI protocol and the two reply traps in it, the register map and what may be kept of it, and the kit's bench confirmation items |
| [PICO2 Test Board User Manual](pico2_test_board/PICO2_Test_Board_User_Manual.md) | ETB-PICO-002. Using the PICO2 Test Board (named the Pico 2 SHT30 Temperature Sensor before #330): wiring, flashing, every serial command, `benchtools pico2`, the Python driver, test sequences (`specs/pico2_test_board.yaml`), worked examples, limits and troubleshooting |
| [PICO2 Test Board Notes](pico2_test_board/PICO2_Test_Board_Notes.md) | The PICO2 Test Board's engineering note: wiring, building and flashing the firmware, the SHT30 datasheet facts it depends on, its MISRA C position, and bench confirmation items. [References](pico2_test_board/References.md) lists the official datasheets, schematics and user guides, with `fetch_datasheets.sh` |
| [GPD-3303D Notes](psu/GPD3303D_Notes.md) | The GW Instek bench supply: why it rejects an out-of-range setting silently, why constant current matters to every other measurement on the bench, why per-channel output is emulated and what that does not promise, why a channel it is slaving to another is refused rather than reported, and its bench confirmation items |
| [TTi 1604 Notes](dmm/TTi1604_Notes.md) | The TTi 1604 multimeter: its interface and protocol, the stream read and why a key press is confirmed from the readings, the derived resistance multiplier, the bench test and front-panel check, and its bench confirmation items. The manufacturer's documents are in `dmm/reference/` |

## Adding an instrument

A new driver needs its own requirements section in SWE.1 (prefix it, e.g.
`PSU-`), a design unit in SWE.3, a test group in SWE.4, and rows in the
traceability matrix. It does **not** need its own copy of the doc set. If it
raises an instrument-specific engineering question - as the VISA question did for
the oscilloscope, and the DLL-versus-GDB question did for the probe - that gets
its own report under `docs/<instrument>/`.

An instrument that needs firmware of its own is an element spanning two
languages, as the BLE dongle does. It stays **one** element with one interface
artefact that both halves are built from and a test compares them against - see
AD-16 - rather than a separate `FW-` element with its own document set.

The J-Link is the worked example of a driver that is **not** a SCPI instrument: it
implements `core.instrument.Instrument` rather than `ScpiInstrument`, which is the
same seam the BLE dongle and the RS-232 multimeter (STK-18) use. The
GPD-3303D supply is the intermediate case: it answers `*IDN?` and nothing else
from IEEE 488.2, so it takes the transport and lifecycle from `ScpiInstrument`
and replaces the SCPI-specific parts explicitly. Adding one should not require touching `benchtools.core`; if it does,
that is a finding about the core, not about the instrument.
