<img src="../../assets/brand/svg/logos/embeddedtestbench-logo-compact.svg" alt="Embedded Test Bench" width="240">

# Process Quality Assurance Record

*Automotive SPICE® PAM v4.0 | SUP.1 — Quality Assurance*

---

## 1. Document Identification & Control

| Field | Value | Field | Value |
|---|---|---|---|
| **Document ID** | ETB-SUP1-003 | **Version** | [latest, §2](#2-revision-history) |
| **Project** | Embedded Test Bench | **Date** | [latest, §2](#2-revision-history) |
| **Status** | [by location, ETB-SUP1-001 §6.3](EmbeddedTestBench_SUP1_Quality_Assurance_Plan.md#63-document-status) | **Classification** | Internal |
| **Author** | Claude | **Reviewer** | Dermot Murphy |
| **Approver** | Dermot Murphy | **Related Process** | SUP.1 |

> Reviewer and Approver are the same person; see ETB-DEV-002.

---

## 2. Revision History

| Version | Date | Author | Description of Change |
|---|---|---|---|
| 0.1 | 2026-11-17 | Claude | #373: initial. The first process QA audit (ETB-SUP1-001 §6.7): the 15 pull requests merged into `develop` from 2026-11-14 to 2026-11-17, and the QA summary for `v0.03.0000`. |
| next | 2026-11-17 | Claude | #373, review round 1 (PR #390): §4 states the sample's cutoff, the merge of #381 (`83443f7`), and that later pull requests belong to the next audit. |
| next | 2026-11-17 | Claude | #373, review round 2 (PR #390): §3.1 names PQ1 to PQ9. Audit 1 predates PQ9, which is n/a for it. |
| next | 2026-12-04 | Claude | #445: §3.1 - each entry uses the PQ criteria in force at the time: PQ1 to PQ9 up to `v0.03.0000`, PQ1 to PQ10 from #423. |
| next | 2026-12-07 | Claude | #410: §5 - Audit 2, release `v0.04.0000` (RR1): the process QA audit and QA summary made by the PR Review session, entered unchanged from its comment on #410 (2026-12-07, at release head 0c93644). Review & Approval is now §6. A note below §5.4 records that F3 was closed on 2026-12-07. |

---

## 3. Purpose & Scope

### 3.1 Purpose

The record of process QA (ETB-SUP1-001 §6.7): one entry per release, each giving
the pull requests checked against the criteria in force at the time (PQ1 to
PQ9 up to `v0.03.0000`, PQ1 to PQ10 from #423), the failures and what was
done about them, and the QA summary for the release (SUP.1.BP5). Entries are
appended, oldest first, and are not edited afterwards.

### 3.2 Referenced Documents

| Document ID | Title | Version |
|---|---|---|
| ETB-SUP1-001 | Embedded Test Bench Quality Assurance Plan | 0.5 |
| ETB-SUP1-002 | Internal Audit Report, `v0.03.0000` | 0.1 |
| ETB-DEV-003 | Embedded Test Bench QA Independence Deviation | 0.1 |

### 3.3 Scope

Pull requests merged into `develop` or `main`.

---

## 4. Audit 1: The 15 Pull Requests Merged up to #381

Performed 2026-11-17 by Claude, in the session working #373. It was not
performed by the PR Review session, as §6.7 now requires, because §6.7 did not
exist yet. The PR Review session's QA review of the pull request that adds this
record is the independent check on it.

**Sample.** The 15 pull requests merged into `develop` up to and including the
merge of #381 (`83443f7`, 2026-11-17 15:36:51Z), from #337 on. It covers
the period of the gap ETB-SUP1-002 found under GP 2.2.4 (AUD-v0.03-110), and
ends with #381, the first pull request under the QA review of §6.5.
Pull requests merged after `83443f7` (#383 and later) belong to the next
audit. This is not every pull
request since `v0.02.0002`: the first audit is not a release audit, because
`v0.03.0000` was released before §6.7 existed.

**Evidence.** For each pull request:

- `gh pr view <n> --json baseRefName,mergeCommit,reviews,statusCheckRollup,title`;
- `git rev-list --parents -n1` and `git log -1 --format=%b` on the merge commit;
- `gh issue view` for the issue named in the title.

### 4.1 Results

| PR | Merged | Issue | PQ1 base | PQ2 merge | PQ3 checks | PQ4 QA review | PQ5 issue | PQ6 rows | PQ7 labels | PQ8 release |
|---|---|---|---|---|---|---|---|---|---|---|
| #381 | 2026-11-17 | #371 | Pass | Pass, note | Pass | Pass, 4 rounds | Pass | Pass | n/a | n/a |
| #378 | 2026-11-17 | #198 | Pass | Pass, note | Pass | n/a | Pass | Pass | n/a | n/a |
| #361 | 2026-11-17 | #325 | Pass, back-merge | Pass, note | Pass | n/a | Pass | Pass | n/a | n/a |
| #354 | 2026-11-15 | #349 | Pass | Pass, note | Pass | n/a | Pass | Pass | n/a | n/a |
| #353 | 2026-11-15 | #352 | Pass | Pass, note | Pass | n/a | Pass | Pass | n/a | n/a |
| #351 | 2026-11-15 | #349 | Pass | Pass, note | Pass | n/a | Pass | Pass | n/a | n/a |
| #350 | 2026-11-15 | #70 | Pass | Pass, note | Pass | n/a | Pass | Pass | n/a | n/a |
| #348 | 2026-11-15 | #84 | Pass | Pass, note | Pass | n/a | Pass | Pass | n/a | n/a |
| #347 | 2026-11-14 | #195 | Pass | Pass, note | Pass | n/a | Pass | Pass | n/a | n/a |
| #346 | 2026-11-14 | #335 | Pass | Pass, note | Pass | n/a | Pass | Pass | n/a | n/a |
| #345 | 2026-11-14 | #340 | Pass | Pass, note | Pass | n/a | Pass | Pass | n/a | n/a |
| #343 | 2026-11-14 | #342 | Pass | Pass, note | Pass | n/a | Pass | Pass | n/a | n/a |
| #339 | 2026-11-14 | #303 | Pass | Pass, note | Pass | n/a | Pass | Pass | n/a | n/a |
| #338 | 2026-11-14 | #70 | Pass | Pass, note | Pass | n/a | Pass | Pass | n/a | n/a |
| #337 | 2026-11-14 | #71 | Pass | Pass, note | Pass | n/a | Pass | Pass | n/a | n/a |

How to read the columns:

- **PQ2:** every merge commit has two parents, and every one carries the note "Merged by Claude Code on the owner's instruction". So all 15 merges in the sample were Claude's, made on instruction, and none was the owner's own.
- **PQ3:** no check run on any of the 15 ended in a conclusion other than success, skipped or neutral.
- **PQ4:** the criterion applies from #371 on. Of the 14 earlier pull requests, 13 carry COMMENTED reviews posted through the owner's account, which are the automated review comments ETB-SUP1-002 found (AUD-v0.03-110). Nine of them mention C1 somewhere, but none uses the §6.5 form. #361, the back-merge, has no review.
- **PQ5:** each issue named in a title is closed, on the day of the merge or the day after.
- **PQ6:** `scripts/doc_versions.py check` passes on `develop` at `83443f7`, the merge of #381. It fails on any document whose history is not numbered in order. The diffs were not read to confirm that every changed document gained a row.
- **PQ7:** the criterion applies from #375 on.
- **PQ8:** the criterion applies from #374 on. The configuration audit of `v0.03.0000` was made afterwards and is in ETB-SUP8-002 §4.
- **PQ9:** the criterion applies from #373 on, to release audits. This audit is not a release audit, so it is n/a.

### 4.2 Non-conformances

None open against the criteria in force when each pull request merged.

Three observations are recorded, but no issue is raised for them:

1. **QA review before #371.** Reviews before #371 were not in a fixed form. That
   is the gap AUD-v0.03-110 recorded. #371 closed it from #381 on.
2. **Merges.** All 15 merges in the sample were made by Claude on instruction.
   That is allowed (ETB-SUP8-001 §5.7), but it means the merge record names the
   owner's instruction, not the owner's own act. The re-audit (#380) should
   sample the owner's own merges too, if there are any.
3. **PQ6 method.** PQ6 was checked with the versioning check, not by reading
   each diff. A change that adds no row passes the check. The next audit reads
   the diffs.

### 4.3 QA Summary: `v0.03.0000`

The QA summary for the release, which is the summary ETB-ANA-001 used to stand
in for (SUP.1.BP5).

| Objective (ETB-SUP1-001 §4) | Target | Result | Evidence |
|---|---|---|---|
| ETB-QA-001 The suite passes | Every change | Pass: 4 555 passed, 2 skipped | CI on `4b71a51`, run 44057132180 (ETB-SUP1-002 SWE.4.BP3) |
| ETB-QA-002 Statement coverage | ≥ 90 % | 95.3 % | As above |
| ETB-QA-003 Documents and code agree | Every change | Pass | `tests/test_traceability.py` in the same run |
| ETB-QA-004 Every requirement verified | No requirement without a test | Pass for the software requirements; system requirements not qualified on hardware for this release (#363) | `tests/test_traceability.py`; ETB-SUP1-002 SYS.5 |
| ETB-QA-005 Firmware builds | Every push | Pass | `firmware.yml` run 44057131868 |
| ETB-QA-006 C conforms to the standard | Every push | Pass, against a baseline of 107 known violations | `style.yml`; ETB-SVD-001 §5.5. Closing the baseline is #379 |
| ETB-QA-007 Nothing unconfirmed presented as confirmed | No exceptions | Not met in full: stale figures and statements in ETB-SWE4-002, ETB-SWE5-001, ETB-SWE6-001, ETB-SYS4-001 and ETB-SYS5-002 | ETB-SUP1-002 §8; #362, #363, #369, #370 |
| ETB-QA-008 Suite and lint where they block a merge | Every push | Pass; pylint against a baseline of 436 | `tests.yml`, `lint.yml`; #379 |

**Open non-conformances carried forward.** Each is tracked to closure on its issue:

- the MISRA checker and the dongle `-std` and `-Wextra` flags, ETB-ANA-001 §6.3 and §6.4 (#379);
- the pylint and CStyleCheck baselines (#379);
- every finding of ETB-SUP1-002 not yet closed (#362 to #379, under #380).

## 5. Audit 2: Release `v0.04.0000`

Performed 2026-12-07 by the *PR Review* session, on the release branch `release/v0.04.0000` at `0c93644` (`develop` at `3116450` plus the version bump).

**Sample.** Every pull request merged into `develop` or `main` after the tag `v0.03.0000` (`4b71a51`, 2026-11-17T09:36:12Z), up to and including `3116450`: #361 and #378 to #451, 42 pull requests. The list was taken from the GitHub API (merged pull requests with `mergedAt` after the tag) and matches the list the release session gave. #360, the `v0.03.0000` release pull request into `main`, merged one second after the tag and belongs to that release; it is not in the sample. #361, #378 and #381 were also in Audit 1 (§4), which was not a release audit. They are checked again here, and the results agree.

**Criteria.** PQ1 to PQ10, each applied only to pull requests merged after the plan that introduced it (ETB-SUP1-001 §6.7, ETB-SUP1-003 §3.1):

- PQ4 from #371, so from #381 on;
- PQ7 from #375, so for pull requests merged after #389;
- PQ10 from #423, so for pull requests merged after #424 (#426 on);
- PQ8 and PQ9 for the release only, so n/a for each pull request into `develop`, and rated for the release in §5.3.

**Evidence.** For each pull request:

- GraphQL `pullRequest`: base, head, `mergedAt`, merge commit and its parents and message, labels, reviews (with `commit` and body), review threads, commits;
- `commits/<head>/check-runs?per_page=100` on the head commit: every run, not only the newest per name;
- the named issue: state, `closedAt`, labels, labelled-event timeline, comments;
- the diff of each merge commit against its first parent, for each controlled document it changes (a file with "Document ID" and "Revision History"), read for an added history row;
- `scripts/doc_versions.py check` run on an export of each merge commit's `docs/` and `scripts/`. A deliberately out-of-order history was used to confirm that the check fails when it should;
- for a change request, the time of its first push, taken from the first workflow run on its branch (`actions/runs?branch=`).

### 5.1 Results

| PR | Merged | Issue | PQ1 base | PQ2 merge | PQ3 checks | PQ4 QA review | PQ5 issue | PQ6 rows | PQ7 labels | PQ8 | PQ9 | PQ10 PR labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| #450 | 2026-12-04 | #449 | Pass | Pass, note | Pass | Pass, 4 rounds | Pass | Pass | Pass, CR | n/a | n/a | Pass |
| #451 | 2026-12-04 | #447 | Pass | Pass, note | Pass | Pass, 2 rounds | Pass | Pass | Pass, CR | n/a | n/a | Pass |
| #448 | 2026-12-04 | #445 | Pass | Pass, note | Pass | Pass, 2 rounds | Pass | Pass | Pass, S4 | n/a | n/a | Pass |
| #443 | 2026-12-04 | #425 | Pass | Pass, note | Pass | Pass, 3 rounds | Pass | Pass | Pass, S4 | n/a | n/a | Pass |
| #442 | 2026-12-04 | #428 | Pass | Pass, note | Pass | Pass, 2 rounds | Pass | Pass | Pass, S3 | n/a | n/a | Pass |
| #441 | 2026-12-04 | #429 | Pass | Pass, note | Pass | Pass, 2 rounds | Pass | Pass | Pass, S3 | n/a | n/a | Pass |
| #440 | 2026-12-04 | #427 | Pass | Pass, note | Pass | Pass, 2 rounds | Pass | Pass | Pass, S2 | n/a | n/a | Pass |
| #439 | 2026-12-04 | #431 | Pass | Pass, note | Pass | Pass, 2 rounds | Pass | Pass | Pass, CR | n/a | n/a | Pass |
| #438 | 2026-12-03 | #430 | Pass | Pass, note | Pass | Pass, 2 rounds | Pass | Pass | Pass, S3 | n/a | n/a | Pass |
| #437 | 2026-12-03 | #433 | Pass | Pass, note | Pass | Pass, 2 rounds | Pass | Pass | Pass, CR | n/a | n/a | Pass |
| #434 | 2026-12-03 | #433 | Pass | Pass, note | Pass | Pass, 2 rounds | Pass | Pass | Pass, CR | n/a | n/a | Pass |
| #426 | 2026-12-03 | #420 | Pass | Pass, note | Pass | Pass, 3 rounds | Pass | Pass | Pass, CR | n/a | n/a | Pass |
| #424 | 2026-12-03 | #423 | Pass | Pass, note | Pass | Pass, 3 rounds | Pass | Pass | Pass, CR | n/a | n/a | n/a (O5) |
| #422 | 2026-12-03 | #380 | Pass | Pass, note | Pass | Pass, 1 round | Pass, partial (O4) | Pass | n/a (O6) | n/a | n/a | n/a |
| #416 | 2026-11-24 | #415 | Pass | Pass, note | Pass | **Fail** (F1) | Pass | Pass | **Fail** (F2) | n/a | n/a | n/a |
| #414 | 2026-11-20 | #413 | Pass | Pass, note | Pass | Pass, 2 rounds | Pass | Pass | n/a (O6) | n/a | n/a | n/a |
| #412 | 2026-11-19 | #411 | Pass | Pass, note | Pass | Pass, 2 rounds | Pass | Pass | Pass, S3 | n/a | n/a | n/a |
| #409 | 2026-11-18 | #384 | Pass | Pass, note | Pass | Pass, 1 round | Pass | n/a, no controlled document | n/a, issue raised before #389 | n/a | n/a | n/a |
| #408 | 2026-11-18 | #387 | Pass | Pass, note | Pass | Pass, 3 rounds | Pass | Pass | n/a, issue raised before #389 (O6) | n/a | n/a | n/a |
| #407 | 2026-11-18 | #382 | Pass | Pass, note | Pass | **Fail** (F1) | Pass | Pass | n/a, issue raised before #389 | n/a | n/a | n/a |
| #406 | 2026-11-18 | #385 | Pass | Pass, note | Pass | **Fail** (F1) | Pass | Pass | n/a, issue raised before #389 (O6) | n/a | n/a | n/a |
| #405 | 2026-11-18 | #396 | Pass | Pass, note | Pass | **Fail** (F1) | Pass | Pass | Pass, S3 | n/a | n/a | n/a |
| #404 | 2026-11-17 | #403 | Pass | Pass, note | Pass | Pass, 1 round | Pass | Pass | **Fail** (F3) | n/a | n/a | n/a |
| #402 | 2026-11-17 | #379 | Pass | Pass, note | Pass | Pass, 2 rounds | Pass | Pass | n/a, issue raised before #389 | n/a | n/a | n/a |
| #401 | 2026-11-17 | #364 | Pass | Pass, note | Pass | Pass, 2 rounds | Pass | Pass | n/a, issue raised before #389 | n/a | n/a | n/a |
| #400 | 2026-11-17 | #370 | Pass | Pass, note | Pass | Pass, 3 rounds (O1) | Pass | Pass | n/a, issue raised before #389 | n/a | n/a | n/a |
| #399 | 2026-11-17 | #363 | Pass | Pass, note | Pass | Pass, 3 rounds | Pass | Pass | n/a, issue raised before #389 | n/a | n/a | n/a |
| #398 | 2026-11-17 | #362 | Pass | Pass, note | Pass | Pass, 3 rounds | Pass | Pass | n/a, issue raised before #389 | n/a | n/a | n/a |
| #397 | 2026-11-17 | #367 | Pass | Pass, note | Pass | Pass, 2 rounds | Pass | Pass | n/a, issue raised before #389 | n/a | n/a | n/a |
| #395 | 2026-11-17 | #369 | Pass | Pass, note | Pass | Pass, 2 rounds (O2) | Pass | Pass | n/a, issue raised before #389 | n/a | n/a | n/a |
| #394 | 2026-11-17 | #366 | Pass | Pass, note | Pass | Pass, 2 rounds | Pass | Pass | n/a, issue raised before #389 | n/a | n/a | n/a |
| #393 | 2026-11-17 | #365 | Pass | Pass, note | Pass | Pass, 2 rounds | Pass | Pass | n/a, issue raised before #389 | n/a | n/a | n/a |
| #392 | 2026-11-17 | #368 | Pass | Pass, note | Pass | Pass, 1 round (O3) | Pass | Pass | n/a, issue raised before #389 | n/a | n/a | n/a |
| #391 | 2026-11-17 | #372 | Pass | Pass, note | Pass | Pass, 2 rounds | Pass | Pass | n/a, issue raised before #389 | n/a | n/a | n/a |
| #390 | 2026-11-17 | #373 | Pass | Pass, note | Pass | Pass, 3 rounds (O1) | Pass | Pass | n/a, issue raised before #389 | n/a | n/a | n/a |
| #389 | 2026-11-17 | #375 | Pass | Pass, note | Pass | Pass, 2 rounds | Pass | Pass | n/a | n/a | n/a | n/a |
| #388 | 2026-11-17 | #376 | Pass | Pass, note | Pass | Pass, 1 round | Pass | Pass | n/a | n/a | n/a | n/a |
| #386 | 2026-11-17 | #374 | Pass | Pass, note | Pass | Pass, 2 rounds | Pass | Pass | n/a | n/a | n/a | n/a |
| #383 | 2026-11-17 | #377 | Pass | Pass, note | Pass | Pass, 2 rounds | Pass | Pass | n/a | n/a | n/a | n/a |
| #381 | 2026-11-17 | #371 | Pass | Pass, note | Pass | Pass, 4 rounds | Pass | Pass | n/a | n/a | n/a | n/a |
| #378 | 2026-11-17 | #198 | Pass | Pass, note | Pass | n/a | Pass | Pass | n/a | n/a | n/a | n/a |
| #361 | 2026-11-17 | #325 | Pass, back-merge | Pass, note | Pass | n/a | Pass | Pass | n/a | n/a | n/a | n/a |

"Rounds" counts the QA reviews with the `claude-auto-review` marker posted before the merge. "CR" is a change request; S1 to S4 is the problem's `severity:` label.

How to read the columns:

- **PQ1:** all 42 target `develop`. #361 is the back-merge of `v0.03.0000` from `main` (ETB-SUP8-001 §5.6).
- **PQ2:** every merge commit has two parents and carries the note "Merged by Claude Code on the owner's instruction". All 42 merges were Claude's, on instruction; none was the owner's own act, so Audit 1 observation 2 still has nothing to sample.
- **PQ3:** on each head commit, every check run ended in success, skipped or neutral, and each required check (ETB-SUP8-001 §5.5) has a successful run that completed before the merge. `pytest (3.14, Windows)` exists from #406 on, when it became a required check (#385); before #406 it is absent, not failed. On #361 the only runs that completed after the merge are the weekly `Constraints refresh` runs on the tagged commit, all success.
- **PQ4:** see F1 and O1 to O3. From #424 on (§6.5 as changed by #423), the last QA review of each pull request is on its merged head and carries the marker: 13 of 13. Before #424, §6.5 asked for a new review only when a change after it was substantial.
- **PQ5:** each named issue was closed after the merge, with a comment that names the pull request and its merge commit, except #380 (O4). #433 was closed after the second of its two pull requests, #437.
- **PQ6:** every controlled document changed by a merge gained a history row in that merge (41 merges, 1 to 35 documents each; #409 changes none), and `scripts/doc_versions.py check` passes on every merge commit. This closes Audit 1 observation 3: the diffs were read.
- **PQ7:** see F2, F3 and O6. Change requests raised from 2026-12-03 (#423, #431, #433, #447, #449) each have an impact analysis and the owner's approval, quoted with its date, on the issue before the first push. #420 was raised on 2026-12-02 and meets the rule anyway. Each problem raised after #389 carries `bug` and exactly one `severity:` label, set when it was raised, except #403 (F3) and #415 (F2).
- **PQ10:** from #426 on, each pull request carries exactly its issue's labels: 12 of 12.

### 5.2 Non-conformances

| # | Criterion | Pull requests | What was found | Raised as | Status |
|---|---|---|---|---|---|
| F1 | PQ4 | #405, #406, #407, #416 | Merged with no QA review on the pull request | #419 (`bug`, `severity: S2`) | Closed. QA reviews were posted afterwards, on 2026-12-03, on each merged head; their findings were raised as #427 and fixed by #440. Corrective action: #423 (PR #424), the §6.5 check that the QA review is on the head commit before the owner is told. The S2 alert that was not raised is accepted by ETB-DEV-006 (#449, PR #450) |
| F2 | PQ7 | #416 | #415 was raised as a problem with `bug` but no `severity:` label. `severity: S3` was added on 2026-12-02, after the merge on 2026-11-24 | #423, which names it ("#415 had no severity") | Closed. The label is on the issue. Corrective action: PQ10, the pull request carries its issue's labels (#423) |
| F3 | PQ7 | #404 | #403 is a problem: its body is headed "Problem" (ETB-SUP9-001 §9.1 stated something no longer true) and it carries `severity: S4`, but it has no `bug` label. It still lacks it | Not raised | **Open.** Under §6.7 step 4: either add `bug` to #403 before this record is merged, which fixes it, or raise it as an issue with `bug` and `severity: S4`. The project lead decides |

Observations, with no issue raised:

- **O1.** The last QA review of #390 and #400 is not on the merged head. That met §6.5 as it stood on 2026-11-17, which asked for a new review only for a substantial change; the head rule came with #424. #390: review at `7e9c44a`, merged head `b708ac0`. The one commit after it adds a single history row to ETB-SUP1-003 ("PQ9 is n/a for audit 1"). #400: review at `fb51a1b`, merged head `2a008aa`. The commit after it is a merge of `develop` that brought in #398 and #399, each QA-reviewed on its own pull request. Its one conflict, in ETB-RTM-001, was resolved by hand: #400's own section moved from §20 to §22, Review & Approval to §23, and its history row was changed to match. No content changed, and CI passed on `2a008aa`. Neither change is substantial, so both pass. Under today's §6.5 both would need a review on the head.
- **O2.** #395: finding U1 (Critical) was fixed in `898b8ab`, answered in a pull request comment, and confirmed fixed by round 2 on the merged head. Its review thread was left unresolved.
- **O3.** #392: finding R1 (Minor, a "wip" commit subject) was answered with the reason it was left as is. The merge was made on that answer.
- **O4.** #422 names #380, which stays open by design. #380 is the umbrella for the re-audit, and its comment after the merge records what #422 did and what is still to do: this release, its re-audit and the final ratings in ETB-PA2-001.
- **O5.** #424 carries `bug` and `severity: S2`, which its issue #423 does not. PQ10 is n/a for #424, because it is the pull request that introduced PQ10.
- **O6.** The change requests #380, #385, #387, #413 and #415 predate the cut-off of 2026-12-03 (ETB-SUP10-001 §5; the owner's decision on #380, 2026-12-03). Their `change-request` labels and impact analyses were added on 2026-12-02, after their merges. As the decision says, they are listed here and not corrected.
- **O7.** Labels: from #426 on, PQ10 holds for every pull request. Of the 30 pull requests before #426, 27 carry no labels at all; the rule did not exist yet. #378 carries `aspice`, #416 `bug` and #424 the labels of O5.

### 5.3 The Release Criteria

| # | Criterion | Result | Evidence |
|---|---|---|---|
| PQ8 | The configuration audit and recovery check are recorded before the merge into `main` | **Not yet recorded**; due before the merge | ETB-SUP8-002 on `release/v0.04.0000` at `0c93644` has only the `v0.03.0000` baseline (§4). The `Release records` check, required on `main` (#433, ruleset 28658633), fails the release pull request until the entry is there. To be checked again in the QA review of the release pull request |
| PQ9 | This audit is recorded in ETB-SUP1-003, and the entry matches what the QA reviewer posted | **Pending** | This comment is the posted result. The QA review of the release pull request compares the ETB-SUP1-003 entry with it |

### 5.4 QA Summary: `v0.04.0000`

The QA summary for the release (SUP.1.BP5). The measures are taken on `develop` at `3116450`; the release branch adds only the version bump (`0c93644`), and no CI has run on it apart from `CI image`.

| Objective (ETB-SUP1-001 §4) | Target | Result | Evidence |
|---|---|---|---|
| ETB-QA-001 The suite passes | Every change | Pass: 4 750 passed, 2 skipped | `tests.yml` run 47395407280, `pytest (3.12)` on `3116450`. Each of the 42 pull requests had the required pytest legs green before its merge (PQ3) |
| ETB-QA-002 Statement coverage | ≥ 90 % | 95.36 % (95.3 % at `v0.03.0000`) | As above |
| ETB-QA-003 Documents and code agree | Every change | Pass | `tests/test_traceability.py` in the same run. `scripts/doc_versions.py check` passes on every merge commit (PQ6) |
| ETB-QA-004 Every requirement verified | No requirement without a test | Pass for the traceability check, which fails a requirement with no covering test | Same run. Whether the system requirements are qualified on hardware is RR2's measure, from ETB-SYS5-002 and ETB-DEV-004; this audit did not check it |
| ETB-QA-005 Firmware builds | Every push | Pass | `firmware.yml` run 47325489781 on `8a0614e`, the last `develop` commit that changed `firmware/`; nothing under `firmware/` changed from there to `3116450` |
| ETB-QA-006 C conforms to the standard | Every push | Pass | `style.yml` run 47395407307 on `3116450`; the cppcheck MISRA steps exit 0. The baseline of 107 violations at `v0.03.0000` was closed by #402 (#379) |
| ETB-QA-007 Nothing unconfirmed presented as confirmed | No exceptions | Met for the 37 pull requests with a QA review before their merge, which applied C6 (#361, the back-merge, predates the QA review). Not met at merge for the four of F1: their reviews afterwards found documentation findings (#427, S2), fixed by #440 | QA reviews on each pull request; #419, #427 |
| ETB-QA-008 Suite and lint where they block a merge | Every push | Pass; pylint 0 findings, against 436 in the baseline at `v0.03.0000` | `lint.yml` run 47395406774 on `3116450`; the pylint baseline was closed by #402 (#379) |

**Process QA result.** 42 pull requests were checked against PQ1 to PQ10. There were three non-conformances: F1 and F2 are closed, and F3 is open and needs the project lead's decision. PQ8 is not yet recorded and PQ9 is pending; both are checked again in the QA review of the release pull request.

**Open non-conformances carried forward from Audit 1 (§4.3).** #362 to #379 are closed: merged in #383 to #402. #380, the re-audit, is open; it continues through this release.

> **Note, added when the entry was filed (#410, 2026-12-07).** F3 of §5.2 is
> closed. On the owner's instruction of 2026-12-07, the PR Review session added
> the `bug` label to #403, whose labels now read `bug`, `documentation`,
> `aspice` and `severity: S4`. Under ETB-SUP1-001 §6.7 step 4, a failure fixed
> before the record merges needs no issue. ETB-SUP9-001 §9.1 counts #403 in the
> `v0.04.0000` trend analysis. The text of §5 to §5.4 above is as the PR Review
> session posted it on #410.


---

## 6. Review & Approval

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
