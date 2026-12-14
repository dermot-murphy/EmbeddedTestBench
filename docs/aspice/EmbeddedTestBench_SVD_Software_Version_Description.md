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
| 0.15 | 2026-12-14 | Claude | #488: revised for the release baseline `v0.05.0000`, a minor release of `develop` at d267d95, made on the owner's instruction of 2026-12-13 without the hardware campaign of #421. §3.2 adds ETB-SYS2-001, ETB-SUP1-003 and ETB-SUP8-002, which the body cites. §4 identifies the new tag and lists the changes since `v0.04.0000`. §5 brought up to date: package 0.05.0000; S2-LP kit firmware V1.01.0000 with line protocol 2 (#463); the dongle and PICO2 Test Board firmware unchanged; the images and manifests a release keeps under `docs/aspice/firmware_images/v0.05.0000/` (ETB-SUP8-001 §6.1, #454); the Kepler reference run's specifications, run file and script (#239), the shaker and J-Link backup specifications and benches. §6 records CI on `develop` at d267d95, the hardware runs since `v0.04.0000`, and the Kepler reference run (RR11), which replaces the "Kepler regression run" row; that row of the `v0.03.0000` and `v0.04.0000` SVDs was its precursor (ETB-SUP8-001 §5.6). §7 restates the instruments with the owner's statements of 2026-12-13 and 2026-12-14, replaces the regression-run limit with the reference run's, adds ETB-SYS2-093 (#489), drops the Dependabot item (#452 fixed, ETB-DEV-007 closed), and lists the problems and deviations open at release: ETB-DEV-004 extended to `v0.06.0000`. §8 names the new tag. |
| 0.16 | 2026-12-14 | Claude | #488, local review round 1: §6 the RR11 row gives the dongle firmware the run used; §7 item 2 gives the counts of ETB-SYS5-002 §14.5; §7 item 6 states how this release's RR11 departed from the method it describes |
| 0.17 | 2026-12-14 | Claude | #488: §5.2, §5.4 and §6 - the release images, their SHA-256 and the `firmware` run 49302290385 on `f040037`, the release branch head, which they are taken from |

---

## 3. Purpose & Scope

### 3.1 Purpose

This document describes exactly what an Embedded Test Bench baseline contains, so
that the baseline can be rebuilt and a result produced by it can be attributed to
a known configuration.

### 3.2 Referenced Documents

| Document ID | Title | Version |
|---|---|---|
| ETB-SUP8-001 | Embedded Test Bench Configuration Management Plan | 0.45 |
| ETB-SUP9-001 | Embedded Test Bench Problem Resolution Management Plan | 0.19 |
| ETB-SYS5-001 | Embedded Test Bench System Qualification Test | 0.21 |
| ETB-SYS5-002 | Embedded Test Bench System Qualification Test Report | 1.19 |
| ETB-SWE4-002 | Embedded Test Bench Unit Verification Report | 1.122 |
| ETB-ACQ4-001 | Embedded Test Bench Supplier Monitoring Plan | 0.23 |
| ETB-PA2-001 | Embedded Test Bench Process Capability Records | 0.16 |
| ETB-SYS4-001 | Embedded Test Bench System Integration & Integration Test | 0.20 |
| ETB-SUP1-001 | Embedded Test Bench Quality Assurance Plan | 0.13 |
| ETB-MAN3-001 | Embedded Test Bench Project Management Plan | 0.17 |
| ETB-STD-001 | Embedded Test Bench Industry C Coding Standards — Applicability | 0.10 |
| ETB-DEV-004 | Embedded Test Bench Deviation Record — System Integration and Qualification on Hardware | 0.7 |
| ETB-DEV-007 | Embedded Test Bench Deviation Record — Dependabot Still Ignores CStyleCheck | 0.4 |
| ETB-DEV-001 | Embedded Test Bench Deviation Record — AI Authorship of Work Products | 0.7 |
| ETB-DEV-002 | Embedded Test Bench Deviation Record — Reviewer Independence | 0.7 |
| ETB-DEV-003 | Embedded Test Bench Deviation Record — Independence of Quality Assurance | 0.3 |
| ETB-DEV-005 | Embedded Test Bench Deviation Record — Integration and Qualification Cases Realised in Part | 0.3 |
| ETB-DEV-006 | Embedded Test Bench Deviation Record — Problem Alerts Not Raised for Three S2 Problems | 0.4 |
| ETB-MAN3-002 | Embedded Test Bench Release Progress and Risk Review Record | 0.12 |
| ETB-SUP1-002 | Embedded Test Bench Internal Audit Report — Release v0.03.0000 | 0.6 |
| ETB-SWE5-001 | Embedded Test Bench Software Integration & Integration Test | 0.18 |
| ETB-ANA-001 | Embedded Test Bench Repository Analysis Report | 0.12 |
| ETB-SYS2-001 | Embedded Test Bench System Requirements Specification | 0.22 |
| ETB-SUP1-003 | Embedded Test Bench Process Quality Assurance Record | 0.7 |
| ETB-SUP8-002 | Embedded Test Bench Configuration Audit and Recovery Check Record | 0.11 |

### 3.3 Scope

The software, firmware, documents and tools that make up the baseline described
in §4. Physical instruments are identified per run, in the run's own report,
not here.

---

## 4. Baseline Identification

| Field | Value |
|---|---|
| **Baseline** | Release baseline `v0.05.0000`, a minor release after `v0.04.0000` |
| **Tag** | `v0.05.0000`, annotated, on the merge commit of `release/v0.05.0000` into `main` (ETB-SUP8-001 §5.6) |
| **Revision** | The commit the tag points to; the tag is the identifier (`git rev-parse v0.05.0000^{commit}`) |
| **Repository** | `dermot-murphy/EmbeddedTestBench` (formerly `dermot-murphy/TestTools`) |
| **Prepared on** | Branch `release/v0.05.0000`, taken from `develop` at d267d95 |
| **Date** | Released before the planned date, 2027-01-19 (milestone "v0.05.0000 — hardware qualification", ETB-MAN3-001 §7.1), on the owner's instruction of 2026-12-13: "Release v0.05.0000 now" (#488). The release date is the date of the merge into `main` |
| **Issue** | #488 |
| **Previous baseline** | `v0.04.0000` (ETB-SVD-001 0.14, #410), tagged on 31d24bb on 2026-12-07 |

The tag and this document together are the baseline (ETB-SUP8-001 §7). The
baseline is not edited after the tag is created. A correction is a new release
with its own tag and a new revision of this document.

It is a minor release, and the first that makes the release record RR11, the
Kepler reference run (ETB-SUP8-001 §5.6, #239). Its main change is that run:
one command, `scripts/kepler_reference.py`, backs up the bench's J-Link
sensor, programs the Kepler firmware named for the release, runs a fixed
subset of Kepler's automated set from an innovateuk-sensor clone at a pinned
ref, restores the sensor and checks the restore. It also adds the J-Link
backup and restore, a `requires: {benchtools: ...}` block for specification
and bench files with the `benchtools` version in every report, transmission on
the project's S2-LP kit firmware (V1.01.0000), and a calibrated shaker driver,
and it fixes defects in the J-Link, S2-LP kit, PPK2 and event log host code.

The milestone's hardware work, #421 (the SYS.4 integration cases and the SYS.5
requalification), is not in this release. On the owner's decisions of
2026-12-13 (#488, #421) #421 stays open and moves to the next release, and
ETB-DEV-004 is extended to `v0.06.0000`.

A `requires` block is optional: a specification or bench file without one
states no requirement, and its report says "none stated" (#466). Kepler
(innovateuk-sensor) uses Embedded Test Bench releases from `main` only. The
legacy Kepler names (`s2lp.kepler_frame`, `s2lp.kepler_samples`,
`configs/s2lp_kepler_433_rx.regs`) still load in this release, with a
deprecation warning (#238), although `benchtools/core/plugins.py` says they are
kept for one release; #240, which removes them, is paused on the owner's
decision of 2026-11-15.

**Changes since `v0.04.0000`:**

The milestone "v0.05.0000 — hardware qualification" holds 8 issues: 6 closed,
and #421 and #488, this release, open (checked 2026-12-14). 24 pull requests
were merged into `develop` after the `v0.04.0000` tag (2026-12-07T21:28:00Z)
and up to d267d95, the back-merge #455 among them.

| Area | Change | Issue / PR |
|---|---|---|
| Release `v0.04.0000` | The back-merge of `v0.04.0000`; its records RR9 and RR10; the re-audit of `v0.04.0000` and the final Capability Level 2 ratings | #410 / #455, #456; #380 / #459 |
| Kepler reference run (RR11) | `scripts/kepler_reference.py` runs QS-20 in one command, from `specs/qualification/kepler_reference.yaml`, `kepler_reference_run.yaml` and `kepler_reference_restore.yaml`; RR11 is a release record, checked by `Release records` from `v0.05.0000`; the J-Link backup of flash and UICR and the restore from a backup; `requires: {benchtools: ...}` in specification and bench files and the `benchtools` version in every report; the `gdb` backend halts a running core to read or write memory; JLINK-OPEN-06 verified on hardware, with the J-Link on 5C168B; the evidence of the first reference run; IDs and addresses shown in hex in reports and logs | #239 / #466, #467, #468, #473, #474, #475, #476, #477 |
| S2-LP kit | Firmware V1.01.0000 transmits a single packet with `tx`, line protocol 2, and the driver transmits on it; QS-07 covers the project's kit firmware and its identification (`qs07b_kit_firmware.yaml`); the kit probe finds the kit firmware with ST's banner left in the buffer, and stops a board left inside ST's receive loop | #463 / #469; #457 / #461; #465 / #484; #483 / #485 |
| Shaker | A calibrated shaker driver: calibrated against a reference, then set open loop in use (`benchtools.instruments.shaker`, `specs/shaker.yaml`, `benches/bench_pc_shaker*.yaml`, `benches/calibration/bench_pc_shaker.json`) | #246 / #470 |
| J-Link | The J-Link unit named by role, with a UICR guard on the destructive specifications; the `gdb` backend's flash time includes the programming | #471 / #478; #472 / #479 |
| Firmware manifests | The PICO2 Test Board and S2-LP kit builds write their firmware manifest; a release keeps its images with their manifests | #454 / #462 |
| Event log and PPK2 | The event log writes a sensor's text reply as text; `ppk2 power on` is documented as lasting only while the command holds the port | #481 / #482; #480 / #487 |
| Traceability | The traceability checks run without git, on an exported tree | #458 / #460 |
| Dependabot | The Dependabot ignore of CStyleCheck is lifted; ETB-DEV-007 closed | #452 / #464 |
| Documentation | The docs index points to the release the Kepler bench file names | #199 / #486 |

The full list is the merge commits on `develop` between `v0.04.0000` and
d267d95 (`git log --first-parent v0.04.0000..d267d95`).

---

## 5. Contents

### 5.1 Software

| Item | Version | Notes |
|---|---|---|
| `benchtools` (Python package) | **0.05.0000** | `__version__` in `benchtools/__init__.py` and `version` in `pyproject.toml`; requires Python ≥ 3.8; no mandatory runtime dependencies |
| Optional extras | `spec` (PyYAML ≥ 6.0.3), `plot` (matplotlib ≥ 3.3), `visa` (pyvisa ≥ 1.11, pyvisa-py ≥ 0.5), `serial` (pyserial ≥ 3.5), `test` | A driver works on a bare Python install; extras add file formats, plots and transports |

> **Version as packaged.** Python packaging normalises versions under PEP 440,
> so `0.05.0000` is recorded in the built wheel's metadata as `0.5.0`: the wheel
> is `benchtools-0.5.0-py3-none-any.whl`, and `pip show benchtools` reports
> `0.5.0`. Both strings name the same version. The tag, `__version__` and every
> `--version` option give the project's form, `0.05.0000`. Checked on
> 2026-12-14 with `packaging.version.Version("0.05.0000")`, which gives
> `0.5.0`; the wheel was not built for this check.
>
> Earlier revisions of this document gave the package as 4.0.0, a number carried
> over from before the project's version scheme was set. No release was ever
> made under it, so nothing is lost by renumbering.

### 5.2 Firmware

| Item | Version | Notes |
|---|---|---|
| Nordic dongle application | 1.9.1 | `firmware/nordic_dongle/include/firmware_version.h`; host protocol 1.8 (`protocol.h`). Unchanged since `v0.04.0000`. `send_package` needs 1.7.0 or later on the dongle. Image: `docs/aspice/firmware_images/v0.05.0000/nordic_dongle/nordic_dongle_pca10059.hex`, sha256 `e1f75e85759f10bf988499c21bc8e81eb88bc186765edf11b0e525e091d58c84`, with its `firmware_manifest.json` |
| Dongle target | nRF52840, board PCA10059 | |
| Dongle platform | nRF5 SDK 17.1.0, S140 SoftDevice 7.2.0 | Vendor-supplied, not redistributed |
| PICO2 Test Board application | V1.00.0002 | `firmware/pico2_test_board/include/firmware_version.h`; versioned on its own scheme; unchanged since `v0.04.0000`. Its build now writes its manifest (#454). Image: `docs/aspice/firmware_images/v0.05.0000/pico2_test_board/pico2_test_board.uf2`, sha256 `3c53c7d8fd737e7c377a4e1420a390740ebba960016202397de000bc8a67a2bf`, with its `firmware_manifest.json` |
| Pico target and platform | Raspberry Pi Pico 2 (RP2350), Pico SDK 2.1.1 | `.github/workflows/firmware.yml` |
| S2-LP kit application | V1.01.0000 | `firmware/s2lp_kit/include/firmware_version.h`; line protocol 2 (`PROTO_VERSION`, `protocol.h`), which adds `tx` (#463); NUCLEO-L053R8 (STM32L053R8, Cortex-M0+) with STEVAL-FKI433V2; no vendor SDK (#84). V1.01.0000 (#463) since `v0.04.0000`; its build now writes its manifest (#454). Image: `docs/aspice/firmware_images/v0.05.0000/s2lp_kit/s2lp_kit.hex`, sha256 `224068a7904e3c8ebec76fa38a07aced01713fcf92f8b34e4619ee616d9b9b7d`, with its `firmware_manifest.json` |
| Flash and RAM usage | Recorded by each CI build | ETB-SWE4-002 §7.6 |
| Dongle DFU package, Pico UF2, S2-LP kit image | Produced by the firmware workflow, kept 90 days; the release keeps its images in the repository | The release images are taken from `firmware.yml` run 49302290385 on `f040037`, the head of `release/v0.05.0000`, and kept with their manifests under `docs/aspice/firmware_images/v0.05.0000/<firmware>/` (ETB-SUP8-001 §6.1, #454). Each manifest gives the version, the build date (the commit's, from `SOURCE_DATE_EPOCH`) and the sha256 above. `v0.04.0000` kept the manifests only |

The Kepler sensor firmware used during qualification and by the Kepler
reference run is not part of this baseline. The manifests under
`specs/qualification/firmware/` are for it, and the reference run names its
firmware by path and sha256 in `specs/qualification/kepler_reference_run.yaml`;
the image itself is never copied into this repository.

### 5.3 Documents

| Document ID | Title | Version | Status |
|---|---|---|---|
| ETB-SYS2-001 | System Requirements Specification | 0.22 | Released |
| ETB-SYS3-001 | System Architecture | 0.16 | Released |
| ETB-SYS4-001 | System Integration & Integration Test | 0.20 | Released |
| ETB-SYS5-001 | System Qualification Test | 0.21 | Released |
| ETB-SYS5-002 | System Qualification Test Report | 1.19 | Released |
| ETB-SWE1-001 | Software Requirements Specification | 1.96 | Released |
| ETB-SWE2-001 | Software Architecture Description | 0.49 | Released |
| ETB-SWE3-001 | Software Detailed Design | 1.127 | Released |
| ETB-SWE3-002 | GPD-3303D Driver Design and Lessons Learned | 0.6 | Released |
| ETB-SWE4-001 | Software Unit Verification Specification | 1.149 | Released |
| ETB-SWE4-002 | Software Unit Verification Report | 1.122 | Released |
| ETB-SWE5-001 | Software Integration & Integration Test | 0.18 | Released |
| ETB-SWE6-001 | Software Qualification Test | 0.15 | Released |
| ETB-IF-001 | GPD-3303D Remote Control Interface Specification | 0.6 | Released |
| ETB-IF-002 | PicoScope 3000D Driver Interface and Dependencies | 0.4 | Released |
| ETB-RTM-001 | Requirements Traceability Matrix | 1.118 | Released |
| ETB-MAN3-001 | Project Management Plan | 0.17 | Released |
| ETB-MAN3-002 | Release Progress and Risk Review Record | 0.12 | Released |
| ETB-MAN5-001 | Risk Management Plan | 0.22 | Released |
| ETB-SUP1-001 | Quality Assurance Plan | 0.13 | Released |
| ETB-SUP1-002 | Internal Audit Report — Release v0.03.0000 | 0.6 | Released |
| ETB-SUP1-003 | Process Quality Assurance Record | 0.7 | Released |
| ETB-SUP8-001 | Configuration Management Plan | 0.45 | Released |
| ETB-SUP8-002 | Configuration Audit and Recovery Check Record | 0.11 | Released |
| ETB-SUP9-001 | Problem Resolution Management Plan | 0.19 | Released |
| ETB-SUP10-001 | Change Request Management Plan | 0.9 | Released |
| ETB-ACQ4-001 | Supplier Monitoring Plan | 0.23 | Released |
| ETB-SVD-001 | Software Version Description *(this document)* | 0.17 | Released |
| ETB-PA2-001 | Process Capability Records — Level 2 | 0.16 | Released |
| ETB-STD-001 | Industry C Coding Standards — Applicability | 0.10 | Released |
| ETB-STD-002 | Embedded C Coding Standard | 0.12 | Released |
| ETB-STY-001 | Embedded C Style Guide | 0.9 | Released |
| ETB-ANA-001 | Repository Analysis Report | 0.12 | Released |
| ETB-DEV-001 | Deviation Record — AI Authorship of Work Products | 0.7 | Released |
| ETB-DEV-002 | Deviation Record — Reviewer Independence | 0.7 | Released |
| ETB-DEV-003 | Deviation Record — Independence of Quality Assurance | 0.3 | Released |
| ETB-DEV-004 | Deviation Record — System Integration and Qualification on Hardware | 0.7 | Released |
| ETB-DEV-005 | Deviation Record — Integration and Qualification Cases Realised in Part | 0.3 | Released |
| ETB-DEV-006 | Deviation Record — Problem Alerts Not Raised for Three S2 Problems | 0.4 | Released |
| ETB-DEV-007 | Deviation Record — Dependabot Still Ignores CStyleCheck | 0.4 | Released |
| ETB-TMPL-001 | Work Product Review Record — Template | 0.9 | Released |
| ETB-TMPL-002 | Test Case Specification — Template | 0.8 | Released |
| ETB-DOCK-001 | Bench Tools in a Container: Investigation and Recommendation | 0.8 | Released |
| ETB-PICO-002 | PICO2 Test Board User Manual | 0.5 | Released |

The Version column is set by `python scripts/doc_versions.py number` on the
release branch, from each document's revision history (ETB-SUP8-001 §6.2).
No controlled document was added or removed since `v0.04.0000`.
Since #371 a document's status is not written into it: it follows from where
the copy is in the repository (ETB-SUP1-001 §6.3). Every copy in the tree of
the tag `v0.05.0000` is **Released**. Since #204, review and approval of a
change are given by the merge of its pull request (ETB-SUP8-001 §5.7), so each
document version in this table was merged by, or on the instruction of, the
Reviewer and Approver.

### 5.4 Specifications and Bench Descriptions

| Item | Purpose |
|---|---|
| `action.yml` | The bench-runner composite action this repository publishes, used as `dermot-murphy/EmbeddedTestBench@v0.05.0000` |
| `.github/workflows/bench.yml` | Runs the simulated-bench specifications through that action |
| `.github/workflows/tests.yml` | Runs the Python suite with coverage on Python 3.8, 3.9 and 3.12 on Linux, and on Python 3.14 on Windows (#385), gated at 90% |
| `.github/workflows/lint.yml` | Runs pylint over `benchtools/`, `tests/` and `scripts/`; any finding fails, with no baseline (#379) |
| `.github/workflows/style.yml` | Runs CStyleCheck and Cppcheck's MISRA C:2012 addon over the firmware; any finding fails, with no baseline (#379) |
| `.github/workflows/firmware.yml` | Builds and unit-tests the dongle, PICO2 Test Board and S2-LP kit firmware (path-filtered); each build writes its manifest beside its image, with the build date from `SOURCE_DATE_EPOCH` (#454) |
| `.github/workflows/release_records.yml`, `scripts/release_records.py` | The `Release records` check on pull requests into `main`: RR1 to RR8 on a release, and RR11 from `v0.05.0000`; RR6 to RR8 on a hotfix (ETB-SUP8-001 §5.6, #433, #239) |
| `scripts/kepler_reference.py` | The Kepler reference run (QS-20 of ETB-SYS5-001, release record RR11) in one command: refuses the run unless the firmware's sha256, the clone's commit and the sensor are the run file's, then backs up, programs, runs the Kepler subset and restores (#239) |
| `specs/qualification/kepler_reference.yaml`, `kepler_reference_restore.yaml` | The reference run's first half (back up flash and UICR through the J-Link, program the reference image with the sensor ID kept, check the version) and last half (restore from the backup, check `RD VERSION`, `RD SHA`, `RD ID` and `RD CONFIG` against the replies recorded before) (#239) |
| `specs/qualification/kepler_reference_run.yaml` | The reference run's parameters, which change from release to release: the Kepler firmware (path, sha256, version), the innovateuk-sensor ref and commit, the unit the subset is written for, and the subset (#239) |
| `specs/qualification/kepler_reference_simulated.hex` | A three-record image for the simulated reference run |
| `specs/kepler_backup_restore.yaml` | The J-Link backup and restore of a Kepler sensor, with the UICR guard (#239, #471) |
| `specs/qualification/qs07b_kit_firmware.yaml` | QS-07's case for the project's S2-LP kit firmware and its identification (#457) |
| `specs/shaker.yaml`, `benches/bench_pc_shaker.yaml`, `benches/bench_pc_shaker_calibrate.yaml`, `benches/calibration/bench_pc_shaker.json` | The shaker in use and in calibration, and the bench calibration, made against Kepler sensor 5C314E (#246) |
| `scripts/export_github_records.py` | Exports the GitHub-only records (issues, pull requests, reviews, review threads, issue events, releases, milestones) at each release (#387) |
| `scripts/doc_versions.py` | Derives each document's version and date from its revision history, numbers the `next` rows on a release branch, and checks the Referenced Documents tables (#210, #377) |
| `scripts/lint.py` | The pylint runner |
| `.github/workflows/wiki_publish.yml`, `.github/workflows/pages_publish.yml`, `scripts/publish_docs.py` | Generate and publish the wiki and the `gh-pages` home page from `main` (ETB-SUP8-001 §5.8) |
| `.github/dependabot.yml` | Weekly GitHub Actions version updates, targeting `develop`. The ignore of CStyleCheck versions is lifted (#452) |
| `.github/workflows/constraints_refresh.yml`, `constraints/` | The exact Python libraries CI installs, refreshed weekly (#284); `constraints/py3.14.txt` for the Windows leg |
| `.github/workflows/ci_image.yml` | Builds the CI image that runs CI's Python legs locally (#282) |
| `benches/simulated_bench.yaml`, `benches/simulated.yaml`, `benches/simulated_kepler_bench.yaml` | The fully simulated bench, and the simulated bench the Kepler reference run is tested on |
| `benches/bench_pc.yaml`, `benches/lab1.yaml` | The Windows bench PC, with the J-Link unit named by role (#471), and the lab bench |
| `benches/simulated/sensor/firmware_manifest.json` | Simulated sensor image, version 1.4.2 |
| `benches/simulated/dongle/firmware_manifest.json` | Simulated dongle image, version 1.9.1, protocol 1.8 |
| `specs/*.yaml`, `specs/sensor_commands.md` | Bench specifications, including bring-up (QS-01) and the BLE command set |
| `specs/qualification/` | The hardware qualification scenarios run for ETB-SYS5-002, and the procedure of the Kepler reference run (`README.md`) |
| `plugins/kepler/` | The Kepler device plugin: decoder, register files, viewer panel and the reference run's sensor reference (`reference.py`), loaded through the plugin interface (#238, #239) |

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
| Cppcheck, with its `misra` addon | 2.13.0, as installed from Ubuntu 24.04 by `apt-get`; not pinned | `.github/workflows/style.yml` (#379); version read from the `style` run on d267d95 |
| C rule configuration | `.cstylecheck.yml` with its per-step aliases and exclusions files; `.cppcheck-misra-suppressions.txt`. No baseline (#379) | Repository root |
| Python rule configuration | `[tool.pylint]` in `pyproject.toml`. No baseline (#379) | Repository root |
| `pytest`, `pytest-cov` | As declared in the `test` extra (`pytest-cov` ≥ 4.0); CI installs exact versions | `pyproject.toml`; `constraints/py3.8.txt`, `py3.9.txt`, `py3.12.txt`, `py3.14.txt` (#284, #385) |
| `pylint` | **4.0.8** | `constraints/lint.txt`; exact pin, because its rule set decides what a green lint means |

No tool pin changed since `v0.04.0000`. Every commit since the tag names the
same AI model in its `Co-Authored-By` trailer as before, Claude Opus 5.5
(ETB-ACQ4-001; ETB-DEV-001).

---

## 6. Verification Status

| Measure | Value |
|---|---|
| Continuous integration on the release branch base | CI on `develop` at d267d95, the commit `release/v0.05.0000` was taken from, on push, 2026-12-13, all successful: `tests` (run 49153803832), `lint` (49153804005), `style` (49153803908) and `bench` (49153803941). The CI of the release pull request into `main` is recorded when that pull request is opened |
| Tests passing | On d267d95: **5 331** passed and 2 skipped on each of `pytest (3.8)`, `pytest (3.9)` and `pytest (3.12)`; **5 333** passed on `pytest (3.14, Windows)`; none failed (`tests` run 49153803832) |
| Statement coverage | 95.53 % (3.8, 3.12, and 3.14 on Windows), 95.52 % (3.9), against the 90% gate, in the same run |
| Requirements without a covering test | 0, enforced by `tests/test_traceability.py` |
| Firmware build and unit tests | The `firmware` workflow is path-filtered and did not run on d267d95. Its last run on `develop`, 48359489869 on 4a9ab72 (#469), succeeded in all six jobs; no file under `firmware/` and not the workflow changed between 4a9ab72 and d267d95. The run on the release branch head that the release images are taken from: 49302290385 on `f040037`, dispatched by hand on 2026-12-14, succeeded in all six jobs |
| C coding-standard check | `Embedded C standard` green on d267d95, with CStyleCheck v2.0.0 and Cppcheck 2.13.0, no baseline; the MISRA C:2012 step reports cppcheck exit code 0 for each of `nordic_dongle`, `pico2_test_board` and `s2lp_kit` |
| Python lint | `pylint` green on d267d95, 0 findings, no baseline |
| Simulated bench | `Simulated bench` green on d267d95: 9 passed, 0 failed, across `specs/sensor_bringup.yaml` and `specs/sensor_commands.yaml` on `benches/simulated_bench.yaml` |
| Kepler reference run | PASS on 2026-12-14, on 5C168B with Kepler V11.05.0000, by supply and BLE DFU because the J-Link was not on the bench, with no restore check, and with the dongle on firmware 1.8.0, not the release's 1.9.1; `session_f_h_k.md` passed on its second attempt, with the test gateway out of TEST mode. Recorded in ETB-SYS5-002, ``Qualification Summary for `v0.05.0000` ``, under `Kepler Reference Run` (release record RR11 of ETB-SUP8-001 §5.6; QS-20 of ETB-SYS5-001) |
| System qualification on hardware | Not rerun for this release: #421 is not in it, on the owner's decision of 2026-12-13 (#488). The campaign of record is 2026-10-04: **44 of 64** system requirements then qualified (ETB-SYS5-002 §7.1). Against the **74** at `v0.05.0000` (the 73 of ETB-SYS5-002 §13.3 and ETB-SYS2-066, the shaker, added by #246): 43 qualified and 4 partly qualified by results carried from that campaign, 17 not qualified, and 10 added since and never assessed. ETB-SYS2-093, counted as qualified from that campaign, was found not met at a desk inspection on 2026-12-13 (#489, §7.1 item 12). Deferred to the next release by ETB-DEV-004, extended to `v0.06.0000` |
| System integration | None of the 25 cases of ETB-SYS4-001 §5 (ETB-SIT-25, the shaker, added by #246) has been performed as an integration case (ETB-DEV-004) |
| Hardware runs of changes since `v0.04.0000` | Under `docs/aspice/qualification/`: the J-Link backup and restore on 5C168B, PASS 4 of 4 on each of the `gdb` and `segger` backends (`2026-12-09/239_jlink_backup_restore/`); the S2-LP kit firmware V1.01.0000 transmitting, 5 of 5 on a review-round build with the same image hashes as CI's, reception of a kit packet not shown (`2026-12-09/463_kit_tx/`); the shaker checks and calibration sweep against Kepler sensor 5C314E, not traceable to a national standard (`2026-12-09/246_shaker*/`); the first Kepler reference run on 5C168B with Kepler V11.05.0000, run 1 FAIL with nothing programmed (fixed by #475), run 2 PASS (`2026-12-10/239_kepler_reference/`); the UICR guard and the flash time on 5C1712 (`2026-12-10/471_472_bench/`); the S2-LP kit probe fixes (`2026-12-10/465_kit_probe/`, `2026-12-11/483_st_first_command/`); the PPK2's DUT power on 5C1712 (`2026-12-12/480_ppk2_cli_power/`). None is an integration case or a qualification scenario run for this release |

The "Kepler regression run" row of the SVDs of `v0.03.0000` and `v0.04.0000`,
the run of 2026-11-15 to 2026-11-16 on Kepler V11.03.0000 made by hand for
#325, was the precursor of the Kepler reference run. It is not RR11, and
those released SVDs are not changed (ETB-SUP8-001 §5.6). The reference run
of 2026-12-10 (§6) was made for #239, before the release branch; the
release's own run is the one recorded under RR11.

The release branch changes the version, the release documents and records of
ETB-SUP8-001 §5.6, the document version numbers and this document
(`git diff d267d95 v0.05.0000` lists them).

---

## 7. Known Problems and Limitations

### 7.1 Limitations

| # | Limitation | Reference |
|---|---|---|
| 1 | #178 (J-Link), #179 (S2-LP receive after a transmit) and #181 (TTi 1604 frequency and ohms) are fixed, and the runs in ETB-SYS5-002 §12.2 exercised the fixes, but QS-01b, QS-07 and QS-09 have not been rerun, so ETB-SYS2-004, -031, -046, -051 and -053 are still recorded as not qualified. They are requalified with #421, in the next release | ETB-SYS5-002 §7.1, §12.3; ETB-DEV-004 |
| 2 | System qualification is incomplete: of 74 system requirements, 42 are qualified and 4 partly qualified by results carried from the 2026-10-04 campaign, 18 are assessed and not qualified, and 10 have never been assessed; ETB-SYS2-093 is no longer counted qualified while #489 is open. No requirement has a hardware qualification result for this release: the Kepler reference run (QS-20) qualifies no system requirement of its own. The features added since `v0.01.0000` are verified by unit tests and the hardware runs in §6, not by a qualification run | ETB-SYS5-002 §14.5; ETB-SYS5-001 QS-20; ETB-DEV-004; #421 |
| 3 | None of the 25 system integration cases of ETB-SYS4-001 has been performed as an integration case | ETB-SYS4-001 §5, §8.2; ETB-DEV-004; #421 |
| 4 | Instruments, as the record and the owner state them. The PicoScope 3405D MSO (#200) was checked on the bench on 2026-11-13, channel A against the PICO2 Test Board's generator; its digital channels, digital trigger and signal generator are not yet confirmed (PSCOPE-OPEN-01 to -05). The Nordic PPK2 (#342) was checked on 2026-11-14 with nothing wired to it; on 2026-12-12 it powered sensor 5C1712 and measured its current while one process held it open (#480), but a current through a known load is not yet shown (PPK-OPEN-01 to -03, #344). The serial capture instrument (#247) has never been run on hardware, and there is no USB serial device or relay board on the bench; the owner, 2026-12-13: "There is no usb serial device or relay.  They are not needed by kepler and not yet implemented here." The relay board driver is #341. The Tektronix TDS3014B is not used on the bench, and its driver is verified against a simulator only; the owner, 2026-12-13: "The tds3014b is also unused by kepler". The J-Link: the owner, 2026-12-14: "The jlink is not present". Each driver is otherwise verified by unit tests against simulators | ETB-SWE4-002 §13C, §13D; ETB-SYS5-002 §3.3, §12.1; ETB-DEV-004 §4; #421 |
| 5 | The Kepler plugin interface is in transition. The plugin loads from this repository's `plugins/kepler`; loading it from an innovateuk-sensor checkout is not yet shown on the bench (#238). The legacy Kepler names still load, with a deprecation warning, until #240 removes them; #240 is paused on the owner's decision of 2026-11-15. Kepler as a product that uses the bench, and as a simulated instrument within it, is #197. Kepler's specifications do not yet use the frame measures of #243 | #197, #238, #240, #243 |
| 6 | The Kepler reference run (RR11) uses one sensor, the bench's J-Link unit (5C168B), one Kepler firmware named for the release, and a fixed subset of Kepler's automated set that runs on the RELEASE image with that unit alone: no DEBUG build, RTT or test hook, no other sensor and no supply switched. What it leaves out, and why, is in `specs/qualification/README.md`. For `v0.05.0000` it was not made that way: the J-Link was not on the bench, so the firmware went by BLE DFU with GPD-3303D CH2 switched on at 3.3 V, which also powered 5C1805, 5C1705 and the test gateway 5C4EE7; there was no backup, restore or restore check, and the dongle ran 1.8.0, not the release's 1.9.1 (ETB-SYS5-002 §14.6) | #239; `specs/qualification/kepler_reference_run.yaml`; §6 |
| 7 | Qualification has not been reproduced by an independent engineer (QS-05); the owner, 2026-12-13: "No one available" | ETB-SYS5-002 §11; #421 |
| 8 | Two software integration cases, ETB-IT-03 and ETB-IT-16, are realised in part: their pass criteria need the bench, which the host tests cannot show | ETB-DEV-005; ETB-SWE5-001 §6 |
| 9 | Cppcheck's `misra` addon is not a certified checker and does not implement every rule or any directive; what it cannot see rests on review | ETB-STD-001 §7.1 |
| 10 | Python 3.8 is end-of-life upstream. It is tested because `pyproject.toml` declares it as the floor; when supporting it stops being tenable, the floor should be raised rather than the leg dropped | ETB-ANA-001 §6.1 |
| 11 | pylint's `duplicate-code` is disabled because its output is not reproducible across machines | `pyproject.toml`, `[tool.pylint]` |
| 12 | Five vendor PDF documents are tracked under `docs/` (three Aim-TTi, one NXP, one Adafruit), against ETB-SYS2-093. ETB-SYS2-093 was counted as qualified from the 2026-10-04 campaign, whose inspection did not look at `docs/` | #489; ETB-SYS2-001 |
| 13 | The simulated S2-LP kit receives the simulated Kepler sensor's frames (#122), but Kepler's specifications are written for the real bench and are not run on the simulated one | #119 |
| 14 | The DFU client has been run against two bootloaders on one sensor, 5C1712: Kepler V1.01.0000 (SDK 15.2) and V2.00.0000. On both, at a 30 ms interval with 20-byte pieces, the first data object of an image loses data unless the client waits after its create; the client finds the loss in a receipt and sends the image again with a 0.15 s pause, so each such transfer takes one retry. Why the data is lost is inferred (the flash page erase), not traced. A bootloader link that fails to establish (0x3E) is tried again (#275); hardware cannot force one, so that retry is shown by unit tests only. The client needs dongle firmware 1.7.0 or later; an older dongle refuses `dfucp` as an unknown command | #244, #271, #275; ETB-SWE4-002 §10.6 to §10.8 |
| 15 | The shaker's calibration is against Kepler sensor 5C314E, a product sensor: it is not traceable to a national standard, and the velocities it gives are relative to what 5C314E reads | #246; `docs/aspice/qualification/2026-12-09/246_shaker_sweep/` |

Items 1 to 3 wait for the hardware work of #421, moved to the next release.
The `v0.04.0000` items on the Kepler regression run and on Dependabot are
replaced or dropped: the reference run (item 6) replaces the first, and #452
closed the second. The other items are the distance between what Embedded
Test Bench is shown to do and what it will eventually be shown to do, recorded
so that the distance is visible.

### 7.2 Problems and Deviations at Release

Problems open at release (issues labelled `bug`, checked 2026-12-14):

| Issue | Severity | Problem |
|---|---|---|
| #489 | S3 | Five vendor PDF documents are tracked under `docs/`, against ETB-SYS2-093 |

Other open issues that bear on what this release is shown to do: #421 (the
SYS.4 and SYS.5 hardware campaign, not in this release), #344 (the PPK2 against
real loads), #341 (the relay board driver), #240 (removal of the Kepler-specific
code, paused) and #197 (the Kepler dependency).

Deviations: ETB-DEV-006 and ETB-DEV-007 are closed; the other five are open at
release.

| Deviation | Subject | Disposition |
|---|---|---|
| ETB-DEV-001 | AI authorship of work products | Accepted with justification |
| ETB-DEV-002 | Reviewer independence: the Reviewer and the Approver are one person | Accepted with justification |
| ETB-DEV-003 | Independence of quality assurance | Accepted with justification (owner's decision, 2026-11-17) |
| ETB-DEV-004 | System integration and qualification on hardware not performed for this release | Accepted, time-limited; extended to `v0.06.0000` on the owner's decision of 2026-12-13, "Release v0.05.0000 now" (#488, #421) |
| ETB-DEV-005 | ETB-IT-03 and ETB-IT-16 realised in part | Accepted while the limit stands, reviewed at each release |
| ETB-DEV-006 | The S2 alerts not raised for #419, #427 and #432 | **Closed** at the release review of `v0.04.0000` (RR4, ETB-MAN3-002 §6.8) |
| ETB-DEV-007 | Dependabot still ignores CStyleCheck | **Closed** on 2026-12-08 by #452: the Dependabot run of that date no longer holds the ignore |

Each deviation is confirmed, extended or closed at the release review, RR4,
recorded in ETB-MAN3-002.

---

## 8. Installation

From a clone, at the release:

```
git checkout v0.05.0000
pip install -e .[spec,serial,test]
pytest
```

Without cloning:

```
pip install "benchtools @ git+https://github.com/dermot-murphy/EmbeddedTestBench@v0.05.0000"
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
