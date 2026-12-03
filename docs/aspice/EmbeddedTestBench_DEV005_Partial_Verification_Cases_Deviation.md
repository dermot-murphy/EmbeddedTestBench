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
| 0.1 | 2026-12-03 | Claude | #423: initial. Six software integration cases and six software qualification cases that are realised only in part are accepted, on the owner's decision of 2026-12-03 (#380). |

---

## 3. Deviation Summary

| Field | Value |
|---|---|
| **Deviation ID** | ETB-DEV-005 |
| **Severity** | SEV-3 Minor, because each gap is stated with its case, and no case that runs fails |
| **Standard Clause** | ASPICE PAM v4.0: SWE.5.BP3 (integrate software elements and perform integration verification) and SWE.6.BP3 (verify the integrated software), for the cases marked **Partial** in ETB-SWE5-001 §6 and ETB-SWE6-001 §5 |
| **Affected Work Products** | ETB-SWE5-001, ETB-SWE6-001 |
| **Disposition** | **Accepted, reviewed at each release**: at each release review (ETB-MAN3-001 §10.2) the partial cases are counted again, and any that can now be realised in full is planned |
| **Decided by** | The owner, 2026-12-03, recorded on #380 |
| **Rating in the re-audit** | F. By the owner's decision of 2026-12-03 (#380), the gap this deviation covers is rated F in the re-audit of #380, and this deviation, not a performance record, is the evidence for that rating |

---

## 4. Non-Conformance Description

At develop after #422 (2026-12-03), these cases are realised only in part. The
gap of each is stated in its own row:

- **Software integration, ETB-SWE5-001 §6:** ETB-IT-02, -03, -07, -08, -09
  and -16 (6 of 16).
- **Software qualification, ETB-SWE6-001 §5:** ETB-QT-02, -02a, -03, -16, -17
  and -21 (6 of 22).

For each, the tests that exist pass, but they do not show the whole of the
case's pass criterion. ETB-IT-16, for example, reads the dongle firmware
sources as text. It does not run the firmware's parser.

---

## 5. Justification

**The gaps are stated, not hidden.** Each partial case says what its tests show
and what they do not, so no reader takes a partial case for a full one
(ETB-SUP1-001 §7).

**Most of the gaps need hardware or a second runtime.** For example: the
firmware's parser running against the host (ETB-IT-16), an instrument behaving
as its simulator does (ETB-IT-03), and a non-simulated bench with no terminal
(ETB-QT-21). These are the same bench limits that ETB-DEV-004 records.

**The behaviour is covered in other ways.** The unit verification
(ETB-SWE4-002) and the simulated qualification run on every change. The
hardware campaigns cited in ETB-SYS5-002 exercised much of the same behaviour.

---

## 6. Compensating Measures

1. Every partial case keeps its gap stated in its own row, and the release
   summaries (ETB-SWE5-001 §9.1, ETB-SWE6-001 §7.1) count partial cases
   separately from full ones.
2. A partial case is never reported as passed in full.
3. The unit tests that realise each case run on every change, and fail the
   build when they fail.

---

## 7. Corrective Action and Closure

This deviation is closed when every case in ETB-SWE5-001 §6 and
ETB-SWE6-001 §5 is realised in full, or when a case that cannot be is
rewritten so that its pass criterion is what can be shown. Either change is
made in the case's own document, with a pull request.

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
| ETB-SWE5-001 | Embedded Test Bench Software Integration Test | 0.5 |
| ETB-SWE6-001 | Embedded Test Bench Software Qualification Test | 0.7 |
| ETB-DEV-004 | Deviation Record — System Integration and Qualification on Hardware | 0.1 |
| ETB-MAN3-001 | Embedded Test Bench Project Management Plan | 0.5 |
