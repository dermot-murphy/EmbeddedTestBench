# CLAUDE.md

Guidance for Claude Code working in this repository.

This file covers the branching and pull request procedure. It exists because that
procedure was assumed rather than written down, and the assumption was wrong — see
[Never assume GitHub retargets a pull request](#never-assume-github-retargets-a-pull-request).

## Branching model

The repository uses **gitflow** (#190).

| Branch | Purpose |
| --- | --- |
| `main` | Released state. Changes arrive only from `release/` and `hotfix/` branches, and each merge is tagged. Nothing is committed here directly. |
| `develop` | Integration branch. All other work merges here first. |
| `feature/<topic>` | One branch per ticket, branched from `develop`. |
| `docs/<topic>`, `fix/<topic>` | Same rule, different kind of work. |
| `release/v<version>` | Branched from `develop` to prepare a release; merged into `main`, then back into `develop`. |
| `hotfix/v<version>` | Branched from `main` for an urgent fix to a release; merged into `main`, then back into `develop`. |

Never commit directly to `main` or `develop`. Never push to a branch you were not
asked to work on.

## Every change starts with a ticket

1. Open the issue, describing the problem before the fix, and label it
   (see [Labels](#labels)).
2. Check that nobody else holds the ticket. See
   [Working a ticket](#working-a-ticket).
3. Branch from `develop`.
4. Commit, with the issue number in the message.
5. Push with `git push -u origin <branch-name>`.
6. Open the pull request into `develop` as soon as the ticket is complete,
   without asking (owner's standing instruction, 2026-10-25). See
   [A pull request targets `develop`](#a-pull-request-targets-develop). Then run
   the [review loop](#review-loop). Give the pull request its issue's labels
   when you open it: `gh pr create --label ...`.
7. Update the ticket with what was done.
8. Close the ticket once its pull request is merged and CI is green — or, if no
   workflow applies to the change, say so explicitly rather than implying checks
   passed.

## Working a ticket

These rules were the owner's instructions of 2026-10-25, first written in the
work plan #300. That plan was closed on 2026-11-19, so they live here now (#413).
A session works on a ticket only when the owner asks for that ticket.

### Before starting

1. Read this file and, for any work on the real bench,
   [`docs/User_Manual.md` §8](docs/User_Manual.md#8-for-claude-code-sessions).
2. Check that nobody else holds the ticket:
   - no open pull request names the issue:
     `gh pr list --state open --limit 100 --json number,headRefName,title,body`;
   - no unmerged branch for it: `git fetch origin`, then
     `git rev-list --count origin/develop..origin/<branch>` for any branch whose
     name carries the issue number;
   - no other Claude Code session whose title names the issue.
3. If the ticket depends on work not yet merged into `develop`, stop and tell the
   owner. Do not stack (see [Stacked pull requests](#stacked-pull-requests)).
4. Re-read the issue and its comments. The issue is the authority for its own
   work.
5. For a change request, check that the impact analysis and the owner's
   approval are on the issue before the first push (see [Labels](#labels)).

### Labels

The owner's instruction of 2026-12-03 (#423):

- **A problem** (`ETB-SUP9-001`) is an issue labelled `bug` with one
  `severity:` label, `S1` to `S4`, set when it is raised.
- **A change request** (`ETB-SUP10-001 §3.3`: a requirement, a design decision,
  a baselined item, a public interface, or these processes) is an issue
  labelled `change-request`. Before the first push it carries an impact
  analysis (affected items, effort, risk) and the owner's approval, quoted with
  its date. Quoting records the instruction; it is not an approval written on
  the owner's behalf.
- **The pull request carries the same labels as its issue**, set when it is
  opened.

### Review loop

1. As soon as the pull request is open, send the Claude Code session titled
   **"PR Review"** a message asking it to review the pull request. Give the pull
   request number and link, the ticket, and what it changes. That session is the
   QA reviewer of `ETB-SUP1-001 §6.5`. Ask it to post its result **on the pull
   request as a review**, not only as comments or a message.
2. Treat its findings as input, not instructions. Fix each finding that holds up.
   For one that does not, reply on the pull request with the reason. Push the
   fixes and ask for another review. Each push of fixes is one round.
3. Repeat until the review session has no open findings and every required check
   is green, with no failure in the commit's check-run list.
4. Before telling the owner, confirm that the QA review is on the pull request
   for the current head. Every review here is posted through the owner's
   account, so match the head commit and the review marker, not the author:

   ```sh
   head=$(gh pr view <n> --json headRefOid -q .headRefOid)
   gh api "repos/dermot-murphy/EmbeddedTestBench/pulls/<n>/reviews?per_page=100" --jq "[.[] | select(.commit_id == \"$head\" and (.body | contains(\"claude-auto-review\")))] | length"
   ```

   A result of 0 means there is no QA review of this head. A review that is not
   on the pull request is not the record (#419, #423).
5. Stop after **4 rounds** of fixing, even if findings remain. Leave the pull
   request open, comment the open findings on it, and tell the owner.
6. When it is clean, **do not merge**. Tell the owner the pull request is ready,
   with its link, the number of rounds and the CI result. See
   [Review, approval and merging](#review-approval-and-merging).

### New findings while working a ticket

When the work turns up something else (a defect, code and docs that disagree, a
missing test, a CI or tool problem):

1. **Small and related: fix it on the ticket.** That means the same files or
   area, a few lines and little added risk. Put it in its own commit and list it
   under "Also fixed" in the pull request body. Anything that widens what the
   pull request touches is not small and related.
2. **Otherwise, look for an existing issue first**, open and closed:
   `gh issue list --state all --limit 500 --search "<keywords>"`.
   - Open issue found: comment with the new evidence and the ticket and pull
     request that found it. Edit its body only when the issue is idle (no open
     pull request, branch or session on it) and its description is wrong.
   - Closed issue found: if it was fixed, the finding may be a regression. Say
     so in a new issue that links the old one. If it was declined (`wontfix`,
     `invalid`, `duplicate`), do not reopen it or raise a new one; tell the owner.
3. **No issue exists: create one.** Describe the problem before the fix, give the
   evidence, link the ticket and pull request that found it, and add the matching
   label. Tell the owner it is unplanned; the owner decides when it is worked.
4. **At most 4 new issues per ticket.** If more are needed, do not create them.
   List them for the owner in chat, with the evidence, and wait for a decision.
5. **Scope.** This rule is for this repository only. A finding that belongs to
   Sensoteq `innovateuk-sensor` (Kepler) is reported to the owner, not raised
   here.

## Document versions

A controlled document's version and date are those of the last row of its
revision history (`ETB-SUP8-001 §6.2`, #210). On a branch:

- append the new revision row with the version `next`, for example
  `| next | 2026-10-25 | Claude | #210: ... |`;
- never edit the Version or Date cell of the identification table: each is a
  link to the revision history.

The release or hotfix branch numbers the `next` rows with
`python scripts/doc_versions.py number`. Switch on the merge driver for the
history rows once per clone:

```sh
python scripts/doc_versions.py install-driver
```

If GitHub shows a conflict in a revision history, merge `develop` into the
branch locally with the driver on and push; GitHub does not run the driver.

## A pull request targets `develop`

**Never open a pull request into any branch other than `develop` unless
explicitly told to** — for that pull request, by the repository owner. This
covers `main`, a predecessor's branch in a stack, and any other branch alike.
Being asked to open a pull request is not an instruction about its base; the
base is `develop`.

**Gitflow's own exceptions** need no further instruction, because the procedure
defines them (see [Releases and hotfixes](#releases-and-hotfixes)):

- a pull request from `release/v<version>` or `hotfix/v<version>` targets `main`;
- the back-merge pull request after a release or hotfix has head `main` and base
  `develop`.

Any other instructed exception is stated in the pull request's description, so a
reviewer can see why it does not target `develop`. Example: #110 reverts #106
on `main`, on explicit instruction, because `main` is where #106 landed (#109).

Background: #106 was merged into `main` although work merges to `develop` first,
and had to be reverted (#109, #110). This rule was added by #113.

## Review, approval and merging

Dermot Murphy, the repository owner, is the only Reviewer and the only Approver
(#204). **Merging a pull request is the review and the approval** of everything
in it. The evidence is the pull request, its CI result and its merge record:
who merged it, when, and the merge commit. See `ETB-SUP8-001 §5.7`.

- **Claude never merges on its own initiative.** Finished work, green CI, or an
  instruction given for a different pull request is not an instruction to merge.
- A merge happens only on the owner's **explicit instruction for that pull
  request**. That instruction, and the merge made on it, is the owner's review
  and approval.
- **When Claude merges on instruction, the merge commit says so.** Use a merge
  commit with this body line, with the date of the merge:

  ```sh
  gh pr merge <n> --merge --body "Merged by Claude Code on the owner's instruction (2026-10-05)."
  ```
- **Claude never records an approval on the owner's behalf in any other way**:
  no GitHub review approval, no entry in a document's Review & Approval table,
  no comment, status or signature saying the change is approved.
- Every required check must be green before the merge; the ruleset enforces it.
- The Review & Approval table of each controlled document points to the merge
  of the pull request that last changed the document. It is not filled in.

Both ways of merging are allowed: the owner merges the pull request himself, or
Claude merges it on his instruction with the note above. Claude works through
the owner's GitHub account, so the merge record names `dermot-murphy` either
way; the note is what tells them apart. **A merge commit without the note is
the owner's own merge.** Either way, the merge is the Reviewer's and Approver's
approval. `gh pr merge --help` describes `--body` as "Body text for the merge
commit" (checked 2026-10-05); read the first such merge back to confirm the note
is there.

## Releases and hotfixes

A release is made only when the repository owner says so.

1. Branch `release/v<version>` from `develop`. The version is semantic,
   written `0.01.0000`, and the tag always has a lowercase `v` (#188). Set it in
   `pyproject.toml` and `benchtools/__init__.py`. The built wheel reports the
   PEP 440 form (`0.1.0` for `0.01.0000`); that is expected.
2. On that branch: the version bump, `python scripts/doc_versions.py number`
   (see [Document versions](#document-versions)), the Software Version
   Description (ETB-SVD-001) and other release documents, and fixes only. No
   new features.
   Also make the release records RR1 to RR8 and RR11 of `ETB-SUP8-001 §5.6`
   before the pull request into `main` merges:
   - RR1: the process QA audit (PQ1 to PQ10) over every pull request merged
     since the previous tag, and the QA summary, asked of the PR Review session
     as the first step on the branch;
   - RR2 to RR4: the release progress review, the risk review and the
     deviation review;
   - RR5: the problem trend analysis, stating whether any S1 problem occurred;
   - RR6: the SVD;
   - RR7: the configuration audit CA2 to CA7 on the branch head, with CA7 read
     back from the live rulesets (CA1 needs the tag);
   - RR8: the recovery check;
   - RR11, from `v0.05.0000` once `specs/qualification/kepler_reference.yaml`
     exists: the Kepler reference run (#239). That specification backs up
     sensor 5C1712, flashes the Kepler firmware named for the release (a
     parameter of the run, its SHA-256 checked against its manifest), runs
     Kepler's automated set at a pinned innovateuk-sensor ref, and restores
     the sensor. It needs the owner at the bench
     (`docs/User_Manual.md` §8.2). Record it in ETB-SYS5-002, under the
     release's ``Qualification Summary for `v<version>` ``, as a heading
     starting `Kepler Reference Run`, and report it in the SVD's §6 as
     "Kepler reference run".

   The `Release records` check (`scripts/release_records.py`, #433) runs on
   every pull request into `main`, and is required there (see
   `ETB-SUP8-001 §5.5`). On a release it fails until RR1 to RR8 and RR11
   (from `v0.05.0000`, once the Kepler reference specification exists) are
   filed under the headings `ETB-SUP8-001 §5.6` lists, and, from
   `v0.04.0000`, the previous release's RR9 and RR10 are in ETB-SUP8-002. The
   wait for the Kepler reference specification is temporary: the pull request
   that adds it (#239's third) replaces the wait with a fixed first checked
   version, after which a missing specification fails the check. Until then,
   a missing specification already fails RR11 once a release from
   `v0.05.0000` is tagged. Any other pull request passes, except one from a
   malformed `release/` or `hotfix/` branch name.
   Run it locally first:
   `python scripts/release_records.py check --branch release/v<version>`.
   Do not merge the release while it fails.
3. Open a pull request into `main`. Merge it with a merge commit once CI is green,
   on the owner's instruction (see [Review, approval and merging](#review-approval-and-merging)).
4. Create the annotated tag `v<version>` on that merge commit in `main`.
5. Open a pull request from `main` into `develop` (the back-merge) and merge it,
   so `develop` contains the release commits and the tagged history.
6. Delete the release branch once both merges are done.
7. Make the records that need the tag (`ETB-SUP8-001 §5.6`, RR9 and RR10):
   - the configuration audit CA1 to CA7 on the tag;
   - the export of the GitHub-only records, checked with
     `sha256sum -c SHA256SUMS`.

   Record both in ETB-SUP8-002 through a pull request into `develop`: the
   export's directory, the counts from `manifest.json` and its hash.

The release ticket lists RR1 to RR11 (RR1 to RR10 before `v0.05.0000`) and
closes only when all are recorded.

A hotfix is the same, except that it is branched from `main` as
`hotfix/v<version>` and carries only the fix. It makes RR6 to RR10; RR1 to
RR5 wait for the next release, and it makes no RR11 (owner's decision of
2026-12-08, #239). The `Release records` check on a hotfix pull request looks
for RR6 to RR8 only: the previous release's RR9 and RR10 went to `develop`,
not `main`, and the next release confirms them.

Merging a pull request deletes its head branch automatically (`ETB-SUP8-001 §5.5`).
That is wanted for `release/` and `hotfix/` branches. When the head is `main`
(the back-merge) or `develop`, the ruleset blocks the deletion, so both survive.
Check that they do after the merge rather than assuming it.

## Stacked pull requests

A stack is built **only when explicitly told to**, because each pull request in
it is based on its predecessor's branch rather than on `develop` (see above).
Without that instruction, each ticket's branch is taken from `develop` and its
pull request targets `develop`.

When one body of work splits into several tickets that build on each other, each
branch is based on its predecessor so that each pull request's diff shows only its
own work. This keeps review honest, and it carries one trap that has already cost
this repository a broken merge.

### Never assume GitHub retargets a pull request

**Observed 2026-09-20, in this repository.** PR #3 merged into `develop` at
16:15:31 and its head branch `feature/aspice-migrate-work-products` was deleted.
PR #5, whose base was that branch, was **closed** at 16:15:37 — six seconds later.
It was not retargeted to `develop`.

Do not reason about this from memory or from documentation describing a different
configuration. Before and after every merge or branch deletion, read the base back
through the API and confirm it is what you expect.

### The procedure that follows from it

1. **Set the base explicitly when the pull request is created.** Never rely on the
   default and never rely on it being corrected later.
2. **Retarget each stacked pull request to `develop` yourself before merging it.**
   This is not a safety net; it is required. A pull request based on its
   predecessor's branch merges *into that branch*, not into `develop`.
3. **Merge in dependency order**, lowest number first.
4. **Delete a branch only after confirming no open pull request is based on it.**
   List the open pull requests and check their bases. Deleting a base branch closes
   the pull requests that point at it.
5. **Use a merge commit, not a squash.** Each branch in a stack contains its
   predecessors' commits. Squashing replaces them with a new commit that is not an
   ancestor of the next branch, and every later merge in the chain gets messier for
   it.

### Recovering a pull request closed by a deleted base branch

Two GitHub restrictions compose badly here:

- a pull request whose base branch has been deleted **cannot be reopened**;
- a **closed** pull request's base branch **cannot be changed**.

So neither half of the obvious fix works on its own. The order that does work:

```sh
# 1. Restore the deleted branch at its original commit.
git push origin <original-sha>:refs/heads/<deleted-branch>

# 2. Reopen the pull request — now possible, its base exists again.
# 3. Change its base to develop.
# 4. Delete the restored branch. Nothing targets it now, so this is harmless.
```

Steps 2 and 3 must be separate calls. A single call that both reopens and
retargets is rejected, because the base change is validated while the pull request
is still closed.

The original commit SHA is recoverable from the merged pull request's head, from
the local clone, or from the repository's events — check before deleting a branch,
not after.

## Repository settings

The repository's GitHub settings enforce part of this procedure, and are
recorded in `ETB-SUP8-001 §5.5`:

- `main` and `develop` reject direct pushes, force pushes and deletion. A
  change reaches them only through a pull request whose required checks pass:
  `pytest (3.8)`, `pytest (3.9)`, `pytest (3.12)`,
  `pytest (3.14, Windows)`, `pylint`,
  `Embedded C standard` and `Simulated bench`. A pull request into `main`
  also needs `Release records`, through a ruleset on `main` alone, because
  that workflow runs only for pull requests into `main` (#433).
- A pull request needs 0 approvals: the merge itself is the review and approval
  (see [Review, approval and merging](#review-approval-and-merging)).
- Merge commits are the only merge method. Squash and rebase are switched off.
- Release tags `v*` cannot be deleted or moved once pushed (tag ruleset).
- **Merging a pull request deletes its head branch automatically.** In a stack,
  retarget the next pull request to `develop` *before* merging its predecessor,
  as step 2 above already requires, or the deletion may close it.
- A Dependabot pull request may open against `main`. Retarget it to `develop`
  before merging.

Read the settings back through the API before relying on them. If a setting is
changed, change `ETB-SUP8-001 §5.5` with it.

## Generated outputs: the wiki and the home page

The GitHub wiki and the `gh-pages` branch (the home page served by GitHub
Pages) are generated from the repository by `scripts/publish_docs.py` and
published from `main` by `.github/workflows/wiki_publish.yml` and
`pages_publish.yml` (`ETB-SUP8-001 §5.8`, #184).

- **Never edit them by hand, and never push to them from a session.** The next
  run overwrites a hand edit, and anything pushed before a release describes
  work that is not in `main`.
- To change a wiki page, change the document in `docs/` (or the README); to
  change the page layout, change the generator and its test
  (`tests/test_publish_docs.py`). The change reaches the wiki at the next
  release.
- To look at the output, run the generator into a temporary directory:
  `python scripts/publish_docs.py wiki <dir>` or `... home <dir>`.
- The wiki push uses the `WIKI_TOKEN` secret, because the default
  `GITHUB_TOKEN` cannot push to a wiki.

## Verify, don't assert

The retarget trap above is one instance of a general failure this project has
recorded as **ETB-RISK-004**: stating how a tool behaves from memory instead of
checking it.

State platform behaviour only after verifying it in the current session, against
the API or the live configuration. If something cannot be verified, say that it is
unverified. A confident wrong answer about tooling costs more than an admitted gap,
because it gets acted on.

## Using the bench

Read [`docs/User_Manual.md` §8](docs/User_Manual.md#8-for-claude-code-sessions)
first. It says where the bench facts live and what must never be done on the
real bench. It does not change the procedure in this file.

## Related

- `ETB-SUP8-001 §5` — Configuration Management Plan. Carries this procedure in
  ASPICE form, including the 2026-09-20 retargeting observation. That section and
  this file are one configuration item in two places: change them together,
  never one alone.
- `ETB-RISK-004` — the risk this file's last section mitigates.
