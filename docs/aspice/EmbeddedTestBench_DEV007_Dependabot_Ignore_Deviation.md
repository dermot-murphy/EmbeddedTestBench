<img src="../../assets/brand/svg/logos/embeddedtestbench-logo-compact.svg" alt="Embedded Test Bench" width="240">

# Deviation Record — Dependabot Still Ignores CStyleCheck

*Automotive SPICE® PAM v4.0 | ACQ.4.BP4, SUP.10.BP5, SUP.10.BP6*

---

## 1. Document Identification & Control

| Field | Value | Field | Value |
|---|---|---|---|
| **Document ID** | ETB-DEV-007 | **Version** | [latest, §2](#2-revision-history) |
| **Project** | Embedded Test Bench | **Date** | [latest, §2](#2-revision-history) |
| **Status** | [by location, ETB-SUP1-001 §6.3](EmbeddedTestBench_SUP1_Quality_Assurance_Plan.md#63-document-status) | **Classification** | Internal |
| **Author** | Claude | **Reviewer** | Dermot Murphy |
| **Approver** | Dermot Murphy | **Related Process** | ACQ.4, SUP.10 |

> Reviewer and Approver are the same person; see ETB-DEV-002.

---

## 2. Revision History

| Version | Date | Author | Description of Change |
|---|---|---|---|
| 0.1 | 2026-12-07 | Claude | #410: initial. Dependabot still ignores every CStyleCheck version above 1.5.1, after the unignore of #420; accepted for the release `v0.04.0000`, on the owner's instruction of 2026-12-07. The investigation is #452. |
| 0.2 | 2026-12-07 | Claude | #410, review round 1 (PR #453): F16, §9 adds ETB-SUP8-001, cited in §8 and now in §6, and ETB-MAN3-002, now cited in §6. §6 item 2 put the check of the CStyleCheck pin at RR2 and §7 put the review at RR4; both now say the check is made at each release review in its deviation review (RR4), as ETB-MAN3-002 §6.8 did for `v0.04.0000`. |
| next | 2026-12-07 | Claude | #380: re-audit of v0.04.0000, AUD-v0.04-03 - §3 Standard Clause and the line under the title: the clause titles corrected to those of ETB-SUP1-002 §6. ACQ.4.BP4 is "Review progress of the supplier" (not "Act to correct deviations", which is BP5); SUP.10.BP5 is "Confirm the implementation of change requests" (the implementation of #420 not confirmed), and SUP.10.BP6, "Track change requests to closure", is added (#420 closed with its acceptance item unverified). §9 adds ETB-SUP1-002. |
| next | 2026-12-08 | Claude | #452: closed. Re-opening #222 lifted the ignore, and the Dependabot run of 2026-12-08 (run 48025272163) holds no ignore condition for CStyleCheck. §3 Disposition and §7 say so. |

---

## 3. Deviation Summary

| Field | Value |
|---|---|
| **Deviation ID** | ETB-DEV-007 |
| **Severity** | SEV-3 Minor, because no CStyleCheck release is missed today: the pin is v2.0.0, the latest release |
| **Standard Clause** | ASPICE PAM v4.0: ACQ.4.BP4 (review progress of the supplier), as ETB-ACQ4-001 §6 applies it to CStyleCheck through Dependabot; SUP.10.BP5 (confirm the implementation of change requests), because the implementation of #420 was not confirmed: the ignore it was to lift is still in force; and SUP.10.BP6 (track change requests to closure), because #420 was closed on 2026-12-03 with its acceptance item "The Dependabot log no longer shows the CStyleCheck ignore" unverified. Titles as ETB-SUP1-002 §6 gives them |
| **Affected Work Products** | `.github/dependabot.yml` as Dependabot applies it to `dermot-murphy/CStyleCheck`; the change request #420 |
| **Disposition** | **Closed** on 2026-12-08 by #452, as §7 provides: the Dependabot run of that date no longer holds the ignore. It was accepted for the release `v0.04.0000` only |
| **Decided by** | The owner, 2026-12-07, in the Claude Code session working #410: "Deviation now, raise an issue to investigate this, start 410" |
| **Rating in the re-audit** | F. By the owner's decision of 2026-12-02 (#380), a gap covered by an accepted deviation is rated F in the re-audit of #380, with the deviation, not a performance record, as the evidence |

---

## 4. Non-Conformance Description

On 2026-10-05 the comment `@dependabot ignore this version` on #222 was meant
to skip CStyleCheck v1.6.0. Dependabot stored it as an ignore of every version
above 1.5.1 (ETB-ACQ4-001 §6). #420 moved the pin to v2.0.0 by hand on
2026-12-03, and commented `@dependabot unignore dermot-murphy/CStyleCheck` on
#222, which was closed, to lift the ignore. Dependabot did not reply.

The Dependabot run of 2026-12-07 (run 47896138357, job 1766831495) logged:

```
Checking if dermot-murphy/CStyleCheck 2.0.0 needs updating
Ignored versions:
  > 1.5.1 - from @dependabot ignore command
No update needed for dermot-murphy/CStyleCheck 2.0.0
```

So the ignore is still in force, and #420's acceptance item is not met. The
result is recorded on #420 (comment of 2026-12-07).

---

## 5. Justification

**Nothing is missed today.** The pin is v2.0.0, and v2.0.0 is the latest
CStyleCheck release. Dependabot's check found no update needed.

**The cause is not known yet.** It may be that Dependabot does not act on a
command in a closed pull request, or that the unignore did not match the
ignore as it was stored. Neither is verified. When it set the ignore,
Dependabot replied on #222 that it would not propose CStyleCheck again "unless
you re-open this PR". Whether re-opening #222 lifts the ignore is also
unverified. #452 investigates, and a fix can be shown only by a later
Dependabot run.

**The release does not depend on it.** Waiting for a run after a fix would
delay `v0.04.0000` by at least a week, for a gap that changes nothing in the
release itself.

---

## 6. Compensating Measures

1. CStyleCheck is owned by the repository owner. A new CStyleCheck release is
   therefore known to the owner when it is made, whether or not Dependabot
   proposes it.
2. Until #452 is closed, each release review (ETB-MAN3-001 §10.2) checks the
   CStyleCheck releases against the pin in `.github/workflows/style.yml`, in
   its deviation review (RR4, ETB-SUP8-001 §5.6). For `v0.04.0000` that is
   ETB-MAN3-002 §6.8.

---

## 7. Corrective Action and Closure

#452 investigates why the unignore had no effect and lifts the ignore. This
deviation is closed when a Dependabot run log no longer shows the ignore for
`dermot-murphy/CStyleCheck`, and that is recorded on #452 and in ETB-ACQ4-001
§6. Until then it is reviewed, and the check of §6 item 2 made, at each
release review, in its deviation review (RR4).

**Closed on 2026-12-08.** #222 was re-opened, the remedy Dependabot named when
it set the ignore, and Dependabot then reported "No ignore conditions found"
for CStyleCheck. #222 was closed again without merging. The Dependabot run of
2026-12-08 (run 48025272163) has no ignore conditions in its job definition,
logs no ignored versions, and finds no update needed for CStyleCheck v2.0.0,
the latest release. The steps and the log lines are on #452, and ETB-ACQ4-001
§6 records the result. The compensating measures of §6 end with this closure,
and the check of §6 item 2 is no longer made at release reviews.

The closure takes effect with the merge of the pull request that carries it
(ETB-SUP8-001 §5.7).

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
| ETB-ACQ4-001 | Embedded Test Bench Supplier Monitoring Plan | 0.22 |
| ETB-SUP10-001 | Embedded Test Bench Change Request Management Plan | 0.9 |
| ETB-MAN3-001 | Embedded Test Bench Project Management Plan | 0.15 |
| ETB-DEV-002 | Embedded Test Bench Deviation Record — Reviewer Independence | 0.7 |
| ETB-PA2-001 | Embedded Test Bench Process Capability Records — Level 2 | 0.14 |
| ETB-SUP8-001 | Embedded Test Bench Configuration Management Plan | 0.39 |
| ETB-MAN3-002 | Embedded Test Bench Release Progress and Risk Review Record | 0.7 |
| ETB-SUP1-002 | Embedded Test Bench Internal Audit Report — Release v0.03.0000 | 0.3 |
