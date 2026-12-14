<img src="../../assets/brand/svg/logos/embeddedtestbench-logo-compact.svg" alt="Embedded Test Bench" width="240">

# Deviation Record — Integration and Qualification Cases Realised in Part

*Automotive SPICE® PAM v4.0 | SWE.5.BP3, SWE.6.BP3*

---

## 1. Document Identification & Control

| Field | Value | Field | Value |
|---|---|---|---|
| **Document ID** | ETB-DEV-005 | **Version** | [latest, §2](#2-revision-history) |
| **Project** | Embedded Test Bench | **Date** | [latest, §2](#2-revision-history) |
| **Status** | [by location, ETB-SUP1-001 §6.3](EmbeddedTestBench_SUP1_Quality_Assurance_Plan.md#63-document-status) | **Classification** | Internal |
| **Author** | Claude | **Reviewer** | Dermot Murphy |
| **Approver** | Dermot Murphy | **Related Process** | SWE.5, SWE.6 |

> Reviewer and Approver are the same person; see ETB-DEV-002.

---

## 2. Revision History

| Version | Date | Author | Description of Change |
|---|---|---|---|
| 0.1 | 2026-12-03 | Claude | #423: initial. Six software integration cases and six software qualification cases that are realised only in part are accepted, on the owner's decision of 2026-12-03 (#380): two as bench limits, ten until their tests are written (#431). |
| 0.2 | 2026-12-03 | Claude | #431: narrowed to ETB-IT-03 and ETB-IT-16. The ten cases accepted until `v0.05.0000` are realised in full by the tests #431 added, and marked so in ETB-SWE5-001 §6 and ETB-SWE6-001 §5. §3, §4, §5 and §7 say so; §4 keeps the ten as the record of what was closed. |
| 0.3 | 2026-12-04 | Claude | #445: §4 and §5 - the ETB-IT-16 gap also states, as ETB-SWE5-001 §6 does, that the tests do not show that replies carry dongle-side timestamps. |

---

## 3. Deviation Summary

| Field | Value |
|---|---|
| **Deviation ID** | ETB-DEV-005 |
| **Severity** | SEV-3 Minor, because each gap is stated with its case, and no case that runs fails |
| **Standard Clause** | ASPICE PAM v4.0: SWE.5.BP3 (integrate software elements and perform integration verification), for the cases marked **Partial** in ETB-SWE5-001 §6: ETB-IT-03 and ETB-IT-16. Until #431 also SWE.6.BP3 (verify the integrated software), for the cases then marked **Partial** in ETB-SWE6-001 §5 |
| **Affected Work Products** | ETB-SWE5-001; until #431, ETB-SWE6-001 |
| **Disposition** | **Accepted** for ETB-IT-03 and ETB-IT-16, while the limit in §4 stands, reviewed at each release (ETB-MAN3-001 §10.2). The other ten were accepted until the release `v0.05.0000` (ETB-MAN3-001 §7.1); #431 wrote their tests, so they are **closed** and this deviation no longer covers them |
| **Decided by** | The owner, 2026-12-03, recorded on #380 (comment of 2026-12-03) |
| **Rating in the re-audit** | F. By the owner's decision of 2026-12-02 (#380), a gap covered by an accepted deviation is rated F in the re-audit of #380, with the deviation, not a performance record, as the evidence; the owner's decision of 2026-12-03 accepts this deviation |

---

## 4. Non-Conformance Description

At develop after #422 (2026-12-03), twelve cases are realised only in part:
six of the 16 software integration cases (ETB-SWE5-001 §6) and six of the 22
software qualification cases (ETB-SWE6-001 §5). For each, the tests that exist
pass, but they do not show the whole of the case's pass criterion. The gap of
each is stated in its own row. They are of two kinds. Since #431, only the
first kind remains: two integration cases, and no qualification case.

**Bench limits: two cases.** These need hardware or a second runtime that the
host suite does not have:

| Case | Gap, as its row states it |
|---|---|
| ETB-IT-03 | Against simulators and real transports only; equivalence with the instrument itself is ETB-SYS4-001's |
| ETB-IT-16 | The tests read the firmware's sources as text and do not run its parser, and they do not show that replies carry dongle-side timestamps; the parser is run by the firmware's own unit tests (SWE4-UT-FWUNIT), and the link over real USB is ETB-SYS4-001's |

**Tests not yet written: ten cases, closed by #431.** These needed only host
assertions, which had not been written. #431 wrote them, and each case is now
marked full with the tests that close its gap. They are kept here as the
record of what this deviation covered until then:

| Case | Gap, as its row states it |
|---|---|
| ETB-IT-02 | No test injects a transport fault into a YAML step run by the runner |
| ETB-IT-07, ETB-QT-17 | The console summary line is not asserted |
| ETB-IT-08, ETB-QT-03 | Shown through the script runner, not through `specs/sensor_commands.yaml` and the runner |
| ETB-IT-09 | No YAML test asserts a later step in the same case after a FAIL step |
| ETB-QT-02 | No test asserts that the run's report names the specification, the bench and every identity |
| ETB-QT-02a | Identities are not asserted for this run |
| ETB-QT-16 | No test shows a measurement returned with its resolution |
| ETB-QT-21 | That no instrument is opened is shown only by the exit code |

---

## 5. Justification

**The gaps are stated, not hidden.** Each partial case says what its tests show
and what they do not, so no reader takes a partial case for a full one
(ETB-SUP1-001 §7).

**The two bench limits cannot be closed on the host.** ETB-IT-03 asks whether a
driver behaves the same against the instrument as against its simulator, and
ETB-IT-16 whether the dongle firmware's parser accepts what the host sends, and
whether its replies carry dongle-side timestamps. On
the host, the first is shown against simulators and real transports, and the
second by the firmware's own unit tests run in CI. The rest is hardware work,
which ETB-DEV-004 defers to `v0.05.0000`.

**The ten unwritten tests were accepted for a bounded time only, and are now
written (#431).** They were host tests that could be written; nothing
prevented them except the work. They were not written because #370 recorded
the cases honestly rather than in full. The behaviour each one would assert was
exercised by the existing tests of the same case, which passed. What was
missing was the assertion of the specific property named in the row. Their
acceptance was to end at `v0.05.0000`; #431 wrote them before then.

---

## 6. Compensating Measures

1. Every partial case keeps its gap stated in its own row, citing this
   deviation, and the release
   summaries (ETB-SWE5-001 §9.1, ETB-SWE6-001 §7.1) count partial cases
   separately from full ones.
2. A partial case is never reported as passed in full.
3. The unit tests that realise each case run on every change, and fail the
   build when they fail.

---

## 7. Corrective Action and Closure

For the ten unwritten tests, this deviation was narrowed by #431: each case is
realised in full and marked so in its document. Two of them, ETB-IT-07 and
ETB-QT-17, needed a change to the software as well as a test: the console
summary line did not say that a run was simulated, and now does.

For ETB-IT-03 and ETB-IT-16, the deviation is closed when the hardware work of
ETB-DEV-004 shows them on the bench, or when the case is rewritten so that its
pass criterion is what the host can show.

At each release review, the partial cases are counted again and the count is
recorded in ETB-MAN3-002.

---

## 8. Approval

Review and approval of this document are not entered in this table. They are
given by the merge of the pull request that last changed the document, and that
merge is the record (ETB-SUP8-001 §5.7). The evidence is the pull request, its
CI result and its merge record: who merged it, when, and the merge commit. The
last row of the revision history names the issue, and the issue links the pull
request.

| Role | Name | Recorded by |
|---|---|---|
| Raised by | Claude | The commits in the pull request |
| Quality Assurance | PR Review session | Its QA review on the pull request |
| Approver | Dermot Murphy | The merge of the pull request that last changed this document |

---

## 9. Referenced Documents

| Document ID | Title | Version |
|---|---|---|
| ETB-SWE5-001 | Embedded Test Bench Software Integration & Integration Test | 0.18 |
| ETB-SWE6-001 | Embedded Test Bench Software Qualification Test | 0.15 |
| ETB-SWE4-002 | Embedded Test Bench Software Unit Verification Report | 1.122 |
| ETB-SYS5-002 | Embedded Test Bench System Qualification Test Report | 1.19 |
| ETB-DEV-002 | Embedded Test Bench Deviation Record — Reviewer Independence | 0.7 |
| ETB-DEV-004 | Embedded Test Bench Deviation Record — System Integration and Qualification on Hardware | 0.6 |
| ETB-MAN3-001 | Embedded Test Bench Project Management Plan | 0.17 |
| ETB-MAN3-002 | Embedded Test Bench Release Progress and Risk Review Record | 0.11 |
| ETB-SUP1-001 | Embedded Test Bench Quality Assurance Plan | 0.13 |
| ETB-SUP8-001 | Embedded Test Bench Configuration Management Plan | 0.45 |
