<img src="../../assets/brand/svg/logos/embeddedtestbench-logo-compact.svg" alt="Embedded Test Bench" width="240">

# Supplier Monitoring Plan

*Automotive SPICE® PAM v4.0 | ACQ.4 — Supplier Monitoring*

---

## 1. Document Identification & Control

| Field | Value | Field | Value |
|---|---|---|---|
| **Document ID** | ETB-ACQ4-001 | **Version** | [latest, §2](#2-revision-history) |
| **Project** | Embedded Test Bench | **Date** | [latest, §2](#2-revision-history) |
| **Status** | [by location, ETB-SUP1-001 §6.3](EmbeddedTestBench_SUP1_Quality_Assurance_Plan.md#63-document-status) | **Classification** | Internal |
| **Author** | Claude | **Reviewer** | Dermot Murphy |
| **Approver** | Dermot Murphy | **Related Process** | ACQ.4 |

> Reviewer and Approver are the same person; see ETB-DEV-002.

---

## 2. Revision History

| Version | Date | Author | Description of Change |
|---|---|---|---|
| 0.1 | 2026-09-19 | Claude | Initial |
| 0.2 | 2026-10-04 | Claude | #183: product renamed to Embedded Test Bench - document file name prefix `EmbeddedTestBench_`, identifier prefix `ETB-` (was `TB-`), product name in prose. Earlier revision rows keep the names in use when they were written. |
| 0.3 | 2026-10-05 | Claude | #204: Review & Approval table points to the merge of the pull request that last changed the document, which is the review and approval (ETB-SUP8-001 §5.7); no per-change signatures or dates. |
| 0.4 | 2026-10-05 | Claude | #203: §4.3 records the GitHub-owned actions and the runner images, and the CStyleCheck pin is re-dated. §6 adds Dependabot version updates. §7 records that CStyleCheck v1.6.0 was re-checked and is still broken, so the pin stays at v1.5.1. |
| 0.5 | 2026-10-05 | Claude | #194: the compact brand logo added above the title, the same line in every controlled document (ETB-SUP8-001 §6.3). |
| 0.6 | 2026-10-05 | Claude | #228: §6 - Dependabot changes a Python requirement only when its range excludes a new release; #219, #223 and #224 declined because they raised floors the supported Pythons cannot install. |
| 0.7 | 2026-10-06 | Claude | #229: CStyleCheck moved to v1.6.1, which fixes CStyleCheck#439. §4.3 and §7 updated: baseline line numbers moved for 27 findings, one Pico finding excluded (CStyleCheck#447). |
| 0.8 | 2026-10-24 | Claude | #284: §6 - Dependabot no longer proposes pip updates; new library releases reach CI through the weekly `constraints_refresh.yml`, which regenerates `constraints/` and offers the result on a branch. #248 and #250 declined for the same reason as #219, #223 and #224. |
| 0.9 | 2026-10-25 | Claude | #210: Version and Date in the identification table are links to the last revision history row, which holds them (ETB-SUP8-001 §6.2). |
| 0.10 | 2026-11-13 | Claude | #200: Pico Technology added - §4.1 the PicoScope 3405D MSO, §4.4 the `ps3000a` library (from PicoScope 7 T&M Stable, unit driver version 2.2.160.7569; WinUSB driver 2.4.0.2 of 2022-06-10), not pinned, its licence not yet reviewed; §5 what the library is trusted to do. |
| 0.11 | 2026-11-14 | Claude | #342: §4.1 Nordic's Power Profiler Kit II and its serial protocol, read from Nordic's Power Profiler app; facts only, no code copied (AD-31). |
| 0.12 | 2026-11-17 | Claude | #371: the Status cell links to the status rule, ETB-SUP1-001 §6.3. A document's status follows from where it is in the repository (Released, Agreed, In review, In work) and is not written in by hand. |
| 0.13 | 2026-11-17 | Claude | #377: Referenced Documents cite each controlled document at the version of its last numbered revision row, kept by `scripts/doc_versions.py` (ETB-SUP8-001 §6.2). |
| 0.14 | 2026-11-17 | Claude | #376: §3.1 and §4.5 - the AI model supplier (Anthropic, Claude Code) is listed: what is depended upon, what is agreed and exchanged, and how it is monitored. §4.3 - CPython versions as CI runs them (3.8, 3.9, 3.12; 3.10 for `nrfutil`). §4.4 and §6 - the Pico licence review tracked on #382. §6 - Dependabot reads its configuration from `main`, which is why pip pull requests #320 to #324 and #355 to #359 opened after #284; #355 to #359 closed. §9 - supplier corrective action requests are raised on the supplier's tracker (CStyleCheck#439, #447). |
| 0.15 | 2026-11-17 | Claude | #379: §4.3 lists Cppcheck, installed from the Ubuntu archive for the MISRA C:2012 check. §7 - the CStyleCheck baseline is gone, so moving the pin means dealing with what the newer version finds. |
| 0.16 | 2026-11-18 | Claude | #385: §4.3 - CPython 3.14 and the `windows-2025` runner image for the Windows test leg. |
| 0.17 | 2026-11-18 | Claude | #382: §4.1 and §4.4 - Pico Technology's licence terms read on 2026-11-18 (the 3000A programmer's guide `ps3000apg.en-15` §1.2, and the software licence on Pico's legal-information page); each condition checked against this project's use, and the use is within them. §6 - the Pico licence review is no longer open. |
| 0.18 | 2026-12-02 | Claude | #380: §4.3 - CPython 3.12 also for `wiki_publish.yml` and `pages_publish.yml`; CStyleCheck v2.0.0 not yet taken. §6 - the Dependabot ignore set on #222 for v1.6.0 was stored as every version above 1.5.1, and hides v2.0.0 (#420). §7 - CStyleCheck#447 is closed and its fix released in v2.0.0; moving the pin and lifting the exclusion is open work (#420). |
| 0.19 | 2026-12-03 | Claude | #420: §4.3 and §7 - CStyleCheck pinned at v2.0.0, the `hal_pico.c` exclusion lifted, and the dongle's X-macro exclusion added, with what v2.0.0 found. §6 - the Dependabot ignore asked to be removed on #222. |
| 0.20 | 2026-12-04 | Claude | #427: §4.4 - the bench-PC installation is dated 2026-11-17, apart from the reading of the terms on 2026-11-18; the copyright row says what `ps3000apg.en-15` §1.2 says; the 6000A and 4000A sources are recorded as not identified, and the outcome rests on the first two sources only (#407 review F1 to F3). |
| 0.21 | 2026-12-04 | Claude | #425: §7 item 6 - the dongle's X-macro exclusion is lifted: its error type is `protocol_error_t`, with members `PROTOCOL_ERROR_*` and the table `PROTOCOL_ERROR_TABLE`, so `.cstylecheck-dongle-exclusions.yml` is removed. |
| 0.22 | 2026-12-07 | Claude | #410: §6 - the Dependabot run of 2026-12-07 still logged the CStyleCheck ignore; ETB-DEV-007 accepts it for `v0.04.0000`, and #452 investigates. |
| 0.23 | 2026-12-08 | Claude | #452: §6 - the CStyleCheck ignore lifted on 2026-12-08 by re-opening #222, the remedy Dependabot named when it set the ignore; the Dependabot run of 2026-12-08 (run 48025272163) holds no ignore condition. ETB-DEV-007 is closed. |
| next | 2026-12-14 | Claude | #489: §4.6 added - the vendor material held in the repository (ETB-SYS2-093, revised): the three Aim-TTi documents, the NXP and Adafruit UDA1334A documents and the Raspberry Pi Pico 2 pinout, each with its supplier, title, issue and source where known, and the commit that added it. §4.2 - SLA0072 is ST's constraint, not one on all vendor material. |

---

## 3. Purpose & Scope

### 3.1 Purpose

Embedded Test Bench has no suppliers in the contractual sense — nothing is subcontracted
and no supplier agreement exists. What it does have is a set of parties whose
products it depends on and cannot influence: instrument manufacturers,
toolchain vendors, open-source maintainers, and the supplier of the AI model
that writes the work products (§4.5).

This plan says what is depended upon, what each dependency is trusted to do,
how a change in it would be noticed, and what happens then. That is the part of
ACQ.4 that has meaning here; the acquisition, tendering and agreement parts do
not apply and are recorded as not applicable in §9 rather than invented.

### 3.2 Referenced Documents

| Document ID | Title | Version |
|---|---|---|
| ETB-MAN3-001 | Embedded Test Bench Project Management Plan | 0.17 |
| ETB-MAN5-001 | Embedded Test Bench Risk Management Plan | 0.22 |
| ETB-SUP8-001 | Embedded Test Bench Configuration Management Plan | 0.45 |
| ETB-SUP9-001 | Embedded Test Bench Problem Resolution Management Plan | 0.19 |
| ETB-SVD-001 | Embedded Test Bench Software Version Description | 0.17 |

### 3.3 Scope

Every external product Embedded Test Bench depends on at build time or run time, and the
bench instruments themselves.

---

## 4. Dependencies

### 4.1 Instruments

| Supplier | Product | Depended upon for | Licence / terms |
|---|---|---|---|
| Tektronix | TDS3014B oscilloscope | Programmer-manual command set and response formats over VISA | Documentation used as reference only |
| GW Instek | GPD-3303D power supply | Programming-manual command set, tracking-mode behaviour, status byte encoding | Documentation used as reference only |
| SEGGER | J-Link probe, J-Link Commander, RTT | Flash programming, memory read, RTT transport | SEGGER licence terms; tools used, not redistributed |
| Nordic Semiconductor | nRF52840 dongle (PCA10059), nRF5 SDK 17.1.0, S140 SoftDevice 7.2.0, `nrfutil` | Firmware platform, BLE stack, DFU packaging | Nordic 5-clause licence for SDK; SoftDevice binary not redistributed |
| Nordic Semiconductor | Power Profiler Kit II, USB serial number D527E1DA8DBA (#342); its serial protocol as Nordic's Power Profiler app (`pc-nrfconnect-ppk`) uses it | The opcodes, the metadata, the sample word, the calibration formula and the spike filter, read from the app's source on 2026-11-14 (`docs/ppk2/PPK2_Notes.md`) | The app is under Nordic's 4-clause licence; protocol facts only are used, no code is copied or redistributed (AD-31). The kit's firmware is not pinned and is not reported by the kit beyond its hardware number |
| STMicroelectronics | S2-LP sub-GHz transceiver | Register map — addresses, widths, reset values | **SLA0072** |
| Pico Technology | PicoScope 3405D MSO (3000D series), serial HT415/0202; the `ps3000a` driver library and the WinUSB device driver (§4.4) | The behaviour of the `ps3000a` API - each call, its arguments and its status codes - and the unit's ranges, timebases, memory and signal generator as the specification page states them and as measured on the bench (#200) | Pico Technology's terms for PicoScope 7 and the PicoSDK; the library is installed on the bench PC, called through `ctypes`, and not vendored or redistributed. Terms read 2026-11-18 (#382): use only with Pico products, no mission-critical use; the use here is within them (§4.4) |

### 4.2 Licence Constraint — SLA0072

ST's package is licensed under SLA0072. No ST source is vendored into this
repository and no ST documentation prose is reproduced. The S2-LP register map
in `benchtools/instruments/s2lp/` records facts about the device — register
addresses, field widths and reset values — written independently
(S2LP-NFR-002). This is the treatment of ETB-RISK-005 for ST and is checked at
review (ETB-TMPL-001 §6.1 C2). It is a constraint of ST's terms: other vendor
material may be held in the repository, listed in §4.6 (ETB-SYS2-093).

### 4.3 Tools and Libraries

| Supplier | Product | Version | Why pinned |
|---|---|---|---|
| Python Software Foundation | CPython | 3.8, 3.9 and 3.12 for the Linux test legs and 3.14 for the Windows leg (`tests.yml`, #385); 3.12 for `pylint` and for publishing the wiki and the home page (`wiki_publish.yml`, `pages_publish.yml`); 3.10 for the dongle firmware job (`firmware.yml`) | 3.8 is the oldest Python the package supports; 3.10 because `nrfutil` 6.1.7 requires it |
| Nordic Semiconductor | `nrfutil` | **6.1.7** | The last Python release packaging for the SDK 17 bootloader; unpinned installs resolve backwards to a Python 2 release that fails on `dict.iteritems` (ETB-RISK-006) |
| Arm | GNU Arm Embedded toolchain | As pinned in `.github/workflows/firmware.yml` | Flash and RAM figures are toolchain-dependent |
| PyPI maintainers | `pyvisa`, `pyserial`, `bleak`, `pytest`, `PyYAML` | As declared in `pyproject.toml` | Interface stability |
| `dermot-murphy` | `CStyleCheck` GitHub Action | `@v2.0.0` | Coding-standard enforcement (ETB-RISK-011); v1.6.0 skipped, §7; v2.0.0 taken on 2026-12-03 (#420) |
| Cppcheck team, through Ubuntu | `cppcheck` and its `misra` addon | Not pinned: the `ubuntu-24.04` archive's package, installed by `style.yml` (#379) | MISRA C:2012 check (ETB-STD-002 §7.4). The version is the runner image's; a new one that reports more fails the style job, and is dealt with as a finding |
| GitHub | `actions/checkout`, `actions/setup-python`, `actions/upload-artifact` | `@v7` | Major tag: a breaking change arrives only as a new major, read before it is taken (#203) |
| GitHub | `actions/cache` | `@v6` | As above |
| `carlosperate` | `arm-none-eabi-gcc-action` | `@v1` | No newer major exists; the toolchain release itself is pinned per job |
| GitHub | Hosted runner images | `ubuntu-24.04`; `ubuntu-22.04` for the Python 3.8 leg; `windows-2025` for the Windows leg (#385) | Named, not `ubuntu-latest`, so an image change is a decision (#203); 3.8 is not in the 24.04 tool cache |

### 4.4 Pico Technology `ps3000a` library (#200)

The PicoScope driver (`benchtools.instruments.picoscope3000`, PSCOPE-ARC-001)
is built on Pico Technology's `ps3000a` C library, called through `ctypes`. No
Pico Python package is used (PSCOPE-NFR-001), and nothing of Pico's is vendored
into this repository: the library is installed on the bench PC with PicoScope 7
or the PicoSDK, and found there at run time.

| Item | Seen on the bench PC (2026-11-13) | Where it is reported |
|---|---|---|
| `ps3000a.dll` | From PicoScope 7 T&M Stable; driver version **2.2.160.7569** | The driver version is what `ps3000aGetUnitInfo` returns, given by `benchtools pscope info` and in the identity recorded with each run |
| USB device driver | WinUSB, version **2.4.0.2**, dated **2022-06-10** | Windows, in the device's driver properties; not reported by `ps3000a` or recorded by a run |
| Unit | PicoScope 3405D MSO, serial HT415/0202 | `ps3000aGetUnitInfo` (variant and serial), as above |

- **Not pinned.** The library is whatever PicoScope 7 or the PicoSDK installed
  on the bench PC; this project does not install or choose it. Its version is
  reported with the unit's identity (`driver <version>`) and so is recorded in
  every run that uses the scope (§6, "Instrument firmware revision").
- **What was checked against it.** The ranges, offset limits, timebases, memory
  and full-scale code the driver uses were measured through this library on the
  bench unit on 2026-11-13 (ETB-SWE1-001 §17). Some enumeration values were not
  measured and are taken from the SDK's header; they are marked unverified in
  `constants.py` and listed as PSCOPE-OPEN-05 (ETB-RTM-001 §19).
- **Licence (#382).** The installation on the bench PC was checked on
  2026-11-17 (#382): it holds third-party licence files (Austra, NotoSans,
  OpenCV, Roboto) and a `LICENSES` file, none of which is Pico's own terms. The
  terms were therefore read on 2026-11-18 from Pico Technology's own
  publications:

  | Source | What it covers |
  |---|---|
  | *PicoScope 3000 Series (A API) Programmer's Guide*, `ps3000apg.en-15` (© 2011-2022), §1.2 "License agreement", from `https://www.picotech.com/download/manuals/picoscope-3000-series-a-api-programmers-guide.pdf` | The `ps3000a` SDK, the API this driver calls |
  | "Software license" on `https://www.picotech.com/about/legal-information` (page © 2026) | Pico software in general. No PicoScope 7 specific licence was found on Pico's site |
  | The 6000A and 4000A programmer's guide licence pages on `picotech.com/helpfiles/` | Read to compare, and found to have the same conditions as the 3000A guide. Their URLs and editions were not recorded (#382), so the comparison cannot be checked from this record; the outcome below rests on the first two sources only (#427) |

  The conditions, and this project's use against each:

  | Condition | This project's use |
  |---|---|
  | Licensed, not sold, to the person who installs the software | The owner installed PicoScope 7 on the bench PC; this project installs nothing of Pico's |
  | Access only for persons informed of the conditions who agree to them | Those who use the bench PC. This section is where the conditions are stated for them |
  | Use only with Pico products or data collected with them | The library drives the PicoScope 3405D MSO only. The simulator (`sim://`) does not load it |
  | Copyright: the SDK may be copied and distributed without restriction, provided Pico's copyright statements are kept (`ps3000apg.en-15` §1.2) | Nothing of Pico's is copied into the repository, the wheel or any image. The few enumeration values taken from the SDK header are numbers, marked as such in `constants.py` |
  | No liability unless statute excludes it; the user must make sure the product suits the application | The ranges and timebases the driver relies on were measured on the bench unit (above); values not measured are marked unverified (PSCOPE-OPEN-05) |
  | No use in mission-critical applications, for example life support | The bench tests sensors in development. It is not a mission-critical application |
  | The user virus-checks the software once installed | The bench PC's own protection; not checked by this project |
  | Upgrades free from Pico's website | Not taken by this project; an upgrade is a new version under "Not pinned" above |

  **Outcome:** the use is within the terms. They restrict what the library is
  used with and for, not how it is called, so calling it through `ctypes` from
  an installation is not in question. The terms do not forbid redistributing
  the SDK, but this project does not do it, and would review the terms again
  before it did. "PicoScope" and "PicoSDK" are Pico Technology's registered
  trademarks; this project uses them only to name Pico's products.
- **Interface note.** `docs/picoscope3000/PicoScope3000_Notes.md`.

### 4.5 AI Model Supplier

Every work product in this repository is drafted by an AI model (ETB-DEV-001):
Anthropic's Claude, used through Claude Code. That makes Anthropic a supplier
of the authoring and the QA review (ETB-SUP1-001 §6.5), not only of a tool.

| Item | Value |
|---|---|
| Supplier | Anthropic |
| Product | Claude Code, with the Claude model it runs; the model is named in each commit's `Co-Authored-By` trailer (in October and November 2026: `Claude Opus 5.5`) |
| Depended upon for | Drafting documents, code and tests; running the suite; the QA review on each pull request (the *PR Review* session) |
| Agreement | No project-specific agreement. The product is used under Anthropic's published terms for it. Nothing in this repository is agreed with Anthropic |
| Information exchanged | To the supplier: the repository content and the owner's instructions that each session reads. From the supplier: the commits, pull requests, issue text and review comments the sessions write |
| Joint activities | None with the supplier. The interface that is managed is the one between the owner and the sessions: instructions in `CLAUDE.md`, the documents in `docs/`, and the owner's decisions recorded on issues and pull requests |
| Not trusted to | Be right without checking; state tool or platform behaviour from memory (ETB-RISK-004); review its own work independently (ETB-DEV-002 §4) |
| How the project copes | Mechanical checks on every change (ETB-SUP1-001 §6.1, §6.2); the QA review on every pull request; the owner's review and approval by merge (ETB-SUP8-001 §5.7); the rule to verify, not assert (`CLAUDE.md`) |
| Monitoring | The model named in the commit trailers. A change of model is noted in the next release's ETB-SVD-001. A defect in the product is reported on Anthropic's tracker for Claude Code (`anthropics/claude-code`) |

### 4.6 Vendor Material Held in the Repository (#489)

ETB-SYS2-093 allows vendor-supplied source or documentation to be held in this
repository, on the owner's instruction of 2026-12-14: "Update the doc to allow
vendor-supplied source or documentation to be included in the repo". Each item
held is listed here, in the change that adds it. The list records where each
item came from. It does not record that the supplier's terms allow the item to
be redistributed: the owner decided on 2026-12-14 that vendor material is
allowed and listed, without that condition (#489). ST material stays excluded
by SLA0072 (§4.2).

| Path | Supplier | Title and issue | Published at | Added |
|---|---|---|---|---|
| `docs/dmm/reference/TTi_1604_Datasheet.pdf` | Aim-TTi | *1604 high resolution true rms bench multimeter from TTi* (the 1604 datasheet); no issue printed, and the file's metadata dates it 2005-06-24 | Not known | 5853cd1, 2026-09-30 (#106); on `develop` by the merge of #117, 2026-10-02 |
| `docs/dmm/reference/TTi_1604_Instruction_Manual.pdf` | Aim-TTi | *1604 Instruction Manual*, Issue 12 | Not known | As above |
| `docs/dmm/reference/TTi_1604_Remote_Control_Commands.pdf` | Aim-TTi | *1604 Remote Control Commands and Logging Data Format*, V.1 23.04.98, amended 03.08.01 | Not known | As above |
| `docs/pico2_test_board/datasheets/UDA1334ATS.pdf` | NXP Semiconductors | *UDA1334ATS data sheet*, 2000 Jul 31 | https://cdn.components.ru/media/PDF/1912383.pdf (a distributor's copy) | 1cc28f7, 2026-11-08 (#202), under `docs/pico_sht30/`; moved here by 9955ed5 (#330) |
| `docs/pico2_test_board/datasheets/adafruit-i2s-stereo-decoder-uda1334a.pdf` | Adafruit | *Adafruit I2S Stereo Decoder - UDA1334A*; issue not known | https://learn.adafruit.com/adafruit-i2s-stereo-decoder-uda1334a | c12bbf2, 2026-11-08 (#202), under `docs/pico_sht30/`; moved here by 9955ed5 (#330) |
| `docs/pico2_test_board/datasheets/pico-2-r4-pinout.svg` | Raspberry Pi Ltd | *Raspberry Pi Pico 2 pinout*, as an SVG; issue not known. Licensed CC BY-SA 4.0 | https://datasheets.raspberrypi.com/pico/Pico-2-Pinout.pdf (the PDF form); the SVG came from Raspberry Pi's documentation repository on GitHub | cf04a33, 2026-09-30 (#104), under `docs/pico_sht30/`; moved here by 9955ed5 (#330) |

"Not known" means the item does not state it and it was not found when this
list was made; ETB-SYS2-093 asks for the issue and the source where they are
known. `docs/pico2_test_board/References.md` lists the Pico references (the
SVG's licence is from there), and `docs/dmm/TTi1604_Notes.md` §1 the TTi ones.

---

## 5. What Each Dependency Is Trusted To Do

Trust is stated so that it can be checked rather than assumed.

| Dependency | Trusted to | Not trusted to | How Embedded Test Bench copes |
|---|---|---|---|
| Instrument firmware | Implement the documented command set of its revision | Behave identically across revisions | Identity queried at connection and recorded in every report |
| Instrument documentation | Describe the common cases correctly | Describe every edge case | Undocumented behaviour observed on the bench is recorded in the element's notes and modelled in the simulator |
| SEGGER tools | Programme and read the target faithfully | Have a stable command-line output format | Output parsing is tested; a parse failure is an error, never a default value |
| `nrfutil` | Produce a valid DFU package for a given SDK | Remain compatible across versions | Pinned exactly |
| PyPI packages | Honour semantic versioning | Never regress | Version ranges declared; the suite is the check |
| CStyleCheck | Report violations of ETB-STD-002 and ETB-STY-001 | Be available forever | Pinned tag; failure blocks the style job only |
| Pico Technology `ps3000a` library | Implement the `ps3000a` API as its calls and status codes behave on the bench unit | Keep enumeration values the driver has not measured where the header puts them; be the same version on every PC | Every call's status is checked and a refusal raised with the call's name; values not measured are marked unverified (PSCOPE-OPEN-05); the driver version is recorded with the unit's identity |

---

## 6. Monitoring

| What is watched | How | Trigger for action |
|---|---|---|
| Instrument firmware revision | Recorded in every report | A revision not seen before appears → confirm the affected commands on the bench before the result is used |
| Toolchain and library versions | Pinned in CI, recorded in ETB-SVD-001 | CI fails on a revision that previously passed with no source change → problem under ETB-SUP9-001 |
| Vendor documentation changes | Checked when a driver is next worked on | A documented behaviour differs from what the driver assumes → problem, and the simulator is corrected |
| Licence terms | Reviewed when a vendor product is added or upgraded. Pico Technology reviewed 2026-11-18 (§4.4, #382) | Terms that would require vendoring source → the dependency is not taken |
| AI model supplier | The model named in the commit trailers; the QA review's findings; the owner's review | A change of model → noted in ETB-SVD-001; a product defect → reported to the supplier (§4.5) |
| CStyleCheck | The style workflow's result | A failure unrelated to the firmware source → problem under ETB-SUP9-001 |
| GitHub Actions versions | Dependabot version updates, weekly, `.github/dependabot.yml`, targeting `develop` (#203). Dependabot reads that file from the default branch, `main`, so a change to it takes effect at the next release (#376) | A Dependabot pull request → release notes read, CI result reviewed, merged or declined with the reason |
| Python package versions | `.github/workflows/constraints_refresh.yml`, weekly: `etb-ci lock` regenerates the exact pins in `constraints/` that CI installs (#282, #284) | A changed lock → pushed to `fix/constraints-refresh` and reported in an issue; a pull request is opened from the branch, release notes read, CI result reviewed, merged or declined with the reason |
| Python package vulnerabilities | Dependabot security updates (ETB-SUP8-001 §5.5), independent of `dependabot.yml` | A Dependabot security pull request → as above |
| Runner and action deprecations | Annotations on CI runs | A deprecation warning → ticket to move the pin before the deadline (#203 was the Node.js 20 warning) |

There is no supplier audit, no supplier scorecard and no escalation path to any
of these parties. Where a vendor's product misbehaves, the only available
responses are to work around it, pin away from it, or stop using it — and to
record which was chosen.

**Python requirement floors (#228).** `pyproject.toml` states lower bounds, and
the project supports Python 3.8 and later. With Dependabot's default strategy,
each new release raised a floor to that release. Three such pull requests could
not be installed on Python versions the project supports and were declined on
2026-10-05: #224 (matplotlib 3.10.9, Python 3.10 or later), #223 (pyvisa-py 0.8.1,
Python 3.10 or later) and #219 (pytest-cov 7.1.0, not installable on 3.8). The
pip entry now uses `increase-if-necessary`, which GitHub documents as leaving a
requirement unchanged when it already allows the new release. A floor is raised
deliberately, by a ticket, when the project needs a newer release or drops a
Python version.

**Dependabot pip updates removed (#284).** The strategy did not hold: on
2026-10-14 Dependabot proposed #248 (pytest 9.1.1) and #250 (pyvisa 1.16.2),
although `pytest>=7.0` and `pyvisa>=1.11` already allowed both. Why the strategy
was not applied has not been verified. Neither floor installs on Python 3.8 or
3.9, where the newest releases are pytest 8.3.5 (3.8) and 8.4.2 (3.9), and pyvisa
1.14.1, so both were declined. Since #282, CI installs the exact versions in
`constraints/`, resolved for each Python, and a floor no longer decides what CI
tests. The pip entry was therefore removed from `dependabot.yml`.
**Pip pull requests after #284 (#376).** Dependabot still opened pip pull
requests against `develop` on 2026-11-02 (#320 to #324) and 2026-11-16 (#355
to #359), each changing `constraints/py*.txt`. The cause: Dependabot reads
`.github/dependabot.yml` from the default branch, `main`, and `main` kept the
pip entry until the `v0.03.0000` release merged on 2026-11-17. This was
checked against the tags: the file at `v0.02.0002` has the pip entry and the
file at `v0.03.0000` does not. #355 to #359 were closed on the owner's
instruction. No further pip version-update pull request is expected. If one
opens after 2026-11-17, it is a problem under ETB-SUP9-001.

`constraints_refresh.yml` now runs `etb-ci lock` each week. When the pins move,
it pushes them to `fix/constraints-refresh` and opens or updates an issue that
lists each pin that moved. It does not open the pull request itself, for the
reason given in the workflow and in ETB-SUP8-001 §5.5. The schedule runs from
`main`, so it starts with the first release that contains the workflow.

**CStyleCheck: the Dependabot ignore is wider than intended (#420).** On #222,
Dependabot's proposal of CStyleCheck v1.6.0 (2026-10-05), the comment
`@dependabot ignore this version` was meant to skip v1.6.0 only. Dependabot
stored it as an ignore of every version above 1.5.1. The job definition of the
Dependabot run of 2026-11-30 (run 46489593841) holds the ignore condition
`dermot-murphy/CStyleCheck`, `> 1.5.1`, with the source `@dependabot ignore
command` and the date 2026-10-05, and the run logged that all updates for
CStyleCheck were ignored. The pin reached v1.6.1 by hand (#229), so the ignore
did not hide that release. It does hide v2.0.0, released on 2026-11-20, which
Dependabot has never proposed, and any later release. On 2026-12-03 the pin
was moved to v2.0.0 by hand (#420), and `@dependabot unignore
dermot-murphy/CStyleCheck` was commented on #222 to remove the ignore.
Dependabot did not reply. The next run, on 2026-12-07 (run 47896138357), still
logged the ignore `> 1.5.1 - from @dependabot ignore command` for CStyleCheck
2.0.0, so the unignore had no effect (recorded on #420). No release is missed
yet, because v2.0.0 is the latest. The gap is accepted for `v0.04.0000` by
ETB-DEV-007, and #452 investigates and lifts the ignore.

**The ignore is lifted (#452, 2026-12-08).** GitHub's page on Dependabot
comment commands lists `@dependabot unignore` only for grouped updates, and
describes it as acting on the current pull request, which it closes and
replaces. #222 is not a grouped update and was closed, which is the likely
reason the unignore had no effect; the page does not say whether commands work
on closed pull requests. When it set the ignore, Dependabot had replied that it
would not propose CStyleCheck again "unless you re-open this PR". So on
2026-12-08 #222's deleted head branch was restored at its original commit and
#222 re-opened. Dependabot then answered `@dependabot show
dermot-murphy/CStyleCheck ignore conditions` with "No ignore conditions found".
#222 was closed again by hand, without merging, and the restored branch
deleted. Dependabot replied that it would not propose that release (v1.6.0)
again, but would propose a new version. The Dependabot run of 2026-12-08
(run 48025272163, started by hand) has `"ignore-conditions":[]` in its job
definition, logs no ignored versions for CStyleCheck, and finds no update
needed for v2.0.0, the latest release. The evidence is on #452. ETB-DEV-007 is
closed.

To skip one CStyleCheck release in future, close Dependabot's pull request for
it without a command: that skips the release only. `@dependabot ignore this
version` is not used, because of the range it stored here.

---

## 7. Coding-Standard Checker

`dermot-murphy/CStyleCheck@v2.0.0` is run by `.github/workflows/style.yml` against
`firmware/nordic_dongle`, its host unit tests and `firmware/pico2_test_board`. It is the mechanical enforcement of ETB-STD-002 and
ETB-STY-001. It is a dependency like any other: pinned by tag, its failures
treated as findings against the firmware source, and its unavailability treated
as a problem with the style job rather than a licence to merge unchecked C.

The pin is the **exact** version, `@v2.0.0`, not a floating `@v2`. Six things
are recorded here. The first four were found by running it rather than by
reading about it:

1. **`@v1` does not resolve.** The repository publishes exact version tags only,
   so a workflow referring to `@v1` fails to start. The `@v1` form came from the
   action's own usage example, which is not a tag list.
2. **v1.6.0 is skipped because its action is broken.** The checker runs
   correctly — 17 files, 0 violations — and the action then fails with
   `could not read results JSON`, because v1.6.0 writes its version banner into
   the results file the action parses as JSON. v1.5.1, v1.5.0 and v1.4.1 write
   the file cleanly. This is a defect in the supplier's product, of the kind
   §6 exists to notice; the response available to this project is to pin away
   from it, which is what §5 says about a dependency that misbehaves.
   **Re-checked 2026-10-05 for #203**, with the intention of moving to v1.6.0:
   the `v1.6.0` tag still points at `b8ddf41`, its `action.yml` still passes
   `--log` to the results file and parses that file as JSON, and v1.6.0's
   release notes say the new startup banner is "also written to the log file
   when `--log` is used". Run locally exactly as the action runs it, over all
   three steps of `style.yml`, every results file began with the two banner
   lines, and `json.loads` failed on each - the step would fail whatever the
   firmware contained. No newer release exists. The pin therefore stays at
   v1.5.1, and the baseline is not regenerated.
   Reported as dermot-murphy/CStyleCheck#439; Dependabot's proposal of v1.6.0
   (#222) was declined for it.
3. **An exact pin is what ETB-SUP8-001 §4 asks for anyway**, because a checker
   that silently changes its rule set changes what a green build means.
4. **v1.6.1 fixes the banner, and the pin moved to it on 2026-10-06 (#229).**
   Its release notes say the banner is no longer written to a `json`, `sarif`
   or `html` `--log` file, closing CStyleCheck#439. Run locally as the action
   runs it, over all three steps of `style.yml`, every results file parsed.
   Against v1.5.1 it found two differences, both dealt with in the same change:
   - **27 `function.prefix` findings in `firmware/nordic_dongle/src` moved by
     one line.** v1.6.1 reports each static function on the line of its
     definition, where v1.5.1 reported the line before it, the end of the
     comment above. They are the same 27 findings, not new ones. The baseline
     entries' line numbers were moved to match, so the baseline still holds
     the same 110 violations. Under Linux paths, as CI runs it, the dongle
     step reports 0 findings against the baseline.
   - **One new Pico finding**, `misc.constant_comparison` on
     `#if (BOARD_I2C_INSTANCE == 0U)` in `firmware/pico2_test_board/src/hal_pico.c`,
     a compile-time board selection. It is a false positive, reported as
     dermot-murphy/CStyleCheck#447, and the rule is disabled for that file in
     `.cstylecheck-pico-exclusions.yml` while the pin is at a version without
     the fix. The exclusion cannot
     be narrower: CStyleCheck keys an identifier entry on the first quoted text
     of the finding, which for this rule is the operator.

   The host unit tests step reported nothing under either version.
5. **The fix for CStyleCheck#447 shipped in v2.0.0 (2026-11-20).**
   CStyleCheck#447 was closed on 2026-10-06 by CStyleCheck#448, merged after
   v1.6.1 was released. v2.0.0's release notes say `misc.constant_comparison`
   no longer reports `#if` and `#elif` conditions.
6. **v2.0.0 is taken, on 2026-12-03 (#420).** It is a major release. Run in CI
   on every step of `style.yml` (run 47093353753, on commit 155d5d1), it differed from v1.6.1 in
   two ways, both dealt with in the same change:
   - **The `hal_pico.c` exclusion is lifted.** With it removed from
     `.cstylecheck-pico-exclusions.yml`, the PICO2 Test Board step reports 0
     findings, so the #447 fix holds for this code.
   - **One new dongle finding.** v2.0.0 checks an enum's last member
     (CStyleCheck#423), and reads the X-macro invocation
     `PROTOCOL_ERROR_TABLE(...)` in `firmware/nordic_dongle/include/protocol.h`
     as that member. That is a macro name, not a member, so the finding is
     excluded for that identifier only, in the new
     `.cstylecheck-dongle-exclusions.yml`. The generated members
     (`PROTO_ERR_*`) are not seen by the check at all; that their prefix
     differs from the one `proto_error_t` implies is #425.
   - **#425 lifts the dongle exclusion.** The dongle's error type is renamed
     `protocol_error_t`, with members `PROTOCOL_ERROR_*`, so the table name
     `PROTOCOL_ERROR_TABLE` carries both the module prefix every macro in
     `protocol.h` needs (the dongle step has no aliases file) and the prefix
     the type implies. `.cstylecheck-dongle-exclusions.yml` is removed and the
     dongle step runs with no exclusions. The PICO2 Test Board keeps
     `proto_error_t`, with members `PROTO_ERROR_*`: its aliases file maps the
     module `protocol` to `proto`.

   With these, every CStyleCheck step reports 0 findings.

Until #379 the dongle step ran against a baseline, which was written by the
pinned version and was not portable across versions: the same 113 violations
recorded by v1.6.0 were not matched by v1.5.1, and v1.6.1 reported 27 of
v1.5.1's 110 on different lines. #379 fixed what the baseline held and deleted
it, so no step has one. Moving the pin now means dealing, in the same change,
with whatever the newer version finds.

---

## 8. Acceptance of Supplied Items

A supplied item is accepted when it has been used successfully in a green CI
run or a recorded bench run, and its version is recorded in ETB-SVD-001. There is
no separate incoming inspection: for software dependencies, the build and the
suite *are* the inspection; for instruments, the first recorded run against real
hardware is.

---

## 9. Not Applicable

| ACQ.4 expectation | Status | Reason |
|---|---|---|
| Supplier agreements and their monitoring | Not applicable | No agreements exist; all dependencies are commercially or openly available products used under their published terms |
| Joint progress reviews with suppliers | Not applicable | No supplier relationship exists to review |
| Supplier corrective action requests | Performed, where the supplier has a public tracker | A defect is reported on the supplier's tracker, and the pin or workaround records it: CStyleCheck#439 (banner in the results file, fixed in v1.6.1) and CStyleCheck#447 (false positive, excluded until fixed), §7. Where there is no tracker, the only responses are those in §6 |
| Acceptance against contractual criteria | Replaced | §8 — acceptance against use in a green build or a recorded run |

These are recorded as not applicable, with the reason, rather than described as
performed.

---

## 10. Review & Approval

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
