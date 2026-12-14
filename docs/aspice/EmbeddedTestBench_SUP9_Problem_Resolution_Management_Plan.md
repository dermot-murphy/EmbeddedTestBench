<img src="../../assets/brand/svg/logos/embeddedtestbench-logo-compact.svg" alt="Embedded Test Bench" width="240">

# Problem Resolution Management Plan

*Automotive SPICE® PAM v4.0 | SUP.9 — Problem Resolution Management*

---

## 1. Document Identification & Control

| Field | Value | Field | Value |
|---|---|---|---|
| **Document ID** | ETB-SUP9-001 | **Version** | [latest, §2](#2-revision-history) |
| **Project** | Embedded Test Bench | **Date** | [latest, §2](#2-revision-history) |
| **Status** | [by location, ETB-SUP1-001 §6.3](EmbeddedTestBench_SUP1_Quality_Assurance_Plan.md#63-document-status) | **Classification** | Internal |
| **Author** | Claude | **Reviewer** | Dermot Murphy |
| **Approver** | Dermot Murphy | **Related Process** | SUP.9 |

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
| 0.6 | 2026-11-17 | Claude | #371: the Status cell links to the status rule, ETB-SUP1-001 §6.3. A document's status follows from where it is in the repository (Released, Agreed, In review, In work) and is not written in by hand. |
| 0.7 | 2026-11-17 | Claude | #377: Referenced Documents cite each controlled document at the version of its last numbered revision row, kept by `scripts/doc_versions.py` (ETB-SUP8-001 §6.2). |
| 0.8 | 2026-11-17 | Claude | #375: the plan follows the practice. §5 records severity by `severity: S1` to `S4` label and priority by milestone; §5.1 authorises urgent resolution of an S1; §5.2 alert notifications. §6 - a problem is an issue labelled `bug`, its ID the issue number. §7 - each state as the issue shows it. §9 - trend analysis per milestone and release, the first in §9.1. Review round 1 (PR #389): pattern 3 lists #177, #178, #259 and #349; the cause counts are reconciled; the current milestone is defined. |
| 0.9 | 2026-11-17 | Claude | #403: §9.1 records that the `severity:` labels were applied to the 39 closed `bug` issues, matching the table; it no longer says they were not. |
| 0.10 | 2026-12-03 | Claude | #423: §5.1 - a period with no S1 is recorded in the trend analysis, and the S1 and alert rules are then rated on the rule as defined, on the owner's decision of 2026-12-03 (#380). §6 - the fixing pull request carries the problem's labels. |
| 0.11 | 2026-12-04 | Claude | #427: §9.1 pattern 2 - #384 was raised after the tag, and its cause was load timing in the test, not Windows (PR #409). |
| 0.12 | 2026-12-04 | Claude | #449: §5.2 - the S2 alert not raised for #419, #427 and #432 is accepted by ETB-DEV-006, and recorded in the `v0.04.0000` trend analysis; the rule applies in full from 2026-12-04. |
| 0.13 | 2026-12-04 | Claude | #449, on the owner's instruction of 2026-12-04 ("Adjust the wording"): §5.2 - a raised problem is alerted by the session that raises it telling the owner, with the issue number. GitHub's new-issue notification is not counted: sessions open issues through the owner's account, and whether GitHub notifies a user of their own issue is not verified. |
| 0.14 | 2026-12-04 | Claude | #449, review round 2 (PR #450), S1, on the owner's instruction of 2026-12-04 ("Yes add"): §5.2 - the in-session alert is recorded on the issue in a comment, `Owner told in the session, YYYY-MM-DD`. Round 3 (F1): the placeholder is in a code span with a date format, because GitHub dropped `<date>` as an HTML tag. |
| 0.15 | 2026-12-07 | Claude | #410: §9.1 - the trend analysis of the release `v0.04.0000` (RR5): 14 problems, no S1, the S2 alerts not performed for #419, #427 and #432 (ETB-DEV-006, #446), and the open #452 (ETB-DEV-007). |
| 0.16 | 2026-12-07 | Claude | #410: §9.1 `v0.04.0000` - #403 is counted (15 problems, S4 3), after the `bug` label was added on the owner's instruction of 2026-12-07 (ETB-SUP1-003 §5.2, F3). |
| 0.17 | 2026-12-07 | Claude | #410, review round 1 (PR #453): F13, §9.1 `v0.04.0000` gave the end of the period as 2026-12-07 19:28 UTC, when the record was read, but counts #403, labelled `bug` at 19:43:24 UTC. The `bug` issues were read again from GitHub at 2026-12-07 20:23 UTC, with the same result (15 raised, 14 closed, #452 open, 54 in all), and that is now the time given. F14, #403 is added to the problems that give no cause as such, as its row says. F15, §3.2 adds the documents §9.1 cites: ETB-SUP1-003, ETB-MAN3-001, ETB-SVD-001, ETB-DEV-005, ETB-DEV-006, ETB-DEV-007, ETB-SWE3-001 and ETB-DOCK-001. |
| 0.18 | 2026-12-07 | Claude | #380: re-audit of v0.04.0000, AUD-v0.04-13 - §9.1 `v0.04.0000`, a dated addition to the release record, not a rewrite of it: the causes of #396, #403, #445 and #446 were recorded on the issues after closure on 2026-12-07, on the owner's instruction, after the re-audit found them missing; "Causes recorded late" says so, and each of the four rows gives its cause, marked as recorded after closure. |
| 0.19 | 2026-12-14 | Claude | #488: §9.1 - the problem trend analysis of `v0.05.0000` (RR5): 9 problems raised, none S1 or S2; #489 open; 7 closed with no cause stated as such. |
| next | 2026-12-14 | Claude | #488: §9.1 `v0.05.0000` - a dated addition, not a rewrite: the causes of #457, #458, #465, #471, #472, #480 and #481 were recorded on the issues after closure on the owner's instruction of 2026-12-14; the table's cause cells give them, each marked so. |

---

## 3. Purpose & Scope

### 3.1 Purpose

This plan says what counts as a problem in Embedded Test Bench, how problems are recorded,
classified, resolved and closed, and what may never be done to make one go away.

### 3.2 Referenced Documents

| Document ID | Title | Version |
|---|---|---|
| ETB-SUP1-001 | Embedded Test Bench Quality Assurance Plan | 0.13 |
| ETB-SUP8-001 | Embedded Test Bench Configuration Management Plan | 0.45 |
| ETB-SUP10-001 | Embedded Test Bench Change Request Management Plan | 0.9 |
| ETB-MAN5-001 | Embedded Test Bench Risk Management Plan | 0.22 |
| ETB-TMPL-001 | Embedded Test Bench Work Product Review Record — Template | 0.9 |
| ETB-SUP1-003 | Embedded Test Bench Process Quality Assurance Record | 0.7 |
| ETB-MAN3-001 | Embedded Test Bench Project Management Plan | 0.17 |
| ETB-SVD-001 | Embedded Test Bench Software Version Description | 0.17 |
| ETB-DEV-005 | Embedded Test Bench Deviation Record — Integration and Qualification Cases Realised in Part | 0.3 |
| ETB-DEV-006 | Embedded Test Bench Deviation Record — Problem Alerts Not Raised for Three S2 Problems | 0.4 |
| ETB-DEV-007 | Embedded Test Bench Deviation Record — Dependabot Still Ignores CStyleCheck | 0.4 |
| ETB-SWE3-001 | Embedded Test Bench Software Detailed Design | 1.127 |
| ETB-DOCK-001 | Embedded Test Bench Bench Tools in a Container: Investigation and Recommendation | 0.8 |

### 3.3 Scope

Problems found anywhere: in the code, the firmware, the documents, the bench
specifications, the CI workflows, or in an instrument's behaviour that Embedded Test Bench
must accommodate.

---

## 4. What Is a Problem

A problem is any observed difference between what Embedded Test Bench does and what its
documents say it does, or any observation that a Embedded Test Bench result cannot be
trusted. Specifically:

| Kind | Examples |
|---|---|
| Functional defect | A driver returns a wrong value; a limit compares the wrong way round |
| Evidence defect | A report omits an instrument identity; a simulated run is not labelled as such |
| Document defect | A requirement contradicts another; the design describes an interface that does not exist |
| Process defect | A change merged with a red build; a document not updated with its code |
| External behaviour | An instrument does something its documentation does not describe |
| Test defect | A test passes when the thing it tests is broken; a test asserts the simulator |

A **failing test is a problem**, always. It is never an infrastructure flake
until that has been shown, and showing it means identifying what failed and why
it was unrelated to the change.

---

## 5. Classification

| Severity | Meaning | Response |
|---|---|---|
| S1 Critical | A measurement produced by Embedded Test Bench could be wrong and be believed | Stop other work; fix before anything else is merged |
| S2 Major | A documented capability does not work, or evidence is missing from a result | Fix before the affected capability is used or released |
| S3 Minor | Incorrect but not misleading; a workaround exists | Scheduled against a milestone |
| S4 Cosmetic | Wording, formatting, a broken link | Fixed opportunistically |

| Priority | Meaning |
|---|---|
| P1 | Blocking work now |
| P2 | Needed for the next milestone |
| P3 | Whenever convenient |

Severity is about consequence and is not negotiable. Priority is about order of
work and is the project lead's call.

Severity is recorded on the issue with one of the labels `severity: S1` to
`severity: S4`, set when the problem is raised and changed, with the reason in a
comment, if the analysis shows it was wrong. Priority is recorded by the
issue's milestone (ETB-MAN3-001 §7): a P1 problem is in the current milestone (the open GitHub milestone with the earliest due date, ETB-MAN3-001 §7.1)
and named in the plan (§11), and P2 and P3 are in the next milestone or none.

### 5.1 Urgent Resolution (S1)

An S1 problem stops other work. When one is raised:

1. it is labelled `severity: S1` and pinned on the repository's issue list;
2. no other pull request is merged into `develop` or `main` until it is resolved,
   except one that resolves it or one the owner instructs, with the reason on
   the S1 issue;
3. any bench result that the defect could have made wrong is listed on the issue,
   and each is rerun or withdrawn before the issue closes.

The owner authorises the urgent action by instructing the fix. The session
records that instruction on the issue, quoting it with its date. An S2 problem
in a released baseline is handled the same way through a hotfix
(ETB-SUP8-001 §5.6).

**A period with no S1.** When no S1 problem occurs between two releases, the
release's trend analysis (§9.1) says so. The urgent-resolution rule of this
section and the alerts of §5.2 are then rated in an audit on the rule as
defined, with that absence recorded, since there was nothing to act on (the
owner's decision of 2026-12-03, #380).

### 5.2 Alert Notifications

| Event | Alert | Who receives it |
|---|---|---|
| A problem is raised | The issue is open in the repository's issue list. The session that raises it tells the owner, in the session, with the issue number, and records that on the issue in a comment reading `Owner told in the session, YYYY-MM-DD`, with the date it was told, so the alert leaves a record. GitHub's own new-issue notification is not counted as the alert: Claude Code sessions open issues through the owner's account, and GitHub's notification settings list email for "Your own updates" as an option, so whether it reaches the owner is not verified (2026-12-04) | The owner |
| `severity: S1` or `severity: S2` is applied | The issue is pinned, and a comment states the severity and what is affected | The owner, and every session that reads the open issues |
| A required check fails on `develop` or `main` | GitHub's failed-workflow notification for the run | The owner |
| A problem is found in a released baseline | The issue names the tag; ETB-SVD-001 lists it as a known problem in the next release | Readers of the release |

The S2 alert was not raised for #419, #427 and #432. Those three misses are
accepted by ETB-DEV-006 and recorded in the trend analysis of `v0.04.0000`
(§9.1). The rule applies in full from 2026-12-04 (#446).

---

## 6. Problem Record

A problem is recorded as a repository issue labelled `bug`. Its ID is the issue
number, `#n`, and the pull request that fixes it carries the same `bug` and
`severity:` labels (ETB-SUP8-001 §5.9); there is no separate ETB-PR-nnn number, and no copy is kept under
`docs/aspice/`. A problem found during a review is raised in the review (the QA
review on the pull request, ETB-SUP1-001 §6.5, or ETB-TMPL-001 §7), and as an
issue when it is Critical or Major. The issue carries the fields below: in its
body when it is raised, and in comments as the analysis and resolution happen.

| Field | Content |
|---|---|
| **Problem ID** | The issue number, `#n` |
| **Raised by / date** | |
| **Found in** | Revision, document ID and version, or bench run |
| **Severity / Priority** | The `severity:` label and the milestone (§5) |
| **Observed** | What happened, verbatim where possible — output, failing assertion, instrument reply |
| **Expected** | What should have happened, and which requirement says so |
| **Reproduction** | The exact steps or command; "intermittent" is recorded as such with the frequency observed |
| **Analysis** | The cause, once known — not the symptom |
| **Resolution** | The change made, by revision |
| **Verification** | The test that now fails without the fix |
| **Related** | Risk ID if it materialised a risk; change request ID if one was needed |

---

## 7. Lifecycle

Each state is read from the issue as GitHub holds it, so no state is recorded by
hand that the tracker already shows.

| State | How it shows on the issue | Exit |
|---|---|---|
| Open | Open; no cause stated yet | A comment states the cause (Analysis) |
| Analysed | Open; the cause is stated and the severity label is confirmed | A pull request is linked |
| In progress | Open, with a linked open pull request | The pull request merges |
| Resolved | The linked pull request is merged, with a test that fails without the fix | Verified on the affected configuration |
| Closed | Closed as completed, with a closing comment naming the merged pull request and the test (Verification) | — |
| Rejected | Closed as not planned, with the reason in a comment | — |
| Deferred | Open, labelled `blocked`, with the reason and the milestone in a comment | Picked up at that milestone |

A problem fixed by the pull request that closes it is Resolved and Closed in one
step. Its closing comment is then the verification record.

A problem is closed only when there is a test that would catch it again. A fix
without such a test leaves the problem free to return unnoticed, which is the
same as not having fixed it.

---

## 8. Prohibited Resolutions

None of the following closes a problem:

1. Skipping, `xfail`-ing, deleting or weakening the test that found it.
2. Re-running CI until it passes, without identifying why it failed.
3. Widening a tolerance so a measurement fits, unless the wider tolerance is
   justified against the instrument's specification and the requirement is
   changed to match, through ETB-SUP10-001.
4. Recording an unexplained failure as a flake.
5. Changing the document to match the code when the code is what is wrong.

Item 5 has a legitimate mirror image: when the *document* is wrong, changing it
is the correct fix — and it goes through the same record, so the decision about
which was wrong is visible.

---

## 9. Trend Analysis

At each milestone and each release the open and closed problems are looked at
together for patterns: repeated problems in one element, repeated problems of
one kind, problems found late that earlier checks should have caught. A pattern
is treated as a defect in the process and raised against this plan or
ETB-SUP1-001, not as a run of bad luck. The analysis is recorded in §9.1, one
entry per milestone or release, newest last.

### 9.1 Trend Analyses

#### Release `v0.03.0000` (2026-11-17, #375)

The first trend analysis, covering every problem recorded up to the release: the
39 issues labelled `bug`, all closed. Before #375 only 5 of them stated a
severity, all as words ("Major", "Minor"), and 35 stated their cause in the
issue or its comments. Of the other four, the cause of two came from the
fixing pull request (#33, #79), and two are not determinable (below). The
severity and the cause of each are therefore
assigned here, after the fact, from the issue, its comments and the pull
request that fixed it. Where the record does not show the cause, that is said.
On 2026-11-17, on the owner's instruction, each of these closed issues was
given the `severity:` label this table assigns it (#403); the labels read back
from GitHub match the table. This table remains the record of why each
severity was assigned.

| Measure | Count |
|---|---|
| Problems | 39, all closed |
| By severity | S1 5, S2 16, S3 18, S4 0 |
| By kind | Functional 31, External behaviour 3, Test 2, Process 1, Document 1, Evidence 1 |
| By element | Nordic dongle driver 9, J-Link driver 7, dongle firmware 7, S2-LP driver 4, Kepler plugin and specifications 4, core, scripts and tests 4, GPD-3303D 2, TTi 1604 1, procedure 1 |
| Cause not determinable from the record | 2 (#237, a sensor firmware defect moved to Jira; #305, the "Permission denied" is unverified) |

**Patterns.**

1. **First contact with hardware.** At least ten problems are a driver or its
   simulator built on the same wrong assumption about an instrument, which
   passed every test until it met the real one: #30, #38, #61, #64, #69, #76,
   #177, #179, #256 and #314. Three of the five S1 problems (#76, #178, #256)
   are in this group or next to it. The control already in place is to treat a
   simulated pass as unconfirmed (ETB-SUP1-001 §7, ETB-RISK-001) and to run the
   driver on the bench before relying on it. The pattern says that control is
   the one that finds these. No change to this plan follows; the SYS.4 and
   SYS.5 hardware runs (#362, #363) are where it acts.
2. **Windows only.** Four problems appeared only on Windows: #79, #81, #214 and
   #305. A fifth, #384, was raised on 2026-11-17, after the tag; its cause was
   later found to be load timing in the test, not Windows (PR #409, #427). CI
   runs on Linux only, and the bench PC runs Windows. Corrective action: a
   Windows leg in CI is proposed on #385.
3. **GDB Server state hidden from GDB.** #177, #178, #259 and #349 are each the
   J-Link driver trusting GDB's view of the target after a `monitor` command, or
   an attach, that GDB does not see. They are fixed one at a time. ETB-SWE3-001's J-Link design is
   where the rule belongs, and it is carried there by #367.

| Problem | Severity | Kind | Element | Cause | Fixed by |
|---|---|---|---|---|---|
| #30 | S3 | Functional | firmware/nordic_dongle/ses (SES project, flash_placement.xml); docs/ble/BLE_Dongle_Notes.md | The SES project had never been built, since CI builds only the Makefile: no solution-level configurations, a project macro overriding -D SDK_ROOT, missing log include paths, a flash_placement.xml not matching SES linker conventions, no thumb_crt0.s or hex output, and an int-only printf. Fixed by PR #31 (c1a84db). | #31 |
| #32 | S2 | Functional | firmware/nordic_dongle/scripts/package_dfu.bat, package_dfu.sh; firmware/nordic_dongle/Makefile; docs/ble/BLE_Dongle_Notes.md | The scripts, Makefile and notes used SoftDevice ID 0xCA, which nrfutil lists as S140 7.0.1; S140 7.2.0 is 0x100. Fixed by PR #35 (c67d955). | #35 |
| #33 | S3 | Functional | firmware/nordic_dongle (bootloader_enter_dfu, command_dfu) | From PR #37: the PCA10059 open bootloader in SDK 17.1.0 is built with NRF_BL_DFU_ENTER_METHOD_PINRESET 1 and GPREGRET 0, so it ignored the 0xB1 written to GPREGRET; and one cdc_acm_process() pass only starts the USB transfer, so the reset lost the reply. Fixed by a pin reset via P0.19 and a bounded reply flush (PR #37, bb12beb). | #37 |
| #34 | S3 | Functional | firmware/nordic_dongle/include/firmware_version.h | The fallback build stamp '"local:" __DATE__ " " __TIME__' contains spaces, and the host splits reply fields on spaces. Fixed by PR #36 (2858526). | #36 |
| #38 | S2 | Functional | firmware/nordic_dongle/src (main.c, nus_client.c) | Nothing called ble_db_discovery_start() on BLE_GAP_EVT_CONNECTED, so discovery-complete never arrived (unit tests faked that event); once discovery was started a second cause appeared: events were forwarded by hand to modules that register their own observers, so each GATT response was handled twice. Fixed by PR #41 (807852f). | #41 |
| #39 | S3 | Functional | firmware/nordic_dongle/src/nus_client.c (nus_client_connect) | The connect scan used scan_params.timeout = 500 (5 s) and a window of 80 in an interval of 160 (50 % duty), too short for sensors advertising up to 9 s apart, and the host could not set the timeout. Fixed by PR #43 (3ed29e6). | #43 |
| #40 | S2 | Functional | benchtools/instruments/nordic_dongle/dongle.py (NordicDongle.open_link) | open_link raised without sending disconnect when the link never reached ready, and it waited its full timeout and used the 'linked but not ready' message even when the dongle had reported +disc with no +conn linked. Fixed by PR #42 (777f269). | #42 |
| #50 | S3 | Functional | benchtools/instruments/nordic_dongle/script.py (_cells) | _cells() split a table row on every '\|' (stripped.split('\|')), so an escaped '\\|' still split the cell. Fixed by splitting only on unescaped pipes (PR #55, 9629931). | #55 |
| #51 | S2 | Evidence | benchtools/instruments/nordic_dongle (run_script, NordicDongle.is_linked); event log (BLE-FR-115) | run_script read dongle events only while a step waited for its own reply, so a +disc during a delay or between steps went unnoticed, no DISCONNECT event was logged, and is_linked was never cleared. Fixed by PR #58 (2051d83). | #58 |
| #61 | S2 | Functional | benchtools/instruments/gpd3303d (driver, simulator); serial transport | The driver and simulator were written from assumptions rather than the V1.09 supply: reply terminator \r not \n, STATUS? as spaced fields plus two legend lines, output on bit 6, tracking bits in the opposite order, and 0.1 V / 0.01 A read-back resolution against a 50 mV regulation tolerance. Fixed by PR #62 (7708be3). | #62 |
| #64 | S3 | Document | PSU-FR-002, PSU-FR-003; TB-SWE3-001; READMEs; GPD-3303D notes; GPD-3303D simulator | Requirements, design, docs and simulator were written assuming the supply clamps an out-of-range setting; the V1.09 supply keeps the setpoint and reports 'Data out of range.' (and read-back resolution is 0.1 V, contradicting PSU-FR-003's equality). Corrected by PR #65 (3506aea). | #65 |
| #69 | S2 | Functional | benchtools/instruments/jlink (GdbServer, find_gdb, JLinkProbe, CLI) | Written and tested only against a simulator: the spawned server used -singlerun and exited after the TCP readiness probe, find_gdb accepted a non-ARM gdb, only PATH was searched, no erase command existed, and the GDB Server halts on attach while -target-detach does not resume. Further hardware faults (flash erase reported O.K. while firmware ran, MI parser, structure values, UICR ID erased by the HEX) were fixed on the way. Fixed by PRs #72 and #73. | #72, #73 |
| #76 | S1 | Functional | benchtools/instruments/s2lp (driver, reply parser, register map); docs/s2lp/S2LP_Devkit_Notes.md | The driver was written against ST's published CLI source and a simulator and had never been run on a kit, so it assumed tag names, number formats, a board identification reply, a millisecond timer and gap-free capture that the real firmware does not provide. Fixed, with further hardware faults (nIRQ routing, PN9 TX source, port timeout), by PR #78 (44a06c0). | #78 |
| #79 | S3 | Functional | benchtools/core/transport (ProcessTransport.read_message); tests/test_layering.py | From PR #92: on Windows a child's text-mode stdout ends lines with CR LF and ProcessTransport split on LF, returning b'done\r'; and the layering test's pre-3.10 standard-library fallback looked only under Lib, while Windows extension modules such as select live in DLLs. Fixed in the transport and the helper (PR #92, 0027d12). | #92 |
| #81 | S3 | Functional | scripts/lint.py (key_of) | key_of keyed findings on pylint's path, which has backslashes on Windows, while .pylint-baseline.json uses forward slashes, so no finding matched its baseline entry. Fixed by normalising the path to POSIX form (PR #91, d759034). | #91 |
| #99 | S2 | Functional | benchtools/instruments/s2lp (prepare_traffic, receive set-up) | Stopping a receive leaves an interrupt pending in IRQ_STATUS, holding the active-low nIRQ line (GPIO3) low, so the firmware never sees the falling edge it waits for; prepare_traffic cleared IRQ_STATUS only once per session. Fixed by clearing IRQ_STATUS and checking the line before every send and receive (PR #100, 148fc41). | #100 |
| #108 | S2 | Functional | benchtools/instruments/jlink/rtt.py (RttClient._pump) | _pump runs on both the reader thread and the caller's thread and called self._backend.rtt_poll() before taking self._lock, so two pumps could poll at once and the simulator's check-then-pop drain raised. Fixed by polling under the lock (PR #107, 67ba78e; D-42). | #107 |
| #109 | S3 | Process | Configuration management procedure (CLAUDE.md / ETB-SUP8-001 section 5); main branch | PR #106 was merged into main (a9c813f) although work merges to develop first, putting a second, independently written TTi 1604 driver on main. Why its base was main is not recorded beyond the rule being broken (the rule was then written down by #113). Reverted by PR #110 (a110e95). | #110 |
| #124 | S3 | Functional | benchtools/instruments/nordic_dongle/cli.py (_select, _cmd_cmd) | _select scanned with a substring name filter but then called dongle.select(), whose find_sensor matches names exactly and treats a non-match as an address; _cmd_cmd never read args.addr. Fixed by resolving names and fragments through select_by_name and honouring --addr (commit e24ee5c, PR #125). | #125 |
| #177 | S2 | Functional | benchtools/instruments/jlink/probe.py (JLinkProbe.reset) | reset(halt=False) sent 'monitor reset 0' and nothing resumed the core, because SEGGER's GDB Server halts after any monitor reset; the simulator had modelled reset 0 as reset-and-run since D-39, which hid it. Fixed by resuming with -exec-continue after the reset (PR #212, ba8932a). | #212 |
| #178 | S1 | Functional | benchtools/instruments/jlink/probe.py (JLinkProbe.reset) | reset() resets and halts through GDB Server 'monitor' commands that GDB does not see, so GDB kept its pre-reset register cache; confirmed on the bench (monitor reg pc gave 0xA80 while GDB returned the old PC). Fixed by 'maintenance flush register-cache' after every reset (PR #213, c125230). | #213 |
| #179 | S2 | Functional | benchtools/instruments/s2lp (restore_defaults, power_cycle, receive set-up) | The issue's suspected cause (the transmit) was wrong: the defaults reset before the receive put GPIO3_CONF back to 0xA2 (a GND output) and IRQ_MASK to 0 while the driver still trusted the interrupt routing from the earlier send, shown on the kit with no transmit. Fixed by having both resets make the next send or receive route the interrupt again (PR #278, ef3e7d23b). | #278 |
| #180 | S3 | Functional | benchtools/instruments/nordic_dongle (NordicDongle.open_link) | open_link made a single attempt, while a command document's connect step already retried up to three times, so the two paths into a link differed. Fixed by a bounded 0x3E retry shared through CONNECT_ATTEMPTS, each attempt logged (PR #234, c91e95d). | #234 |
| #181 | S2 | External behaviour | benchtools/instruments/tti1604 (select_hertz, measure); TTi 1604 multimeter | The meter's behaviour was unhandled: in Hz with no signal it sends no frames and ignores every key over the link until V is pressed on the front panel, and on open ohms it sends six blank frames over 2.8 s while auto-ranging; the driver confirmed a mode only from frames and the test read a single frame. Fixed by waiting past blank frames and reporting the Hz stall (PR #317, b197cd0). | #317 |
| #214 | S3 | Functional | benchtools/instruments/nordic_dongle (NordicDongle.sample_command); tests/instruments/nordic_dongle/test_sampling.py | sample_command scheduled commands from time.monotonic(), which on Windows CPython before 3.13 is GetTickCount64 with 15.625 ms resolution, and did not repeat a sleep that ended early. Fixed by timing with perf_counter and sleeping until each command is due (PR #227, 2e7550d). | #227 |
| #236 | S3 | External behaviour | Kepler sensor firmware (innovateuk-sensor, APP_Normal_RadioVersionStringBuild); specs/kepler_version.yaml | The V11 firmware builds the VERSION frame's version field with '%s %s' from API_PARAM_VERSION and API_PARAM_SHA, carried over from V10.01.2000's APP_Normal_RadioAction, although V11 also writes the SHA to its own field. Moved to Jira TX-1052; no ETB pull request is in the record. | none (sensor firmware, Jira) |
| #237 | S3 | External behaviour | Kepler sensor firmware (innovateuk-sensor), BLE advertising name | Not determinable from the record: the issue says where the cut happens is not known (lack of room in the advertising packet is suspected but unchecked), and it was moved to Jira TX-1053 as a sensor firmware defect with no ETB change. | none (sensor firmware, Jira) |
| #251 | S2 | Functional | benchtools/instruments/nordic_dongle (open_link, _disconnect, DISCONNECT_EVENT_TIMEOUT); firmware/nordic_dongle/src/nus_client.c | A race: after a sensor reset the dongle reports +disc only at the 4 s supervision timeout, but the driver waited 2 s, so the late event stayed unread and the next open_link took it as its own failure; the firmware's disconnect could not cancel a pending connect (no sd_ble_gap_connect_cancel), so later connects got err 10 and the pending connect linked unseen. Analysed and confirmed on hardware in the issue comments; fixed in firmware 1.5.0 and the driver (PR #257, 623cf8c). | #257 |
| #256 | S1 | Functional | firmware/nordic_dongle (Makefile nano.specs; 64-bit printf formats) | The firmware formatted 64-bit values with %llu while the Makefile links newlib-nano (--specs=nano.specs), whose printf has no long long support; host unit tests link a full C library and the bench dongle ran an SES build, so nothing caught it. Fixed by timestamp_format_us() for all 64-bit output and a CI guard against long long conversions (PR #258, a7a62bb). | #258 |
| #259 | S3 | Functional | benchtools/instruments/jlink/probe.py (flash, reset) | flash() called reset(halt=True), and reset() sent 'monitor reset' without interrupting a running core; the GDB Server refuses monitor commands while the core runs. Fixed by halting through -exec-interrupt before any monitor command, and before load (PR #262, 7e9c9a9). | #262 |
| #271 | S2 | Functional | benchtools/instruments/nordic_dongle (send_package DFU client) | The client did not check Packet Receipt Notifications against what it had sent, found a lost 20-byte piece only at the object's checksum, and had no recovery. The loss came about 0.2 s after a data object's create, inferred (not traced in the bootloader) to be writes arriving during the flash page erase. Fixed by checking every receipt and resending the image with a pause after each data create, bounded and logged (PR #272, hotfix v0.02.0001). | #272 |
| #275 | S3 | Functional | benchtools/instruments/nordic_dongle (send_package, _open_dfu_link) | #244 (37e9939) added send_package with its own connect, _open_dfu_link, without the bounded 0x3E retry that open_link has had since #180 (d31d608). Fixed by routing it through the same retry loop (PR #276, hotfix v0.02.0002). | #276 |
| #293 | S2 | Functional | benchtools/instruments/s2lp/traffic.py (kepler_frame, _stream_batch); MockTransport | When a call returned, _stream_batch's finally stopped the board and any reports arriving with the stop were logged and dropped, so the next call started with nothing (confirmed in code, on the simulated kit and on hardware); MockTransport also discarded undelivered simulator output on the stop write. Fixed by setting those frames aside for kepler_frame(since_last=True) (PR #298, c552778); the remaining 26-27 ms deaf gap was split to #299. | #298 |
| #305 | S3 | Test | tests/test_doc_versions.py (TestMergeDriver); scripts/doc_versions.py (_conflict_style) | The underlying 'Permission denied' writing .git/objects is not determinable from the record: it is stated as unverified (a scanner holding new object files is suspected, and it was reproduced outside pytest on a plain git add). The test's own weakness is recorded: repository() ran git setup with check=False. PR #310 (67212eb) checks setup, retries refused object writes, and gives _conflict_style the merged file's folder. | #310 |
| #313 | S2 | Functional | plugins/kepler/decoder.py (LAYOUTS) | LAYOUTS held only the V11 TWF layout (type version 1, 100 bytes); a type-version-0 frame fell back to it (#287), so the 96-byte V10.00 frame was rejected as too short. Fixed by adding the V10.00 layout taken from the V10.00.0000 firmware source (PR #333, 9fe25a0). | #333 |
| #314 | S2 | Test | specs/kepler_version.yaml, kepler_battery.yaml, kepler_temperature.yaml; benchtools/simulated/kepler.py | The specification patterns were written for the V11.00 reply form ('= (\d+)mV'); V11.02 firmware puts a space before the unit (and changes reply case and writes 'Sec'), and the simulated sensor still answered in the old form, which hid it. Fixed with patterns accepting both forms and tests against both (PR #315, 77a0056). | #315 |
| #319 | S3 | Functional | benchtools/core/transport/serial_port.py (SerialTransport._split_baudrate) | _split_baudrate treated a trailing :<digits> as a line rate unless the host name had no dot, so a socket:// URL with an IP address lost its TCP port. Fixed so a pyserial URL keeps its whole text and only a bare port name carries a rate (PR #332, b2417b4). | #332 |
| #349 | S1 | Functional | benchtools/instruments/jlink/probe.py (JLinkProbe.attach, halt) | attach() set _halted=True on the assumption that the GDB Server halts the core on every attach; an attach made after an earlier client's 'monitor go' (which GDB never sees) finds the core running, and halt() then returned early. Fixed by sending 'monitor halt' and flushing GDB's register cache after -target-select (PR #351, 30ba9cb); ETB-DOCK-001 aligned in PR #354. | #351, #354 |
| #352 | S1 | Functional | benchtools/instruments/jlink (JLinkProbe.read_variable) | read_variable read whatever address GDB gave the variable without checking it; a static discarded by the linker keeps a DWARF entry at address 0, so the read returned flash address 0 (the vector table). Fixed by refusing address-0 variables in read_variable, write_variable and variable_address (PR #353, 357774d). | #353 |

#### Release `v0.04.0000` (2026-12-07, #410)

**Period and source.** From the tag `v0.03.0000` (2026-11-17 09:36:12 UTC) to
2026-12-07 20:23 UTC, when the record was last read. The problems are the issues
labelled `bug` that were raised or closed in the period:
`gh issue list --state all --label bug`, filtered on `createdAt` and
`closedAt`. All 15 were raised in the period. No `bug` issue raised before the
tag was closed in it, and none raised before it is open. With the 39 of
`v0.03.0000`, the repository holds 54 `bug` issues. #403 (2026-11-17,
`severity: S4`) had no `bug` label when this record was first drafted; RR1
found that (ETB-SUP1-003 §5.2, F3), and the label was added on 2026-12-07 on
the owner's instruction, so #403 is counted. Times are UTC, read from GitHub
on 2026-12-07.

| Measure | Count |
|---|---|
| Raised | 15: S1 0, S2 3, S3 9, S4 3 |
| Closed | 14: S1 0, S2 3, S3 8, S4 3 |
| Open at release | 1: #452 (S3) |
| Time to close | 7 min (#403) to 25 h 58 min; median 18 h 35 min, between #427 and #415; all 14 within 26 h |
| By kind | Document 5, Functional 3, Test 3, Process 3, Coding standard 1 |
| By element | Controlled documents 4, Nordic dongle host, simulator and firmware 3, J-Link driver 2, dongle and J-Link together 1, serial capture 1, firmware protocol headers 1, process records and tooling 3 |
| Cause not determinable from the record | 1: #452, still under investigation |

**No S1 problem occurred in the period.** No issue labelled `severity: S1` was
raised, and no `severity: S1` label was added to any issue. So the urgent
resolution of §5.1 was not exercised, and it is rated on the rule as defined
(§5.1, the owner's decision of 2026-12-03, #380).

**The S2 alerts of §5.2.** Three S2 problems were raised: #419, #427 and #432.
None of them was pinned or given the alert comment: each has no `pinned` event
in its timeline, and the repository has no pinned issue (read 2026-12-07). On
the owner's decision of 2026-12-04 (#446), "Keep rule, record miss", §5.2 stays
as written, the three misses are recorded here, and ETB-DEV-006 accepts them.
The rule applies in full from 2026-12-04. Since then no S1 or S2 problem has
been raised, and no `severity: S1` or `severity: S2` label has been added to any
issue (the issue events, read 2026-12-07), so no alert has fallen due. The
alert for a raised problem, a comment `Owner told in the session, YYYY-MM-DD`,
was added to §5.2 by #449 (PR #450, merged 2026-12-04 18:13). Of the problems
raised after that merge, only #452 is one. The owner was told of it in the
session that raised it, and the comment `Owner told in the session,
2026-12-07` was added on #452 the same day, after the first draft of this
record found it missing.

**The open problem.** #452, raised 2026-12-07: Dependabot still ignores every
CStyleCheck version above 1.5.1. The unignore issued on PR #222 under #420
(2026-12-03) had no effect, and nothing checked that it had until the
Dependabot run of 2026-12-07. Why is not yet known; the possible causes on the
issue are unverified. No CStyleCheck release is missed today, since the pin is
v2.0.0, the latest. ETB-DEV-007 accepts it for `v0.04.0000` only, on the
owner's instruction of 2026-12-07, and closes with #452.

**Causes recorded late.** #427, #428, #429, #430 and #432 had no cause on the
issue when they were closed. The causes were added on 2026-12-04 under #446,
each marked as retrospective. #396, #403, #445 and #446 state what is wrong but
gave no cause as such when this record was made; the table gave what the record
showed.

*Added 2026-12-07, after the release (#380).* The re-audit of `v0.04.0000`
found those four causes missing (SUP.9.BP2). On the owner's
instruction of 2026-12-07 the causes were recorded on the four issues, after
closure, each in a comment of 2026-12-07 marked as recorded after closure. The
table's cause cells for them now give those causes, each marked so; the rest of
this entry is as it was at the release. RR1's PQ7 checks the `severity:` label,
not the cause, so the release records did not find the gap.

**Patterns.**

1. **Merged without a QA review, then defects found in it.** PRs #405, #406,
   #407 and #416 merged with no QA review on the pull request (#419). The
   retrospective reviews found #427, #428, #429 and #430. Three of those are
   follow-on defects of fixes made in the period: #428 and #429 of #396
   (PR #405), and #430 of #415 (PR #416). The process defect was raised as #419,
   and its corrective action is #423 (PR #424): the review is posted on the pull
   request, its presence on the head is checked before the owner is told
   (CLAUDE.md, Review loop step 4), and PQ4 checks it at each release.
2. **Statements not checked against their source (ETB-RISK-004).** #427 (a
   wrong count of problems, a verification claim with no test), #432 F1 (a
   justification generalised from two cases to twelve) and #445 (counts and
   section references left stale by later changes, items 1, 5 and 8) are each a
   statement written without checking it. #452 is the same failure in another
   form: an action taken, and its effect assumed. The corrective actions are the
   QA review on the pull request (#423) and the mechanical checks of table
   integrity and RTM counts and mirrors (#447, merged 2026-12-04).
3. **Tests that depend on how fast the host runs.** #384 and #411 each failed
   only under load. Each was reproduced, and each test was made independent of
   wall-clock time (PRs #409 and #412). #384 was listed in the `v0.03.0000`
   analysis as Windows-only; its cause was load timing (pattern 2 there). Not
   raised as a process defect: there are two cases, and each was fixed at its
   cause. If a third occurs, it is raised against ETB-SUP1-001.
4. **Patterns of `v0.03.0000` seen again.** A model checked against itself
   rather than against the real thing (pattern 1 there): #429, where the
   simulator did not aggregate `+drop` as the firmware does, and #430 F5, where
   the tests built their lines from the host side. GDB Server state hidden from
   GDB (pattern 3 there): #396 item 3 and #428 F4 (`monitor("go")`). Both were
   fixed in the code: `monitor()` flushes GDB's register cache (#396), and
   `monitor("go")` is refused (#428). No Windows-only problem was raised in the period; the
   Windows CI leg proposed there was added by #385.

| Problem | Severity | Kind | Element | Raised | Closed | Cause | Fixed by |
|---|---|---|---|---|---|---|---|
| #384 | S3 | Test | tests/instruments/serial_capture/test_cli.py | 2026-11-17 | 2026-11-18 | The test assumed the capture outlived the commands; the pattern ends it at about 200 ms, and under load the CLI's `running` check came at 0.2 to 0.5 s. Reproduced: 198 failures in 200 under load. | #409 |
| #396 | S3 | Document | Dongle firmware, simulator and notes (`+drop`); J-Link `timing.py` docstring; J-Link probe (GDB view after `monitor`) | 2026-11-17 | 2026-11-18 | Not stated as such: code, docstrings and notes disagreed, found while writing the dynamic views for #367. Cause recorded on the issue after closure, 2026-12-07: statements about behaviour (the `+drop` event, the TARGET_TIMER docstring, GDB re-synchronisation on only some paths) were written without checking them against the code, and no check compared notes, docstrings or simulator with it (ETB-RISK-004). | #405 |
| #403 | S4 | Document | ETB-SUP9-001 §9.1, the `v0.03.0000` trend analysis | 2026-11-17 | 2026-11-17 | Not stated as such: the sentence that the `severity:` labels were not applied was left unchanged when the labels were applied the same day. Cause recorded on the issue after closure, 2026-12-07: the labels were applied and the record edited as separate actions, with nothing tying the record to the change. | #404 |
| #411 | S3 | Test | tests/instruments/jlink/test_timing.py | 2026-11-18 | 2026-11-19 | The host-clock case measured a real interval; a stall over 10 ms under load made it read as trustworthy. Reproduced 1 in 300 under load. | #412 |
| #415 | S3 | Functional | benchtools/instruments/nordic_dongle/protocol.py (`parse_fields`) | 2026-11-23 | 2026-11-24 | The parser split the whole line on spaces, while the firmware puts `name=` before other fields in `+adv`, `select` and `connect`. | #416 |
| #419 | S2 | Process | QA review loop | 2026-12-02 | 2026-12-03 | Nothing checked that the review was on the pull request: #416's reviews went to the authoring session by message; for #405, #406 and #407 none was asked for. | #424 |
| #425 | S4 | Coding standard | firmware/nordic_dongle and firmware/pico2_test_board `protocol.h` | 2026-12-03 | 2026-12-04 | The members are generated by an X-macro, which CStyleCheck does not expand, so it never saw them break the prefix rule. | #443 |
| #427 | S2 | Document | Controlled documents changed by #405, #406, #407 and #416 | 2026-12-03 | 2026-12-04 | Claims written without checking them against the source, and no QA review before the merge (#419) (retrospective, 2026-12-04). | #440 |
| #428 | S3 | Functional | benchtools/instruments/jlink/probe.py (`halt`, `monitor`) | 2026-12-03 | 2026-12-04 | #396 (PR #405) took the buffered stop only as a state change, and tests covered only stops the driver asked for (retrospective, 2026-12-04). | #442 |
| #429 | S3 | Test | Dongle simulator; firmware `cdc_acm` unit tests | 2026-12-03 | 2026-12-04 | #396 (PR #405) changed the simulator to a delta but not to the firmware's aggregation, and no test drove a refused write; each side verified against itself (retrospective, 2026-12-04). | #441 |
| #430 | S3 | Functional | Dongle host parser (spaced names) | 2026-12-03 | 2026-12-03 | #415 (PRs #416, #418) joined tokens after `name=` without handling `=` in a name part, stripped both ends of the line, and tested only host-built lines (retrospective, 2026-12-04). | #438 |
| #432 | S2 | Document | ETB-DEV-005 §5; ETB-SUP1-001 §6.7 | 2026-12-03 | 2026-12-03 | F1 generalised from two cases to twelve without checking ten; F2: no check ties a criteria list to the places that cite it (retrospective, 2026-12-04). | #424 |
| #445 | S4 | Document | 18 documentation items across SWE, SYS, MAN and SUP documents | 2026-12-04 | 2026-12-04 | Not stated as such: the items show figures and references left stale by later changes, a blank line in a table since #342, and a review finding not carried into a ticket. Cause recorded on the issue after closure, 2026-12-07: no mechanical check tied a figure, reference or table to its source; #447 added those checks. | #448 |
| #446 | S3 | Process | SUP.9 and SUP.10 records | 2026-12-04 | 2026-12-04 | Not stated as such: S2 alerts not performed, causes not recorded, and labels and change request fields missing. Worked on GitHub only. Cause recorded on the issue after closure, 2026-12-07: the rules in force from the 2026-12-03 cut-off were in the plans but not in the steps the sessions followed, and no check or QA criterion looked for them (RR1's PQ7 checks the label, not the cause or the alert). | none (GitHub records) |
| #452 | S3 | Process | Dependabot ignore for `dermot-murphy/CStyleCheck` | 2026-12-07 | open | Not yet known; under investigation (ETB-DEV-007). | open |

#### Release `v0.05.0000` (2026-12-14, #488)

**Period and source.** From the tag `v0.04.0000` (2026-12-07 21:28:00 UTC) to
2026-12-14, when the record was read. The problems are the issues labelled
`bug` that were raised or closed in the period:
`gh issue list --state all --label bug`, filtered on `createdAt` and
`closedAt`. Nine were raised in the period. One raised before the tag, #452,
was closed in it. None raised before the tag is open. With the 54 of
`v0.04.0000`, the repository holds 63 `bug` issues. #199 (raised 2026-10-05,
labelled `hardware`, closed 2026-12-13 by PR #486) describes a problem but has
no `bug` label; it was raised before #389 defined a problem as a `bug` issue
(§6), so it is not counted (RR1, ETB-SUP1-003 §6, observation). Times are UTC,
read from GitHub.

| Measure | Count |
|---|---|
| Raised | 9: S1 0, S2 0, S3 4, S4 5 |
| Closed | 9, #452 among them: S1 0, S2 0, S3 4, S4 5 |
| Open at release | 1: #489 (S3) |
| Time to close | 3 h 39 min (#481) to 47 h 37 min (#480); median 13 h 57 min (#452); all 9 within 48 h |
| By kind (the 10 in the table) | Functional 4, Document 2, Test 2, Process 1, Configuration 1 |
| By element (the 10) | S2-LP kit driver 2, J-Link driver 1, runner event log 1, PPK2 CLI and notes 1, bench documents and specifications 1, qualification scenarios 1, traceability tests 1, Dependabot configuration 1, tracked vendor documents 1 |
| Cause not stated as such on the issue | 7 of the 9 closed: #457, #458, #465, #471, #472, #480, #481 (at the release; recorded after closure on 2026-12-14, see the addition below) |

**No S1 problem occurred in the period.** No issue labelled `severity: S1` was
raised, and no `severity: S1` label was added to any issue. The urgent
resolution of §5.1 was not exercised.

**The S2 alerts of §5.2.** No S2 problem was raised in the period, and no
`severity: S2` label was added, so no alert fell due.

**The open problem.** #489, raised 2026-12-13 by the QS-11 inspection
prepared for #421: five vendor PDF documents are tracked under `docs/`,
against ETB-SYS2-093. QS-11 cannot pass ETB-SYS2-093 while they are tracked.
It is not fixed in this release: a release branch carries fixes only, and
the fix needs a decision on what replaces the files. It is open for a later release.

**Causes not stated as such.** Seven of the nine problems closed in the period
were closed with no comment stating the cause (§7, Analysed): #457, #458,
#465, #471, #472, #480 and #481. Each issue's Problem section and its fixing
pull request show what was wrong, and the table gives that, marked "not stated
as such". #452 and #483 state their cause in a comment. This is the gap that
`v0.04.0000`'s re-audit found (AUD-v0.04-13) recurring: RR1's PQ7 checks the
`severity:` label, not the cause, so no release record or check finds it
before the release.

*Added 2026-12-14, after the release (#488).* On the owner's instruction of
2026-12-14, "Yes add causes", the causes of the seven were recorded on the
issues after closure, each in a comment of 2026-12-14 marked as recorded after
closure. The table's cause cells for them now give those causes, each marked
so; the rest of this entry is as it was at the release.

**Patterns.**

1. **Facts about the bench not kept current.** #471: the J-Link moved from
   5C1712 to 5C168B on 2026-12-04 (Kepler TX-1255), and the documents and
   specifications still named 5C1712, until a hardware run for #239 read the
   probe's UICR on 2026-12-09. #480: the PPK2 notes said the kit keeps its DUT
   power after the port closes, which a run on 2026-12-10 showed to be wrong.
   Both are ETB-RISK-004: a fact recorded once and not checked against the
   instrument again. Both were found by checking the instrument, as
   `docs/User_Manual.md` §8.3 asks.
2. **Serial state left by an earlier session.** #465 (ST's banner left in the
   USB buffer) and #483 (the board left inside ST's receive loop) are the same
   failure: the S2-LP kit probe assumed a clean port. Each was reproduced on the
   bench and fixed at its cause (PRs #484, #485).
3. **Gaps found by the re-audit of `v0.04.0000`.** #457 and #458 are findings
   AUD-v0.04-06 and AUD-v0.04-09 of #380, raised as problems the day of the
   release and fixed the next day.
4. **Evidence that is correct but hard to read.** #472 (a per-image flash time
   that left out the programming) and #481 (BLE replies logged as hex) changed
   no result; each made the evidence harder to check.

| Problem | Severity | Kind | Element | Raised | Closed | Cause | Fixed by |
|---|---|---|---|---|---|---|---|
| #452 | S3 | Process | Dependabot ignore for `dermot-murphy/CStyleCheck` | 2026-12-07 | 2026-12-08 | Likely, not verified by GitHub (comment of 2026-12-08): `@dependabot unignore` acts on the current pull request of a grouped update, and #222 was neither grouped nor open when #420 posted it. | #464 |
| #457 | S3 | Test | ETB-SYS5-001 QS-07 | 2026-12-07 | 2026-12-08 | Recorded after closure, 2026-12-14: #365 changed ETB-SYS2-047 without updating QS-07, the scenario tracing to it; nothing checked that a changed requirement's scenario changed with it. | #461 |
| #458 | S4 | Test | tests/test_traceability.py | 2026-12-07 | 2026-12-08 | Recorded after closure, 2026-12-14: the checks took their file list from `git ls-files`, and every run, local and in CI, was in a clone, so a tree with no `.git` was never tried. | #460 |
| #465 | S4 | Functional | benchtools/instruments/s2lp/kit_firmware.py (probe) | 2026-12-09 | 2026-12-11 | Recorded after closure, 2026-12-14: the probe sent `id` without emptying the receive buffer and wanted the answer at the start of a line; ST's banner, cut short, joined it. The tests' fake transport gave only whole lines. | #484 |
| #471 | S3 | Document | Bench documents and specifications naming the J-Link sensor | 2026-12-09 | 2026-12-10 | Recorded after closure, 2026-12-14: the J-Link's move to 5C168B on 2026-12-04 (Kepler TX-1255) was made outside this repository, which named the J-Link sensor by its ID, not its role; nothing told it or checked the bench. | #478 |
| #472 | S4 | Functional | benchtools/instruments/jlink (gdb backend flash log) | 2026-12-09 | 2026-12-10 | Recorded after closure, 2026-12-14: the clock stopped after GDB's `load`; the GDB Server programs the flash at the following symbol load, outside the clock. No test covered it. | #479 |
| #480 | S3 | Document | docs/ppk2 and the `ppk2 power on` help | 2026-12-10 | 2026-12-12 | Recorded after closure, 2026-12-14: the notes' statement that the kit keeps DUT power after its port closes came with the driver (#342) and was not checked on hardware: nothing was wired to the kit then. The record does not say where it came from. | #487 |
| #481 | S4 | Functional | benchtools/core/events.py (`jsonable`) | 2026-12-10 | 2026-12-10 | Recorded after closure, 2026-12-14: `jsonable` wrote every `bytes` value as hex, with no case for text; the reports record only the measurements, so only the event log showed it. | #482 |
| #483 | S4 | Functional | benchtools/instruments/s2lp/kit_firmware.py (probe) | 2026-12-10 | 2026-12-11 | An earlier session left the board inside ST's receive loop, which reads the port only for `S`; the probe heard nothing for `id` (comment of 2026-12-11). | #485 |
| #489 | S3 | Configuration | Vendor PDF documents under docs/dmm/reference and docs/pico2_test_board/datasheets | 2026-12-13 | open | Not yet stated; found by the QS-11 inspection for #421. | open |

---

## 10. Review & Approval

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
