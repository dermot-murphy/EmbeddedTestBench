<img src="../../assets/brand/svg/logos/embeddedtestbench-logo-compact.svg" alt="Embedded Test Bench" width="240">

# Software Version Description

*Automotive SPICE® PAM v4.0 | SUP.8 — Configuration Management*

---

## 1. Document Identification & Control

| Field | Value | Field | Value |
|---|---|---|---|
| **Document ID** | ETB-SVD-001 | **Version** | [latest, §2](#2-revision-history) |
| **Project** | Embedded Test Bench | **Date** | [latest, §2](#2-revision-history) |
| **Status** | [by location, ETB-SUP1-001 §6.3](EmbeddedTestBench_SUP1_Quality_Assurance_Plan.md#63-document-status) | **Classification** | Internal |
| **Author** | Claude | **Reviewer** | Dermot Murphy |
| **Approver** | Dermot Murphy | **Related Process** | SUP.8 |

> Reviewer and Approver are the same person; see ETB-DEV-002.

---

## 2. Revision History

| Version | Date | Author | Description of Change |
|---|---|---|---|
| 0.1 | 2026-09-19 | Claude | Initial |
| 0.2 | 2026-09-23 | Claude | Known problem 6 restated: the multimeter is implemented but unconfirmed against hardware, rather than deferred. |
| 0.3 | 2026-10-04 | Claude | #170: §4 repository identifier updated for the rename from `dermot-murphy/TestTools` to `dermot-murphy/EmbeddedTestBench`; the former name is kept beside it. |
| 0.4 | 2026-10-04 | Claude | #183: product renamed to Embedded Test Bench - document file name prefix `EmbeddedTestBench_`, identifier prefix `ETB-` (was `TB-`), product name in prose. Earlier revision rows keep the names in use when they were written. |
| 0.5 | 2026-10-05 | Claude | #188: rewritten for the first release, `v0.01.0000`. §4 identifies the release baseline and its tag; §5 restated for the current software, firmware, documents, specifications and tools; §6 brought up to the CI run on `develop` at cddb106 and the hardware qualification in ETB-SYS5-002; §7 lists the open defects #177 to #181 and drops limitations that no longer hold. The package version note in §5.1 is replaced: the package is renumbered to the project's version scheme. |
| 0.6 | 2026-10-05 | Claude | #215: revised for the release baseline `v0.01.0001`. §4 identifies the new tag and lists the changes since `v0.01.0000`; §5 brought up to date (package 0.01.0001, document versions, publish workflows, action and runner pins); §6 brought up to the CI run on `develop` at f1eac09 and the J-Link fixes confirmed on hardware; §7 drops #177 and #178 (fixed) and adds the CStyleCheck pin and the Windows timing test. The brand logo (ETB-SUP8-001 §6.3) and the Review & Approval table that points to the merge (§5.7), both held back from the `v0.01.0000` baseline, are applied. |
| 0.7 | 2026-10-23 | Claude | #268: revised for the release baseline `v0.02.0000`, a minor release. §4 identifies the new tag and lists the changes since `v0.01.0001`; §5 brought up to date (package 0.02.0000, dongle firmware 1.7.0 and protocol 1.7, document versions, CStyleCheck v1.6.1, both baselines); §6 brought up to the CI run on `develop` at 7507bda and the dongle and J-Link changes confirmed on hardware; §7 drops #180, #214, the CStyleCheck hold and the first wiki publication (all resolved), restates the simulated Kepler limitation now that #121 is done, and adds the limits of the DFU client. |
| 0.8 | 2026-10-23 | Claude | #271: revised for the release baseline `v0.02.0001`, a hotfix. §4 identifies the new tag, branched from `main` at 213fe0a, and its one change; §5 brought up to date (package 0.02.0001, document versions); §6 records the tests on the hotfix branch and the DFU retry on hardware; §7 item 14 restated for the SDK 15.2 bootloader. |
| 0.9 | 2026-10-23 | Claude | #275: revised for the release baseline `v0.02.0002`, a hotfix. §4 identifies the new tag, branched from `main` at 677f681, and its one change; §5 brought up to date (package 0.02.0002, document versions); §6 records the tests on the hotfix branch and the bench run; §7 item 14 notes the bootloader link retry. |
| 0.10 | 2026-11-17 | Claude | #325: revised for the release baseline `v0.03.0000`, a minor release of `develop` at a274967. §1 Version and Date link to the revision history (#210, held back from this document until now). §4 identifies the new tag and lists the changes since `v0.02.0002`; §5 brought up to date (package 0.03.0000, dongle firmware 1.8.0 and protocol 1.8, the PICO2 Test Board and S2-LP kit firmware, document versions, the Kepler plugin, workflows and pins); §6 records the tests on the release branch, CI on `develop`, and the regression run of Kepler's bench specifications on Kepler V11.03.0000 (2026-11-15 to 2026-11-16), the firmware this release is qualified against; §7 drops #179, #181 and the J-Link backend switch (#71), all fixed, restates the simulated Kepler limitation now that #122 is done, and adds the Kepler plugin interface still in transition (#238, #240, #243) and the instruments verified by unit tests only. |
| 0.11 | 2026-11-17 | Claude | #371: the Status cell links to the status rule, ETB-SUP1-001 §6.3. A document's status follows from where it is in the repository (Released, Agreed, In review, In work) and is not written in by hand. |
| 0.12 | 2026-12-07 | Claude | #410: revised for the release baseline `v0.04.0000`, a minor release of `develop` at 3116450. §3.2 adds ETB-SYS4-001, ETB-SUP1-001, ETB-MAN3-001, ETB-STD-001, ETB-DEV-004 and ETB-DEV-007. §4 identifies the new tag and lists the changes since `v0.03.0000`. §5 brought up to date: package 0.04.0000; dongle firmware 1.9.1, PICO2 Test Board V1.00.0002, S2-LP kit V1.00.0001; the flash and RAM row cites ETB-SWE4-002 §7.6, not §4.6; §5.3 lists the records and deviations added since `v0.03.0000` and gives status by location (ETB-SUP1-001 §6.3), not Draft; the release records and Windows test workflows; CStyleCheck v2.0.0 (#420), Cppcheck's MISRA addon, and no lint or C baseline (#379). §6 records CI on `develop` at 3116450, the base of the release branch, and the hardware check of #396. §7 gives the instruments as the record shows them (PicoScope 2026-11-13, PPK2 2026-11-14 with nothing wired, serial capture never run on hardware), drops the MISRA, compiler-flag and baseline items closed by #379, adds the integration cases not performed and the partial cases, and adds §7.2, the problems open at release (#452) and the open deviations ETB-DEV-001 to ETB-DEV-007. §8 names the new tag. |
| 0.13 | 2026-12-07 | Claude | #410, review round 1 (PR #453): F9, ETB-DEV-006 was closed at the release review (RR4, ETB-MAN3-002 §6.8), so it is not open at release as the 0.12 row and the §7.2 heading said: §7.2 is renamed "Problems and Deviations at Release", states that ETB-DEV-006 is closed and the other six deviations are open, and shows ETB-DEV-006 as closed. F11, §3.2 adds the documents the body cites that it left out: ETB-DEV-001, ETB-DEV-002, ETB-DEV-003, ETB-DEV-005, ETB-DEV-006, ETB-MAN3-002, ETB-SUP1-002, ETB-SWE5-001 and ETB-ANA-001. §7.1 item 4 also names the TDS3014B as not live on the bench, as ETB-DEV-004 §6 item 5 cites it. |
| 0.14 | 2026-12-07 | Claude | #410, review round 1 (PR #453): F2/F7 - §5.2, each firmware application row cites its image's manifest, now committed under `docs/aspice/firmware_images/v0.04.0000/`, and the image's sha256; the images row names the artefacts of `firmware.yml` run 47325489781 and their expiry, 2027-03-04; on the owner's decision of 2026-12-07 |

---

## 3. Purpose & Scope

### 3.1 Purpose

This document describes exactly what an Embedded Test Bench baseline contains, so
that the baseline can be rebuilt and a result produced by it can be attributed to
a known configuration.

### 3.2 Referenced Documents

| Document ID | Title | Version |
|---|---|---|
| ETB-SUP8-001 | Embedded Test Bench Configuration Management Plan | 0.39 |
| ETB-SUP9-001 | Embedded Test Bench Problem Resolution Management Plan | 0.17 |
| ETB-SYS5-001 | Embedded Test Bench System Qualification Test | 0.13 |
| ETB-SYS5-002 | Embedded Test Bench System Qualification Test Report | 1.11 |
| ETB-SWE4-002 | Embedded Test Bench Unit Verification Report | 1.106 |
| ETB-ACQ4-001 | Embedded Test Bench Supplier Monitoring Plan | 0.22 |
| ETB-PA2-001 | Embedded Test Bench Process Capability Records | 0.14 |
| ETB-SYS4-001 | Embedded Test Bench System Integration & Integration Test | 0.17 |
| ETB-SUP1-001 | Embedded Test Bench Quality Assurance Plan | 0.13 |
| ETB-MAN3-001 | Embedded Test Bench Project Management Plan | 0.15 |
| ETB-STD-001 | Embedded Test Bench Industry C Coding Standards — Applicability | 0.10 |
| ETB-DEV-004 | Embedded Test Bench Deviation Record — System Integration and Qualification on Hardware | 0.4 |
| ETB-DEV-007 | Embedded Test Bench Deviation Record — Dependabot Still Ignores CStyleCheck | 0.2 |
| ETB-DEV-001 | Embedded Test Bench Deviation Record — AI Authorship of Work Products | 0.7 |
| ETB-DEV-002 | Embedded Test Bench Deviation Record — Reviewer Independence | 0.7 |
| ETB-DEV-003 | Embedded Test Bench Deviation Record — Independence of Quality Assurance | 0.3 |
| ETB-DEV-005 | Embedded Test Bench Deviation Record — Integration and Qualification Cases Realised in Part | 0.3 |
| ETB-DEV-006 | Embedded Test Bench Deviation Record — Problem Alerts Not Raised for Three S2 Problems | 0.4 |
| ETB-MAN3-002 | Embedded Test Bench Release Progress and Risk Review Record | 0.7 |
| ETB-SUP1-002 | Embedded Test Bench Internal Audit Report — Release v0.03.0000 | 0.3 |
| ETB-SWE5-001 | Embedded Test Bench Software Integration & Integration Test | 0.14 |
| ETB-ANA-001 | Embedded Test Bench Repository Analysis Report | 0.12 |

### 3.3 Scope

The software, firmware, documents and tools that make up the baseline described
in §4. Physical instruments are identified per run, in the run's own report,
not here.

---

## 4. Baseline Identification

| Field | Value |
|---|---|
| **Baseline** | Release baseline `v0.04.0000`, a minor release after `v0.03.0000` |
| **Tag** | `v0.04.0000`, annotated, on the merge commit of `release/v0.04.0000` into `main` (ETB-SUP8-001 §5.6) |
| **Revision** | The commit the tag points to; the tag is the identifier (`git rev-parse v0.04.0000^{commit}`) |
| **Repository** | `dermot-murphy/EmbeddedTestBench` (formerly `dermot-murphy/TestTools`) |
| **Prepared on** | Branch `release/v0.04.0000`, taken from `develop` at 3116450 |
| **Date** | 2026-12-08, the planned date (milestone "v0.04.0000 — audit findings closed", ETB-MAN3-001 §7.1). The release date is the date of the merge into `main` |
| **Issue** | #410 |
| **Previous baseline** | `v0.03.0000` (ETB-SVD-001 0.10, #325), tagged on 4b71a51 on 2026-11-17 |

The tag and this document together are the baseline (ETB-SUP8-001 §7). The
baseline is not edited after the tag is created. A correction is a new release
with its own tag and a new revision of this document.

It is a minor release. Most of it closes the findings of the internal audit of
`v0.03.0000` (ETB-SUP1-002, #198) and of the pre-release audit of `develop`
(#444): documents, traces, records, checks and process rules. It also fixes
defects in the dongle firmware and the host drivers, adds a Windows leg to CI,
and adds the release records check and the export of the GitHub-only records.
Nothing in it breaks a specification written for `v0.03.0000`. Kepler
(innovateuk-sensor) uses Embedded Test Bench releases from `main` only. The
legacy Kepler names (`s2lp.kepler_frame`, `s2lp.kepler_samples`,
`configs/s2lp_kepler_433_rx.regs`) still load in this release, with a
deprecation warning (#238), although `benchtools/core/plugins.py` says they are
kept for one release; #240, which removes them, is not in this release.

**Changes since `v0.03.0000`:**

The milestone "v0.04.0000 — audit findings closed" holds 37 issues: 36 closed
and #410, this release, open (checked 2026-12-07). 42 pull requests were merged
into `develop` after the `v0.03.0000` tag (2026-11-17T09:36:12Z) and up to
3116450, the back-merge #361 among them.

| Area | Change | Issue / PR |
|---|---|---|
| Internal audit | The internal audit of `v0.03.0000` against Capability Level 2, ETB-SUP1-002 | #198 / #378 |
| System documents | SYS.2 and SYS.3 content: context, elements, dynamic views, analysis; SYS.4 cases for every interface, traced and resourced, with an integration report; SYS.5 scenarios for every requirement, the selection rule and the status against the current requirements; the trace chain stakeholder to system to software, per requirement | #365 / #393; #362 / #398; #363 / #399; #364 / #401 |
| Software documents | SWE.1 attributes (criterion, release, priority, analysis); SWE.2 and SWE.3 views, alternatives, dynamics and catalogue; SWE.4 results for `v0.03.0000`; SWE.5 and SWE.6 cases traced to tests and results; the ten missing host assertions of the partly realised SWE.5 and SWE.6 cases, with the console summary line now saying that a run was simulated | #366 / #394; #367 / #397; #369 / #395; #370 / #400; #431 / #439 |
| Traceability and document checks | The traceability checker names and cites units and includes the firmware; Markdown table integrity, the RTM figures and the RTM case mirrors are checked mechanically | #368 / #392; #447 / #451 |
| Unit conformance | pylint and the C coding standard brought to zero findings, with both baselines deleted; MISRA C:2012 checked in CI by Cppcheck's `misra` addon; the dongle build sets `-std=gnu11` and `-Wextra` on the project's own sources; patch bumps of the three firmware images | #379 / #402 |
| Management and support processes | Review evidence per pull request and document status by location; Referenced Documents tables cite released versions; configuration audit and recovery check; supplier monitoring (the AI supplier, current facts); problem and change records; process QA and the QA summary per release; project and risk management objectives, schedule and reviews; severity labels on the closed bug issues; Pico Technology's licence terms; the rules for working a ticket; labels and the QA review on the pull request, the release records RR1 to RR10, and the rating decisions of 2026-12-03 (also the corrective action of #419 and the fix of #432) | #371 / #381; #377 / #383; #374 / #386; #376 / #388; #375 / #389; #373 / #390; #372 / #391; #403 / #404; #382 / #407; #413 / #414; #423 / #424 |
| Pre-release fixes | Documentation findings of the pre-release dry-run audit (#380); of the #419 retrospective QA reviews; of the pre-release audit of `develop` (#444); ETB-DEV-006, the S2 alerts not raised for #419, #427 and #432 | #380 / #422; #427 / #440; #445 / #448; #449 / #450 |
| Release records | `scripts/export_github_records.py` exports the GitHub-only records at each release; the `Release records` check fails a release pull request into `main` without RR1 to RR8, and is required on `main` | #387 / #408; #433 / #434, #437 |
| CI | A Windows leg, `pytest (3.14, Windows)`, at the bench PC's Python, a required check; CStyleCheck v2.0.0, with the #447 exclusion lifted | #385 / #406; #420 / #426 |
| BLE dongle firmware | Firmware 1.9.0: the dongle reports lines it dropped in `+drop`; the protocol error enum members carry their type's prefix (firmware 1.9.1, PICO2 Test Board V1.00.0002; codes, texts and wire format unchanged). Protocol 1.8 is unchanged | #396 / #405; #425 / #443 |
| BLE dongle host | An advertised name that holds a space is joined and reported; a name part holding `=` no longer overwrites an `+adv` field silently, trailing spaces are kept, and the field order is pinned by tests; the simulator reports a run of lost lines in one `+drop`, as the firmware does, and the firmware's send-fail path is tested | #415 / #416; #430 / #438; #429 / #441 |
| J-Link | The timing docstring and the GDB view after `monitor` agree with the code; `halt()` reports a buffered breakpoint stop with its `bkptno`, and `monitor("go")` is refused; the host-clock timing test uses a fixed host clock for the trustworthy cases | #396 / #405; #428 / #442; #411 / #412 |
| Serial capture | The CLI test holds its script until the tool waits, so it no longer fails intermittently | #384 / #409 |

#446 (SUP.9 and SUP.10 records after the 2026-12-03 cut-off) was closed on the
owner's instruction with its items recorded on the issue; it has no pull
request. The full list is the merge commits on `develop` between `v0.03.0000`
and 3116450 (`git log --first-parent v0.03.0000..3116450`).

---

## 5. Contents

### 5.1 Software

| Item | Version | Notes |
|---|---|---|
| `benchtools` (Python package) | **0.04.0000** | `__version__` in `benchtools/__init__.py` and `version` in `pyproject.toml`; requires Python ≥ 3.8; no mandatory runtime dependencies |
| Optional extras | `spec` (PyYAML ≥ 6.0.3), `plot` (matplotlib ≥ 3.3), `visa` (pyvisa ≥ 1.11, pyvisa-py ≥ 0.5), `serial` (pyserial ≥ 3.5), `test` | A driver works on a bare Python install; extras add file formats, plots and transports |

> **Version as packaged.** Python packaging normalises versions under PEP 440,
> so `0.04.0000` is recorded in the built wheel's metadata as `0.4.0`: the wheel
> is `benchtools-0.4.0-py3-none-any.whl`, and `pip show benchtools` reports
> `0.4.0`. Both strings name the same version. The tag, `__version__` and every
> `--version` option give the project's form, `0.04.0000`. Checked on
> 2026-12-07 with `packaging.version.Version("0.04.0000")`, which gives
> `0.4.0`; the wheel was not built for this check.
>
> Earlier revisions of this document gave the package as 4.0.0, a number carried
> over from before the project's version scheme was set. No release was ever
> made under it, so nothing is lost by renumbering.

### 5.2 Firmware

| Item | Version | Notes |
|---|---|---|
| Nordic dongle application | 1.9.1 | `firmware/nordic_dongle/include/firmware_version.h`; host protocol 1.8 (`protocol.h`). 1.8.1 (#379), 1.9.0 (`+drop` reports dropped lines, #396) and 1.9.1 (error enum renamed, #425) since `v0.03.0000`. `send_package` needs 1.7.0 or later on the dongle. Image: manifest `docs/aspice/firmware_images/v0.04.0000/nordic_dongle/firmware_manifest.json`; `nordic_dongle_pca10059.hex` sha256 `5d0e3cd473fc078bf091b0346413025df31f9c5ff76e160b12cc2c155213bf04` |
| Dongle target | nRF52840, board PCA10059 | |
| Dongle platform | nRF5 SDK 17.1.0, S140 SoftDevice 7.2.0 | Vendor-supplied, not redistributed |
| PICO2 Test Board application | V1.00.0002 | `firmware/pico2_test_board/include/firmware_version.h`; versioned on its own scheme; V1.00.0001 (#379) and V1.00.0002 (#425) since `v0.03.0000`. Image: manifest `docs/aspice/firmware_images/v0.04.0000/pico2_test_board/firmware_manifest.json`; `pico2_test_board.uf2` sha256 `99b3a81894351958e0edb495959b52c11b43c2c83ec3ef45b9180da662f1fc1a` |
| Pico target and platform | Raspberry Pi Pico 2 (RP2350), Pico SDK 2.1.1 | `.github/workflows/firmware.yml` |
| S2-LP kit application | V1.00.0001 | `firmware/s2lp_kit/include/firmware_version.h`; NUCLEO-L053R8 (STM32L053R8, Cortex-M0+) with STEVAL-FKI433V2; no vendor SDK (#84); V1.00.0001 (#379) since `v0.03.0000`. Image: manifest `docs/aspice/firmware_images/v0.04.0000/s2lp_kit/firmware_manifest.json`; `s2lp_kit.hex` sha256 `d1118113ac927fc6659fddc5b60f907e9dfb9cf8f0102a1983b71cd62481a6b3` |
| Flash and RAM usage | Recorded by each CI build | ETB-SWE4-002 §7.6 |
| Dongle DFU package, Pico UF2, S2-LP kit image | Produced by the firmware workflow, kept 90 days | The release images are the artefacts of `firmware.yml` run 47325489781 on `8a0614e` (`nordic-dongle-firmware-<commit>`, `pico2-test-board-firmware-<commit>` and `s2lp-kit-firmware-<commit>`, where `<commit>` is the full SHA of `8a0614e`), which expire on 2027-03-04. Nothing under `firmware/` or in `firmware.yml` changed between `8a0614e` and the release. The images are not in the repository; their manifests are, under `docs/aspice/firmware_images/v0.04.0000/`, each giving the version, the source commit, the run, the artefact and the sha256 above |

The Kepler sensor firmware used during qualification is not part of this
baseline. Its manifests are under `specs/qualification/firmware/`.

### 5.3 Documents

| Document ID | Title | Version | Status |
|---|---|---|---|
| ETB-SYS2-001 | System Requirements Specification | 0.17 | Released |
| ETB-SYS3-001 | System Architecture | 0.14 | Released |
| ETB-SYS4-001 | System Integration & Integration Test | 0.17 | Released |
| ETB-SYS5-001 | System Qualification Test | 0.13 | Released |
| ETB-SYS5-002 | System Qualification Test Report | 1.11 | Released |
| ETB-SWE1-001 | Software Requirements Specification | 1.85 | Released |
| ETB-SWE2-001 | Software Architecture Description | 0.43 | Released |
| ETB-SWE3-001 | Software Detailed Design | 1.105 | Released |
| ETB-SWE3-002 | GPD-3303D Driver Design and Lessons Learned | 0.6 | Released |
| ETB-SWE4-001 | Software Unit Verification Specification | 1.120 | Released |
| ETB-SWE4-002 | Software Unit Verification Report | 1.106 | Released |
| ETB-SWE5-001 | Software Integration & Integration Test | 0.14 | Released |
| ETB-SWE6-001 | Software Qualification Test | 0.14 | Released |
| ETB-IF-001 | GPD-3303D Remote Control Interface Specification | 0.6 | Released |
| ETB-IF-002 | PicoScope 3000D Driver Interface and Dependencies | 0.4 | Released |
| ETB-RTM-001 | Requirements Traceability Matrix | 1.104 | Released |
| ETB-MAN3-001 | Project Management Plan | 0.15 | Released |
| ETB-MAN3-002 | Release Progress and Risk Review Record | 0.7 | Released |
| ETB-MAN5-001 | Risk Management Plan | 0.18 | Released |
| ETB-SUP1-001 | Quality Assurance Plan | 0.13 | Released |
| ETB-SUP1-002 | Internal Audit Report — Release v0.03.0000 | 0.3 | Released |
| ETB-SUP1-003 | Process Quality Assurance Record | 0.5 | Released |
| ETB-SUP8-001 | Configuration Management Plan | 0.39 | Released |
| ETB-SUP8-002 | Configuration Audit and Recovery Check Record | 0.8 | Released |
| ETB-SUP9-001 | Problem Resolution Management Plan | 0.17 | Released |
| ETB-SUP10-001 | Change Request Management Plan | 0.9 | Released |
| ETB-ACQ4-001 | Supplier Monitoring Plan | 0.22 | Released |
| ETB-SVD-001 | Software Version Description *(this document)* | 0.14 | Released |
| ETB-PA2-001 | Process Capability Records — Level 2 | 0.14 | Released |
| ETB-STD-001 | Industry C Coding Standards — Applicability | 0.10 | Released |
| ETB-STD-002 | Embedded C Coding Standard | 0.12 | Released |
| ETB-STY-001 | Embedded C Style Guide | 0.9 | Released |
| ETB-ANA-001 | Repository Analysis Report | 0.12 | Released |
| ETB-DEV-001 | Deviation Record — AI Authorship of Work Products | 0.7 | Released |
| ETB-DEV-002 | Deviation Record — Reviewer Independence | 0.7 | Released |
| ETB-DEV-003 | Deviation Record — Independence of Quality Assurance | 0.3 | Released |
| ETB-DEV-004 | Deviation Record — System Integration and Qualification on Hardware | 0.4 | Released |
| ETB-DEV-005 | Deviation Record — Integration and Qualification Cases Realised in Part | 0.3 | Released |
| ETB-DEV-006 | Deviation Record — Problem Alerts Not Raised for Three S2 Problems | 0.4 | Released |
| ETB-DEV-007 | Deviation Record — Dependabot Still Ignores CStyleCheck | 0.2 | Released |
| ETB-TMPL-001 | Work Product Review Record — Template | 0.9 | Released |
| ETB-TMPL-002 | Test Case Specification — Template | 0.8 | Released |
| ETB-DOCK-001 | Bench Tools in a Container: Investigation and Recommendation | 0.7 | Released |
| ETB-PICO-002 | PICO2 Test Board User Manual | 0.5 | Released |

The Version column is set by `python scripts/doc_versions.py number` on the
release branch, from each document's revision history (ETB-SUP8-001 §6.2).
Since #371 a document's status is not written into it: it follows from where
the copy is in the repository (ETB-SUP1-001 §6.3). Every copy in the tree of
the tag `v0.04.0000` is **Released**. Since #204, review and approval of a
change are given by the merge of its pull request (ETB-SUP8-001 §5.7), so each
document version in this table was merged by, or on the instruction of, the
Reviewer and Approver.

### 5.4 Specifications and Bench Descriptions

| Item | Purpose |
|---|---|
| `action.yml` | The bench-runner composite action this repository publishes, used as `dermot-murphy/EmbeddedTestBench@v0.04.0000` |
| `.github/workflows/bench.yml` | Runs the simulated-bench specifications through that action |
| `.github/workflows/tests.yml` | Runs the Python suite with coverage on Python 3.8, 3.9 and 3.12 on Linux, and on Python 3.14 on Windows (#385), gated at 90% |
| `.github/workflows/lint.yml` | Runs pylint over `benchtools/`, `tests/` and `scripts/`; any finding fails, with no baseline (#379) |
| `.github/workflows/style.yml` | Runs CStyleCheck and Cppcheck's MISRA C:2012 addon over the firmware; any finding fails, with no baseline (#379) |
| `.github/workflows/firmware.yml` | Builds and unit-tests the dongle, PICO2 Test Board and S2-LP kit firmware (path-filtered) |
| `.github/workflows/release_records.yml`, `scripts/release_records.py` | The `Release records` check on pull requests into `main`: RR1 to RR8 on a release, RR6 to RR8 on a hotfix (ETB-SUP8-001 §5.6, #433) |
| `scripts/export_github_records.py` | Exports the GitHub-only records (issues, pull requests, reviews, review threads, issue events, releases, milestones) at each release (#387) |
| `scripts/doc_versions.py` | Derives each document's version and date from its revision history, numbers the `next` rows on a release branch, and checks the Referenced Documents tables (#210, #377) |
| `scripts/lint.py` | The pylint runner |
| `.github/workflows/wiki_publish.yml`, `.github/workflows/pages_publish.yml`, `scripts/publish_docs.py` | Generate and publish the wiki and the `gh-pages` home page from `main` (ETB-SUP8-001 §5.8) |
| `.github/dependabot.yml` | Weekly GitHub Actions version updates, targeting `develop`. Dependabot still ignores CStyleCheck versions above 1.5.1 (ETB-DEV-007, #452) |
| `.github/workflows/constraints_refresh.yml`, `constraints/` | The exact Python libraries CI installs, refreshed weekly (#284); `constraints/py3.14.txt` for the Windows leg |
| `.github/workflows/ci_image.yml` | Builds the CI image that runs CI's Python legs locally (#282) |
| `benches/simulated_bench.yaml`, `benches/simulated.yaml` | The fully simulated bench |
| `benches/bench_pc.yaml`, `benches/lab1.yaml` | The Windows bench PC as qualified on 2026-10-04, and the lab bench |
| `benches/simulated/sensor/firmware_manifest.json` | Simulated sensor image, version 1.4.2 |
| `benches/simulated/dongle/firmware_manifest.json` | Simulated dongle image, version 1.9.1, protocol 1.8 |
| `specs/*.yaml`, `specs/sensor_commands.md` | Bench specifications, including bring-up (QS-01) and the BLE command set |
| `specs/qualification/` | The hardware qualification scenarios run for ETB-SYS5-002 |
| `plugins/kepler/` | The Kepler device plugin: decoder, register files and viewer panel, loaded through the plugin interface (#238) |

### 5.5 Build and Check Tools

| Tool | Version | Where pinned |
|---|---|---|
| Python (CI, test matrix) | 3.8, 3.9, 3.12 on Linux; 3.14 on Windows | `.github/workflows/tests.yml`; 3.8 is the floor `pyproject.toml` declares |
| Python (CI, lint) | 3.12 | `.github/workflows/lint.yml` |
| Python (CI, dongle DFU packaging) | 3.10 | `.github/workflows/firmware.yml` |
| Python (CI, wiki and home page publishing) | 3.12 | `.github/workflows/wiki_publish.yml`, `pages_publish.yml` |
| GitHub Actions | `actions/checkout@v7`, `actions/setup-python@v7`, `actions/upload-artifact@v7`, `actions/cache@v6` | All workflows (#203) |
| Runner images | `ubuntu-24.04`; the Python 3.8 test leg on `ubuntu-22.04`; the Python 3.14 test leg on `windows-2025` | All workflows (#203, #385) |
| `nrfutil` | 6.1.7 | `.github/workflows/firmware.yml`; exact pin, see ETB-ACQ4-001 §4.3 |
| GNU Arm Embedded toolchain, dongle | 10.3-2021.10 | `.github/workflows/firmware.yml` |
| Arm GNU toolchain, Pico and S2-LP kit | 14.2.Rel1 | `.github/workflows/firmware.yml` |
| Pico SDK | 2.1.1 | `.github/workflows/firmware.yml` |
| `dermot-murphy/CStyleCheck` | `@v2.0.0` | `.github/workflows/style.yml`, all four steps (#420) |
| Cppcheck, with its `misra` addon | 2.13.0, as installed from Ubuntu 24.04 by `apt-get`; not pinned | `.github/workflows/style.yml` (#379); version read from the `style` run on 3116450 |
| C rule configuration | `.cstylecheck.yml` with its per-step aliases and exclusions files; `.cppcheck-misra-suppressions.txt`. No baseline (#379) | Repository root |
| Python rule configuration | `[tool.pylint]` in `pyproject.toml`. No baseline (#379) | Repository root |
| `pytest`, `pytest-cov` | As declared in the `test` extra (`pytest-cov` ≥ 4.0); CI installs exact versions | `pyproject.toml`; `constraints/py3.8.txt`, `py3.9.txt`, `py3.12.txt`, `py3.14.txt` (#284, #385) |
| `pylint` | **4.0.8** | `constraints/lint.txt`; exact pin, because its rule set decides what a green lint means |

---

## 6. Verification Status

| Measure | Value |
|---|---|
| Continuous integration on the release branch base | CI on `develop` at 3116450, the commit `release/v0.04.0000` was taken from, on push, 2026-12-04, all successful: `tests` (run 47395407280), `lint` (47395406774), `style` (47395407307) and `bench` (47395406922). The CI of the release pull request into `main` is recorded when that pull request is opened |
| Tests passing | On 3116450: **4 750** passed and 2 skipped on each of `pytest (3.8)`, `pytest (3.9)` and `pytest (3.12)`; **4 752** passed on `pytest (3.14, Windows)`; none failed (`tests` run 47395407280) |
| Statement coverage | 95.33 % (3.8), 95.34 % (3.9), 95.36 % (3.12 and 3.14, Windows) against the 90% gate, in the same run |
| Requirements without a covering test | 0, enforced by `tests/test_traceability.py` |
| Firmware build and unit tests | The `firmware` workflow is path-filtered and did not run on 3116450. Its last run on `develop`, 47325489781 on 8a0614e (#443), succeeded; no file under `firmware/` and not the workflow changed between 8a0614e and 3116450 |
| C coding-standard check | `Embedded C standard` green on 3116450, with CStyleCheck v2.0.0 and Cppcheck 2.13.0, no baseline |
| Python lint | `pylint` green on 3116450, no baseline |
| System qualification on hardware | Not rerun for this release. The campaign of record is 2026-10-04: **44 of 64** system requirements then qualified (ETB-SYS5-002 §7.1). Against the current **73** at `v0.04.0000`: 43 qualified and 4 partly qualified by results carried from that campaign, 17 not qualified, and 9 added since and never assessed; none has a hardware result for this release (ETB-SYS5-002 §13.3). Deferred to `v0.05.0000` by ETB-DEV-004 (#421) |
| System integration | ETB-SYS4-001 §8.2: all 24 cases selected for `v0.04.0000`, none performed (ETB-DEV-004); 17 have evidence from other bench runs and 7 have none |
| Kepler regression run | Not rerun for this release. The latest is the run of 2026-11-15 to 2026-11-16 on Kepler V11.03.0000 with sensor 5C1712, recorded for `v0.03.0000` (#325; `docs/aspice/qualification/2026-11-16/325_kepler_v11_03/`) |
| Hardware runs of changes since `v0.03.0000` | One: the #396 check of 2026-11-17, dongle firmware 1.9.0 on the bench dongle, `+drop` count equal to the firmware's dropped total, PASS (`docs/aspice/qualification/2026-11-17/396_dongle_drop/`). Dongle firmware 1.9.1 and PICO2 Test Board V1.00.0002 (#425) and S2-LP kit V1.00.0001 (#379) have no hardware record in this repository; #425 states that their codes, texts and wire format are unchanged |

The release branch changes the version, the release documents and records of
ETB-SUP8-001 §5.6 (ETB-DEV-007 among them), the document version numbers and
this document (`git diff 3116450 v0.04.0000` lists them).

---

## 7. Known Problems and Limitations

### 7.1 Limitations

| # | Limitation | Reference |
|---|---|---|
| 1 | #178 (J-Link), #179 (S2-LP receive after a transmit) and #181 (TTi 1604 frequency and ohms) are fixed, and the runs in ETB-SYS5-002 §12.2 exercised the fixes, but QS-01b, QS-07 and QS-09 have not been rerun, so ETB-SYS2-004, -031, -046, -051 and -053 are still recorded as not qualified. They are requalified at `v0.05.0000` | ETB-SYS5-002 §7.1, §12.3; ETB-DEV-004 |
| 2 | System qualification is incomplete: of 73 system requirements, 43 are qualified and 4 partly qualified by results carried from the 2026-10-04 campaign, 17 are not qualified, and 9 added since have never been assessed. No requirement has a hardware result for this release. The features added since `v0.01.0000` are verified by unit tests and the hardware runs in §6, not by a qualification run | ETB-SYS5-002 §13.3; ETB-DEV-004; #421 |
| 3 | None of the 24 system integration cases of ETB-SYS4-001 has been performed as an integration case; 17 have evidence from other bench runs | ETB-SYS4-001 §8.2; ETB-DEV-004; #421 |
| 4 | Instruments, as the record shows them. The PicoScope 3405D MSO (#200) was checked on the bench on 2026-11-13: among other checks, a 32-setting sweep from 10 Hz to 12 kHz against the PICO2 Test Board's generator, every frequency within ±40 ppm of the frequency the board reported; its digital channels, digital trigger and signal generator are not yet confirmed (PSCOPE-OPEN-01 to -05). The Nordic PPK2 (#342) was checked on 2026-11-14 with nothing wired to it; a current through a real load is not yet shown (PPK-OPEN-01 to -03, #344). The serial capture instrument (#247) has never been run on hardware: no USB serial adapter or device UART was connected. All three are otherwise verified by unit tests against simulators. The Tektronix TDS3014B is not live on the bench, and its driver is verified against a simulator only (ETB-SYS5-002 §3.3) | ETB-SWE4-002 §13C, §13D; ETB-SYS5-002 §3.3, §12.1; ETB-DEV-004 §4 |
| 5 | The Kepler plugin interface is in transition. The plugin loads from this repository's `plugins/kepler`; loading it from an innovateuk-sensor checkout is not yet shown on the bench (#238). The legacy Kepler names still load, with a deprecation warning, until #240 removes them. Kepler's specifications do not yet use the frame measures of #243 | #238, #240, #243 |
| 6 | The Kepler regression run used one sensor, 5C1712, on one firmware version, V11.03.0000, and was made for `v0.03.0000`; it was not rerun for this release | #239, #325, §6 |
| 7 | Qualification has not been reproduced by an independent engineer (QS-05) | ETB-SYS5-002 §11 |
| 8 | Two software integration cases, ETB-IT-03 and ETB-IT-16, are realised in part: their pass criteria need the bench, which the host tests cannot show | ETB-DEV-005; ETB-SWE5-001 §6 |
| 9 | Cppcheck's `misra` addon is not a certified checker and does not implement every rule or any directive; what it cannot see rests on review | ETB-STD-001 §7.1 |
| 10 | Python 3.8 is end-of-life upstream. It is tested because `pyproject.toml` declares it as the floor; when supporting it stops being tenable, the floor should be raised rather than the leg dropped | ETB-ANA-001 §6.1 |
| 11 | pylint's `duplicate-code` is disabled because its output is not reproducible across machines | `pyproject.toml`, `[tool.pylint]` |
| 12 | The simulated S2-LP kit receives the simulated Kepler sensor's frames (#122), but Kepler's specifications are written for the real bench and are not run on the simulated one | #119 |
| 13 | The DFU client has been run against two bootloaders on one sensor, 5C1712: Kepler V1.01.0000 (SDK 15.2) and V2.00.0000. On both, at a 30 ms interval with 20-byte pieces, the first data object of an image loses data unless the client waits after its create; the client finds the loss in a receipt and sends the image again with a 0.15 s pause, so each such transfer takes one retry. Why the data is lost is inferred (the flash page erase), not traced. A bootloader link that fails to establish (0x3E) is tried again (#275); hardware cannot force one, so that retry is shown by unit tests only. The client needs dongle firmware 1.7.0 or later; an older dongle refuses `dfucp` as an unknown command | #244, #271, #275; ETB-SWE4-002 §10.6 to §10.8 |
| 14 | Dependabot still ignores every CStyleCheck version above 1.5.1, after the unignore of #420. Nothing is missed today: the pin, v2.0.0, is the latest CStyleCheck release | ETB-DEV-007; #452 |

Items 1 to 3 wait for the hardware work of `v0.05.0000` (#421). The items of
`v0.03.0000` on MISRA in CI, the dongle build's `-std` and `-Wextra`, and the
pylint and C baselines are dropped: #379 closed them. The other items are the
distance between what Embedded Test Bench is shown to do and what it will
eventually be shown to do, recorded so that the distance is visible.

### 7.2 Problems and Deviations at Release

Problems open at release (issues labelled `bug`, checked 2026-12-07):

| Issue | Severity | Problem |
|---|---|---|
| #452 | S3 | Dependabot still ignores CStyleCheck after the unignore on #222 (ETB-DEV-007) |

Deviations: ETB-DEV-006 is closed; the other six are open at release.

| Deviation | Subject | Disposition |
|---|---|---|
| ETB-DEV-001 | AI authorship of work products | Accepted with justification |
| ETB-DEV-002 | Reviewer independence: the Reviewer and the Approver are one person | Accepted with justification |
| ETB-DEV-003 | Independence of quality assurance | Accepted with justification (owner's decision, 2026-11-17) |
| ETB-DEV-004 | System integration and qualification on hardware not performed for this release; three instruments not available on the bench as the cases need them | Accepted, time-limited, until `v0.05.0000` (#421) |
| ETB-DEV-005 | ETB-IT-03 and ETB-IT-16 realised in part | Accepted while the limit stands, reviewed at each release |
| ETB-DEV-006 | The S2 alerts not raised for #419, #427 and #432 | **Closed** at the release review of `v0.04.0000` (RR4, ETB-MAN3-002 §6.8). It was accepted for those three problems only |
| ETB-DEV-007 | Dependabot still ignores CStyleCheck | Accepted for `v0.04.0000` (owner's decision, 2026-12-07); closed when a Dependabot run no longer shows the ignore (#452) |

Each deviation is confirmed, extended or closed at the release review, RR4,
recorded in ETB-MAN3-002.

---

## 8. Installation

From a clone, at the release:

```
git checkout v0.04.0000
pip install -e .[spec,serial,test]
pytest
```

Without cloning:

```
pip install "benchtools @ git+https://github.com/dermot-murphy/EmbeddedTestBench@v0.04.0000"
```

The firmware is built with `make` under `firmware/nordic_dongle` and with CMake
under `firmware/pico2_test_board`, and with `make` under
`firmware/s2lp_kit`, with the tool versions of §5.5.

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
