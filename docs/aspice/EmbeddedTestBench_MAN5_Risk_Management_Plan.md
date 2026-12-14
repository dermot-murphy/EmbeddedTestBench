<img src="../../assets/brand/svg/logos/embeddedtestbench-logo-compact.svg" alt="Embedded Test Bench" width="240">

# Risk Management Plan

*Automotive SPICE® PAM v4.0 | MAN.5 — Risk Management*

---

## 1. Document Identification & Control

| Field | Value | Field | Value |
|---|---|---|---|
| **Document ID** | ETB-MAN5-001 | **Version** | [latest, §2](#2-revision-history) |
| **Project** | Embedded Test Bench | **Date** | [latest, §2](#2-revision-history) |
| **Status** | [by location, ETB-SUP1-001 §6.3](EmbeddedTestBench_SUP1_Quality_Assurance_Plan.md#63-document-status) | **Classification** | Internal |
| **Author** | Claude | **Reviewer** | Dermot Murphy |
| **Approver** | Dermot Murphy | **Related Process** | MAN.5 |

> Reviewer and Approver are the same person; see ETB-DEV-002.

---

## 2. Revision History

| Version | Date | Author | Description of Change |
|---|---|---|---|
| 0.1 | 2026-09-19 | Claude | Initial |
| 0.2 | 2026-10-03 | Claude | #141: TB-RISK-013 added - the test run viewer opened to the network. |
| 0.3 | 2026-10-04 | Claude | #183: product renamed to Embedded Test Bench - document file name prefix `EmbeddedTestBench_`, identifier prefix `ETB-` (was `TB-`), product name in prose. Earlier revision rows keep the names in use when they were written. |
| 0.4 | 2026-10-05 | Claude | #204: Review & Approval table points to the merge of the pull request that last changed the document, which is the review and approval (ETB-SUP8-001 §5.7); no per-change signatures or dates. |
| 0.5 | 2026-10-05 | Claude | #194: the compact brand logo added above the title, the same line in every controlled document (ETB-SUP8-001 §6.3). |
| 0.6 | 2026-10-06 | Claude | #229: ETB-RISK-011 - CStyleCheck pin moved to v1.6.1, which fixes the v1.6.0 action defect (CStyleCheck#439). |
| 0.7 | 2026-10-25 | Claude | #210: Version and Date in the identification table are links to the last revision history row, which holds them (ETB-SUP8-001 §6.2). |
| 0.8 | 2026-11-17 | Claude | #371: the Status cell links to the status rule, ETB-SUP1-001 §6.3. A document's status follows from where it is in the repository (Released, Agreed, In review, In work) and is not written in by hand. |
| 0.9 | 2026-11-17 | Claude | #377: Referenced Documents cite each controlled document at the version of its last numbered revision row, kept by `scripts/doc_versions.py` (ETB-SUP8-001 §6.2). |
| 0.10 | 2026-11-17 | Claude | #372: §6 - ETB-RISK-001's status gives its treatment so far. ETB-RISK-014 (product coupling and the paused Kepler move), -015 (AI supplier change), -016 (records held only by GitHub) and -017 (Windows-only defects, trigger fired) added. §7 - risks are reviewed at each release in the release progress review, recorded in ETB-MAN3-002, with corrective actions on issues. The first review was held 2026-11-17. |
| 0.11 | 2026-11-18 | Claude | #387: §6 - ETB-RISK-016's treatment names the export script and ETB-SUP8-001 §10. |
| 0.12 | 2026-11-18 | Claude | #387: §6 - ETB-RISK-016's first export is scheduled for `v0.04.0000` (#410), not `v0.05.0000`. |
| 0.13 | 2026-12-02 | Claude | #380: §4 - triggers are checked at each release review, as §7 and ETB-MAN3-001 §10 say, not at each milestone review. §6 - ETB-RISK-017's treatment is in place: the Windows leg has been a required check since PR #406 (#385), 2026-11-18. |
| 0.14 | 2026-12-03 | Claude | #420: ETB-RISK-011 - the pin is v2.0.0. |
| 0.15 | 2026-12-04 | Claude | #427, review round 1 (PR #440): §6 - ETB-RISK-017 fired on four Windows-only problems (#79, #81, #214, #305); #384 came after the tag and was not Windows-only (PR #409). |
| 0.16 | 2026-12-04 | Claude | #445: §6 - ETB-RISK-011's status records the move to CStyleCheck v2.0.0 (#420). |
| 0.17 | 2026-12-07 | Claude | #410: §6 - the `v0.04.0000` risk review (ETB-MAN3-002 §6.7): ETB-RISK-010's trigger fired (the TDS3014B, a PPK2 load and a USB serial adapter not on the bench for milestone 1), P2 to P3, exposure 6; ETB-RISK-001's status names #421, since #363 closed with ETB-DEV-004. |
| 0.18 | 2026-12-07 | Claude | #410, review round 1 (PR #453): F6 - §6, ETB-RISK-010: at exposure 6 the treatment is Mitigate, not Accept and monitor (§5). No bench result is claimed for a capability whose instrument is not on the bench and checked (ETB-DEV-004 §6), and the three instruments are a precondition of the #421 bench days that use them. §3.2 adds ETB-DEV-004 and ETB-MAN3-002, which §6 cites. |
| 0.19 | 2026-12-07 | Claude | #410: §6 - ETB-RISK-016's treatment cites the first export of the GitHub-only records, of `v0.04.0000`, made 2026-12-07 into `U:\GitHub\EmbeddedTestBench_Export\v0.04.0000`, with its `manifest.json` SHA-256 and the `sha256sum -c` result (ETB-SUP8-002 §5.4); status stays Open, because the export is held only on the bench PC. |
| 0.20 | 2026-12-07 | Claude | #380: re-audit of v0.04.0000, AUD-v0.04-04 - §4: a risk materialises when its consequence occurs, not when its trigger fires. §6, ETB-RISK-010: the fired trigger is not a materialised risk, so no problem is raised; why, and that the work is tracked on the change request #421; a blocked #421 bench day would be raised as a problem. ETB-MAN3-002 §6.7, a dated record, is not changed. |
| 0.21 | 2026-12-07 | Claude | #380, review round 1 (PR #459): F6 - the #380 revision row moved below the #410 row, which reached `develop` first (#456), so the newest row is last; §6, the ETB-RISK-013 row moved into numeric order, between ETB-RISK-012 and ETB-RISK-014, content unchanged. |
| 0.22 | 2026-12-14 | Claude | #488: ETB-RISK-005's trigger fired (#489), at the risk review of `v0.05.0000` (ETB-MAN3-002 §7.7). |
| next | 2026-12-14 | Claude | #489: ETB-RISK-005 - treatment Accept for vendor material listed in ETB-ACQ4-001 §4.6, on the owner's decision of 2026-12-14, and Avoid for ST; the trigger is a vendor file added without a row there, or ST text added; the fired trigger is dealt with by #489. |

---

## 3. Purpose & Scope

### 3.1 Purpose

This plan says how Embedded Test Bench identifies, judges, treats and watches risk, and
records the risks currently carried.

The central risk of a test tool is not that it fails — a tool that fails is
noticed. It is that it succeeds in a way that produces a measurement nobody can
challenge and nobody should believe. Most of the register below is about that.

### 3.2 Referenced Documents

| Document ID | Title | Version |
|---|---|---|
| ETB-MAN3-001 | Embedded Test Bench Project Management Plan | 0.17 |
| ETB-SUP1-001 | Embedded Test Bench Quality Assurance Plan | 0.13 |
| ETB-SUP9-001 | Embedded Test Bench Problem Resolution Management Plan | 0.19 |
| ETB-ACQ4-001 | Embedded Test Bench Supplier Monitoring Plan | 0.23 |
| ETB-SYS2-001 | Embedded Test Bench System Requirements Specification | 0.22 |
| ETB-DEV-001 | Embedded Test Bench AI Authorship Deviation | 0.7 |
| ETB-DEV-004 | Embedded Test Bench Deviation Record — System Integration and Qualification on Hardware | 0.7 |
| ETB-MAN3-002 | Embedded Test Bench Release Progress and Risk Review Record | 0.12 |

### 3.3 Scope

Technical, process and supply risks to Embedded Test Bench itself. Risks in the products
that Embedded Test Bench is used to test belong to those products' projects, except where
Embedded Test Bench could cause such a risk to be missed — that case is ETB-RISK-001.

---

## 4. Risk Management Process

| Step | What happens |
|---|---|
| Identify | A risk is raised by anyone at any time: while writing a requirement, while reviewing, when a test fails for an unexpected reason, or when a supplier changes something. Risks arising from a problem are raised from ETB-SUP9-001 |
| Analyse | Probability and impact are assigned per §5, and the exposure computed |
| Treat | One of: avoid, mitigate, transfer, accept. A treatment names the action and who does it |
| Monitor | Each risk has a **trigger** — an observable event meaning the risk is materialising. Triggers are checked at each release review (§7), and a risk is reviewed whenever its trigger fires |
| Close | A risk is closed when its trigger can no longer fire, or when it has materialised and become a problem under ETB-SUP9-001 |

A risk that materialises stops being a risk. It is raised as a problem and
tracked there; the risk entry records which problem it became.

A risk materialises when its consequence occurs, not when its trigger fires.
A fired trigger is the warning that the Monitor step above reviews; the risk entry
records it and the action it leads to.

---

## 5. Risk Classification

**Probability**

| Level | Meaning |
|---|---|
| P1 Low | No reason to expect it in the project's lifetime |
| P2 Medium | Plausible; has happened in similar work |
| P3 High | Expected unless something is done |

**Impact**

| Level | Meaning |
|---|---|
| I1 Low | Local rework; nothing outside Embedded Test Bench is affected |
| I2 Medium | A capability is unavailable, or work has to be redone across a work package |
| I3 High | A measurement made through Embedded Test Bench could be believed and be wrong |

**Exposure** = probability × impact.

| Exposure | Response |
|---|---|
| 6–9 | Treat now; a mitigation is required before the affected capability is used |
| 3–4 | Treat, with the action scheduled against a milestone |
| 1–2 | Accept and monitor |

---

## 6. Risk Register

| ID | Risk | P | I | Exp | Treatment | Trigger | Status |
|---|---|---|---|---|---|---|---|
| ETB-RISK-001 | A driver is confirmed only against its simulator, so both share a misunderstanding of the instrument and a wrong measurement looks right | P3 | I3 | 9 | **Mitigate.** Every element carries explicit bench-confirmation items; a simulated run is labelled as simulated in every report format; simulators model instrument behaviour (state machines, refusals, silent discard) rather than echoing expected replies | A bench-confirmation item is closed without a recorded hardware run | Open. Treatment under way: hardware runs from 2026-10-04 to 2026-11-16 (ETB-SYS5-002, `docs/aspice/qualification/`); system requalification on hardware is #363. Reviewed 2026-11-17 (ETB-MAN3-002 §4.7). #363 closed with ETB-DEV-004; the hardware execution is #421, for `v0.05.0000`. Reviewed 2026-12-07 (ETB-MAN3-002 §6.7) |
| ETB-RISK-002 | A vendor changes an instrument's command set or response format in a firmware revision, and the driver silently misparses | P2 | I3 | 6 | **Mitigate.** Instrument identity is queried and recorded in every report; ETB-ACQ4-001 §5 requires the tested firmware revision to be recorded per instrument | A report shows an instrument revision not previously recorded | Open |
| ETB-RISK-003 | Documents and code drift apart, so the documents describe a system that no longer exists | P3 | I2 | 6 | **Mitigate.** `tests/test_traceability.py` fails the build if code cites an undeclared requirement or a declared requirement is untested or absent from ETB-RTM-001 | The traceability check is skipped, marked xfail, or weakened | Open |
| ETB-RISK-004 | The author is a model with no memory between sessions; knowledge not written down is lost | P3 | I2 | 6 | **Mitigate.** ETB-DEV-001 §5; every decision that matters is written into a document in the change that acts on it | A change is made whose reason exists only in conversation | Open |
| ETB-RISK-005 | Vendor licence terms (e.g. ST SLA0072) are breached by vendoring source or reproducing vendor prose | P2 | I3 | 6 | **Accept** for vendor material listed in ETB-ACQ4-001 §4.6: ETB-SYS2-093 allows it to be held, and the owner decided on 2026-12-14 that its terms are not a condition (#489). **Avoid** for ST: no ST source is vendored, and the S2-LP register map records facts — addresses, widths, reset values — not vendor text (S2LP-NFR-002, SLA0072). ETB-ACQ4-001 §4 lists each supplier's terms | A vendor file is added without a row in ETB-ACQ4-001 §4.6, or ST source or documentation text is added | Trigger fired 2026-12-13 — five vendor PDF documents tracked under `docs/` (#489; the release review of `v0.05.0000`, ETB-MAN3-002 §7.7). Dealt with by #489: ETB-SYS2-093 revised, and the six vendor files tracked listed in ETB-ACQ4-001 §4.6. Open |
| ETB-RISK-006 | An unpinned Python or toolchain dependency resolves to an incompatible version and the build breaks or, worse, behaves differently | P3 | I2 | 6 | **Mitigate.** Build-critical tools are pinned (`nrfutil==6.1.7`); CI pins the Python version; a resolver surprise is a problem under ETB-SUP9-001 | CI fails on a revision that previously passed, with no source change | Mitigated |
| ETB-RISK-007 | A test asserts the simulator's behaviour rather than the driver's, so it passes whatever the driver does | P2 | I3 | 6 | **Mitigate.** ETB-TMPL-001 §6.4 check T5; simulators are written from instrument documentation, tests from the requirements | A test fails when the simulator changes but the driver does not | Open |
| ETB-RISK-008 | A power supply setpoint is accepted by the driver but silently discarded by the instrument (tracking modes on the GPD-3303D) and the operator believes the rail is set | P3 | I3 | 9 | **Mitigate.** Per-channel writes are refused while tracking is active; `read` reports tracking state and a warning | A report shows a channel setpoint with tracking active | Mitigated |
| ETB-RISK-009 | Firmware flashed to a target differs from the firmware the report names | P2 | I3 | 6 | **Mitigate.** A firmware manifest beside the image records version and build date; the runner compares the version the device reports against the manifest | A run reports a version mismatch, or a manifest is missing | Mitigated |
| ETB-RISK-010 | The single J-Link, dongle or supply is unavailable, blocking all hardware confirmation | P3 | I2 | 6 | **Mitigate.** Every capability can be exercised against the simulated bench, so work continues; only confirmation is blocked. No bench result is claimed for a capability whose instrument is not on the bench and checked: its documents say so, and the cases and requirements that need it are recorded as not performed or not qualified (ETB-DEV-004 §6 items 1 and 5). An instrument is on the bench and checked before a bench day that needs it; for `v0.05.0000`, the TDS3014B, a load in the PPK2's supply line and a USB serial adapter are a precondition of the #421 bench days that use them (ETB-MAN3-001 §8.1, ETB-DEV-004 §7 item 4) | An instrument is unavailable for longer than a milestone | **Trigger fired** at the `v0.04.0000` review (2026-12-07, ETB-MAN3-002 §6.7): the TDS3014B was not live on the bench for the whole of milestone 1, nor were a load for the PPK2 or a USB serial adapter (ETB-DEV-004 §4). No `v0.04.0000` work was blocked; five integration cases and five requirements of `v0.05.0000` wait on them. P raised from P2 to P3. The treatment changed at the same review from "Accept and monitor" to "Mitigate", as §5 requires at exposure 6. ETB-MAN3-002 §6.7 says the risk "has happened": what happened is the trigger, the instruments' absence. The risk, hardware confirmation blocked, has not materialised in the sense of §4, so no problem is raised: no planned work was blocked, since `v0.04.0000` planned no bench time, and the absence is not a problem under ETB-SUP9-001 §4, because the documents say that the cases and requirements needing these instruments are not performed or not qualified (ETB-DEV-004). The work it calls for, bringing the instruments onto the bench, is tracked on the change request #421. If a #421 bench day is blocked because an instrument is not on the bench, the risk has materialised, and a problem is raised as §4 requires. Action: #421 |
| ETB-RISK-011 | The coding-standard checker is an external repository that may change or become unavailable | P2 | I1 | 2 | **Accept and monitor.** The workflow pins `dermot-murphy/CStyleCheck@v2.0.0` (#420); a failure blocks the style job only, not the build | The style workflow fails for a reason unrelated to the firmware source | **Trigger fired** — v1.6.0's action could not parse its own output; held at v1.5.1 until v1.6.1 fixed it, then moved to v1.6.1 on 2026-10-06 (#229, ETB-ACQ4-001 §7); moved to v2.0.0 on 2026-12-03 (#420, PR #426) |
| ETB-RISK-012 | One person holds all project knowledge and all roles | P2 | I2 | 4 | **Mitigate.** Everything of record is in the repository (ETB-MAN3-001 §11); reviewer independence is recorded as a deviation rather than assumed away (ETB-DEV-002) | A question about the project cannot be answered from the repository | Open |
| ETB-RISK-013 | The test run viewer, opened to the network so a run can be watched from another PC (#141), lets someone else on that network watch or steer a run that drives the bench's supply | P2 | I3 | 6 | **Mitigate.** The viewer listens on 127.0.0.1 unless told otherwise; another address needs an access token, generated at start, compared in constant time, on every request; `--read-only` removes control altogether; `--tls-cert`/`--tls-key` keep the token off the wire in clear, and the viewer warns when they are not used; the runner's control channel never leaves 127.0.0.1, and teardown cannot be interrupted (VIEW-FR-025 … -027, RUN-FR-061, -065) | The viewer is run with `--bind` on a network the bench does not trust, or the printed address is shared | Open |
| ETB-RISK-014 | A product the bench tests is coupled into the bench (the Kepler plugin, the simulated Kepler sensor, Kepler specifications), so a change in that product breaks the bench, or the paused move out (#240) leaves both repositories inconsistent | P2 | I2 | 4 | **Mitigate.** Device-specific decoding loads through the plugin interface (#238); product tests live in the product's repository; the product uses the bench only from a release (ETB-MAN3-001 §9.1) | A bench test fails after a change in the product's repository, with no change here | Open. Raised 2026-11-17 (#372) |
| ETB-RISK-015 | The AI supplier changes the model or the product, and the quality or behaviour of authoring or QA changes unnoticed | P2 | I2 | 4 | **Mitigate.** The model is named in every commit trailer; the required checks and the QA review apply whatever the model; a change of model is noted in ETB-SVD-001 (ETB-ACQ4-001 §4.5) | The model named in the commit trailers changes | Open. Raised 2026-11-17 (#372) |
| ETB-RISK-016 | Records held only by GitHub (issues, pull requests, reviews, CI logs) are lost, taking the review, approval and problem records with them | P1 | I3 | 3 | **Mitigate.** Export the issues, pull requests and reviews at each release with `scripts/export_github_records.py`, as part of the recovery check (ETB-SUP8-001 §10, #387), and record it in ETB-SUP8-002. The first export, of `v0.04.0000` (#410), was made on 2026-12-07 (`exported_at` 2026-12-07T21:29:11Z) into `U:\GitHub\EmbeddedTestBench_Export\v0.04.0000` on the bench PC; the SHA-256 of its `manifest.json` is `3a9a017abfa39ce3325d93daf0b0d4a43dfaf42599a54551439fcff9eb229d5c`, and `sha256sum -c SHA256SUMS` passed (ETB-SUP8-002 §5.4). CI logs are not exported; each pull request's check results are. The git history, the documents and the tags are recovered from any clone (ETB-SUP8-002 §4.2, §5.2) | GitHub reports the repository's issues or pull requests unavailable, or the account is lost | Open. Treatment in place from `v0.04.0000`: the first export is made and checked (ETB-SUP8-002 §5.4). The export is held only on the bench PC, so a loss of that PC and of GitHub together is not yet covered. Raised 2026-11-17 from the recovery check (ETB-SUP8-002 §4.2) |
| ETB-RISK-017 | A defect that shows only on Windows, where the bench PC runs, passes CI, which runs on Linux | P3 | I2 | 6 | **Mitigate.** A Windows leg in CI at the bench PC's Python 3.14, `pytest (3.14, Windows)`, a required check on `main` and `develop` since PR #406 (#385) merged on 2026-11-18 | A problem is found on Windows that CI passed | **Trigger fired** before the treatment: #79, #81, #214, #305 (ETB-SUP9-001 §9.1). #384, raised after the `v0.03.0000` tag, was first counted with them; its cause was load timing in the test, not Windows (PR #409). Raised 2026-11-17. Treatment in place since 2026-11-18 (PR #406) |

---

## 7. Monitoring

Risks are reviewed at each release, as part of the release progress review
(ETB-MAN3-001 §10.2), and whenever a trigger in §6 fires. A review records, for
each risk:

- whether the trigger has fired;
- whether the probability or the impact has changed, and the new exposure;
- whether the treatment is still the right one;
- the corrective action, if any, with the issue that tracks it (MAN.5.BP7).

The review also asks what new risks the release's changes bring: new
instruments, new interfaces, new suppliers, and changes of scope (MAN.5.BP2).

The record is the risk review section of each entry in ETB-MAN3-002. The
register in §6 is updated in the same pull request: the Status cell of each
risk, and the rows of new risks. The first review was held on 2026-11-17, for
`v0.03.0000`.

---

## 8. Review & Approval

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
