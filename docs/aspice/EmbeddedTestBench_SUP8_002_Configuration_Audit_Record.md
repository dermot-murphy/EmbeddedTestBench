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
| 0.9 | 2026-12-07 | Claude | #410: §5.3 - RR9, configuration audit CA1 to CA7 on the tag `v0.04.0000` (`31d24bb`): all Pass; CA6 from the required checks of #453 at `29a6659` and the push CI on `31d24bb` and the tag; CA7 read back again, no drift; the back-merge #455, the surviving `main` and `develop`, and the GitHub release. §5.4 - RR10, the first export of the GitHub-only records: directory, counts, `manifest.json` SHA-256, `sha256sum -c` passed. |
| 0.10 | 2026-12-14 | Claude | #488: §6 - baseline `v0.05.0000`: RR7, configuration audit CA2 to CA4 and CA7 on the release branch head `44f020c`, CA7 read back from the live rulesets, no drift; CA5 and CA6 on the pushed branch; RR8, the recovery check. Review & Approval is now §7. |
| 0.11 | 2026-12-14 | Claude | #488: §6.1 - CA5 performed on the commit that adds the release images from `firmware` run 49302290385 on `f040037`: each image's SHA-256 equals its manifest's; the images are stored `-text`. |
| 0.12 | 2026-12-14 | Claude | #488: §6.1 - CA6 performed on `929cc2f`, the head of #492: all 22 check runs success, the 8 required on `main` named with their run ids. |
| next | 2026-12-14 | Claude | #488: §6.3 - RR9, configuration audit CA1 to CA7 on the tag `v0.05.0000` (`45746b7`): all Pass; CA6 from the push CI on the merge commit and the tag; the back-merge #493 and the GitHub release. §6.4 - RR10, the export of the GitHub-only records to `U:\GitHub\EmbeddedTestBench_Export\v0.05.0000`, `sha256sum -c` all OK; the export of record was made after the back-merge, and a first run, made before the release was published, is kept aside. |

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
| ETB-SUP8-001 | Embedded Test Bench Configuration Management Plan | 0.45 |
| ETB-SVD-001 | Embedded Test Bench Software Version Description | 0.17 |
| ETB-SUP1-002 | Internal Audit Report, `v0.03.0000` | 0.6 |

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

### 5.3 Configuration Audit on the Tag

RR9 (ETB-SUP8-001 §5.6): CA1 to CA7 of ETB-SUP8-001 §7.1 on the tag
`v0.04.0000`, performed 2026-12-07 by Claude, during #410, on the bench PC,
after the back-merge (merged 21:39:05Z) and before 21:43Z. The file checks CA2 to CA5 ran in
a temporary worktree of the tag (`git worktree add --detach <dir> v0.04.0000`,
HEAD `31d24bb`) in a directory under the session's temporary directory,
outside the repository. The worktree was removed afterwards
(`git worktree remove`, then `git worktree prune`; `git worktree list` no
longer names it).

The tag's tree is the head of the release pull request #453, `29a6659`, merged
into `main`; it includes the two review-round commits made after `2983e0a`
(`f815dd1`, `29a6659`), which RR7's checks on `df6d184` and `2983e0a` did not
cover.

| # | Check | Result | Evidence |
|---|---|---|---|
| CA1 | Tag annotated, on the release merge commit | Pass | `git cat-file -t v0.04.0000` is `tag`; the tag object is `274991c32f897f975954f72df256650206ab4e5b`, tagger Dermot Murphy, 2026-12-07T21:28:11Z. `v0.04.0000^{commit}` is `31d24bbe05c2cd804ff67aab97083d701a5c7842`, "Release v0.04.0000 (#410) (#453)", parents `4b71a51` (`main` at `v0.03.0000`) and `29a6659` (the head of #453). `gh pr view 453`: merged 2026-12-07T21:28:01Z into `main` from `release/v0.04.0000`, merge commit `31d24bb`; the commit body is "Merged by Claude Code on the owner's instruction (2026-12-07)." `git ls-remote origin` gives the same tag object and commit, and `refs/heads/main` at `31d24bb`. Ruleset 24492273 "Protect release tags", read back: `tag`, `active`, include `refs/tags/v*`, no exclude, no bypass actors, rules `deletion` and `update`, `updated_at` 2026-10-05T10:16:29+01:00 |
| CA2 | Package version is the tag's | Pass | `pyproject.toml` line 7 `version = "0.04.0000"`; `benchtools/__init__.py` line 26 `__version__ = "0.04.0000"` |
| CA3 | ETB-SVD-001 §5.3 lists every controlled document at its version, and no other | Pass | `python scripts/doc_versions.py list`: 44 controlled documents. ETB-SVD-001 §5.3 at the tag: 44 rows. A script comparing the two found no document missing from §5.3, no extra row, and no version mismatch |
| CA4 | `scripts/doc_versions.py check` passes at the tag | Pass | Exit 0, no output. No `next` row in any document under `docs/` at the tag. Also at the tag: `python -m pytest tests/test_traceability.py tests/test_release_records.py`, 100 passed; `python scripts/release_records.py check --branch release/v0.04.0000`, exit 0, "Release records present for release v0.04.0000."; `git status --porcelain` empty |
| CA5 | Firmware manifests present | Pass | `find` at the tag: the five manifests recorded for RR7 (§5.1), each at the version ETB-SVD-001 §5.2 or §5.4 gives. `docs/aspice/firmware_images/v0.04.0000/nordic_dongle/` 1.9.1, protocol 1.8; `.../pico2_test_board/` V1.00.0002; `.../s2lp_kit/` V1.00.0001; each with `source_commit` `8a0614e14e328038d07b95cc7c389add22de48c6` and the `sha256` §5.2 gives. `benches/simulated/dongle/` 1.9.1, protocol 1.8; `benches/simulated/sensor/` 1.4.2. Each of the five loads with `benchtools.core.firmware.FirmwareBuild.from_manifest`. The three Kepler manifests under `specs/qualification/firmware/` are present and are not part of the baseline. The images themselves are not in the repository (§5.1) |
| CA6 | Required checks passed on the release pull request, and push CI on the merge commit and the tag | Pass | See the tables below. No check run failed, and none is pending |
| CA7 | Repository settings as ETB-SUP8-001 §5.5 | Pass | Read back again 2026-12-07, after the back-merge: every item of the RR7 read-back (§5.1) is unchanged. See below. No drift |

**CA6, the release pull request.** `gh pr view 453 --json statusCheckRollup`:
22 contexts, all `SUCCESS`; `gh pr checks 453` exit 0. Its last head,
`29a6659`, has 22 check runs, all `completed` and `success`, from 11 workflow
runs, 7 for `pull_request` and 4 for `push`
(`gh api .../commits/29a6659.../check-runs`, `gh run list --commit 29a6659...`).
The 8 checks required on `main`:

| Required check | `pull_request` run, job | `push` run, job | Result |
|---|---|---|---|
| `pytest (3.8)` | 47921705241, 146986171703 | 47921695074, 146986139533 | success, both |
| `pytest (3.9)` | 47921705241, 146986171401 | 47921695074, 146986139550 | success, both |
| `pytest (3.12)` | 47921705241, 146986171851 | 47921695074, 146986139388 | success, both |
| `pytest (3.14, Windows)` | 47921705241, 146986172003 | 47921695074, 146986138813 | success, both |
| `pylint` | 47921705168, 146986171303 | 47921695243, 146986138520 | success, both |
| `Embedded C standard` | 47921705171, 146986169793 | 47921695060, 146986137283 | success, both |
| `Simulated bench` | 47921705080, 146986169829 | 47921695094, 146986138485 | success, both |
| `Release records` | 47921705220, 146986170908 | Not run on `push` | success |

The other 7 check runs, in the `pull_request` runs 47921705189 (`ci-image`) and
47921705165 (`firmware`), also succeeded.

**CA6, push CI on the merge commit and the tag.**
`gh run list --commit 31d24bbe05c2cd804ff67aab97083d701a5c7842`: 21 workflow
runs, all `completed` and `success`:

- 9 for the `push` of `main`: `tests` 47923238831, `lint` 47923239121,
  `style` 47923239118, `bench` 47923239070, `ci-image` 47923238872,
  `firmware` 47923238943, `constraints-refresh` 47923239162, `wiki`
  47923238977 and `pages` 47923238909;
- 7 for the `push` of the tag `v0.04.0000`: `tests` 47923253847, `lint`
  47923253949, `style` 47923253689, `bench` 47923253801, `ci-image`
  47923253888, `firmware` 47923254048 and `constraints-refresh` 47923254034;
- 5 for the `pull_request` event with head branch `main` (`tests`
  47923377423, `lint` 47923377429, `style` 47923377503, `bench` 47923377475,
  `ci-image` 47923377426), started 2026-12-07T21:28:57Z, 4 s after the
  back-merge pull request #455 was opened with head `31d24bb`. The API gives
  these runs no pull request number.

`gh api .../commits/31d24bb.../check-runs`: 41 check runs, all `completed`
and `success`: 40 from the runs above, and one, `.github/dependabot.yml`, from
Dependabot, with no workflow run. The commit has no commit statuses
(`.../status`: `total_count` 0; the combined `state` is `pending`, which is
what GitHub reports when there are none). The 7 checks of
"Protect main and develop" ran and succeeded in each of the three groups:

| Required check | `push` of `main`: run, job | `push` of the tag: run, job | `pull_request` (#455): run, job |
|---|---|---|---|
| `pytest (3.8)` | 47923238831, 146991641999 | 47923253847, 146991692797 | 47923377423, 146992143844 |
| `pytest (3.9)` | 47923238831, 146991642133 | 47923253847, 146991692826 | 47923377423, 146992144307 |
| `pytest (3.12)` | 47923238831, 146991642189 | 47923253847, 146991692282 | 47923377423, 146992144297 |
| `pytest (3.14, Windows)` | 47923238831, 146991642114 | 47923253847, 146991692879 | 47923377423, 146992144470 |
| `pylint` | 47923239121, 146991640865 | 47923253949, 146991692487 | 47923377429, 146992143867 |
| `Embedded C standard` | 47923239118, 146991640410 | 47923253689, 146991690740 | 47923377503, 146992143370 |
| `Simulated bench` | 47923239070, 146991640104 | 47923253801, 146991691516 | 47923377475, 146992143639 |

`Release records` runs only for pull requests into `main`, so it has no run
on `31d24bb`. `Publish wiki` (run 47923238977) and `Publish home page` (run
47923238909) succeeded, so the wiki and `gh-pages` were regenerated from
`main` at `31d24bb`; their content was not inspected in this audit.

**CA7 read-back**, 2026-12-07, with the same calls as for RR7 (§5.1), compared
with ETB-SUP8-001 §5.5 at the tag (version 0.39):

| Item | Read back | Match |
|---|---|---|
| Rulesets present | 3: 24468152 "Protect main and develop", 24492273 "Protect release tags", 28658633 "Release records on main", all `active` | Yes |
| 24468152 | `branch`; include `refs/heads/main`, `refs/heads/develop`, no exclude; no bypass actors; `updated_at` 2026-11-18T11:54:26Z; rules `deletion`, `non_fast_forward`, `required_status_checks` (the 7 checks, strict false, `do_not_enforce_on_create` true) and `pull_request` (0 approvals, `allowed_merge_methods` `["merge"]`, the other parameters as in §5.1) | Yes |
| 28658633 | `branch`; include `refs/heads/main` only; no bypass actors; required check `Release records`; strict false; `do_not_enforce_on_create` true; `updated_at` 2026-12-03T13:10:18Z | Yes |
| 24492273 | `tag`; include `refs/tags/v*`; no bypass actors; rules `deletion` and `update` | Yes |
| Effective rules, `main` and `develop` | `main`: 8 required checks, 7 from 24468152 and `Release records` from 28658633, with deletion, non-fast-forward and pull request. `develop`: the 7 checks, deletion, non-fast-forward and pull request | Yes |
| Classic branch protection | `main` and `develop`: 404 "Branch not protected" | Yes |
| Merge settings | `allow_merge_commit` true, `allow_squash_merge` false, `allow_rebase_merge` false, `delete_branch_on_merge` true, `allow_auto_merge` false | Yes |
| Security | `secret_scanning`, `secret_scanning_push_protection` and `dependabot_security_updates` enabled; `.../vulnerability-alerts` HTTP 204; `.../automated-security-fixes` enabled | Yes |
| Actions | `allowed_actions` `selected`: GitHub-owned, `carlosperate/arm-none-eabi-gcc-action@*`, `dermot-murphy/*`; `default_workflow_permissions` `read`; `can_approve_pull_request_reviews` false | Yes |
| Repository, Pages, secrets | Description and 8 topics set; `has_discussions` false; `has_wiki` true; homepage `https://dermot-murphy.github.io/EmbeddedTestBench/`. Pages: `gh-pages`, path `/`, `legacy`, `https_enforced` true. Secrets: `WIKI_TOKEN` only | Yes |

**Back-merge, branches and the GitHub release.**

- Back-merge: pull request #455, head `main`, base `develop`, "Back-merge
  v0.04.0000 into develop (#410)", merged 2026-12-07T21:39:05Z as
  `46b8256b9ab6fdfbe8393cab76381d906e45a661`, whose body is "Merged by Claude
  Code on the owner's instruction (2026-12-07)."
- Both branches survive: `git ls-remote --heads origin main develop` gives
  `main` at `31d24bbe05c2cd804ff67aab97083d701a5c7842` and `develop` at
  `46b8256b9ab6fdfbe8393cab76381d906e45a661`. `git ls-remote --heads origin
  'release/*'` gives nothing: `release/v0.04.0000` has been deleted.
- GitHub release: `gh release view v0.04.0000`: name `v0.04.0000`, not a
  draft, not a prerelease, created 2026-12-07T21:28:11Z, published
  2026-12-07T21:28:43Z, no assets; `gh release list` marks it `Latest`.

### 5.4 Export of the GitHub-only Records

RR10 (ETB-SUP8-001 §5.6 and §10). The export was made on the bench PC with

```sh
python scripts/export_github_records.py U:\GitHub\EmbeddedTestBench_Export\v0.04.0000 --ref v0.04.0000
```

Its manifest gives `exported_at` 2026-12-07T21:29:11Z, `ref` `v0.04.0000`,
`commit` `31d24bbe05c2cd804ff67aab97083d701a5c7842` (the tag's commit),
repository `dermot-murphy/EmbeddedTestBench`, and `gh version 2.92.0
(2026-04-28)`.

| Item | Value |
|---|---|
| Directory | `U:\GitHub\EmbeddedTestBench_Export\v0.04.0000`, on the bench PC |
| SHA-256 of `manifest.json` | `3a9a017abfa39ce3325d93daf0b0d4a43dfaf42599a54551439fcff9eb229d5c` |
| `sha256sum -c SHA256SUMS` | Run 2026-12-07 in that directory: 7 files, all `OK`, exit 0. The 7 are the 6 record files below and `manifest.json` |

| File | Records, from `manifest.json` |
|---|---|
| `issues.json` | 454 |
| `pull_requests.json` | 236 |
| `issue_comments.json` | 550 |
| `issue_events.json` | 2094 |
| `milestones.json` | 2 |
| `releases.json` | 7 |

What the counts cover, read from the files on 2026-12-07:

- `issues.json` holds issues and pull requests together, as the issue
  tracker does: 236 of the 454 records are pull requests. The numbers run from
  1 to 455; #218 is absent, and GitHub answers 404 for it
  (`gh api .../issues/218`).
- `pull_requests.json` embeds, for each pull request, its reviews and its
  review threads with their comments and resolution, and the check results of
  its last commit; there is no separate file for reviews. Across the 236 pull
  requests: 309 reviews, 175 review threads with 257 comments, and 228 pull
  requests with check results.
- `releases.json`: 7 releases, the same number `gh release list` shows.
- The export was taken before the back-merge was merged: #455 is in it as
  `OPEN`, with no merge commit. Its merge is recorded above (§5.3) and will be
  in the next release's export. #453 is in it as `MERGED`, merge commit
  `31d24bb`, with 2 reviews.

Not exported, as ETB-SUP8-001 §10 says: CI logs. The export holds each pull
request's check results instead. The wiki and `gh-pages` are fetched by the
recovery check (§5.2). Whether the export directory is copied anywhere else
was not checked.

---

## 6. Baseline `v0.05.0000`

Performed 2026-12-14 by Claude, during #488, on the bench PC, on the release
branch `release/v0.05.0000` before its pull request into `main` (ETB-SUP8-001
§5.6, RR7 and RR8).

CA2 to CA4 and CA7 were performed on
`44f020caf6476707b3ca635240da5aaf7da10673` (`44f020c`, "#488: number the
revision rows for v0.05.0000"), the local branch head when the audit ran. It
was not yet pushed: no `release/v0.05.0000` existed on GitHub. CA5 needs the
release's firmware images, taken from a `firmware` run on the pushed release
branch (ETB-SUP8-001 §6.1), and CA6 needs the release pull request's checks;
both are performed on the pushed branch and recorded below when done. Only CA1
waits for the tag, and is done in RR9. Anything committed after the commit
each check names is not covered by that check; the audit on the tag (RR9)
covers it.

### 6.1 Configuration Audit

| # | Check | Result | Evidence |
|---|---|---|---|
| CA1 | Tag annotated, on the release merge commit | Not done here | The tag `v0.05.0000` does not exist yet (`git tag -l 'v*'` ends at `v0.04.0000`). Done in RR9 |
| CA2 | Package version is the release's | Pass | `pyproject.toml` line 7 `version = "0.05.0000"`; `benchtools/__init__.py` line 26 `__version__ = "0.05.0000"` |
| CA3 | ETB-SVD-001 §5.3 lists every controlled document at its version, and no other | Pass | `python scripts/doc_versions.py list`: 44 controlled documents. ETB-SVD-001 §5.3: 44 rows. A script comparing the two found no document missing from §5.3, no extra row, and no version mismatch. `python -m pytest tests/test_traceability.py tests/test_release_records.py`: all passed |
| CA4 | `scripts/doc_versions.py check` passes | Pass | `python scripts/doc_versions.py check` exit 0, no output. No `next` row in any controlled document at `44f020c`; the one this entry adds is numbered afterwards |
| CA5 | Firmware images and manifests present, hashes as the manifests | Pass, on the commit that adds the images | The images were taken from `firmware` run 49302290385 on `f040037` (pushed 2026-12-14, dispatched by hand; all six jobs succeeded), artifacts `<firmware>-firmware-f0400375405b37b58a7193386537d51325dbd98f`. `docs/aspice/firmware_images/v0.05.0000/`: `nordic_dongle/nordic_dongle_pca10059.hex` `e1f75e85759f10bf988499c21bc8e81eb88bc186765edf11b0e525e091d58c84`, `pico2_test_board/pico2_test_board.uf2` `3c53c7d8fd737e7c377a4e1420a390740ebba960016202397de000bc8a67a2bf`, `s2lp_kit/s2lp_kit.hex` `224068a7904e3c8ebec76fa38a07aced01713fcf92f8b34e4619ee616d9b9b7d`, each with its `firmware_manifest.json`. `sha256sum` of each file, read from `git archive` of the commit's tree (not the Windows working copy), equals its manifest's `sha256` and ETB-SVD-001 §5.2. The HEX files have CRLF line endings as built; `.gitattributes` now marks `docs/aspice/firmware_images/**` `-text`, so `git` stores and checks them out unchanged (`git ls-files --eol`: `i/crlf w/crlf attr/-text`). Without it, `core.autocrlf` would have stored them with LF and the hashes would not match on a Linux checkout |
| CA6 | Required checks passed on the release pull request | Pass, on `929cc2f`, the head of #492 | `gh api .../commits/929cc2fd287e753b4085af1c60f1e252c6106a8c/check-runs`, 2026-12-14: 22 check runs, all `completed` and `success`, none failed or pending. The 8 checks required on `main` (CA7), from the pull request's runs: `pytest (3.8)` 151701927712, `pytest (3.9)` 151701927736, `pytest (3.12)` 151701927651, `pytest (3.14, Windows)` 151701927222, `pylint` 151701927876, `Embedded C standard` 151701927104, `Simulated bench` 151701926392, `Release records` 151701926915. The other 14 are the push runs of the same checks and the `firmware` workflow's 7 jobs (`CI image`, three unit test jobs, three builds), all success. The QA review of the same head is https://github.com/dermot-murphy/EmbeddedTestBench/pull/492#pullrequestreview-6332252485. The commit that records this entry changes this document only; its checks are on #492, and the audit on the tag (RR9) covers it |
| CA7 | Repository settings as ETB-SUP8-001 §5.5 | Pass | See the read-back below. No drift since the `v0.04.0000` read-back (§5.1) |

CA7 read-back, 2026-12-14, with `gh api repos/dermot-murphy/EmbeddedTestBench/rulesets`
and `.../rulesets/<id>`, compared item by item with ETB-SUP8-001 §5.5 at
`44f020c`:

| Item | Read back | §5.5 | Match |
|---|---|---|---|
| Rulesets present | 3: 24468152, 24492273, 28658633, all `active` | The same three | Yes |
| 24468152 "Protect main and develop" | `branch`; include `refs/heads/main`, `refs/heads/develop`, no exclude; no bypass actors; rules `deletion`, `non_fast_forward`; required checks `pytest (3.8)`, `pytest (3.9)`, `pytest (3.12)`, `pytest (3.14, Windows)`, `pylint`, `Embedded C standard`, `Simulated bench`, strict false, `do_not_enforce_on_create` true; pull request with 0 approvals, `allowed_merge_methods` `["merge"]`, the other options as at `v0.04.0000`; no linear history rule; `updated_at` 2026-11-18T11:54:26Z | The same | Yes |
| 28658633 "Release records on main" | `branch`; include `refs/heads/main` only; no bypass actors; required check `Release records`; strict false; `do_not_enforce_on_create` true; `updated_at` 2026-12-03T13:10:18Z | The same | Yes |
| 24492273 "Protect release tags" | `tag`; include `refs/tags/v*`; no bypass actors; rules `deletion` and `update`; `updated_at` 2026-10-05T09:16:29Z | Deletion and update blocked | Yes |
| Effective rules, `.../rules/branches/main` | The 7 checks and `Release records`: 8; deletion, non-fast-forward, pull request | 8 checks on `main` | Yes |
| Effective rules, `.../rules/branches/develop` | The 7 checks; deletion, non-fast-forward, pull request | 7 checks on `develop` | Yes |
| Classic branch protection | `main` and `develop`: "Branch not protected" | Not used | Yes |
| Merge methods | `allow_merge_commit` true, `allow_squash_merge` false, `allow_rebase_merge` false | On / off / off | Yes |
| Automatic head-branch deletion; auto-merge | `delete_branch_on_merge` true; `allow_auto_merge` false | On; off | Yes |
| Security | `secret_scanning` and `secret_scanning_push_protection` enabled; `dependabot_security_updates` enabled; `.../vulnerability-alerts` HTTP 204; `.../automated-security-fixes` enabled | On | Yes |
| Actions | `allowed_actions` `selected`: GitHub-owned, `carlosperate/arm-none-eabi-gcc-action@*`, `dermot-murphy/*`; `default_workflow_permissions` `read`; `can_approve_pull_request_reviews` false | The same | Yes |
| Repository | Description and 8 topics set; `has_discussions` false; `has_wiki` true; homepage `https://dermot-murphy.github.io/EmbeddedTestBench/` | The same | Yes |
| Pages | Source `gh-pages`, path `/`, `build_type` `legacy`, `https_enforced` true | The same | Yes |
| Secrets | `WIKI_TOKEN` only | `WIKI_TOKEN` | Yes |

### 6.2 Recovery Check

ETB-SUP8-001 §10, performed 2026-12-14 from 13:46:23Z to 13:46:39Z (16 s, to
the deletion of the clone), on the bench PC, in a new empty directory under
the session's temporary directory, outside the repository. The directory and
everything cloned into it were deleted at the end (`rm -rf`; `ls` then reported
it absent).

| # | Check | Result | Evidence |
|---|---|---|---|
| R1 | A fresh mirror clones and is complete | Pass | `git clone --mirror https://github.com/dermot-murphy/EmbeddedTestBench.git` (2.6 s); `git fsck --full` exit 0 (1.9 s); `git count-objects -vH`: 11900 objects in 1 pack, 19.56 MiB |
| R2 | Every release tag's tree is the same as in the working clone | Pass | `<tag>^{tree}` identical in the mirror and in `U:\GitHub\EmbeddedTestBench` for `v0.01.0000`, `v0.01.0001`, `v0.02.0000`, `v0.02.0001`, `v0.02.0002`, `v0.03.0000` and `v0.04.0000` (`774e5a1ae30c52b4e1dfdc07c9ba070b7946547e`) |
| R3 | `develop` and `main` at the commits GitHub shows | Pass | `develop` `d267d959518960d45e2ac96feb67d9091b457648` and `main` `31d24bbe05c2cd804ff67aab97083d701a5c7842`, the same in the mirror, in `origin/` and from `gh api .../branches/<b>`. The release branch was not yet pushed, so it is not in the mirror |
| R4 | A working tree restored from the mirror at the latest tag is usable | Pass | `git clone` from the mirror, `git checkout v0.04.0000` (HEAD `31d24bb`), `python scripts/doc_versions.py check` exit 0, `git status --porcelain` empty |
| R5 | Generated outputs can be fetched | Pass | Wiki: `git clone https://github.com/dermot-murphy/EmbeddedTestBench.wiki.git`, 63 entries, last commit `b5473a5` 2026-12-07T21:28:28Z "Regenerate the wiki from main at 31d24bb". `refs/heads/gh-pages` in the mirror and by `git ls-remote` at `cb237c5821baca8c2c232479378bb74534740020`, "Regenerate the home page from main at 31d24bb" |

The wiki and `gh-pages` were last generated from `main` at the `v0.04.0000`
merge, as expected: `main` has not changed since.

The GitHub-only records are not in a clone. Their export for this baseline,
RR10, needs the tag, and is recorded under `Export of the GitHub-only Records`
after it (§3.1).

### 6.3 Configuration Audit on the Tag

RR9 (ETB-SUP8-001 §5.6): CA1 to CA7 of ETB-SUP8-001 §7.1 on the tag
`v0.05.0000`, performed 2026-12-14 by Claude, during #488, on the bench PC,
on the owner's instruction of 2026-12-14: "Yes merge 492 and complete the
release". The file checks CA2 to CA5 ran in a temporary worktree of the tag
(`git worktree add --detach <dir> v0.05.0000`, HEAD `45746b7`) in a directory
under the session's temporary directory, outside the repository. The worktree
was removed afterwards (`git worktree remove`, then `git worktree prune`;
`git worktree list` no longer names it).

The tag's tree is `6353ad0`, the same as the tree of `7bfec84`, the last head
of the release pull request #492. That head includes the commits made after
`44f020c`, where RR7's CA2 to CA4 and CA7 ran (§6.1): the review fixes, the
firmware images (CA5), and the CA6 entry.

| # | Check | Result | Evidence |
|---|---|---|---|
| CA1 | Tag annotated, on the release merge commit | Pass | `git cat-file -t v0.05.0000` is `tag`; the tag object is `344f04b7c15bffd7c3b06ce8559e533f85a9e11e`, tagger Dermot Murphy, 2026-12-14T15:00:07Z. `v0.05.0000^{commit}` is `45746b7c4d78acf265ea745b97eebf4ca35f7699`, "Release v0.05.0000 (#488) (#492)", parents `31d24bb` (`main` at `v0.04.0000`) and `7bfec84` (the head of #492). `gh pr view 492`: merged 2026-12-14T14:59:43Z into `main` from `release/v0.05.0000`, merge commit `45746b7`; the commit body is "Merged by Claude Code on the owner's instruction (2026-12-14)." `git ls-remote origin` gives the same tag object and commit, and `refs/heads/main` at `45746b7`. Ruleset 24492273 "Protect release tags", read back: `active`, include `refs/tags/v*`, no bypass actors, rules `deletion` and `update`, `updated_at` 2026-10-05T09:16:29Z |
| CA2 | Package version is the tag's | Pass | `pyproject.toml` line 7 `version = "0.05.0000"`; `benchtools/__init__.py` line 26 `__version__ = "0.05.0000"` |
| CA3 | ETB-SVD-001 §5.3 lists every controlled document at its version, and no other | Pass | `python scripts/doc_versions.py list`: 44 controlled documents. ETB-SVD-001 §5.3 at the tag: 44 rows. A script comparing the two found no document missing from §5.3, no extra row, and no version mismatch |
| CA4 | `scripts/doc_versions.py check` passes at the tag | Pass | Exit 0, no output. No `next` row in any document under `docs/` at the tag. Also at the tag: `python -m pytest tests/test_traceability.py tests/test_release_records.py`, 126 passed; `python scripts/release_records.py check --branch release/v0.05.0000`, exit 0, "Release records present for release v0.05.0000."; `git status --porcelain` empty |
| CA5 | Firmware images and manifests present, hashes as the manifests | Pass | At the tag, `sha256sum` of each image under `docs/aspice/firmware_images/v0.05.0000/` equals its manifest's `sha256` and ETB-SVD-001 §5.2: `nordic_dongle/nordic_dongle_pca10059.hex` `e1f75e85...8c84` (1.9.1, protocol 1.8), `pico2_test_board/pico2_test_board.uf2` `3c53c7d8...a2bf` (V1.00.0002), `s2lp_kit/s2lp_kit.hex` `224068a7...9b7d` (V1.01.0000). `git ls-files --eol`: both HEX files `i/crlf w/crlf attr/-text`, the UF2 `-text` |
| CA6 | Required checks passed on the release pull request, and push CI on the merge commit and the tag | Pass | The release pull request: §6.1, and on its last head `7bfec84` all 22 check runs success (QA review round 2 on #492). The merge commit and the tag: see below. No check run failed, and none is pending |
| CA7 | Repository settings as ETB-SUP8-001 §5.5 | Pass | Read back again 2026-12-14, after the back-merge: every item of the RR7 read-back (§6.1) is unchanged. The three rulesets have the same `updated_at` as in §6.1. No drift |

**CA6, push CI on the merge commit and the tag.**
`gh run list --commit 45746b7c4d78acf265ea745b97eebf4ca35f7699`: 22 workflow
runs, all `completed` and `success`:

- 10 for the `push` of `main`: `tests` 49315851690, `lint` 49315851468,
  `style` 49315851736, `bench` 49315851626, `ci-image` 49315851519,
  `firmware` 49315851523, `constraints-refresh` 49315851650, `wiki`
  49315851578, `pages` 49315851554, and GitHub's `Dependency Graph`
  49315846600 (event `dynamic`);
- 7 for the `push` of the tag `v0.05.0000`: `tests` 49315930116, `lint`
  49315930050, `style` 49315930300, `bench` 49315930224, `ci-image`
  49315930058, `firmware` 49315929821 and `constraints-refresh` 49315929879;
- 5 for the back-merge pull request #493, head `main`: `tests` 49315985948,
  `lint` 49315984539, `style` 49315984780, `bench` 49315984889 and
  `ci-image` 49315984583.

`gh api .../commits/45746b7.../check-runs`: 41 check runs, all `completed`
and `success`. The commit has no commit statuses (`.../status`:
`total_count` 0, combined `state` `pending`, as GitHub reports when there are
none). The 7 checks of "Protect main and develop" are in each of the three
groups. `Release records` runs only for pull requests into `main`, so it has
no run on `45746b7`. `Publish wiki` and `Publish home page` succeeded, so the
wiki and `gh-pages` were regenerated from `main` at `45746b7`; their content
was not inspected in this audit.

**Back-merge, branches and the GitHub release.**

- Back-merge: pull request #493, head `main`, base `develop`, "Back-merge
  v0.05.0000 into develop (#488)", QA review on its head `45746b7` with no
  findings, merged 2026-12-14T15:14:33Z as
  `a8b5c8c0a46fd23167acc7137dd301d243b7a475` (parents `d267d95` and
  `45746b7`), whose body is "Merged by Claude Code on the owner's instruction
  (2026-12-14)."
- Both branches survive: `git ls-remote --heads origin main develop` gives
  `main` at `45746b7c4d78acf265ea745b97eebf4ca35f7699` and `develop` at
  `a8b5c8c0a46fd23167acc7137dd301d243b7a475`. `git ls-remote --heads origin
  'release/*'` gives nothing: `release/v0.05.0000` was deleted on merge.
- GitHub release: `gh release view v0.05.0000`: name `v0.05.0000`, not a
  draft, not a prerelease, created 2026-12-14T15:00:07Z, published
  2026-12-14T15:01:22Z, no assets; `gh release list` marks it `Latest`.

### 6.4 Export of the GitHub-only Records

RR10 (ETB-SUP8-001 §5.6 and §10). The export of record was made on the bench
PC after the back-merge, with

```sh
python scripts/export_github_records.py U:\GitHub\EmbeddedTestBench_Export\v0.05.0000 --ref v0.05.0000
```

Its manifest gives `exported_at` 2026-12-14T15:17:42Z, `ref` `v0.05.0000`,
`commit` `45746b7c4d78acf265ea745b97eebf4ca35f7699` (the tag's commit),
repository `dermot-murphy/EmbeddedTestBench`, and `gh version 2.92.0
(2026-04-28)`.

| Item | Value |
|---|---|
| Directory | `U:\GitHub\EmbeddedTestBench_Export\v0.05.0000`, on the bench PC |
| SHA-256 of `manifest.json` | `9d591f1338e0b702e51012b109e6692c1ea0463699ad49893c3478d91240acc6` |
| `sha256sum -c SHA256SUMS` | Run 2026-12-14 in that directory: 7 files, all `OK`, exit 0. The 7 are the 6 record files below and `manifest.json` |

| File | Records, from `manifest.json` |
|---|---|
| `issues.json` | 492 |
| `pull_requests.json` | 262 |
| `issue_comments.json` | 632 |
| `issue_events.json` | 2407 |
| `milestones.json` | 2 |
| `releases.json` | 8 |

What the counts cover, read from the files on 2026-12-14:

- `issues.json` holds issues and pull requests together: 262 of the 492
  records are pull requests. The numbers run from 1 to 493; #218 is absent,
  and GitHub answers 404 for it (`gh api .../issues/218`).
- `pull_requests.json` embeds each pull request's reviews, review threads
  with their comments and resolution, and the check results of its commits.
  Across the 262 pull requests: 360 reviews, 176 review threads with 258
  comments, and 254 pull requests with check results.
- `releases.json`: 8 releases, `v0.01.0000` to `v0.05.0000`.
- #492 is in it as `MERGED`, merge commit `45746b7`, with 2 reviews; the
  back-merge #493 as `MERGED`, merge commit `a8b5c8c`, with its review.

**A first run, superseded.** The export was first run at
2026-12-14T15:00:36Z, before the GitHub release `v0.05.0000` was published
(15:01:22Z) and while #493 was open with no review. So it held 7 releases and
#493 as `OPEN`. The QA reviewer found the gap before this record was pushed,
and the export was run again as above. The first run is kept beside it,
moved aside unchanged, in
`U:\GitHub\EmbeddedTestBench_Export\v0.05.0000_first_150036Z`: `manifest.json`
SHA-256 `2f0a1dd507ed0d4e67197fd7c5437b4b9e8b858e7f5cc304021b5cf173ee9930`,
`sha256sum -c` 7 `OK`; counts 492, 262, 632, 2404, 2 and 7.

Not exported, as ETB-SUP8-001 §10 says: CI logs. The export holds each pull
request's check results instead. The wiki and `gh-pages` are fetched by the
recovery check (§6.2). Whether the export directory is copied anywhere else
was not checked.

---

## 7. Review & Approval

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
