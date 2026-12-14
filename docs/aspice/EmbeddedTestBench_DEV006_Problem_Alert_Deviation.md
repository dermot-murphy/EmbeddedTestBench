<img src="../../assets/brand/svg/logos/embeddedtestbench-logo-compact.svg" alt="Embedded Test Bench" width="240">

# Deviation Record — Problem Alerts Not Raised for Three S2 Problems

*Automotive SPICE® PAM v4.0 | SUP.9.BP4*

---

## 1. Document Identification & Control

| Field | Value | Field | Value |
|---|---|---|---|
| **Document ID** | ETB-DEV-006 | **Version** | [latest, §2](#2-revision-history) |
| **Project** | Embedded Test Bench | **Date** | [latest, §2](#2-revision-history) |
| **Status** | [by location, ETB-SUP1-001 §6.3](EmbeddedTestBench_SUP1_Quality_Assurance_Plan.md#63-document-status) | **Classification** | Internal |
| **Author** | Claude | **Reviewer** | Dermot Murphy |
| **Approver** | Dermot Murphy | **Related Process** | SUP.9 |

> Reviewer and Approver are the same person; see ETB-DEV-002.

---

## 2. Revision History

| Version | Date | Author | Description of Change |
|---|---|---|---|
| 0.1 | 2026-12-04 | Claude | #449: initial. The ETB-SUP9-001 §5.2 alert not raised for the S2 problems #419, #427 and #432 is accepted, on the owner's instruction of 2026-12-04. |
| 0.2 | 2026-12-04 | Claude | #449, review round 1 (PR #450): §5 does not rely on GitHub's new-issue notification, which no record shows reached the owner; §4 says that a severity label added to an already-closed issue, as under #403, raises no alert. |
| 0.3 | 2026-12-04 | Claude | #449: §5 - the new-issue notification is unverified rather than stated as not sent; ETB-SUP9-001 §5.2 no longer names it. |
| 0.4 | 2026-12-07 | Claude | #410: closed at the release review of `v0.04.0000` (ETB-MAN3-002 §6.8, RR4), after RR5 recorded the three misses in ETB-SUP9-001 §9.1, ``Release `v0.04.0000` ``. §3 Disposition and §7 say so, with the references. |

---

## 3. Deviation Summary

| Field | Value |
|---|---|
| **Deviation ID** | ETB-DEV-006 |
| **Severity** | SEV-3 Minor, because the owner knew of each problem when it was raised, each was fixed within a day, and none affected a measurement |
| **Standard Clause** | ASPICE PAM v4.0: SUP.9.BP4 (raise alert notifications), as ETB-SUP9-001 §5.2 defines it for `severity: S2`: "The issue is pinned, and a comment states the severity and what is affected" |
| **Affected Work Products** | The problem records #419, #427 and #432 |
| **Disposition** | **Closed** on 2026-12-07 at the release review of `v0.04.0000` (ETB-MAN3-002 §6.8, RR4 of ETB-SUP8-001 §5.6), as §7 provides. It was accepted for #419, #427 and #432 only, from 2026-12-04. A later S1 or S2 problem is not covered: the rule applies in full from 2026-12-04 (#446) |
| **Decided by** | The owner, 2026-12-04, recorded on #449: "Record a deviation for sup.9 bp4" |
| **Rating in the re-audit** | F. By the owner's decision of 2026-12-02 (#380), a gap covered by an accepted deviation is rated F in the re-audit of #380, with the deviation, not a performance record, as the evidence |

---

## 4. Non-Conformance Description

ETB-SUP9-001 §5.2 was added by #375 and merged on 2026-11-17. It requires two
things when `severity: S1` or `severity: S2` is applied: the issue is pinned,
and a comment states the severity and what is affected. The pre-release audit
of `develop` (#444, 2026-12-04) found that neither was done for three S2
problems. None of them has a `pinned` event, and the repository has no pinned
issue.

| Problem | Raised | Closed | What it was |
|---|---|---|---|
| #419 | 2026-12-02 15:20 | 2026-12-03 11:47 | QA non-conformance: four pull requests merged with no QA review on the pull request |
| #427 | 2026-12-03 11:19 | 2026-12-04 05:19 | Documentation findings of the #419 retrospective QA reviews |
| #432 | 2026-12-03 11:21 | 2026-12-03 11:47 | QA findings F1 and F2 of PR #424, fixed in that pull request before its merge |

All times are UTC, read from GitHub on 2026-12-04. Each issue has its
`severity: S2` label from the moment it was raised, so the severity itself was
recorded. What is missing is the pin and the comment.

**Labels added to closed issues raise no alert.** §5.2 took effect when PR
#389 merged (2026-11-17, 16:53 UTC). Later that day, from 19:31 UTC, the
problems already closed were labelled with their severity under #403, among
them S1 on
#76, #178, #256, #349 and #352 (for example, #76 was closed on 2026-09-27 and
labelled S1 at 19:32). The alert keeps an open problem in front of the people
who must act on it. A closed problem has no one to alert, so a label added to
an already-closed issue raises no alert, and those issues are not misses that
this deviation needs to cover.

---

## 5. Justification

**The alert's purpose was met by other means.** §5.2 makes sure that the owner,
and every session that reads the open issues, knows of a serious problem.
- Each of the three was raised in the Claude Code session working #380, on the
  days the owner was giving decisions there (comments of 2026-12-02 and
  2026-12-03 on #380). The owner's decision of 2026-12-03 names #419 as work
  to be done.
- #427 holds the findings of the retrospective QA reviews that #419 asked for.
- #432 was raised from the QA review of the pull request that fixed it.

GitHub's new-issue notification is not relied on here, and ETB-SUP9-001 §5.2
no longer names it as the alert for a raised problem (#449). The three issues
were opened through the owner's own account. GitHub's notification settings
list email for "Your own updates" as an option, so no record shows that the
notification reached the owner, and it is not verified that it would.

**None stayed open for long.** #432 was closed 26 minutes after it was
raised, #427 after 18 hours, and #419 after 20 hours and a half. A pin keeps an
open problem in front of the sessions that start work; for these three, that
time was short.

**No S2 problem is open, and the rule applies from 2026-12-04.** The owner kept
§5.2 as written (#446). This deviation covers only the three misses before
that decision.

---

## 6. Compensating Measures

1. The misses are recorded in the trend analysis of the release `v0.04.0000`
   (ETB-SUP9-001 §9.1, RR5 of ETB-SUP8-001 §5.6). The rating changes; the
   record does not.
2. From 2026-12-04, every issue labelled `severity: S1` or `severity: S2` is
   pinned, with a comment stating the severity and what is affected
   (ETB-SUP9-001 §5.2).

---

## 7. Corrective Action and Closure

No further action is needed. The three problems are closed, and the rule
applies from 2026-12-04. This deviation is closed at the release review of
`v0.04.0000` (ETB-MAN3-001 §10.2, RR4), once the trend analysis has recorded the
misses. It is not extended to any later problem. A later miss is a new
non-conformance, raised under SUP.9.

**Closed on 2026-12-07.** Both conditions were met on that date, on the branch
`release/v0.04.0000`:

- the trend analysis of the release, RR5, records the three misses: ETB-SUP9-001
  §9.1, ``Release `v0.04.0000` ``, "The S2 alerts of §5.2". It also records that
  no S1 or S2 problem has been raised, and no `severity: S1` or `severity: S2`
  label added to any issue, since 2026-12-04 (issue events read 2026-12-07), so
  no later miss exists;
- the release review of `v0.04.0000`, RR4, closed this deviation and did not
  extend it: ETB-MAN3-002 §6.8, Deviation Review.

The closure takes effect with the merge of the release pull request that
carries those records (ETB-SUP8-001 §5.7).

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
| ETB-SUP9-001 | Embedded Test Bench Problem Resolution Management Plan | 0.19 |
| ETB-SUP1-001 | Embedded Test Bench Quality Assurance Plan | 0.13 |
| ETB-SUP8-001 | Embedded Test Bench Configuration Management Plan | 0.45 |
| ETB-MAN3-001 | Embedded Test Bench Project Management Plan | 0.17 |
| ETB-MAN3-002 | Embedded Test Bench Release Progress and Risk Review Record | 0.12 |
| ETB-DEV-002 | Embedded Test Bench Deviation Record — Reviewer Independence | 0.7 |
| ETB-PA2-001 | Embedded Test Bench Process Capability Records — Level 2 | 0.16 |
