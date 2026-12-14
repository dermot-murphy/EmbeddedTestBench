<img src="../../assets/brand/svg/logos/embeddedtestbench-logo-compact.svg" alt="Embedded Test Bench" width="240">

# Process Capability Records — Level 2

*Automotive SPICE® PAM v4.0 | PA 2.1 Performance Management, PA 2.2 Work Product Management*

---

## 1. Document Identification & Control

| Field | Value | Field | Value |
|---|---|---|---|
| **Document ID** | ETB-PA2-001 | **Version** | [latest, §2](#2-revision-history) |
| **Project** | Embedded Test Bench | **Date** | [latest, §2](#2-revision-history) |
| **Status** | [by location, ETB-SUP1-001 §6.3](EmbeddedTestBench_SUP1_Quality_Assurance_Plan.md#63-document-status) | **Classification** | Internal |
| **Author** | Claude | **Reviewer** | Dermot Murphy |
| **Approver** | Dermot Murphy | **Related Process** | PA 2.1, PA 2.2 |

> Reviewer and Approver are the same person; see ETB-DEV-002.

---

## 2. Revision History

| Version | Date | Author | Description of Change |
|---|---|---|---|
| 0.1 | 2026-09-19 | Claude | Initial |
| 0.2 | 2026-10-04 | Claude | #183: product renamed to Embedded Test Bench - document file name prefix `EmbeddedTestBench_`, identifier prefix `ETB-` (was `TB-`), product name in prose. Earlier revision rows keep the names in use when they were written. |
| 0.3 | 2026-10-05 | Claude | #204: Review & Approval table points to the merge of the pull request that last changed the document, which is the review and approval (ETB-SUP8-001 §5.7); no per-change signatures or dates. |
| 0.4 | 2026-10-05 | Claude | #194: the compact brand logo added above the title, the same line in every controlled document (ETB-SUP8-001 §6.3). |
| 0.5 | 2026-10-25 | Claude | #210: Version and Date in the identification table are links to the last revision history row, which holds them (ETB-SUP8-001 §6.2). |
| 0.6 | 2026-11-17 | Claude | #371: the Status cell links to the status rule, ETB-SUP1-001 §6.3. A document's status follows from where it is in the repository (Released, Agreed, In review, In work) and is not written in by hand. GP 2.2.1 cites the content requirements, ETB-SUP1-001 §6.6. GP 2.2.4 no longer says no review exists: it describes review by merge (#204), the QA review per pull request (#371) and the status rule. The ratings are not changed here; the re-audit sets them (#380). §8 lists the templates under GP 2.2.4. |
| 0.7 | 2026-11-17 | Claude | #374: §8 work product index lists ETB-SUP8-002, the configuration audit and recovery check record. |
| 0.8 | 2026-11-17 | Claude | #373: §8 lists ETB-SUP1-003 and ETB-DEV-003. |
| 0.9 | 2026-11-17 | Claude | #372: §8 lists ETB-MAN3-002. |
| 0.10 | 2026-11-17 | Claude | #362: GP 2.1.4 says the instruments have been available since 2026-10-04 and that the integration cases' bench time is deferred by ETB-DEV-004; §8 lists ETB-DEV-004. The rating is not changed here (#380). |
| 0.11 | 2026-12-02 | Claude | #380: GP 2.1.2 - the schedule of ETB-MAN3-001 §7.1 exists. GP 2.1.3 - human resource is estimated in ETB-MAN3-001 §8.1, with no actuals yet. GP 2.1.5 - the release progress review of `v0.03.0000` was held and recorded in ETB-MAN3-002. Text only: no rating changed; the final ratings follow the re-audit (#380). |
| 0.12 | 2026-12-04 | Claude | #445: §8 - the Deviations row lists ETB-DEV-005 and SWE.5, SWE.6. |
| 0.13 | 2026-12-04 | Claude | #449: §8 - the Deviations row lists ETB-DEV-006 and SUP.9. |
| 0.14 | 2026-12-07 | Claude | #410: §8 - the Deviations row lists ETB-DEV-007 and ACQ.4, SUP.10. |
| 0.15 | 2026-12-07 | Claude | #380: final ratings from the re-audit of `v0.04.0000` (ETB-SUP1-002 §10). Every generic practice rated F for every process, GP 2.1.4 by ETB-DEV-004 for SYS.4, SYS.5 and SWE.1 to SWE.6; text that described the earlier weaknesses brought up to date. §7 gives the earlier and the final rating per practice, and §7.1 the final ratings per process: PA 1.1, PA 2.1 and PA 2.2 F, CL2 for all 17, on the owner's rules (deviations count as F; C1 to C4), with the deviation basis for SYS.4, SYS.5 and ACQ.4. §7.2 lists what remains. §3.1 and §3.2 cite ETB-SUP1-002 and the deviations. |
| 0.16 | 2026-12-07 | Claude | #380, review round 1 (PR #459): F1 - §7.1's heading and text say that the ratings are those of the tag except SUP.9, which was at CL1 at the tag (BP2 L) and is at CL2 from 2026-12-07, after the tag, on the cause records; the SUP.9 row and the overall statement say 16 of 17 at the tag. F2 - §7.1 points to ETB-SUP1-002 §10.10 for the records made after the tag that are credited. F3 - GP 2.2.4 names the RR1 sample of 42 pull requests (#361 and #378 to #451) and counts #453 and #455 separately. |

---

## 3. Purpose & Scope

### 3.1 Purpose

This document records, for each Level 2 generic practice, what Embedded Test Bench
actually does and what evidence exists — and rates each honestly, including
where the rating is **Partially achieved** or **Not achieved**.

It is a self-assessment, not an audit. No independent assessor has looked at
this project, and this document does not stand in for one.

Since `v0.04.0000` the rating of each practice is the one set by the internal
audit of that release, ETB-SUP1-002 §10, for every process (#380). That audit
was performed by Claude Code and is itself not independent (ETB-SUP1-002
§10.3). §7 records the final ratings per process.

### 3.2 Referenced Documents

Every document of the set; each generic practice below cites its own. The
documents the final ratings of §7 rest on:

| Document ID | Title | Version |
|---|---|---|
| ETB-SUP1-002 | Internal Audit Report — Releases v0.03.0000 and v0.04.0000 | 0.6 |
| ETB-DEV-003 | Deviation Record — Independence of Quality Assurance | 0.3 |
| ETB-DEV-004 | Deviation Record — System Integration and Qualification on Hardware | 0.6 |
| ETB-DEV-005 | Deviation Record — Integration and Qualification Cases Realised in Part | 0.3 |
| ETB-DEV-006 | Deviation Record — Problem Alerts Not Raised for Three S2 Problems | 0.4 |
| ETB-DEV-007 | Deviation Record — Dependabot Still Ignores CStyleCheck | 0.4 |
| ETB-MAN3-002 | Release Progress and Risk Review Record | 0.11 |

### 3.3 Scope

The processes Embedded Test Bench performs: SYS.2–SYS.5, SWE.1–SWE.6, SUP.1, SUP.8,
SUP.9, SUP.10, MAN.3, MAN.5, ACQ.4.

---

## 4. Rating Scale

| Rating | Meaning | Achievement |
|---|---|---|
| **F** Fully achieved | Evidence complete; no significant weakness | > 85% |
| **L** Largely achieved | Evidence present; weaknesses recorded | > 50–85% |
| **P** Partially achieved | Some evidence; significant weaknesses | > 15–50% |
| **N** Not achieved | Little or no evidence | 0–15% |

---

## 5. PA 2.1 — Performance Management

### GP 2.1.1 — Identify the objectives for the performance of the process

**Rating at `v0.04.0000`: F** for every process (ETB-SUP1-002 §10.5). Rated L
before the re-audit.

Objectives are stated and measurable: ETB-MAN3-001 §4 for the project,
ETB-SUP1-001 §4 for quality, each with a stated measure. Process performance
objectives are set in ETB-MAN3-001 §4.1, and the release progress review of
`v0.04.0000` reviewed performance against them (ETB-MAN3-002 §6.4). The
schedule of ETB-MAN3-001 §7.1 gives each release a target date.

*Evidence:* ETB-MAN3-001 §4, §4.1, §7, §7.1; ETB-MAN3-002 §6.4; ETB-SUP1-001 §4.

### GP 2.1.2 — Plan the performance of the process

**Rating at `v0.04.0000`: F** for every process (ETB-SUP1-002 §10.5). Rated L
before the re-audit.

ETB-MAN3-001 defines the work packages, their dependencies, the life cycle and
the milestones; the support processes each have their own plan. Since
2026-11-17 a coarse schedule sets a target date for each of the next two
releases, each a GitHub milestone (ETB-MAN3-001 §7.1).

*Evidence:* ETB-MAN3-001 §6, §7, §7.1; ETB-SUP1-001; ETB-SUP8-001; ETB-SUP9-001;
ETB-SUP10-001; ETB-MAN5-001; ETB-ACQ4-001.

### GP 2.1.3 — Determine resource requirements

**Rating at `v0.04.0000`: F** for every process (ETB-SUP1-002 §10.5). Rated P
before the re-audit.

Tool and platform requirements are determined and pinned (ETB-SVD-001 §5.5).
Since 2026-11-17 the human resource is estimated for each of the next two
releases in ETB-MAN3-001 §8.1: the owner's review and bench time, and the
Claude Code authoring and QA sessions. Actual effort is reviewed against those
estimates at the release progress review (ETB-MAN3-002 §6.3). Bench
instruments are named, and each integration case states the instruments and
bench time it needs (ETB-SYS4-001 §5). Their availability is an open risk
(ETB-RISK-010), and the bench time is the resource gap that blocks milestone M6.

*Evidence:* ETB-SVD-001 §5.5; ETB-MAN3-001 §5, §8.1; ETB-MAN3-002 §6.3;
ETB-SYS4-001 §5; ETB-MAN5-001 ETB-RISK-010.

### GP 2.1.4 — Identify and make available resources

**Rating at `v0.04.0000`: F** for every process (ETB-SUP1-002 §10.5). Rated P
before the re-audit.

For SYS.4, SYS.5 and SWE.1 to SWE.6 the rating is F **by deviation**:
ETB-DEV-004 covers the SYS.4 bench time and, widened by the owner's decision
C4 of 2026-12-03, the instruments not available on the bench (the PPK2 with a
load, a USB serial adapter and the TDS3014B). The owner's rule of 2026-12-02
rates a gap that an accepted deviation covers as F (ETB-SUP1-002 §10.2).
Without that rule SYS.4 GP 2.1.4 would be P (ETB-SUP1-002 §10.6).

Software resources are available and pinned. The bench instruments are
available and have been used since 2026-10-04: the qualification campaign
(ETB-SYS5-002) and the bench runs since then. The exception is the TDS3014B
oscilloscope, which has not been on the bench. What is not yet done is
allocating bench time to the system integration cases: their execution is
deferred to `v0.05.0000` (ETB-DEV-004). Each case now states its resources
(ETB-SYS4-001 §5), and the bench time is estimated in ETB-MAN3-001 §8.1.

*Evidence:* ETB-SYS4-001 §5, §6, §8; ETB-SYS5-002; ETB-DEV-004;
ETB-MAN3-001 §8.1.

### GP 2.1.5 — Monitor and adjust the performance of the process

**Rating at `v0.04.0000`: F** for every process (ETB-SUP1-002 §10.5). Rated L
before the re-audit.

Performance is monitored continuously and mechanically: the suite and the
traceability check on every change, the firmware and style workflows on every
push, with the measures in ETB-MAN3-001 §8. Adjustment happens in the open —
when a plan could not be followed, the plan changed or a deviation was recorded.
The release progress review is defined in ETB-MAN3-001 §10.2. One has been
held, for `v0.03.0000` on 2026-11-17, after the release rather than on the
release branch, and is recorded in ETB-MAN3-002 §4. That review set the process
objectives of ETB-MAN3-001 §4.1. A schedule check between releases was made on
2026-12-02 (ETB-MAN3-002 §5). The release progress review of `v0.04.0000`
monitored performance against those objectives and recorded its actions
(ETB-MAN3-002 §6).

*Evidence:* ETB-MAN3-001 §8, §10; ETB-MAN3-002; ETB-SUP1-001 §6; CI run history.

### GP 2.1.6 — Identify and involve stakeholders

**Rating at `v0.04.0000`: F** for every process (ETB-SUP1-002 §10.5). Rated L
before the re-audit. The re-audit records it as borderline for SWE.1 to SWE.3:
#405 and #416 were QA-reviewed only after merge (#419).

The stakeholders are identified (ETB-MAN3-001 §5) and the stakeholder
requirements are recorded and traced (ETB-SWE1-001 §4, ETB-SYS2-001 §14). With a
one-person project, involvement is direct and continuous; there is no evidence
of stakeholder communication beyond the repository, and none is claimed.

*Evidence:* ETB-MAN3-001 §5, §11; ETB-SWE1-001 §4; ETB-SYS2-001 §14.

---

## 6. PA 2.2 — Work Product Management

### GP 2.2.1 — Define the requirements for the work products

**Rating at `v0.04.0000`: F** for every process (ETB-SUP1-002 §10.5). Rated L
before the re-audit.

Requirements for work products are defined: the document layout is uniform and
stated, ETB-SUP1-001 §5 lists which checks apply to which work product, and
ETB-TMPL-001 §6 states what each kind of work product must satisfy, and
ETB-SUP1-001 §6.6 states what each type must contain (#371). Authorship by an
AI assistant is recorded as ETB-DEV-001.

*Evidence:* ETB-SUP1-001 §5, §6.6; ETB-TMPL-001 §6; ETB-DEV-001.

### GP 2.2.2 — Define the requirements for documentation and control

**Rating at `v0.04.0000`: F** for every process (ETB-SUP1-002 §10.5). Rated F
before the re-audit.

Every work product carries a Document ID, version, status, author, reviewer,
approver and revision history. ETB-SUP8-001 defines the configuration items,
versioning, baselines and status accounting, and git enforces the history.

*Evidence:* ETB-SUP8-001 §4–§9; the identification block of every document.

### GP 2.2.3 — Identify, document and control the work products

**Rating at `v0.04.0000`: F** for every process (ETB-SUP1-002 §10.5). Rated L
before the re-audit.

All work products are in the repository under version control, identified and
versioned. Control is real: no change reaches `main` except through a pull
request with a green build.

*Evidence:* ETB-SUP8-001 §5, §6; ETB-SVD-001 §5.

### GP 2.2.4 — Review and adjust work products

**Rating at `v0.04.0000`: F** for every process (ETB-SUP1-002 §10.5). Rated P
before the re-audit, when it was the weakest practice in the set. The re-audit
records it as borderline for SWE.1 to SWE.4: #405, #406 and #416 were
QA-reviewed only after merge (#419, corrected by #423). Of the 42 pull requests
of the RR1 sample (#361 and #378 to #451, ETB-SUP1-003 §5), 37 had the QA
review before merge, and every pull request of the sample from #424 on has it
on its merged head. The release #453 and the back-merge #455, outside the
sample, are counted separately and also have it on their merged heads
(ETB-SUP1-002 §10.5, SUP.1).

What exists: mechanical review that runs on every change — the traceability
check binds documents to code, the layering test binds code to the
architecture, 4 750 tests at about 95 % statement coverage (CI run
47923253847 on the `v0.04.0000` tag) bind behaviour to requirements. These
catch the class of defect a human reviewer most often misses, and they cannot be
skipped.

What exists for human review: since #204 (2026-10-05) every change is reviewed
and approved by the merge of its pull request, by the Reviewer or on his
instruction (ETB-SUP1-001 §6.5, ETB-SUP8-001 §5.7). What the audit of
`v0.03.0000` found missing (ETB-SUP1-002, AUD-v0.03-110, -111) is a record that
checks C1 to C6 were applied: the reviews on the pull requests were automated
comments, and the merge records only the approval. Since #371 (2026-11-17) the
*PR Review* session posts a QA review with C1 to C6 per work product on every
pull request before the merge (ETB-SUP1-001 §6.5, ETB-DEV-002 §4). A document's
status follows from where it is (ETB-SUP1-001 §6.3), so no document is left in
Draft. Reviewer and approver are the same person, recorded as ETB-DEV-002.

Filing review records for reviews that did not happen would have raised this
rating on paper and destroyed the only thing this document is for.

*Evidence:* `tests/test_traceability.py`; `tests/test_layering.py`;
ETB-SWE4-002; ETB-TMPL-001; ETB-DEV-002; ETB-SUP1-001 §6.3, §6.5; the QA
review on each pull request.

---

## 7. Summary

| Practice | Rating before the re-audit (0.14) | Rating at `v0.04.0000` |
|---|---|---|
| GP 2.1.1 Identify objectives | L | F |
| GP 2.1.2 Plan performance | L | F |
| GP 2.1.3 Determine resources | P | F |
| GP 2.1.4 Make resources available | P | F; by ETB-DEV-004 for SYS.4, SYS.5, SWE.1 to SWE.6 |
| GP 2.1.5 Monitor and adjust | L | F |
| GP 2.1.6 Involve stakeholders | L | F |
| GP 2.2.1 Requirements for work products | L | F |
| GP 2.2.2 Documentation and control | F | F |
| GP 2.2.3 Identify and control work products | L | F |
| GP 2.2.4 Review and adjust | P | F |

### 7.1 Final Ratings per Process: at the Tag `v0.04.0000`, and SUP.9 After It

These are the final ratings of #380 step 3, taken without change from the
re-audit of the `v0.04.0000` release (ETB-SUP1-002 §10.5, audit date
2026-12-07, tag on commit 31d24bb). They are the ratings at the tag, except
SUP.9: SUP.9 was at CL1 at the tag and is at CL2 from 2026-12-07, after the
tag, on the cause records made then (ETB-SUP1-002 §10.7). The records made
after the tag that the re-audit credits are listed in ETB-SUP1-002 §10.10.

| Process | PA 1.1 | PA 2.1 | PA 2.2 | Capability level | Ratings that rest on a deviation |
|---|---|---|---|---|---|
| SYS.2 | F | F | F | CL2 | — |
| SYS.3 | F | F | F | CL2 | — |
| SYS.4 | F | F | F | CL2 | BP3, BP5, GP 2.1.4: ETB-DEV-004. Without the rule CL1 |
| SYS.5 | F | F | F | CL2 | BP3, GP 2.1.4: ETB-DEV-004. Without the rule CL1 |
| SWE.1 | F | F | F | CL2 | GP 2.1.4: ETB-DEV-004 |
| SWE.2 | F | F | F | CL2 | GP 2.1.4: ETB-DEV-004 |
| SWE.3 | F | F | F | CL2 | GP 2.1.4: ETB-DEV-004 |
| SWE.4 | F | F | F | CL2 | GP 2.1.4: ETB-DEV-004 |
| SWE.5 | F | F | F | CL2 | BP3: ETB-DEV-005. GP 2.1.4: ETB-DEV-004 |
| SWE.6 | F | F | F | CL2 | GP 2.1.4: ETB-DEV-004 |
| MAN.3 | F | F | F | CL2 | — |
| MAN.5 | F | F | F | CL2 | — |
| SUP.1 | F | F | F | CL2 | BP1, BP7: ETB-DEV-003 |
| SUP.8 | F | F | F | CL2 | — |
| SUP.9 | L at the tag; F from 2026-12-07 | F | F | CL1 at the tag; CL2 from 2026-12-07 | BP4: ETB-DEV-006 (closed). BP2 was L at the tag (21:28:11Z); it is F on the cause records posted after the tag and after closure, at 21:56Z on 2026-12-07 (ETB-SUP1-002 §10.7) |
| SUP.10 | F | F | F | CL2 | BP5, BP6: ETB-DEV-007 |
| ACQ.4 | F | F | F | CL2 | BP4: ETB-DEV-007. Without the rule CL1 |

**Overall: at the tag `v0.04.0000`, Capability Level 2 is achieved for 16 of
17 processes, on the owner's rules; SUP.9 is at Capability Level 1 at the tag.
SUP.9 reaches Capability Level 2 on 2026-12-07, after the tag, on the cause
records made then, and from that date all 17 processes are at Capability
Level 2.** Three qualifications apply, and each is part of the result:

- **Deviations count as F.** On the owner's decision of 2026-12-02 (#380), a
  gap that a recorded, accepted deviation covers is rated F, with the deviation
  as the evidence. SYS.4 and SYS.5 reach CL2 only through ETB-DEV-004: no
  system integration case has been performed (0 of 24) and no qualification
  scenario was run on hardware for this release. ACQ.4 reaches CL2 only through
  ETB-DEV-007. Without the rule, these three would be at CL1 (ETB-SUP1-002
  §10.6).
- **Rating rules C1 to C4** of 2026-12-03 (#380) apply: change requests are
  rated from 2026-12-03, SUP.9 BP3 is rated on the defined rule as no S1
  problem occurred, partly realised cases are accepted by ETB-DEV-005, and
  ETB-DEV-004 covers the instruments not on the bench.
- **The assessment is not independent.** The re-audit was performed by Claude
  Code, which wrote and QA-reviewed the work it audited (ETB-SUP1-002 §10.3).

### 7.2 What Remains

| Practice | What is needed |
|---|---|
| SYS.4 BP3, BP5; SYS.5 BP3; GP 2.1.4 | The hardware work of `v0.05.0000` (#421): the integration cases performed and the qualification scenarios run on the bench, which closes ETB-DEV-004 |
| ACQ.4 BP4; SUP.10 BP5, BP6 | Dependabot proposing CStyleCheck again (#452), which closes ETB-DEV-007 |
| SWE.5 BP3 | ETB-IT-03 and ETB-IT-16 realised in full, which closes ETB-DEV-005 |
| SUP.1 BP1, BP7; GP 2.2.4 | A QA party and a reviewer independent of the author, which would close ETB-DEV-003 and ETB-DEV-002 |

None of these is a documentation exercise. A rating that rests on a deviation
is F by the owner's rule, not by a record of the work.

---

## 8. Work Product Index

| Process | Work product | Document ID |
|---|---|---|
| SYS.2 | System Requirements Specification | ETB-SYS2-001 |
| SYS.3 | System Architecture | ETB-SYS3-001 |
| SYS.4 | System Integration & Integration Test | ETB-SYS4-001 |
| SYS.5 | System Qualification Test | ETB-SYS5-001 |
| SWE.1 | Software Requirements Specification | ETB-SWE1-001 |
| SWE.2 | Software Architecture | ETB-SWE2-001 |
| SWE.3 | Software Detailed Design | ETB-SWE3-001 |
| SWE.4 | Unit Verification Specification / Report | ETB-SWE4-001 / ETB-SWE4-002 |
| SWE.5 | Software Integration & Integration Test | ETB-SWE5-001 |
| SWE.6 | Software Qualification Test | ETB-SWE6-001 |
| All | Traceability Matrix | ETB-RTM-001 |
| MAN.3 | Project Management Plan | ETB-MAN3-001 |
| MAN.5 | Risk Management Plan | ETB-MAN5-001 |
| MAN.3, MAN.5 | Release Progress and Risk Review Record | ETB-MAN3-002 |
| SUP.1 | Quality Assurance Plan | ETB-SUP1-001 |
| SUP.8 | Configuration Management Plan / SVD / Configuration Audit Record | ETB-SUP8-001 / ETB-SVD-001 / ETB-SUP8-002 |
| SUP.9 | Problem Resolution Management Plan | ETB-SUP9-001 |
| SUP.10 | Change Request Management Plan | ETB-SUP10-001 |
| ACQ.4 | Supplier Monitoring Plan | ETB-ACQ4-001 |
| SWE.3/4, SUP.1 | C coding standard, style guide, standards applicability | ETB-STD-002, ETB-STY-001, ETB-STD-001 |
| SUP.1 | Repository Analysis Report | ETB-ANA-001 |
| GP 2.2.4 | Review and test case templates | ETB-TMPL-001, ETB-TMPL-002 |
| SUP.1 | Process QA Record | ETB-SUP1-003 |
| GP 2.1, GP 2.2, SUP.1, SUP.9, SUP.10, SYS.4, SYS.5, SWE.5, SWE.6, ACQ.4 | Deviations | ETB-DEV-001, ETB-DEV-002, ETB-DEV-003, ETB-DEV-004, ETB-DEV-005, ETB-DEV-006, ETB-DEV-007 |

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
