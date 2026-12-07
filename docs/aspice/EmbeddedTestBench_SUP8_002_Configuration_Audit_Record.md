<img src="../../assets/brand/svg/logos/embeddedtestbench-logo-compact.svg" alt="Embedded Test Bench" width="240">

# Configuration Audit and Recovery Check Record

*Automotive SPICE® PAM v4.0 | SUP.8 — Configuration Management*

---

## 1. Document Identification & Control

| Field | Value | Field | Value |
|---|---|---|---|
| **Document ID** | ETB-SUP8-002 | **Version** | [latest, §2](#2-revision-history) |
| **Project** | Embedded Test Bench | **Date** | [latest, §2](#2-revision-history) |
| **Status** | [by location, ETB-SUP1-001 §6.3](EmbeddedTestBench_SUP1_Quality_Assurance_Plan.md#63-document-status) | **Classification** | Internal |
| **Author** | Claude | **Reviewer** | Dermot Murphy |
| **Approver** | Dermot Murphy | **Related Process** | SUP.8 |

> Reviewer and Approver are the same person; see ETB-DEV-002.

---

## 2. Revision History

| Version | Date | Author | Description of Change |
|---|---|---|---|
| 0.1 | 2026-11-17 | Claude | #374: initial. Configuration audit CA1 to CA7 of `v0.03.0000` (ETB-SUP8-001 §7.1) and the first recovery check (ETB-SUP8-001 §10). |
| 0.2 | 2026-11-17 | Claude | #374, review round 1 (PR #386): §4.2 - the gap in what a clone holds is carried by #387 and ETB-RISK-016; R2 is a completeness check, not a backup check. |
| 0.3 | 2026-11-18 | Claude | #387: §4.2 - from the next release, the recovery check records the export of the GitHub-only records: where it is kept, its counts and its manifest hash. |
| 0.4 | 2026-11-18 | Claude | #387: §4.2 - the export's directory is `U:\GitHub\EmbeddedTestBench_Export\v<version>`. |
| 0.5 | 2026-12-03 | Claude | #433, review round 1 (PR #434): §3.1 - the headings of a baseline entry, which `scripts/release_records.py` looks for (ETB-SUP8-001 §5.6, RR7 to RR10): the audit on the tag and the export, made after the tag, have headings of their own. §4.2 - the export's record is in that heading, not a row of the recovery check. |
| 0.6 | 2026-12-07 | Claude | #410: §5 - baseline `v0.04.0000`: RR7, configuration audit CA2 to CA7 on the release branch head `df6d184`, CA7 read back from the live rulesets, no drift; RR8, recovery check. Review & Approval renumbered §6. |
| 0.7 | 2026-12-07 | Claude | #410, review round 1 (PR #453): F1, F8 - §5.1 CA6 performed on `2983e0a`, the head of #453, from its check runs: all 8 checks required on `main` passed, with run and job IDs; §5 says which commit each check was made on, and that only CA1 waits for the tag (RR9). `do_not_enforce_on_create` was found against ETB-SUP8-001 0.38 and is recorded by 0.39 on this branch, the version §3.2 cites. |
| 0.8 | 2026-12-07 | Claude | #410, review round 1 (PR #453): F2/F7 - §5 and §5.1, CA5 performed again, against ETB-SVD-001 §5.2 and §5.4, on the release head after the change that commits the manifests of the three released firmware images under `docs/aspice/firmware_images/v0.04.0000/`: Pass, with the two simulated manifests of `benches/simulated/`. It records that F2 found no manifest for the §5.2 images at `df6d184`, where CA5 had been recorded as Pass, where each manifest came from, and that the `built` time of the PICO2 and S2-LP manifests is not verified against the images; on the owner's decision of 2026-12-07 |

---

## 3. Purpose & Scope

### 3.1 Purpose

This record holds one entry per release baseline. Each entry has the
configuration audit of ETB-SUP8-001 §7.1 and the recovery check of
ETB-SUP8-001 §10, with the commands that were run and what they returned, so
that someone else can repeat them. Entries are appended, oldest first, and are
not edited afterwards.

From `v0.04.0000`, a baseline entry has these headings, numbered within it
(ETB-SUP8-001 §5.6). `scripts/release_records.py` looks for them on the release
pull request: RR7 and RR8 for the release itself, RR9 and RR10 for the
release before it.

| Heading | Record | Made |
|---|---|---|
| ``Baseline `v<version>` `` | The entry | On the release or hotfix branch |
| `Configuration Audit` | RR7: CA2 to CA7 on the branch head | On the release or hotfix branch |
| `Recovery Check` | RR8 | On the release or hotfix branch |
| `Configuration Audit on the Tag` | RR9: CA1 to CA7 on the tag | After the tag, through a pull request into `develop` |
| `Export of the GitHub-only Records` | RR10: the export's directory, the counts from `manifest.json`, its SHA-256, and the `sha256sum -c` result | After the tag, through a pull request into `develop` |

The two headings made after the tag are added to an entry already merged. That
is the one addition allowed to an entry after it is merged.

### 3.2 Referenced Documents

| Document ID | Title | Version |
|---|---|---|
| ETB-SUP8-001 | Embedded Test Bench Configuration Management Plan | 0.39 |
| ETB-SVD-001 | Embedded Test Bench Software Version Description | 0.14 |
| ETB-SUP1-002 | Internal Audit Report, `v0.03.0000` | 0.3 |

### 3.3 Scope

Release baselines, which are the tags `v<version>` on `main`, from `v0.03.0000` on.
Earlier tags are covered by the recovery check (§4.2, R2) but were not audited
against their SVDs.

---

## 4. Baseline `v0.03.0000`

Performed 2026-11-17 by Claude, during #374. The audit ran after the release,
not on the release branch as ETB-SUP8-001 §7.1 now requires; this first
audit is late because §7.1 did not exist at the release (ETB-SUP1-002,
AUD-v0.03-076).

### 4.1 Configuration Audit

| # | Check | Result | Evidence |
|---|---|---|---|
| CA1 | Tag annotated, on the release merge commit | Pass | `git cat-file -t v0.03.0000` is `tag`; `v0.03.0000^{commit}` is `4b71a519179105657c50b69be9f7e29dd3764192`, "Release v0.03.0000 (#325) (#360)", the merge commit of PR #360 into `main` |
| CA2 | Package version is the tag's | Pass | `pyproject.toml` `version = "0.03.0000"`; `benchtools/__init__.py` `__version__ = "0.03.0000"` |
| CA3 | ETB-SVD-001 §5.3 lists every controlled document at its version, and no other | Pass | 35 controlled documents at the tag, 35 rows in §5.3, no version mismatch, no document missing |
| CA4 | `scripts/doc_versions.py check` passes at the tag | Pass | Exit 0 on a working tree restored at the tag (§4.2, R4) |
| CA5 | Firmware manifests present | Pass | `firmware_manifest.json` under `benches/simulated/dongle/`, `benches/simulated/sensor/`, `specs/qualification/firmware/v10.01.2000/`, `.../v11.00.0000-96/` and `.../wrong_version/` |
| CA6 | Required checks passed on the release pull request | Pass | PR #360, merged 2026-11-17T09:36:13Z into `main`: 19 check runs, all `SUCCESS` |
| CA7 | Repository settings as ETB-SUP8-001 §5.5 | Pass | Ruleset 24468152 "Protect main and develop", active, on `refs/heads/main` and `refs/heads/develop`: deletion, non-fast-forward, pull request with 0 approvals, required checks `pytest (3.8)`, `pytest (3.9)`, `pytest (3.12)`, `pylint`, `Embedded C standard`, `Simulated bench`. Ruleset 24492273 "Protect release tags", active, on `refs/tags/v*`: deletion and update. Merge commits on, squash and rebase off, head branches deleted on merge |

Inconsistency found and fixed with this audit (#374): `scripts/doc_versions.py`
held ETB-SVD-001 in `HELD_BACK` although ETB-SVD-001 0.10 already uses the
links. The set is now empty.

### 4.2 Recovery Check

Started 2026-11-17T15:24:52Z, on the bench PC, in an empty directory.

| # | Check | Result | Evidence |
|---|---|---|---|
| R1 | A fresh mirror clones and is complete | Pass | `git clone --mirror https://github.com/dermot-murphy/EmbeddedTestBench.git`; `git fsck --full` exit 0; pack 15.31 MiB |
| R2 | Every release tag's tree is the same as in the working clone | Pass | `v0.01.0000`, `v0.01.0001`, `v0.02.0000`, `v0.02.0001`, `v0.02.0002`, `v0.03.0000`: `<tag>^{tree}` identical in both |
| R3 | `develop` and `main` at the commits GitHub shows | Pass | `develop` `1c514d5195389f5a142e4cda340cc8731234dfcd`, `main` `4b71a519179105657c50b69be9f7e29dd3764192`, in the mirror and in `origin/` |
| R4 | A working tree restored from the mirror is usable | Pass | `git clone` from the mirror, `git checkout v0.03.0000`, `python scripts/doc_versions.py check` exit 0, `git status` clean |
| R5 | Generated outputs can be fetched | Pass | Wiki: 54 files, last commit `32f8ea6` 2026-11-17T09:36:28Z "Regenerate the wiki from main at 4b71a51". `refs/heads/gh-pages` at `5916ac7f5ffbcea0b60bec690e506d6516d48a1c` |

Not covered: the issue tracker, pull request records and CI logs are held by
GitHub only and are not in a git clone. Their loss would remove the review and
approval records (ETB-SUP8-001 §5.7), and the QA reviews (ETB-SUP1-001 §6.5). This is recorded as a gap, not fixed here. It is carried by #387 (export the GitHub-only records at each release) and by ETB-RISK-016 (#372).

R2 compares two clones of the same remote, so it shows that a clone is complete, not that a copy exists off GitHub. The export in #387 is what makes this a backup check.

From the next release, the recovery check includes the export of the GitHub-only records (ETB-SUP8-001 §10, `scripts/export_github_records.py`, #387). Its record is the baseline's `Export of the GitHub-only Records` heading (§3.1): the export's directory, `U:\GitHub\EmbeddedTestBench_Export\v<version>` on the bench PC, the record counts from its manifest, and the SHA-256 of `manifest.json`. `v0.03.0000` has no export; the script did not exist when it was released.

---

## 5. Baseline `v0.04.0000`

Performed 2026-12-07 by Claude, during #410, on the bench PC, on the release
branch `release/v0.04.0000` before its pull request into `main` (ETB-SUP8-001
§5.6, RR7 and RR8).

Three commits were audited:

- CA2 to CA4 and CA7 on `df6d18410a1334f1be419a7a49ff73ba8435ad27`
  (`df6d184`, "#410: number the revision rows for v0.04.0000"), the local
  branch head when the audit ran. It was not yet pushed:
  `origin/release/v0.04.0000` was at `0c93644`, an ancestor 8 commits behind
  it.
- CA6 on `2983e0aeb00364798890c31c1fac116f57b6ace7` (`2983e0a`), the head of
  the release pull request #453. Its parent is `df6d184`; it is the commit
  that adds this entry and ETB-SUP8-001 0.39.
- CA5 on the release head after this change, the commit that adds the
  release's firmware manifests under `docs/aspice/firmware_images/v0.04.0000/`.
  CA5 was first recorded as Pass on `df6d184`, where it was not met for the
  images of ETB-SVD-001 §5.2 (finding F2 of review round 1 of #453), and was
  performed again.

Only CA1 waits for the tag, and is done in RR9. Anything committed after the
commit each check names is not covered by that check; the audit on the tag
(RR9) covers it.

### 5.1 Configuration Audit

CA2 to CA7 of ETB-SUP8-001 §7.1: CA2 to CA4 and CA7 on `df6d184`, CA6 on
`2983e0a`, the head of pull request #453, and CA5 on the release head after
the change that commits the firmware manifests (see the note below the table). CA1 needs the tag and is done in
RR9, after the tag exists, under `Configuration Audit on the Tag`.

| # | Check | Result | Evidence |
|---|---|---|---|
| CA1 | Tag annotated, on the release merge commit | Not done here | The tag `v0.04.0000` does not exist yet (`git tag -l 'v*'` ends at `v0.03.0000`). Done in RR9 |
| CA2 | Package version is the release's | Pass | `pyproject.toml` line 7 `version = "0.04.0000"`; `benchtools/__init__.py` line 26 `__version__ = "0.04.0000"` |
| CA3 | ETB-SVD-001 §5.3 lists every controlled document at its version, and no other | Pass | `python scripts/doc_versions.py list`: 44 controlled documents. ETB-SVD-001 §5.3: 44 rows. A script comparing the two found no document missing from §5.3, no extra row, and no version mismatch. `python -m pytest tests/test_traceability.py`: 51 passed |
| CA4 | `scripts/doc_versions.py check` passes | Pass | `python scripts/doc_versions.py check` exit 0, no output. No `next` row in any controlled document at `df6d184`; the one this entry adds is numbered afterwards |
| CA5 | Firmware manifests present | Pass, on the release head after this change. Not met at `df6d184` | Every firmware image that ETB-SVD-001 §5.2 and §5.4 names has its `firmware_manifest.json` in the tree. §5.2, the three released images: `docs/aspice/firmware_images/v0.04.0000/nordic_dongle/` (1.9.1, protocol 1.8), `.../pico2_test_board/` (V1.00.0002) and `.../s2lp_kit/` (V1.00.0001), each at the version §5.2 gives. §5.4, the two simulated images: `benches/simulated/dongle/` (1.9.1, protocol 1.8) and `benches/simulated/sensor/` (1.4.2), at the versions §5.4 gives. Each of the five loads with `benchtools.core.firmware.FirmwareBuild.from_manifest`. The manifests under `specs/qualification/firmware/` (`v10.01.2000/`, `v11.00.0000-96/`, `wrong_version/`) are for the Kepler sensor firmware, which is not part of the baseline (ETB-SVD-001 §5.2) |
| CA6 | Required checks passed on the release pull request | Pass | On `2983e0a`, the head of #453 (`release/v0.04.0000` into `main`), read 2026-12-07 at 20:22Z. All 8 checks required on `main` (`gh api .../rules/branches/main`) passed. See the table below. No check run failed, and none is pending |
| CA7 | Repository settings as ETB-SUP8-001 §5.5 | Pass | See the read-back below. No drift |

**CA5 and finding F2 (review round 1 of #453).** At `df6d184`, CA5 was
recorded as Pass from `git ls-files '*firmware_manifest.json'`, which found the
two simulated manifests of ETB-SVD-001 §5.4 and the three Kepler qualification
manifests. None of the three images that ETB-SVD-001 §5.2 names had a manifest
in the tree: only the dongle build writes one, and only into a CI artefact. The
entry for `v0.03.0000` (§4.1) used the same reading. On 2026-12-07 the owner
decided to commit the manifests of the release's images now. They are taken
from `firmware.yml` run 47325489781 on `8a0614e`, the last firmware run on
`develop`. Nothing under `firmware/` or in `.github/workflows/firmware.yml`
changed between `8a0614e` and the release head (`git log 8a0614e..HEAD --
firmware .github/workflows/firmware.yml`: no commits).

- Nordic dongle: the manifest the build wrote, from the artefact
  `nordic-dongle-firmware-<commit>` (`<commit>` is the full SHA of `8a0614e`),
  with `source_commit`, `ci_run` and `ci_artifact` added. Its `sha256` is that
  of `nordic_dongle_pca10059.hex` as downloaded.
- PICO2 Test Board and S2-LP kit: their builds write no manifest, so these two
  were written afterwards from the artefacts `pico2-test-board-firmware-<commit>`
  and `s2lp-kit-firmware-<commit>` of the same run. The version is that of
  each `firmware/*/include/firmware_version.h` (V1.00.0002 and V1.00.0001), and
  the string is present in `pico2_test_board.uf2` and in `s2lp_kit.bin` of
  the same artefacts. The `sha256` is that of
  `pico2_test_board.uf2` and `s2lp_kit.hex` as downloaded. `built` is
  `2026-12-04T11:28:03Z`, the commit time of `8a0614e`, which is the time the
  dongle build records. Whether the PICO2 and S2-LP images embed that time is
  **not verified**.

The images themselves are not committed. Their artefacts expire on
2027-03-04 (GitHub API, read 2026-12-07). These manifests are not beside
their images, as ETB-SUP8-001 §6.1 says a manifest is, and the PICO2 and S2-LP
builds write none. #454 (change request, raised 2026-12-07) makes those builds
write one and settles where a release keeps its manifests.

CA7 read-back, 2026-12-07, with `gh api repos/dermot-murphy/EmbeddedTestBench/rulesets`
and `.../rulesets/<id>`, compared item by item with ETB-SUP8-001 §5.5 at
`df6d184` (version 0.38):

| Item | Read back | §5.5 | Match |
|---|---|---|---|
| Rulesets present | 3: 24468152, 24492273, 28658633, all `active` | The same three | Yes |
| 24468152 "Protect main and develop": target, bypass | `branch`; include `refs/heads/main`, `refs/heads/develop`, no exclude; `bypass_actors` `[]`; `updated_at` 2026-11-18T11:54:26Z | Two patterns, no bypass actors; last updated 2026-11-18T11:54:26Z | Yes |
| 24468152: deletion, force push | Rules `deletion` and `non_fast_forward` | Both blocked | Yes |
| 24468152: required status checks | `pytest (3.8)`, `pytest (3.9)`, `pytest (3.12)`, `pytest (3.14, Windows)`, `pylint`, `Embedded C standard`, `Simulated bench`; `strict_required_status_checks_policy` false; `do_not_enforce_on_create` true | The same 7; branch need not be up to date | Yes. `do_not_enforce_on_create` was not named in §5.5 of ETB-SUP8-001 0.38; 0.39 names it (see below) |
| 24468152: pull request | `required_approving_review_count` 0; `allowed_merge_methods` `["merge"]`; `dismiss_stale_reviews_on_push`, `require_code_owner_review`, `require_last_push_approval`, `required_review_thread_resolution` false; `required_reviewers` `[]`; `require_extra_approval_for_unattributed_changes` true | The same | Yes |
| 24468152: linear history | No `required_linear_history` rule | Not required | Yes |
| 28658633 "Release records on main" | `branch`; include `refs/heads/main` only; no bypass actors; required check `Release records`; strict false; `do_not_enforce_on_create` true; `updated_at` 2026-12-03T13:10:18Z | The same; created 2026-12-03 | Yes. `do_not_enforce_on_create` was not named in §5.5 of ETB-SUP8-001 0.38; 0.39 names it (see below) |
| 24492273 "Protect release tags" | `tag`; include `refs/tags/v*`; no bypass actors; rules `deletion` and `update` | Deletion and update blocked | Yes |
| Effective rules, `gh api .../rules/branches/main` | 8 required checks: the 7 from 24468152 and `Release records` from 28658633; deletion, non-fast-forward, pull request | 8 checks on `main` | Yes |
| Effective rules, `gh api .../rules/branches/develop` | 7 required checks from 24468152; deletion, non-fast-forward, pull request | 7 checks on `develop` | Yes |
| Classic branch protection, `.../branches/<b>/protection` | `main` and `develop`: 404 "Branch not protected" | Not used; the rulesets protect | Yes |
| Merge methods, `gh api repos/dermot-murphy/EmbeddedTestBench` | `allow_merge_commit` true, `allow_squash_merge` false, `allow_rebase_merge` false | On / off / off | Yes |
| Automatic head-branch deletion | `delete_branch_on_merge` true | On | Yes |
| Auto-merge | `allow_auto_merge` false | Off | Yes |
| Security | `secret_scanning` and `secret_scanning_push_protection` enabled; `dependabot_security_updates` enabled; `.../vulnerability-alerts` HTTP 204; `.../automated-security-fixes` enabled | On | Yes |
| Actions | `allowed_actions` `selected`: GitHub-owned, `carlosperate/arm-none-eabi-gcc-action@*`, `dermot-murphy/*`; `default_workflow_permissions` `read`; `can_approve_pull_request_reviews` false | The same | Yes |
| Repository | Description and 8 topics set; `has_discussions` false; `has_wiki` true; homepage `https://dermot-murphy.github.io/EmbeddedTestBench/` | The same | Yes |
| Pages | Source `gh-pages`, path `/`, `build_type` `legacy`, `https_enforced` true | The same | Yes |
| Secrets | `WIKI_TOKEN` only | `WIKI_TOKEN` | Yes |

CA6 read-back, 2026-12-07 at 20:22Z, on `2983e0a`, with
`gh pr view 453 --json statusCheckRollup`, `gh pr checks 453` (exit 0, every
check `pass`), `gh api repos/dermot-murphy/EmbeddedTestBench/commits/2983e0aeb00364798890c31c1fac116f57b6ace7/check-runs --paginate`
and `gh api .../actions/runs?head_sha=2983e0a...`. The commit has 22 check
runs, all `completed` and `success`, from 11 workflow runs: 7 for the
`pull_request` event and 4 for the `push` event. It has no commit statuses
(`.../commits/2983e0a.../status`: `total_count` 0). The 8 required checks:

| Required check | Ruleset | `pull_request` run, job | `push` run, job | Result |
|---|---|---|---|---|
| `pytest (3.8)` | 24468152 | 47907940306, 146937365573 | 47907871457, 146937124543 | success, both |
| `pytest (3.9)` | 24468152 | 47907940306, 146937365335 | 47907871457, 146937124502 | success, both |
| `pytest (3.12)` | 24468152 | 47907940306, 146937365412 | 47907871457, 146937124390 | success, both |
| `pytest (3.14, Windows)` | 24468152 | 47907940306, 146937364876 | 47907871457, 146937123847 | success, both |
| `pylint` | 24468152 | 47907940382, 146937364979 | 47907871423, 146937123183 | success, both |
| `Embedded C standard` | 24468152 | 47907940290, 146937366308 | 47907871458, 146937122624 | success, both |
| `Simulated bench` | 24468152 | 47907940353, 146937364373 | 47907871637, 146937122649 | success, both |
| `Release records` | 28658633 | 47907940315, 146937364609 | Not run on `push` | success |

The other 7 check runs, not required, also succeeded, all in `pull_request`
runs: `CI image` (run 47907940345) and, in the `firmware` run 47907940489,
`Unit tests (Unity + CTest)`, `PICO2 Test Board unit tests (Unity + CTest,
ASan/UBSan)`, `S2-LP kit firmware unit tests (Unity + CTest)`,
`Build firmware`, `Build PICO2 Test Board firmware (UF2)` and
`Build S2-LP kit firmware`.

`do_not_enforce_on_create` is true on both status-check rules. The CA7
read-back found it against ETB-SUP8-001 0.38, the version at `df6d184`, whose
§5.5 did not record it. It was an unrecorded parameter, not a change to a
recorded one. ETB-SUP8-001 0.39, added on this branch by `2983e0a`, records it
in §5.5 for both rules, so the finding is closed. What the parameter does has
not been verified in this audit.

Also run on `df6d184`: `python -m pytest tests/test_traceability.py
tests/test_release_records.py`, 100 passed.

### 5.2 Recovery Check

ETB-SUP8-001 §10, performed 2026-12-07 from 20:05:09Z to 20:05:38Z (29 s, to
the deletion of the clone), on the bench PC, in a new empty directory under
the session's temporary directory, outside the repository. The directory and
everything cloned into it were deleted at the end (`rm -rf`; `ls` then reported
it absent).

| # | Check | Result | Evidence |
|---|---|---|---|
| R1 | A fresh mirror clones and is complete | Pass | `git clone --mirror https://github.com/dermot-murphy/EmbeddedTestBench.git` (2.4 s); `git fsck --full` exit 0 (1.6 s); `git count-objects -vH`: 9906 objects in 1 pack, 15.81 MiB |
| R2 | Every release tag's tree is the same as in the working clone | Pass | `<tag>^{tree}` identical in the mirror and in `U:\GitHub\EmbeddedTestBench` for `v0.01.0000`, `v0.01.0001`, `v0.02.0000`, `v0.02.0001`, `v0.02.0002` and `v0.03.0000` (`0454499e8187b779189e5dd6c26e50c00e0aac3c`) |
| R3 | `develop` and `main` at the commits GitHub shows | Pass | `develop` `3116450466f7acd715ab1fe849ec0b2bcd630abb` and `main` `4b71a519179105657c50b69be9f7e29dd3764192`, the same in the mirror, in `origin/` and from `gh api .../branches/<b>`. `release/v0.04.0000` likewise at `0c9364453c0843576cdef9535cc04c06135bda5a`; the audited `df6d184` was not yet pushed, so it is not in the mirror |
| R4 | A working tree restored from the mirror at the latest tag is usable | Pass | `git clone` from the mirror, `git checkout v0.03.0000` (HEAD `4b71a51`), `python scripts/doc_versions.py check` exit 0, `git status --porcelain` empty. `v0.03.0000` is the latest tag; `v0.04.0000` does not exist yet |
| R5 | Generated outputs can be fetched | Pass | Wiki: `git clone https://github.com/dermot-murphy/EmbeddedTestBench.wiki.git`, 54 files, last commit `32f8ea6` 2026-11-17T09:36:28Z "Regenerate the wiki from main at 4b71a51". `refs/heads/gh-pages` in the mirror and by `git ls-remote` at `5916ac7f5ffbcea0b60bec690e506d6516d48a1c`, "Regenerate the home page from main at 4b71a51" |

The wiki and `gh-pages` were last generated from `main` at the `v0.03.0000`
merge, as expected: they are published from `main` (ETB-SUP8-001 §5.8), and
`main` has not changed since.

The GitHub-only records are not in a clone. Their export for this baseline,
RR10, needs the tag, and is recorded under `Export of the GitHub-only Records`
after it (§3.1).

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
