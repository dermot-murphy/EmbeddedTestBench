<img src="../../assets/brand/svg/logos/embeddedtestbench-logo-compact.svg" alt="Embedded Test Bench" width="240">

# Release Progress and Risk Review Record

*Automotive SPICE® PAM v4.0 | MAN.3 — Project Management, MAN.5 — Risk Management*

---

## 1. Document Identification & Control

| Field | Value | Field | Value |
|---|---|---|---|
| **Document ID** | ETB-MAN3-002 | **Version** | [latest, §2](#2-revision-history) |
| **Project** | Embedded Test Bench | **Date** | [latest, §2](#2-revision-history) |
| **Status** | [by location, ETB-SUP1-001 §6.3](EmbeddedTestBench_SUP1_Quality_Assurance_Plan.md#63-document-status) | **Classification** | Internal |
| **Author** | Claude | **Reviewer** | Dermot Murphy |
| **Approver** | Dermot Murphy | **Related Process** | MAN.3, MAN.5 |

> Reviewer and Approver are the same person; see ETB-DEV-002.

---

## 2. Revision History

| Version | Date | Author | Description of Change |
|---|---|---|---|
| 0.1 | 2026-11-17 | Claude | #372: initial. The first release progress review and risk review, for `v0.03.0000` (ETB-MAN3-001 §10.2, ETB-MAN5-001 §7). |
| 0.2 | 2026-11-17 | Claude | #372, review round 1 (PR #391): §4.3 counts up to the tag, with the queries; §4.7 - ETB-RISK-001 and -004 answered against their triggers as written, the evidence kept as notes. |
| 0.3 | 2026-12-02 | Claude | #380: §3.1 - the record also holds the schedule checks made between releases. §5 - the schedule check of 2026-12-02: milestone 1, the dry-run re-audit of `develop`, the due date of 2026-12-08 at risk, and milestone 2. Review & Approval is now §6. |
| 0.4 | 2026-12-03 | Claude | #433, review round 1 (PR #434): §3.1 - the headings of a release entry, which `scripts/release_records.py` looks for (ETB-SUP8-001 §5.6): ``Review: `v<version>` ``, holding `Risk Review` and, from `v0.04.0000`, `Deviation Review`. |
| 0.5 | 2026-12-04 | Claude | #427: §4.7 - ETB-RISK-017 fired on four Windows-only problems (#79, #81, #214, #305), not five, as ETB-SUP9-001 §9.1 lists (#406 review F1). |
| 0.6 | 2026-12-07 | Claude | #410: §6 - the release progress review of `v0.04.0000` (RR2), with the §4.1 process objectives measured for all 17 processes, its risk review (RR3, §6.7) and its deviation review (RR4, §6.8): ETB-DEV-006 closed, the others confirmed. Review & Approval is now §7. |
| 0.7 | 2026-12-07 | Claude | #410, review round 1 (PR #453): F3 - §6.3 counts 14 closed `bug` issues, not 13, as ETB-SUP9-001 §9.1 does (#403 was labelled at 19:43Z). F4 - §6.8, ETB-DEV-004 row: the 73 requirements as 43 qualified, 4 partly qualified, 17 in the campaign and not qualified, 9 never assessed; 26 never qualified, not 29. F5 - §6.3 and §6.9: ETB-MAN3-001 §7.2 and §8.1 are revised in this pull request, as its §10.2 requires. F6 - §6.7: ETB-RISK-010's treatment changed to Mitigate, as ETB-MAN5-001 §5 requires at exposure 6. F10 - §6.1: milestone counts are of issues only; the 3 pull requests of milestone 1 are left out. F12 - §3.2 lists every document §6 cites by ID. |
| 0.8 | 2026-12-14 | Claude | #488: §7 - the release progress review of `v0.05.0000` (RR2), released early on the owner's instruction of 2026-12-13 without #421; its risk review (RR3, §7.7: ETB-RISK-005's trigger fired, #489) and deviation review (RR4, §7.8: ETB-DEV-004 extended to `v0.06.0000`, with the owner's statements on the instruments the bench will not have). Review & Approval is now §8. |
| 0.9 | 2026-12-14 | Claude | #488, local review round 1: §7.8 records the owner's decisions of 2026-12-14 on how RR11 was made, as a departure from ETB-SUP8-001 §5.6 accepted for this release; §7.9 adds the decision on the RR11 method |
| 0.10 | 2026-12-14 | Claude | #488: §7.5 and §7.9 - ETB-DEV-004 §7 narrowed to the instruments the bench has, on the owner's instruction of 2026-12-14. |
| 0.11 | 2026-12-14 | Claude | #488: §7.8 and §7.9 - the owner's decision of 2026-12-14 that RR11 is made by supply and BLE DFU; the change is #491. |
| 0.12 | 2026-12-14 | Claude | #488, local review round 4: §7.5, §7.7 and §7.8 - the ETB-DEV-004 §7 narrowing of 2026-12-14 stated where the text still read as an open decision. |

---

## 3. Purpose & Scope

### 3.1 Purpose

The record of each release progress review (ETB-MAN3-001 §10.2), including its
risk review (ETB-MAN5-001 §7). There is one entry per release. It also records
each schedule check made between releases, when a milestone's due date is near
(ETB-MAN3-001 §7.1). Entries are appended, oldest first, and are not edited
afterwards. A later finding is recorded in a later entry.

A release entry is headed ``Review: `v<version>` ``, numbered as the next
section. It holds a heading `Risk Review` (ETB-SUP8-001 §5.6, RR3) and, from
`v0.04.0000`, a heading `Deviation Review` (RR4), each numbered within the
entry. `scripts/release_records.py` looks for these headings on the release
pull request. The `v0.03.0000` entry predates RR4 and has no deviation review.

### 3.2 Referenced Documents

| Document ID | Title | Version |
|---|---|---|
| ETB-DEV-001 | Embedded Test Bench AI Authorship Deviation | 0.7 |
| ETB-DEV-002 | Embedded Test Bench Independent Review Deviation | 0.7 |
| ETB-DEV-003 | Embedded Test Bench QA Independence Deviation | 0.3 |
| ETB-DEV-004 | Embedded Test Bench Deviation Record — System Integration and Qualification on Hardware | 0.7 |
| ETB-DEV-005 | Embedded Test Bench Deviation Record — Integration and Qualification Cases Realised in Part | 0.3 |
| ETB-DEV-006 | Embedded Test Bench Deviation Record — Problem Alerts Not Raised for Three S2 Problems | 0.4 |
| ETB-DEV-007 | Embedded Test Bench Deviation Record — Dependabot Still Ignores CStyleCheck | 0.4 |
| ETB-MAN3-001 | Embedded Test Bench Project Management Plan | 0.17 |
| ETB-MAN5-001 | Embedded Test Bench Risk Management Plan | 0.22 |
| ETB-RTM-001 | Embedded Test Bench Requirements Traceability Matrix | 1.118 |
| ETB-SUP1-001 | Embedded Test Bench Quality Assurance Plan | 0.13 |
| ETB-SUP1-002 | Internal Audit Report, `v0.03.0000` | 0.6 |
| ETB-SUP1-003 | Process Quality Assurance Record | 0.7 |
| ETB-SUP8-001 | Embedded Test Bench Configuration Management Plan | 0.45 |
| ETB-SUP8-002 | Configuration Audit and Recovery Check Record | 0.12 |
| ETB-SUP9-001 | Embedded Test Bench Problem Resolution Management Plan | 0.19 |
| ETB-SUP10-001 | Embedded Test Bench Change Request Management Plan | 0.9 |
| ETB-SVD-001 | Embedded Test Bench Software Version Description | 0.17 |
| ETB-SWE1-001 | Embedded Test Bench Software Requirements Specification | 1.96 |
| ETB-SWE4-002 | Embedded Test Bench Unit Verification Report | 1.122 |
| ETB-SWE5-001 | Embedded Test Bench Software Integration & Integration Test | 0.18 |
| ETB-SWE6-001 | Embedded Test Bench Software Qualification Test | 0.15 |
| ETB-SYS2-001 | Embedded Test Bench System Requirements Specification | 0.22 |
| ETB-SYS3-001 | Embedded Test Bench System Architecture | 0.16 |
| ETB-SYS4-001 | Embedded Test Bench System Integration & Integration Test | 0.20 |
| ETB-SYS5-002 | Embedded Test Bench System Qualification Test Report | 1.19 |

### 3.3 Scope

Releases from `v0.03.0000` on. The earlier releases were not reviewed. Their
mapping to milestones is in ETB-MAN3-001 §7.

---

## 4. Review: `v0.03.0000`

Held on 2026-11-17 by Claude, in the session working #372. It was held after the
release, not on the release branch as ETB-MAN3-001 §10.2 now requires, because
§10.2 did not exist at the release. The owner's review of it is the merge of the
pull request that adds this record.

### 4.1 Milestones and Schedule

| Milestone | Status at `v0.03.0000` |
|---|---|
| M1 to M4 | Met at `v0.01.0000` |
| M5 Process baseline | Not met. The audit rated 0 of 17 processes at Capability Level 2 (ETB-SUP1-002). Redefined by #371 (ETB-MAN3-001 §7), and targeted for `v0.04.0000` |
| M6 Hardware confirmed | Not met. Hardware runs from 2026-10-04 to 2026-11-16 cover part of it (ETB-SYS5-002); the full qualification is targeted for `v0.05.0000` |

There was no schedule before this review, so there is no slip to measure. The
schedule starts now, in ETB-MAN3-001 §7.1.

### 4.2 Work Packages

| WP | Status at `v0.03.0000` |
|---|---|
| WP1 Core framework | Done; maintained |
| WP2 Instrument drivers | Ten drivers; PicoScope 3000D, PPK2 and serial capture added since `v0.02.0002`. Hardware confirmation partial (ETB-SVD-001 §7) |
| WP3 Bench runner | Done; maintained |
| WP4 Dongle firmware | Done; `-std` and `-Wextra` open (#379) |
| WP5 Bench specifications | Kepler specifications held in innovateuk-sensor (#197, 2026-11-15) |
| WP6 Process documentation | Audited; 112 findings (ETB-SUP1-002) |
| WP7 CI | Done; Windows leg proposed (#385) |
| WP8 PICO2 Test Board | V1.00.0000 (ETB-SVD-001 §5.2) |
| WP9 S2-LP kit firmware | Merged (#84, PR #348) |
| WP10 Plugins | Interface and Kepler plugin merged (#238, #303); the move out is paused (#240) |
| WP11 Viewer | Done; maintained |
| WP12 Capability Level 2 | Started 2026-11-17: #371 and #377 merged |

### 4.3 Measures and Effort

| Measure | Value | Source |
|---|---|---|
| Tests passing | 4 555, 2 skipped | CI run 44057132180 on `4b71a51` |
| Statement coverage | 95.3 % | As above |
| Pull requests merged, 2026-10-24 to the tag (2026-11-17T09:36:13Z) | 47 | `gh pr list --state merged --search "merged:2026-10-24T00:00:00Z..2026-11-17T09:36:13Z"` |
| Issues closed in the same period | 39, of which 9 labelled `bug` | `gh issue list --state closed --search "closed:2026-10-24T00:00:00Z..2026-11-17T09:36:13Z"` |
| Open issues when the review was held (about 16:24Z) | 30 | `gh issue list --state open` |
| Effort | Not estimated before this review, so there is no comparison. Estimates start in ETB-MAN3-001 §8.1 | — |

### 4.4 Process Objectives

The objectives in ETB-MAN3-001 §4.1 were set at this review. There is no earlier
target to compare against. The baseline they start from is the audit's rating:
9 processes at CL1 and 8 at CL0 (ETB-SUP1-002).

### 4.5 Feasibility

Evaluated in ETB-MAN3-001 §7.2: both targets are feasible, `v0.05.0000` on the
condition that the bench is available.

### 4.6 Skills

The skills table in ETB-MAN3-001 §5.1 was written at this review. ETB-DEV-001 is
confirmed again. The trend analysis (ETB-SUP9-001 §9.1) shows that the largest
group of problems came from drivers built against assumptions about hardware.
That points to a missing check, a hardware run, rather than a missing skill.

### 4.7 Risk Review

The first risk review (ETB-MAN5-001 §7). P, I and Exp are the values after the
review.

| Risk | Trigger fired? | P | I | Exp | Change | Treatment still right? | Action |
|---|---|---|---|---|---|---|---|
| ETB-RISK-001 | No: no bench confirmation item was closed without a hardware run. Note: #61, #64, #69, #76, #177 and others were found at first contact with hardware (ETB-SUP9-001 §9.1). That is the treatment working, and it shows the risk is real | P3 | I3 | 9 | None | Yes. The hardware runs are the treatment that finds these | Requalify on hardware (#363) and run the integration cases (#362) for `v0.05.0000` |
| ETB-RISK-002 | No new instrument revision seen without its commands being confirmed | P2 | I3 | 6 | None | Yes | None |
| ETB-RISK-003 | No; the traceability check ran on every change | P3 | I2 | 6 | None | Yes, but the audit found blind spots in the check (#368) | Close the blind spots (#368) |
| ETB-RISK-004 | No: no change was found whose reason exists only in conversation. Note: the cause of the pip pull requests after #284 was found by checking the tags, not from memory, and is recorded in ETB-ACQ4-001 §6 | P3 | I2 | 6 | None | Yes | None beyond `CLAUDE.md`'s "verify, don't assert" |
| ETB-RISK-005 | No | P2 | I3 | 6 | None | Yes | Pico licence review (#382) |
| ETB-RISK-006 | No | P3 | I2 | 6 | None | Yes; CI now installs exact pins (#282) | None |
| ETB-RISK-007 | Not observed | P2 | I3 | 6 | None | Yes | None |
| ETB-RISK-008 | No | P3 | I3 | 9 | None | Yes, mitigated | None |
| ETB-RISK-009 | No | P2 | I3 | 6 | None | Yes, mitigated | None |
| ETB-RISK-010 | No | P2 | I2 | 4 | None | Yes | Plan bench time for `v0.05.0000` (ETB-MAN3-001 §8.1) |
| ETB-RISK-011 | Earlier (v1.6.0, 2026-10-06); not since | P2 | I1 | 2 | None | Yes | None |
| ETB-RISK-012 | No | P2 | I2 | 4 | None | Yes | None |
| ETB-RISK-013 | No | P2 | I3 | 6 | None | Yes | None |
| ETB-RISK-014 | New: identified at this review | P2 | I2 | 4 | Raised | — | Revisit when #240 resumes |
| ETB-RISK-015 | New: identified at this review | P2 | I2 | 4 | Raised | — | None |
| ETB-RISK-016 | New: identified by the recovery check (ETB-SUP8-002) | P1 | I3 | 3 | Raised | — | Export the GitHub records (#387) |
| ETB-RISK-017 | New, and already fired: four Windows-only problems (#79, #81, #214, #305; ETB-SUP9-001 §9.1) | P3 | I2 | 6 | Raised | — | Windows leg in CI (#385) |

New risks were looked for in the release's changes: three new instruments, the
plugin interface, the AI supplier as a listed supplier, and the GitHub records.
The four above were raised from them. The new instruments add no new risk: they
fall under ETB-RISK-001 and ETB-RISK-002.

### 4.8 Actions

| Action | Tracked on |
|---|---|
| Close the audit findings and re-audit | #362 to #379, #380 |
| Windows leg in CI | #385 |
| Export the GitHub-only records | #387 |
| Pico licence review | #382 |
| Intermittent `serial_capture` CLI test | #384 |

---

## 5. Schedule Check: 2026-12-02

Made on 2026-12-02 by Claude, in the session working #380, under the schedule
check of ETB-MAN3-001 §7.1. It is a check between releases, not a release
progress review: it covers the schedule only, and no risk review was held.

### 5.1 Milestone 1, `v0.04.0000`

| Item | State on 2026-12-02 |
|---|---|
| Due date | 2026-12-08, six days away |
| Issues in the milestone | 23: 20 closed, 3 open |
| Open: #380 | Step 1 done on 2026-11-17: all 17 finding issues closed. The dry-run re-audit of `develop` (§5.2) found documentation to fix before the release; the fixes are being made on `docs/380-pre-release-fixes`. Steps 2 and 3, the re-audit of the release and the final ratings, can only follow the release |
| Open: #410 | The release itself. Not started: there is no `release/v0.04.0000` branch and no tag |
| Open: #419 | QA non-conformance: four pull requests merged with no QA review on the PR. Raised 2026-12-02 from the dry-run re-audit; the retrospective reviews are still to be given |

### 5.2 The Dry-Run Re-Audit

On 2026-12-02, on the owner's instruction, `develop` at f3f5115 was audited in
a dry run with ETB-SUP1-002's method (#380, comment of 2026-12-02). It is not
the re-audit of #380 step 2, and nothing in it is final. Its verdict: the
target is not met on `develop`. No process reached Capability Level 2; 17 were
at Capability Level 1, against 9 at `v0.03.0000`. Of the 112 audit findings, 71
were closed, 34 partial, 1 open and 6 carried by a deviation.

The same day the owner decided that a gap covered by an accepted deviation
(ETB-DEV-003, ETB-DEV-004) is rated F in the re-audit, and that the single merge
instruction of 2026-11-17 counts for each of the 17 fix pull requests (#380,
comment of 2026-12-02). Not every gap the dry run found is in the documents:
four pull requests merged with no QA review on the pull request, and the SUP.10
practice was not followed for four issues. A document fix does not change
either.

### 5.3 Risk to the Due Date

**The due date of 2026-12-08 is at risk.** In the six days left, the
documentation fixes must be reviewed and merged, and the release made (#410):
the release branch, the release documents, the pull request into `main`, the
tag, the back-merge, the configuration audit, the recovery check and the first
export of the GitHub-only records. A release is made only when the owner says
so. The re-audit of #380 step 2 follows the release, so M5 cannot be confirmed
by 2026-12-08 even if the release is made by then.

This check sets no new date. If the date slips by more than a week, the slip
and its cause are recorded at the `v0.04.0000` release progress review, and
ETB-MAN3-001 §7.1 is revised.

### 5.4 Milestone 2, `v0.05.0000`

Due 2027-01-19. It holds one open issue, #421: the SYS.4 integration cases and
the hardware requalification that ETB-DEV-004 deferred.

---

## 6. Review: `v0.04.0000`

Held on 2026-12-07 by Claude, in a session working #410, on the branch
`release/v0.04.0000`, before the release pull request into `main`
(ETB-MAN3-001 §10.2). It is release records RR2 to RR4 of ETB-SUP8-001 §5.6.
The branch was created on 2026-12-07 at 19:23 UTC from `develop` at 3116450
(2026-12-04). Unless a row says otherwise, every figure was read from GitHub
or the repository on 2026-12-07, between 19:00 and 20:00 UTC, with the query
named in the row. The owner's review of this entry is the merge of the release
pull request.

The period is from the tag `v0.03.0000` (2026-11-17T09:36:12Z) to the review.
PR #360, the `v0.03.0000` release pull request itself, merged one second after
the tag time and is not counted.

### 6.1 Milestones and Schedule

| Item | State at this review | Source |
|---|---|---|
| GitHub milestone 1, "v0.04.0000 — audit findings closed" | Due 2026-12-08. 37 issues: 36 closed, 1 open (#410, this release). Issues only: the milestone also holds 3 pull requests (#448, #450, #451), which the API's counts of 40 and 39 include and this row leaves out | `gh api "repos/dermot-murphy/EmbeddedTestBench/issues?milestone=1&state=all&per_page=100"`, entries without `pull_request` |
| Issues of milestone 1, closed | #362 to #370, #372 to #377, #379 (16 of the 17 audit finding issues; the 17th, #371, closed 2026-11-17, has no milestone; #378 is the audit's pull request); #382, #384, #385, #387; #419, #420, #423, #425, #427 to #433; #444 to #447, #449 | `gh issue list --milestone "v0.04.0000 — audit findings closed" --state all` |
| #380, the re-audit | Open. Removed from milestone 1 on 2026-12-04, because its steps 2 and 3 can only follow the release (ETB-MAN3-001 §7.1). M5 is therefore not met at this release | Issue events of #380 |
| Release date | Not yet made. The release branch was cut on 2026-12-07; the merge into `main` and the tag wait on the owner's instruction (`CLAUDE.md`, Releases and hotfixes). If the release merges on 2026-12-08, the release is on time. A slip of more than a week would be recorded in the next entry, with ETB-MAN3-001 §7.1 revised | Branch activity of `release/v0.04.0000` |
| The risk to the due date found on 2026-12-02 (§5.3) | Resolved for the release itself: the documentation fixes were merged (PRs #422, #448), and the release branch exists before the due date. Not resolved for M5, as §5.3 foresaw | §5.3; this table |
| GitHub milestone 2, "v0.05.0000 — hardware qualification" | Due 2027-01-19. 1 issue, open: #421; no pull request | As row 1, with `milestone=2` |
| Milestones of ETB-MAN3-001 §7 | M1 to M4 met. M5 not met: it needs the re-audit of this release (#380). M6 not met: no hardware execution in this release, by ETB-DEV-004 | ETB-MAN3-001 §7; §6.8 |

### 6.2 Work Packages

The changes since the tag, from `git log v0.03.0000..HEAD` on each package's
directories, and the release's integration record (ETB-SYS4-001 §8.2).

| WP | Status at `v0.04.0000` |
|---|---|
| WP1 Core framework | Maintained: pylint findings (#379) and header lines (#368) only |
| WP2 Instrument drivers | Ten drivers, none added. J-Link: `halt()` reports a buffered breakpoint stop and `monitor("go")` is refused (#428), GDB register view after `monitor` (#396). Dongle host: advertised names holding a space (#415, #430). Hardware confirmation still partial (ETB-SVD-001 §7) |
| WP3 Bench runner | The console summary line says when a run was simulated (#431); pylint findings (#379) |
| WP4 Dongle firmware | 1.8.0 to 1.9.1: lint and MISRA, `-std=gnu11` and `-Wextra` (#379), `+drop` (#396), names holding a space (#415, #430), protocol error codes renamed (#425). The `-std` and `-Wextra` items open at `v0.03.0000` are done |
| WP5 Bench specifications | No change under `specs/`. `benches/` changed for #379, #396 and #425 |
| WP6 Process documentation | The 112 findings of ETB-SUP1-002 worked through #362 to #379; the pre-release audit #444 and its fixes #445, #446, #447, #449; the deviations ETB-DEV-003 to ETB-DEV-007 added. The re-audit is #380 |
| WP7 CI | Windows leg added and required (#385, PR #406); `Release records` check added, required on `main` (#433); CStyleCheck pin moved to v2.0.0 (#420); MISRA C:2012 check (#379) |
| WP8 PICO2 Test Board | Firmware V1.00.0000 to V1.00.0002: MISRA findings (#379), protocol error codes renamed (#425) |
| WP9 S2-LP kit firmware | V1.00.0000 to V1.00.0001: pylint and MISRA findings (#379), header lines (#368) |
| WP10 Plugins | No change under `plugins/`. The move out stays paused (#240, open) |
| WP11 Viewer | Header lines only (#368) |
| WP12 Capability Level 2 | All 17 finding issues closed; the pre-release audit (#444) closed 2026-12-07. The re-audit of this release (#380 steps 2 and 3) follows the tag |

### 6.3 Measures and Effort

| Measure | Value | Source |
|---|---|---|
| Tests passing | 4 750 passed, 2 skipped, on each Linux leg (3.8, 3.9, 3.12); 4 752 passed on the Windows leg (3.14). At `v0.03.0000`: 4 555, 2 skipped | CI run 47395407280 (`tests`) on 3116450, the branch point |
| Statement coverage | 95.33 % to 95.36 % across the four legs (3.12: 22 423 statements, 1 040 missed). At `v0.03.0000`: 95.3 % | As above |
| Requirements without a test | 0 | `tests/test_traceability.py`, passing in the same run |
| Open bench-confirmation items | 12 OPEN rows in ETB-RTM-001 §19, as at the tag. OPEN-05 and OPEN-06 were narrowed on 2026-12-02 (#380), citing bench runs since 2026-10-04 | `grep -c "^\| OPEN-"` on the matrix at the tag and at the branch head |
| Pull requests merged in the period | 42: #361 (the back-merge) and #378 to #451, all into `develop`. ETB-MAN3-001 §8.1 estimated about 20 | `gh pr list --state merged --search "merged:>=2026-11-17T09:36:12Z"` |
| Issues closed in the period | 48, of which 14 labelled `bug`: #384, #396, #403, #411, #415, #419, #425, #427 to #430, #432, #445, #446. This agrees with ETB-SUP9-001 §9.1 (15 raised in the period, 14 closed, #452 open). #403 was labelled `bug` at 2026-12-07T19:43Z, after this row was first read with 13 | `gh issue list --state closed --search "closed:>=2026-11-17T09:36:12Z"`, and with `label:bug` added |
| Open issues at the review | 14 | `gh issue list --state open` |
| QA reviews per pull request | 1 to 4 (9 pull requests had 1, 22 had 2, 8 had 3, 2 had 4; #361 had none). ETB-MAN3-001 §8.1 estimated 1 to 4 rounds | Reviews whose body carries `claude-auto-review`, per pull request |

**Effort against the ETB-MAN3-001 §8.1 estimates.**

| Resource | Estimate for `v0.04.0000` | Actual | Comment |
|---|---|---|---|
| Owner: review and merge decisions | About 20 pull requests, 5 hours | 42 pull requests merged. Hours are not recorded (ETB-MAN3-001 §8) | Over the estimate by a factor of about two. The estimate counted the audit finding fixes; it did not foresee the QA non-conformance #419 and its findings (#427 to #430), the rules change #423 and the release records check #433, or the pre-release audit #444 and its fixes (PRs #448, #450, #451) |
| Owner: bench time | None | One hardware check: the #396 dongle check of 2026-11-17 (`docs/aspice/qualification/2026-11-17/396_dongle_drop/`). Its duration is not recorded | Within the estimate in substance: it confirmed a defect fix and was not an integration case or a qualification scenario (ETB-SYS4-001 §8.2) |
| Claude: authoring sessions | About 20 pull requests | 42 | As the first row |
| Claude: QA sessions | One review per pull request, 1 to 4 rounds | 85 QA reviews over 41 pull requests, 1 to 4 each. #361, the back-merge, had none, as at `v0.03.0000` (ETB-SUP1-003 §4.1) | Within the estimate per pull request; four pull requests had their review only after the merge (§6.4, SUP.1) |
| Instruments | None | The bench dongle, for the #396 check | — |
| CI | GitHub-hosted runners | As estimated. Push CI on `develop` in the period: 175 runs successful, 8 cancelled, 0 failed, over 42 commits | `gh run list --branch develop --event push --created ">=2026-11-17T09:36:12Z"` |

The estimate for `v0.05.0000` in ETB-MAN3-001 §8.1 (about 10 pull requests,
3 hours of the owner's review) was likely low by the same factor. The plan no
longer described the project, so ETB-MAN3-001 is revised in this pull request,
as its §10.2 requires: §8.1 now estimates about 20 pull requests and 5 hours of
the owner's review for `v0.05.0000`, and §7.2 holds the feasibility evaluated
in §6.5.

### 6.4 Process Objectives

Each target of ETB-MAN3-001 §4.1 for `v0.04.0000`, measured. This closes the
measurement of GP 2.1.5 for the 17 processes in scope. "Met" means the
evidence named shows the target reached; "Not met" says what follows.

| Process | Target, `v0.04.0000` | Measured | Result |
|---|---|---|---|
| SYS.2 | All 73 requirements carry priority, release and analysis; trace in ETB-RTM-001, checked by a test (#364, #365) | 73 distinct ETB-SYS2 IDs, each with a method and a release (counted from the requirement tables of ETB-SYS2-001 §5 to §12). Priority is carried by rule: every requirement is mandatory (ETB-SYS2-001 §3.4). Analysis: ETB-SYS2-001 §15.1, by group, with the five requirements #364 added analysed on 2026-12-02. Trace: `test_every_system_requirement_is_traced_both_ways` passes (run 47395407280). The attributes themselves are not checked by a test | Met |
| SYS.3 | An element for every instrument in the release (#365) | The ten drivers under `benchtools/instruments/` (`pico_sht30` is the old name of the PICO2 Test Board) each have a physical element in ETB-SYS3-001 §5.1 (SE-SCOPE, SE-PSCOPE, SE-PSU, SE-PPK, SE-PROBE, SE-DONGLE, SE-S2LP, SE-DMM, SE-PICO2, SE-SERIAL). Dynamic views §8, decisions §10 | Met |
| SYS.4 | Cases and traces written; execution deviated (#362) | 24 cases, ETB-SIT-01 to -24, written and traced (ETB-SYS4-001 §5); `test_every_system_requirement_has_its_integration_and_qualification_rows` passes. 0 performed, under ETB-DEV-004. The release selection is ETB-SYS4-001 §8.2 | Met, as a target that defers execution |
| SYS.5 | Scenarios cover all 73 requirements; execution deviated (#363) | Every requirement has its qualification row (same test). No scenario run on hardware for this release; the qualification summary for `v0.04.0000` is ETB-SYS5-002 §13 | Met, as a target that defers execution |
| SWE.1 | Every requirement with a verification criterion, priority and release (#366) | 578 requirement rows in ETB-SWE1-001, every one with a Release value (counted from the tables with a Release column). Criterion and priority by the rule of ETB-SWE1-001 §3.1; analysis §22.1. The attributes are not checked by a test | Met |
| SWE.2, SWE.3 | Views, catalogue and dynamic design current at `v0.04.0000` (#367, #368) | #367 and #368 closed 2026-11-17. The design-trace tests (`TestDesignTraceability`: every module names a declared unit, every unit is cited by its code) pass. The pre-release audit's design items were fixed by PR #448. Whether the content is current is judged by the re-audit (#380), not by this count | Met, as far as the checks show |
| SWE.4 | ETB-SWE4-002 current (#369) | ETB-SWE4-002 §4.0 holds the `v0.03.0000` results. When this review was written it held no execution summary for `v0.04.0000` | **Not met at this review.** Action: record the `v0.04.0000` results from the release's CI run before the release pull request merges (§6.9) |
| SWE.5, SWE.6 | Per-case results (#370) | Per-case results are in ETB-SWE5-001 §6 and ETB-SWE6-001 §5. Partial cases: 2 of 16 integration cases (ETB-IT-03, -16) and 0 of 22 qualification cases, down from 6 and 6 (#431). ETB-SWE5-001 §9 and ETB-SWE6-001 §7 hold release results for `v0.03.0000` only | **Partly met.** The case records are met. The release results for `v0.04.0000` are missing; same action as SWE.4 |
| MAN.3 | Release review held and recorded (§10.2) | This entry, on the release branch, before the pull request into `main` | Met |
| MAN.5 | Risk review held and recorded | §6.7 | Met |
| SUP.1 | QA review on every pull request; process QA per release (ETB-SUP1-001 §6.5, §6.7) | Of the 42 pull requests: 37 had a QA review on the pull request before the merge. 4 (#405, #406, #407, #416) had it only on 2026-12-03, after the merge: the non-conformance #419, fixed by #423. 1 (#361, the back-merge) has none. The QA review is on the merged head for 39 of 42; not for #361, #390 (last review at 7e9c44a, merged b708ac0) or #400 (fb51a1b, merged 2a008aa). Since #423's rule (2026-12-03), all 13 pull requests merged (#424 to #451) had a QA review on the merged head before the merge. The process QA audit for this release is RR1, in ETB-SUP1-003 under ``QA Summary: `v0.04.0000` `` | **Not met for the period**: 4 merges without a prior QA review. Met from 2026-12-03. PQ4 of RR1 judges #390 and #400 (#410 step 2) |
| SUP.8 | Configuration audit and recovery check per release, recorded in ETB-SUP8-002 | RR7 and RR8, made on this branch under ``Baseline `v0.04.0000` ``. When this review was written, ETB-SUP8-002 did not yet hold them. The `Release records` check fails the release pull request until they are filed | Open at this review. Met when RR7 and RR8 are filed |
| SUP.9 | Every problem with a severity and a cause, for problems raised from 2026-12-03 | 9 problems raised from 2026-12-03 (#425, #427 to #430, #432, #445, #446, #452). Severity: 9 of 9, each labelled when raised. Cause: #427 to #430 and #432 have a cause, added on 2026-12-04 under #446 and marked retrospective; #425 states its cause in its description; #445 and #446 state what is wrong but no cause as such; #452 is open and its cause is not yet known. S2 alert of ETB-SUP9-001 §5.2: not performed for #427 and #432 (nor for #419, raised 2026-12-02), accepted by ETB-DEV-006. The trend analysis for the release records each of these (ETB-SUP9-001 §9.1, ``Release `v0.04.0000` ``) | **Not met**: 5 of 9 causes were recorded only after closure, 2 have no cause as such, 1 is under investigation; 2 S2 alerts missed. What follows: the alert rule applies in full from 2026-12-04 (ETB-DEV-006); since then no S1 or S2 problem has been raised (ETB-SUP9-001 §9.1). A cause is required on the issue before it closes (ETB-SUP9-001 §6) |
| SUP.10 | Every change request approved before work, from 2026-12-03 | 6 change requests worked in that time: #420, #423, #431, #433, #447, #449. Each has an impact analysis and the owner's approval quoted on the issue, dated before the first push of its branch (approval comments 2026-12-03 11:01 to 2026-12-04 17:33; first pushes from 11:06 to 17:33 on the same days, `gh api repos/dermot-murphy/EmbeddedTestBench/activity?ref=refs/heads/<branch>`). #420 and #431 lacked the "Type" and "Alternatives considered" fields of ETB-SUP10-001 §6 until #446 added them. #420's acceptance item on the Dependabot ignore is not met (ETB-DEV-007, §6.8) | Met for approval before work. The missing fields were added after the work (#446) |
| ACQ.4 | #382 closed | #382 closed 2026-11-18 (PR #407). Supplier actions open at the review: the Dependabot ignore of CStyleCheck, tracked on #452 and accepted by ETB-DEV-007 | Met |

Summary: of the 17 processes, 11 met their target (SYS.2, SYS.3, SYS.4, SYS.5,
SWE.1, SWE.2, SWE.3, MAN.3, MAN.5, SUP.10, ACQ.4); SUP.8 is open until RR7 and
RR8 are filed; SWE.5 and SWE.6 met it in part; SWE.4, SUP.1 and SUP.9 did not. The
adjustments are the actions in §6.9. The targets for `v0.05.0000` in
ETB-MAN3-001 §4.1 stand.

### 6.5 Feasibility

ETB-MAN3-001 §7.2 evaluated again for `v0.05.0000` (due 2027-01-19, #421).

| Aspect | Evaluation at this review |
|---|---|
| Technical | Unchanged. Five of the 24 integration cases (ETB-SIT-01, -02, -15, -20, -23) wait on the three instruments ETB-DEV-004 §4 lists: the TDS3014B, a load in the PPK2's supply line, a USB serial adapter on a target's UART (ETB-SYS4-001 §8.2). Five requirements, ETB-SYS2-060 to -064, wait on the TDS3014B (ETB-SYS5-002 §13.3) |
| Resources | At least 5 bench days (ETB-MAN3-001 §8.1). No bench days are booked yet: #421 step 1 is not done (issue read 2026-12-07) |
| Schedule | About 6 weeks to the due date. The owner's review load for `v0.04.0000` was about twice the estimate (§6.3) |
| Risks | ETB-RISK-001, ETB-RISK-010 (its trigger fired, §6.7) |
| Verdict | Feasible only if the bench days are booked and the three instruments are brought onto the bench. If either is not done by the due date, ETB-DEV-004 is reviewed (its §7) |

### 6.6 Skills

The skills table of ETB-MAN3-001 §5.1 still holds. ETB-DEV-001 is confirmed
again. The trend analysis for the release (ETB-SUP9-001 §9.1) finds three
patterns: merges with no QA review on the pull request (#419), statements not
checked against their source (#427, #432, #445, #452), and a model checked
against itself (#429, #430). Each points to a missing check, for which a check
now exists or is tracked (#423, #447, #452), not to a missing skill.

### 6.7 Risk Review

The second risk review (ETB-MAN5-001 §7). P, I and Exp are the values after
the review. The register in ETB-MAN5-001 §6 is updated in the same pull request
for ETB-RISK-001 and ETB-RISK-010, whose status changes, and for
ETB-RISK-010's treatment.

| Risk | Trigger fired? | P | I | Exp | Change | Treatment still right? | Action |
|---|---|---|---|---|---|---|---|
| ETB-RISK-001 | No. The OPEN rows of ETB-RTM-001 §19 number 12 at the tag and now; OPEN-05 and OPEN-06 were narrowed (#380, 2026-12-02) citing bench runs since 2026-10-04, not closed without one. Note: #429 and #430 show the risk's mechanism in tests: a simulator and tests built from the host's side (ETB-SUP9-001 §9.1, pattern 4) | P3 | I3 | 9 | None. The register's status now names #421, since #363 closed with ETB-DEV-004 | Yes | The hardware execution (#421) |
| ETB-RISK-002 | No. The one hardware run in the period, the #396 check of 2026-11-17, used the bench dongle with this project's firmware; no new vendor instrument revision was recorded | P2 | I3 | 6 | None | Yes | None |
| ETB-RISK-003 | No. `tests/test_traceability.py` grew from 22 to 42 test functions in the period (#364, #368, #447); no test in it was skipped, marked xfail or removed (`git diff v0.03.0000 HEAD -- tests/test_traceability.py`) | P3 | I2 | 6 | None | Yes; the blind spots of #368 are closed, and #447 checks table integrity and the matrix's figures | None |
| ETB-RISK-004 | No change was found whose reason exists only in conversation: the owner's decisions of the period are quoted on #380, #446, #449 and in ETB-DEV-007. Note: the trend analysis's pattern 2 (statements not checked against their source: #427, #432, #445, #452) is the related failure that `CLAUDE.md` names under ETB-RISK-004 | P3 | I2 | 6 | None | Yes | The mechanical checks of #447 (merged) and the QA review on the pull request (#423) |
| ETB-RISK-005 | No. No file added in the period (`git diff --diff-filter=A v0.03.0000 HEAD`: 25 outside `docs/aspice/qualification/`, and the #396 check's records) contains a vendor copyright notice; the three firmware test headers added are this project's stand-ins for SDK headers. #382 reviewed Pico Technology's terms | P2 | I3 | 6 | None | Yes | None |
| ETB-RISK-006 | No. Push CI on `develop` had no failure in the period (§6.3) | P3 | I2 | 6 | None | Yes; `constraints/py3.14.txt` added for the Windows leg (#385) | None |
| ETB-RISK-007 | Not observed as written | P2 | I3 | 6 | None | Yes | None beyond ETB-RISK-001 |
| ETB-RISK-008 | No: no report with tracking active was made in the period | P3 | I3 | 9 | None | Yes, mitigated | None |
| ETB-RISK-009 | No: no run reported a firmware version mismatch | P2 | I3 | 6 | None | Yes, mitigated | None |
| ETB-RISK-010 | **Yes.** The TDS3014B has not been live on the bench for the whole of milestone 1 (ETB-SYS5-002 §3.3), and the PPK2 load and a USB serial adapter were not available either (ETB-DEV-004 §4). It blocked no work of `v0.04.0000`, which planned no bench time; it blocks five integration cases and five requirements of `v0.05.0000` (§6.5) | P3 | I2 | 6 | P2 to P3: it has happened. Treatment changed from "Accept and monitor" to "Mitigate" | No, as written: ETB-MAN5-001 §5 keeps "Accept and monitor" for exposure 1 to 2, and at 6 requires a mitigation before the affected capability is used. The mitigation now in the register: work continues on the simulated bench; no bench result is claimed for a capability whose instrument is not on the bench and checked, and its documents say so (ETB-DEV-004 §6 items 1 and 5); the instruments are on the bench and checked before the #421 bench days that need them, a precondition of those days (ETB-MAN3-001 §8.1, ETB-DEV-004 §7 item 4) | Bring the three instruments onto the bench (#421, ETB-DEV-004 §7 item 4) |
| ETB-RISK-011 | No: the `style` workflow had no failure on `develop` in the period. Note: Dependabot still ignores CStyleCheck versions above 1.5.1 (#452, ETB-DEV-007). The latest CStyleCheck release is v2.0.0 (2026-11-20), which is the pin (§6.8) | P2 | I1 | 2 | None | Yes | #452 |
| ETB-RISK-012 | Not observed | P2 | I2 | 4 | None | Yes | None |
| ETB-RISK-013 | No record of the viewer run with `--bind` in the period. Not verifiable beyond the records | P2 | I3 | 6 | None | Yes | None |
| ETB-RISK-014 | No. Nothing under `plugins/` changed in the period, and no bench test failed after a change in the product's repository. The move stays paused (#240 open) | P2 | I2 | 4 | None | Yes | Revisit when #240 resumes |
| ETB-RISK-015 | No. All 124 commit trailers since the tag name the same model, Claude Opus 5.5 (`git log v0.03.0000..HEAD`) | P2 | I2 | 4 | None | Yes | None |
| ETB-RISK-016 | No | P1 | I3 | 3 | None at this review | Yes. The first export is RR10, made after the tag (#410 step 16). The treatment in the register is updated to cite it then (#410 step 17), not now | RR10, after the tag |
| ETB-RISK-017 | No. No Windows-only problem was raised in the period (ETB-SUP9-001 §9.1); no push run of `tests` on `develop` failed in the period | P3 | I2 | 6 | None | Yes, in place since PR #406 | None |

New risks were looked for in the release's changes: no new instrument; new
interfaces in the `Release records` check and the export script; no new
supplier; the scope unchanged. No new risk is raised. The export depends on the
GitHub API, which is ETB-RISK-016's subject. The Dependabot ignore is a supplier
monitoring gap under ETB-RISK-011, tracked on #452. The release records check
reads headings, not their content; the content is reviewed by the QA review and
the merge.

### 6.8 Deviation Review

Each open deviation, confirmed, extended or closed.

| Deviation | Decision | Counts and grounds |
|---|---|---|
| ETB-DEV-001, AI authorship | Confirmed | The project is still a test tool, not delivered software, so its §6 corrective action is not due. The skills review (§6.6) finds no pattern a missing skill would explain |
| ETB-DEV-002, reviewer and approver the same person | Confirmed | The team is still one person (ETB-MAN3-001 §5.1) |
| ETB-DEV-003, QA independence | Confirmed | Neither closing condition of its §7 has happened. Its compensating measures applied: the QA review on every pull request from 2026-12-03 (§6.4, SUP.1), the process QA audit (RR1), the pre-release audit (#444) |
| ETB-DEV-004, hardware verification deferred | Confirmed, in force until `v0.05.0000` (2027-01-19). Not extended | Integration: 24 cases, all selected, 0 performed; 17 with evidence from other bench runs, 7 with none (ETB-SYS4-001 §8.2). Qualification (ETB-SYS5-002 §13.3): no hardware result for this release for any of the 73 requirements. By the results carried from the 2026-10-04 campaign, the 73 are: 43 qualified; 4 partly qualified (-022, -024, -040, -047); 17 in the campaign and not qualified (10 failed or incomplete, 2 not performed, 5 out of scope because the TDS3014B is not on the bench); 9 never assessed, added since the campaign. 26 have never been qualified, even in part: the 17 and the 9. 16 have no hardware qualification result of any kind: the 9 never assessed, the 2 not performed and the 5 out of scope. The figure "9 of 73" in ETB-DEV-004 §4 and #410 counts the never-assessed requirements only. Its §6 compensating measures, items 1 to 5, are met for this release (ETB-SYS5-002 §13.4). The closure work is #421 |
| ETB-DEV-005, partial verification cases | Confirmed for ETB-IT-03 and ETB-IT-16 | Partial cases counted again: 2 of the 16 integration cases of ETB-SWE5-001 §6 (ETB-IT-03, ETB-IT-16) and 0 of the 22 qualification cases of ETB-SWE6-001 §5. The ten others it covered were closed by #431 (PR #439). Both remaining cases are bench limits, closed by the hardware work of ETB-DEV-004 or a rewrite of the case (its §7) |
| ETB-DEV-006, S2 alerts not performed | **Closed** at this review, as its §7 provides | The three misses (#419, #427, #432) are recorded in the trend analysis for the release, ETB-SUP9-001 §9.1, ``Release `v0.04.0000` ``. No S1 or S2 problem has been raised since 2026-12-04, so no later miss exists (same record). It is not extended |
| ETB-DEV-007, Dependabot ignore of CStyleCheck | Stays open, accepted for `v0.04.0000` only. Reviewed again at the next release review, closed with #452 | #452 is open. No Dependabot run after the one its §4 cites (run 47896138357, 2026-12-07) exists, so there is no evidence the ignore is lifted. The check of its §6 item 2: the CStyleCheck releases are v2.0.0 (2026-11-20, latest), v1.6.1, v1.6.0, v1.5.1 and earlier (`gh release list -R dermot-murphy/CStyleCheck`); `.github/workflows/style.yml` pins `dermot-murphy/CStyleCheck@v2.0.0` in all four of its uses. No release is missed |

### 6.9 Actions

| Action | Tracked on |
|---|---|
| Record the `v0.04.0000` results in ETB-SWE4-002 §4, ETB-SWE5-001 §9 and ETB-SWE6-001 §7 from the release's CI run, before the release pull request merges (§6.4, SWE.4 to SWE.6) | #410 |
| File RR7 and RR8 in ETB-SUP8-002 (§6.4, SUP.8) | #410 steps 9 and 10 |
| Update the ETB-DEV-006 document to record its closure at this review | #410 |
| Revise ETB-MAN3-001: the `v0.05.0000` effort estimate in §8.1 (§6.3), §7.2 feasibility as evaluated in §6.5 | #410. Done in this pull request (PR #453), as ETB-MAN3-001 §10.2 requires |
| Book the bench days and bring the TDS3014B, the PPK2 load and a USB serial adapter onto the bench | #421 |
| Lift the Dependabot ignore of CStyleCheck | #452 |
| Update ETB-RISK-016's treatment to cite the first export | #410 step 17, after RR10 |
| Re-audit `v0.04.0000` | #380 steps 2 and 3 |

The actions of the `v0.03.0000` review (§4.8): #362 to #379, #382, #384,
#385 and #387 are closed; #380 is open, as above.

---

## 7. Review: `v0.05.0000`

Held on 2026-12-14 by Claude, in a session working #488, on the branch
`release/v0.05.0000`, before the release pull request into `main`
(ETB-MAN3-001 §10.2). It is release records RR2 to RR4 of ETB-SUP8-001 §5.6.
The branch was created on 2026-12-13 from `develop` at d267d95. Unless a row
says otherwise, every figure was read from GitHub or the repository on
2026-12-14, with the query named in the row. The owner's review of this entry
is the merge of the release pull request.

The period is from the tag `v0.04.0000` (2026-12-07T21:28:00Z) to the review.
PR #453, the `v0.04.0000` release pull request itself, merged one second after
the tag time and is not counted.

**The release is made early, without its planned content.** The owner
instructed on 2026-12-13: "Release v0.05.0000 now". Milestone 2 was planned as
the hardware qualification (#421: the SYS.4 integration cases and the SYS.5
requalification, M6). That work is not in this release: #421 stays open, and
ETB-DEV-004 is extended, its new due point "v0.06.0000", tied to the next
minor release rather than to a date (owner, 2026-12-13; §7.8). The release
carries the work merged since `v0.04.0000`, above all the Kepler reference run
(#239), which this release is the first to make as RR11.

### 7.1 Milestones and Schedule

| Item | State at this review | Source |
|---|---|---|
| GitHub milestone 2, "v0.05.0000 — hardware qualification" | Due 2027-01-19. 8 issues: 6 closed (#239, #452, #454, #457, #458, #463), 2 open (#421, the hardware campaign, and #488, this release) | `gh api "repos/dermot-murphy/EmbeddedTestBench/issues?milestone=2&state=all"`, entries without `pull_request` |
| #421, the hardware campaign | Open. Not in this release, on the owner's decision of 2026-12-13. Its run sheets are prepared by PR #490 (open, not merged) | #421; PR #490 |
| Release date | Not yet made. The release branch was cut on 2026-12-13, five weeks before the due date; the merge into `main` and the tag wait on the owner's instruction (`CLAUDE.md`, Releases and hotfixes) | Branch `release/v0.05.0000` |
| GitHub milestone 1, "v0.04.0000 — audit findings closed" | Still open on GitHub, with 0 open issues, although `v0.04.0000` was released on 2026-12-07 | As row 1, `milestone=1` |
| Milestones of ETB-MAN3-001 §7 | M1 to M4 met. M5: the re-audit of `v0.04.0000` and the final ratings (#380, PR #459, ETB-PA2-001 §7.1); #380 closed on 2026-12-07 at 22:34 UTC, after the tag. M6 not met: no hardware execution in this release, by ETB-DEV-004 | ETB-MAN3-001 §7; #380; §7.8 |

ETB-MAN3-001 §7.1 is revised in this pull request: `v0.05.0000` is the release
made on 2026-12-13 to 2026-12-14 without #421, and the hardware qualification
and M6 move to `v0.06.0000`.

### 7.2 Work Packages

The changes since the tag, from `git log v0.04.0000..d267d95` on each
package's directories, and the release's integration record (ETB-SYS4-001
§8.3).

| WP | Status at `v0.05.0000` |
|---|---|
| WP1 Core framework | `requires: {benchtools: ...}` in spec and bench files, and the `benchtools` version in every report (#466); hex IDs and addresses in reports and logs (#477); the event log writes a BLE reply as text (#481) |
| WP2 Instrument drivers | J-Link: backup of flash and UICR and restore from a backup (#467), the `gdb` backend halts a running core to read or write memory (#475), the flash time includes the programming (#472), the J-Link unit by role (#471). S2-LP: transmit on kit firmware V1.01.0000 (#463), the kit probe (#465, #483). A calibrated shaker driver (#246). PPK2: the CLI's `power on` lasts only while the command holds the port (#480, documentation) |
| WP3 Bench runner | The `requires` check (#466); the UICR guard on the destructive specifications (#471) |
| WP4 Dongle firmware | No change in the period |
| WP5 Bench specifications | The Kepler reference run, `specs/qualification/kepler_reference*.yaml` and `scripts/kepler_reference.py` (#239, PRs #468, #474); QS-07 covers the project's S2-LP kit firmware (#457) |
| WP6 Process documentation | The re-audit of `v0.04.0000` (#380, PR #459) and its findings #457, #458; release record RR11 (#239, PR #468); this release's records |
| WP7 CI | Firmware manifests written for the PICO2 and S2-LP builds, and kept beside release images (#454); the traceability checks run on an exported tree (#458); the Dependabot ignore of CStyleCheck lifted (#452) |
| WP8 PICO2 Test Board | Firmware manifest (#454) |
| WP9 S2-LP kit firmware | V1.00.0001 to V1.01.0000: transmit (#463); firmware manifest (#454) |
| WP10 Plugins | `plugins/` changed for #246 (the shaker's reference accelerometer read through a plugin). The move out stays paused (#240, open) |
| WP11 Viewer | The `benchtools` version and hex IDs and addresses shown (#239: #466, #477) |
| WP12 Capability Level 2 | The re-audit of `v0.04.0000` closed (#380, 2026-12-07) |

### 7.3 Measures and Effort

| Measure | Value | Source |
|---|---|---|
| Tests passing | 5 331 passed, 2 skipped, on each Linux leg (3.8, 3.9, 3.12); 5 333 passed on the Windows leg (3.14). At `v0.04.0000`: 4 750 passed, 2 skipped | CI run 49153803832 (`tests`) on d267d95, the branch point; ETB-SWE4-002 §4 |
| Statement coverage | 95.52 % to 95.53 % across the four legs (3.12: 24 701 statements, 1 103 missed). At `v0.04.0000`: 95.33 % to 95.36 % | As above |
| Requirements without a test | 0 | `tests/test_traceability.py`, passing in the same run |
| Pull requests merged in the period | 24: #455, #456, #459 to #462, #464, #466 to #470, #473 to #479, #482, #484 to #487, all into `develop`. ETB-MAN3-001 §8.1 estimated about 20 for `v0.05.0000`, for the hardware campaign, which is not in the release | `gh pr list --state merged --search "merged:>=2026-12-07T21:28:00Z"`, less #453 |
| Issues closed in the period | 19: #199, #238, #239, #242, #243, #246, #380, #410, #452, #454, #457, #458, #463, #465, #471, #472, #480, #481, #483. 9 of them labelled `bug`, as ETB-SUP9-001 §9.1 counts | `gh issue list --state closed --search "closed:>=2026-12-07T21:28:00Z"` |
| Open issues at the review | 7: #197, #240, #341, #344, #421, #488 (this release), #489 | `gh issue list --state open` |
| QA reviews per pull request | 1 to 6: 9 pull requests had 1, 10 had 2, 4 had 3, 1 (#478) had 6. ETB-MAN3-001 §8.1 estimated 1 to 4 rounds | Reviews whose body carries `claude-auto-review`, per pull request |

**Effort against the ETB-MAN3-001 §8.1 estimates.**

| Resource | Estimate for `v0.05.0000` | Actual | Comment |
|---|---|---|---|
| Owner: review and merge decisions | About 20 pull requests, 5 hours | 24 pull requests merged. Hours are not recorded (ETB-MAN3-001 §8) | Close to the estimate in number, but for different work: the estimate was for the hardware campaign, which is not in the release |
| Owner: bench time | At least 5 bench days, for #421 | No day of the #421 campaign. Bench runs on 2026-12-09 to 2026-12-12 for #239, #246, #463, #465, #471, #472 and #480 (`docs/aspice/qualification/2026-12-09` to `2026-12-12`), and the RR11 run on 2026-12-14. Their durations are not recorded | The campaign did not start (§7.5) |
| Claude: authoring sessions | About 20 pull requests | 24 | As the first row |
| Claude: QA sessions | One review per pull request, 1 to 4 rounds | 47 QA reviews over 24 pull requests. #478 had 6, over the estimate | Within the estimate for 23 of 24 |
| Instruments | Every instrument in ETB-SVD-001 §5, on the bench at once | The J-Link, dongle, supply, S2-LP kit, PPK2, PICO2 Test Board and shaker used in the period's runs. The J-Link was not on the bench on 2026-12-14 (owner: "The jlink is not present"); the TDS3014B, a USB serial adapter and the relay board are not on it (§7.8) | — |
| CI | GitHub-hosted runners | As estimated. Push CI on `develop` in the period: 98 runs successful, 2 cancelled, 0 failed | `gh run list --branch develop --event push --created ">=2026-12-07T21:28:00Z"` |

### 7.4 Process Objectives

Each target of ETB-MAN3-001 §4.1 for `v0.05.0000`, measured.

| Process | Target, `v0.05.0000` | Measured | Result |
|---|---|---|---|
| SYS.2 | Requirements stay current | No system requirement changed without a change request in the period; the trace test passes | Met |
| SYS.3 | As `v0.04.0000`: an element for every instrument | The one instrument added in the period, the shaker (#246), has its element SE-SHAKER and interfaces ETB-SIF-20 and -21 in ETB-SYS3-001 | Met |
| SYS.4 | Every case performed on the bench, with a dated report | 0 of 25 performed (ETB-SYS4-001 §8.3; ETB-SIT-25, the shaker, added by #246). Deferred to `v0.06.0000` by ETB-DEV-004, extended on the owner's decision of 2026-12-13 | **Not met**, under the deviation |
| SYS.5 | All 73 qualified on hardware (74 at this release: ETB-SYS2-066 added by #246) | No qualification campaign in the release; the RR11 Kepler reference run (QS-20) only (ETB-SYS5-002, the `v0.05.0000` summary) | **Not met**, under the deviation |
| SWE.1 | Maintained | The traceability tests pass | Met |
| SWE.2, SWE.3 | Maintained | The design-trace tests pass, also on an exported tree (#458) | Met, as far as the checks show |
| SWE.4 | Maintained: results per release | ETB-SWE4-002 §4 holds the `v0.05.0000` results, recorded on this branch | Met |
| SWE.5, SWE.6 | Maintained | ETB-SWE5-001 §9 and ETB-SWE6-001 §7 hold the `v0.05.0000` results, recorded on this branch | Met |
| MAN.3 | Release review held and recorded | This entry | Met |
| MAN.5 | Risk review held and recorded | §7.7 | Met |
| SUP.1 | QA review on every pull request; process QA per release | Every one of the 24 pull requests had a QA review on its merged head (RR1, PQ4). RR1 found no non-conformance and seven observations (ETB-SUP1-003 §6) | Met |
| SUP.8 | Configuration audit and recovery check per release | RR7 and RR8 on this branch, ETB-SUP8-002 ``Baseline `v0.05.0000` ``. The `v0.04.0000` RR9 and RR10 were recorded by PR #456 | Met when RR7 and RR8 are filed |
| SUP.9 | Every problem with a severity and a cause | 9 raised: severity 9 of 9, each labelled when raised. Cause: 2 of 9 closed stated as such; 7 closed with none stated (ETB-SUP9-001 §9.1, ``Release `v0.05.0000` ``); #489 open | **Not met** for the cause, the same gap as at `v0.04.0000` (AUD-v0.04-13). Action in §7.9 |
| SUP.10 | Every change request approved before work | RR1's PQ7 passed for every pull request in the sample (ETB-SUP1-003 §6.1) | Met |
| ACQ.4 | As `v0.04.0000` | #452 closed 2026-12-08 (the Dependabot ignore lifted); ETB-DEV-007 closed | Met |

Summary: of the 17 processes, 13 met their target; SUP.8 is met when RR7 and
RR8 are filed; SYS.4 and SYS.5 did not, under ETB-DEV-004; SUP.9 did not, for
the cause. The targets of `v0.05.0000` for SYS.4 and SYS.5 move to
`v0.06.0000`, with the deviation.

### 7.5 Feasibility

ETB-MAN3-001 §7.2 evaluated again, for `v0.06.0000`, which now holds #421.

| Aspect | Evaluation at this review |
|---|---|
| Technical | Not feasible as ETB-DEV-004 §7 item 4 was written on 2026-12-13. The owner said on 2026-12-13: "There is no usb serial device or relay.  They are not needed by kepler and not yet implemented here." and "The tds3014b is also unused by kepler". ETB-SIT-23 and QS-13 need the USB serial adapter; ETB-SIT-01, -02 and -15 and QS-04 need the TDS3014B. The J-Link, which ETB-SIT-06 to -09 and -12 need, was not on the bench on 2026-12-14 |
| Resources | At least 5 bench days (ETB-MAN3-001 §8.1); none booked |
| Schedule | No date: the due point is the next minor release (owner, 2026-12-13) |
| Risks | ETB-RISK-001, ETB-RISK-010 (§7.7) |
| Verdict | Feasible only for the cases and scenarios whose instruments are on the bench. The closure condition of ETB-DEV-004 §7 was narrowed to the instruments the bench has, on the owner's instruction of 2026-12-14: "Narrow ETB-DEV-004 §7 as needed" |

### 7.6 Skills

The skills table of ETB-MAN3-001 §5.1 still holds. ETB-DEV-001 is confirmed
again. The trend analysis (ETB-SUP9-001 §9.1, ``Release `v0.05.0000` ``) finds
bench facts not kept current (#471, #480), serial state left by an earlier
session (#465, #483) and causes not stated on closing. None points to a
missing skill; the first two point to a check against the instrument, which
`docs/User_Manual.md` §8.3 asks for and which found them.

### 7.7 Risk Review

The third risk review (ETB-MAN5-001 §7). P, I and Exp are the values after
the review.

| Risk | Trigger fired? | P | I | Exp | Change | Treatment still right? | Action |
|---|---|---|---|---|---|---|---|
| ETB-RISK-001 | Not as written. Note: #475, the simulator accepted a memory read while the core ran, so CI did not catch what the first Kepler reference run hit on hardware (2026-12-10); found and fixed in the period | P3 | I3 | 9 | None | Yes | #421, at `v0.06.0000` |
| ETB-RISK-002 | No new instrument revision recorded in the period | P2 | I3 | 6 | None | Yes | None |
| ETB-RISK-003 | No. The traceability tests were made to run without git (#458), not weakened | P3 | I2 | 6 | None | Yes | None |
| ETB-RISK-004 | No change whose reason exists only in conversation was found. Note: #471 and #480, facts recorded once and not checked against the instrument, are the related failure | P3 | I2 | 6 | None | Yes | None |
| ETB-RISK-005 | **Yes.** #489: five vendor PDF documents are tracked under `docs/` (Aim-TTi and NXP), against ETB-SYS2-093. The TTi files were added on 2026-09-30, before the risk was raised; found on 2026-12-13 | P2 | I3 | 6 | Status: trigger fired (#489). P unchanged: one finding, from files that predate the risk's treatment; no vendor file was added in the period (`git diff --diff-filter=A v0.04.0000 d267d95`) | Yes, the treatment (Avoid) stands; it had not been applied to `docs/` | #489 |
| ETB-RISK-006 | No: push CI on `develop` had no failure in the period | P3 | I2 | 6 | None | Yes | None |
| ETB-RISK-007 | Not observed as written | P2 | I3 | 6 | None | Yes | None |
| ETB-RISK-008 | No | P3 | I3 | 9 | None | Yes, mitigated | None |
| ETB-RISK-009 | No: manifests are now written for every firmware build (#454) | P2 | I3 | 6 | None | Yes, mitigated | None |
| ETB-RISK-010 | **Yes, again.** The TDS3014B, a USB serial adapter and the relay board are not on the bench, and the owner says Kepler does not need them (§7.5). The J-Link was not on the bench on 2026-12-14, so RR11 was made by supply and BLE DFU instead (ETB-SYS5-002) | P3 | I2 | 6 | None | Yes: no bench result is claimed for those instruments | None. ETB-DEV-004 §7 narrowed, owner 2026-12-14 (§7.9). RR11 method: #491 |
| ETB-RISK-011 | No. #452 closed: the Dependabot ignore of CStyleCheck is lifted (run 48025272163) | P2 | I1 | 2 | None | Yes | None |
| ETB-RISK-012 | Not observed | P2 | I2 | 4 | None | Yes | None |
| ETB-RISK-013 | No record of the viewer run with `--bind` in the period | P2 | I3 | 6 | None | Yes | None |
| ETB-RISK-014 | No break from a change in Kepler. `plugins/` changed for #246 only. The RR11 run reads Kepler's tests from a pinned clone | P2 | I2 | 4 | None | Yes | None |
| ETB-RISK-015 | No. All 90 commit trailers since the tag name Claude Opus 5.5 (`git log v0.04.0000..d267d95 --no-merges`) | P2 | I2 | 4 | None | Yes | None |
| ETB-RISK-016 | No. The first export was made for `v0.04.0000` (RR10, PR #456) | P1 | I3 | 3 | None | Yes | RR10 for this release, after the tag |
| ETB-RISK-017 | No Windows-only problem raised in the period | P3 | I2 | 6 | None | Yes | None |

New risks were looked for in the release's changes: J-Link backup and restore
and the Kepler reference run program a sensor (guarded by the UICR check,
#471, and the backup gate, #467); the shaker driver drives an amplifier
(limits in the bench file, `docs/User_Manual.md` §8.2). No new risk is
raised. The register in ETB-MAN5-001 §6 is updated in this pull request for
ETB-RISK-005, whose trigger fired.

### 7.8 Deviation Review

| Deviation | Decision | Counts and grounds |
|---|---|---|
| ETB-DEV-001, AI authorship | Confirmed | Unchanged: a test tool, not delivered software. §7.6 finds no pattern a missing skill would explain |
| ETB-DEV-002, reviewer and approver the same person | Confirmed | The team is still one person |
| ETB-DEV-003, QA independence | Confirmed | Neither closing condition has happened |
| ETB-DEV-004, hardware verification deferred | **Extended** to `v0.06.0000`, on the owner's decision of 2026-12-13: "Release v0.05.0000 now", with the new due point "v0.06.0000", tied to the next minor release rather than a date | Integration: 25 cases, 0 performed; 19 with evidence from other bench runs, 6 with none (ETB-SYS4-001 §8.3). Qualification (ETB-SYS5-002, the `v0.05.0000` summary): no campaign in this release, the RR11 run only; of 74 requirements, 42 qualified and 4 partly qualified by the 2026-10-04 campaign, 28 never qualified even in part, 17 with no hardware qualification result of any kind. ETB-SYS2-093 is no longer counted qualified while #489 is open. Its §7 item 4 could not be met on this bench as it was written: the owner said on 2026-12-13, "There is no usb serial device or relay.  They are not needed by kepler and not yet implemented here." (ETB-SIT-23, QS-13), and "The tds3014b is also unused by kepler" (ETB-SIT-01, -02, -15, QS-04). On 2026-12-14 §7 was narrowed to the instruments the bench has (owner: "Narrow ETB-DEV-004 §7 as needed"): the USB serial adapter and TDS3014B cases and requirements are excepted (§7.5). The document is revised in this pull request |
| RR11 made other than as ETB-SUP8-001 §5.6 defines it | **Accepted for this release only**, on the owner's decisions of 2026-12-14, given when the J-Link was not on the bench: "Use the psu and dfu.  The jlink is not present"; "Automatic psu control plus dfu"; "5C168B, leave on V11.05.0000"; and, after run 1 failed OT-F-04e, "Change the mode on tge gateway to normal using wr mode normal   on completion of the test restore using wr mode test". No DEV record is raised: it is one release's record, not a standing departure | The firmware went by BLE DFU with GPD-3303D CH2 on, not by the J-Link; no backup, restore or restore check; 5C168B left on V11.05.0000 (it held V11.05.0000-258-G2E6B4622B); the gateway 5C4EE7, 5C1805 and 5C1705 powered; dongle on 1.8.0. `session_f_h_k.md` passed on a second attempt with the gateway in NORMAL mode, then restored to TEST. ETB-SYS5-002 §14.6. `scripts/kepler_reference.py` still needs the J-Link. The owner decided on 2026-12-14: "Use the supply and dfu method"; the change is #491, on `develop` (§7.9) |
| ETB-DEV-005, partial verification cases | Confirmed for ETB-IT-03 and ETB-IT-16 | 2 of 16 integration cases partial, 0 of 22 qualification cases (ETB-SWE5-001 §6, ETB-SWE6-001 §5). Both are bench limits |
| ETB-DEV-006 | Closed at `v0.04.0000` | — |
| ETB-DEV-007, Dependabot ignore of CStyleCheck | Closed on 2026-12-08 with #452 | The Dependabot run of 2026-12-08 (run 48025272163) holds no ignore for CStyleCheck |

### 7.9 Actions

| Action | Tracked on |
|---|---|
| Revise ETB-DEV-004: the extension to `v0.06.0000`, and the instruments the owner says this bench will not have | #488, in this pull request |
| Revise ETB-MAN3-001 §7.1 and §7.2: `v0.05.0000` made without #421; the hardware qualification moves to `v0.06.0000` | #488, in this pull request |
| Update ETB-RISK-005 in ETB-MAN5-001 §6: its trigger fired (#489) | #488, in this pull request |
| Narrow ETB-DEV-004 §7 to the instruments the bench has (owner, 2026-12-14: "Narrow ETB-DEV-004 §7 as needed") | Done: #488, in this pull request |
| Move #421 to a `v0.06.0000` milestone, and close GitHub milestones 1 and 2 when this release is tagged | The owner (GitHub settings) |
| State the cause on #457, #458, #465, #471, #472, #480 and #481, after closure, if the owner so decides; and a check that a `bug` issue states its cause before it closes | The owner; ETB-SUP9-001 §6 |
| Remove or replace the vendor documents under `docs/` | #489 |
| RR11 made by supply and BLE DFU, not the J-Link (owner, 2026-12-14: "Use the supply and dfu method"): `scripts/kepler_reference.py`, its specifications, ETB-SUP8-001 §5.6 and CLAUDE.md | #491 (change request, on `develop`) |

The actions of the `v0.04.0000` review (§6.9): #410 and #452 are closed; the
ETB-RISK-016 treatment cites the first export (PR #456); #380 is closed; #421
is open, as above.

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
