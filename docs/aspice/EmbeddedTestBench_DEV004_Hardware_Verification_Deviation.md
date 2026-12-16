<img src="../../assets/brand/svg/logos/embeddedtestbench-logo-compact.svg" alt="Embedded Test Bench" width="240">

# Deviation Record — System Integration and Qualification on Hardware

*Automotive SPICE® PAM v4.0 | SYS.4.BP3, SYS.4.BP5, SYS.5.BP3, SYS.5.BP5, GP 2.1.4*

---

## 1. Document Identification & Control

| Field | Value | Field | Value |
|---|---|---|---|
| **Document ID** | ETB-DEV-004 | **Version** | [latest, §2](#2-revision-history) |
| **Project** | Embedded Test Bench | **Date** | [latest, §2](#2-revision-history) |
| **Status** | [by location, ETB-SUP1-001 §6.3](EmbeddedTestBench_SUP1_Quality_Assurance_Plan.md#63-document-status) | **Classification** | Internal |
| **Author** | Claude | **Reviewer** | Dermot Murphy |
| **Approver** | Dermot Murphy | **Related Process** | SYS.4, SYS.5 |

> Reviewer and Approver are the same person; see ETB-DEV-002.

---

## 2. Revision History

| Version | Date | Author | Description of Change |
|---|---|---|---|
| 0.1 | 2026-11-17 | Claude | #362: initial. The SYS.4 integration cases and the SYS.5 qualification of all system requirements on hardware are deferred to `v0.05.0000`, on the owner's decision of 2026-11-17. |
| 0.2 | 2026-12-02 | Claude | #380: §3 - the clauses add GP 2.1.4 (no bench time for SYS.4) and the entry criterion of ETB-SYS5-001 §8, which this deviation also covers; the owner's decision of 2026-12-02 that the gaps it covers are rated F in the re-audit, with this deviation as the evidence. §4 - 73 requirements, not 67, and the nine never qualified on hardware; the bench time and the entry criterion. |
| 0.3 | 2026-12-03 | Claude | #423: §3 and §4 - GP 2.1.4 is widened, on the owner's decision of 2026-12-03 (#380), to the three instruments not available on the bench for every process: the PPK2 with a load, a USB serial adapter, and the TDS3014B. §7 - their availability is a closure condition. Review round 1 (PR #424): §5 and §6 - the justification and a compensating measure for the three instruments; §3 - the disposition names #421. |
| 0.4 | 2026-12-04 | Claude | #445: §5 - 17 of the 24 integration cases have evidence from other bench runs, not 18 (ETB-SIT-23). |
| 0.5 | 2026-12-14 | Claude | #488: extended to `v0.06.0000` at the `v0.05.0000` release review (RR4, ETB-MAN3-002 §7.8), on the owner's decision of 2026-12-13. §3 Disposition and Decided by; §4 the extension, and the owner's statements of 2026-12-13 that the bench will have no USB serial adapter, relay board or TDS3014B, so ETB-SIT-01, -02, -15, -23, QS-04 and QS-13 cannot be performed on it; §7 item 4 cannot be met as written for those instruments, the owner's decision open. |
| 0.6 | 2026-12-14 | Claude | #488: §7 - closure items 1, 2 and 4 narrowed to the instruments the bench has, on the owner's instruction of 2026-12-14: "Narrow ETB-DEV-004 §7 as needed". ETB-SIT-01, -02, -15, -23 and ETB-SYS2-037, -060 to -064 no longer hold the deviation open; item 3 has each release's reports name them as not performed. §3 Decided by. |
| 0.7 | 2026-12-14 | Claude | #488, local review round 4: §4 - the statement on §7 item 4 is put in the past, with a pointer to the narrowing. |

---

## 3. Deviation Summary

| Field | Value |
|---|---|
| **Deviation ID** | ETB-DEV-004 |
| **Severity** | SEV-2 Major, because a system requirement may be released without a hardware result |
| **Standard Clause** | ASPICE PAM v4.0: SYS.4.BP3 (integrate and perform integration verification), SYS.4.BP5 (summarise and communicate results), SYS.5.BP3 (perform verification of the integrated system), SYS.5.BP5 (summarise and communicate results), and GP 2.1.4 (resources for the performance of the process), since no bench time is allocated to SYS.4 for `v0.04.0000` (ETB-MAN3-001 §8.1), and, for every process in scope, since three instruments the release supports are not available on the bench (§4). Also the entry criterion of ETB-SYS5-001 §8: system qualification starts only when every integration case has been performed and passed |
| **Affected Work Products** | ETB-SYS4-001, ETB-SYS5-001, ETB-SYS5-002, ETB-MAN3-001 §7.2 |
| **Disposition** | **Accepted, time-limited**: until the release `v0.06.0000`, the next minor release, with no date (ETB-MAN3-001 §7.1). Extended at the `v0.05.0000` release review (ETB-MAN3-002 §7.8); it was until `v0.05.0000`, planned for 2027-01-19. The cases, the requalification and wiring the instruments are #421 |
| **Decided by** | The owner, 2026-11-17, recorded on #380; widened to the instruments on 2026-12-03 (#380, #423); extended to `v0.06.0000` on 2026-12-13 (#488); §7 narrowed to the instruments the bench has on 2026-12-14 (#488) |
| **Rating in the re-audit** | F. By the owner's decision of 2026-12-02 (#380), a gap this deviation covers is rated F in the re-audit of #380, and this deviation, not a performance record, is the evidence for that rating |

---

## 4. Non-Conformance Description

For the release after `v0.03.0000` (`v0.04.0000`):

- **SYS.4:** the integration cases of ETB-SYS4-001 §5 (ETB-SIT-01 to -24) are
  specified, traced and resourced, but none is performed as an integration
  case.
- **SYS.5:** the qualification scenarios of ETB-SYS5-001 cover every system
  requirement (#363), but they are not rerun on hardware against the current
  73 requirements. The hardware campaign of record stays the one of
  2026-10-04 (ETB-SYS5-002), which assessed 64 requirements. The nine added
  since (ETB-SYS2-017, -018, -026, -037, -054, -055, -065, -085 and -086)
  have never been qualified on hardware (ETB-SYS5-002 §12).
- **Bench time (GP 2.1.4):** none is allocated to SYS.4 or SYS.5 for
  `v0.04.0000` (ETB-MAN3-001 §8.1).
- **Instruments not available (GP 2.1.4, every process):** three instruments
  the release supports are not available on the bench as the cases need
  them. The PPK2 was opened and checked on 2026-11-14 with nothing wired to
  it, and has no load in a target's supply line (ETB-SIT-20). No USB serial
  adapter is on a target's UART, so the serial capture instrument has never
  run on hardware (#247, ETB-SIT-23). The TDS3014B is not live on the bench
  (ETB-SYS5-002 §3.3; ETB-SIT-01, -02, -15). Added on the owner's decision of
  2026-12-03 (#380).
- **Entry criterion (ETB-SYS5-001 §8):** system qualification is to start only
  when every integration case has been performed and passed. With no case
  performed, the criterion cannot be met for `v0.04.0000`; this deviation is
  the record the criterion asks for when it is not met.

**Extended at `v0.05.0000`.** The owner instructed on 2026-12-13: "Release
v0.05.0000 now", without the hardware work of #421, and set the new due point
as "v0.06.0000", tied to the next minor release rather than a date (#488). For
`v0.05.0000` the non-conformance is as above: no integration case performed
(ETB-SYS4-001 §8.3), no qualification campaign; the release's Kepler reference
run (RR11, QS-20) is recorded in ETB-SYS5-002 and is not a case performed.

**Instruments this bench will not have.** The owner said on 2026-12-13:
"There is no usb serial device or relay.  They are not needed by kepler and
not yet implemented here." and "The tds3014b is also unused by kepler". So
ETB-SIT-23 and QS-13 (the USB serial adapter) and ETB-SIT-01, -02 and -15 and
QS-04 (the TDS3014B) cannot be performed on this bench, and the condition of
§7 item 4 could not be met as it was then written for those two instruments;
on 2026-12-14 §7 was narrowed to the instruments the bench has (§7). The J-Link was
also not on the bench on 2026-12-14 (owner: "The jlink is not present").

What is done instead is the documentation that lets the hardware execution be
done and recorded properly: cases, traces, resources, selection rules, and a
report per release that states plainly what was not performed.

---

## 5. Justification

**The documents were the larger gap.** The audit (ETB-SUP1-002) found the
cases incomplete, untraced and unplanned. Running them on the bench before
that is fixed would have produced results that trace to nothing.

**Much of the behaviour has hardware evidence already.** The qualification
campaign of 2026-10-04 and the bench runs since then gave evidence for 17 of
the 24 integration cases, two of them only in part (ETB-SYS4-001 §5, last column), and qualified or
partly qualified most system requirements (ETB-SYS5-002 §7). That evidence is
not a substitute for the cases. It is why deferring them does not leave the
bench unverified.

**The deferral is bounded.** It ends at `v0.05.0000`, which has the hardware
execution as its whole content (ETB-MAN3-001 §7.1, milestone 2). Bench time is
estimated in ETB-MAN3-001 §8.1.

**The three instruments are needed only by the deferred cases.** The PPK2
with a load, a USB serial adapter and the TDS3014B are used by ETB-SIT-20,
ETB-SIT-23 and ETB-SIT-01, -02 and -15, all deferred above. No other process
needs them to perform: their drivers are verified against simulators on every
change (ETB-SWE4-002), and the PicoScope and the PPK2 have each been opened and
checked on the bench (2026-11-13, 2026-11-14). Wiring them is part of the
`v0.05.0000` bench work (#421).

---

## 6. Compensating Measures

1. Every report of a release under this deviation states which cases and
   requirements have no hardware result for that release (ETB-SYS4-001 §8,
   ETB-SYS5-002).
2. A result of the bench used as evidence is cited with its date and run, never
   presented as an integration or qualification case performed.
3. The simulated qualification (ETB-SWE6-001) and the unit verification
   (ETB-SWE4-002) run on every change.
4. ETB-RISK-001 stays open, and is reviewed at each release (ETB-MAN5-001 §7).
5. A driver whose instrument is not on the bench says so in its documents,
   and no bench result is claimed for it (ETB-MAN3-001 §7.2, ETB-SVD-001
   §7).

---

## 7. Corrective Action and Closure

This deviation is closed when, for one release:

1. every case in ETB-SYS4-001 §5 has been performed on the bench, with an
   execution record, except ETB-SIT-01, -02, -15 and -23, which need an
   instrument this bench does not have (§4);
2. every system requirement has been qualified on hardware for that release,
   with its records in this repository, except ETB-SYS2-037 (QS-13, the USB
   serial adapter) and ETB-SYS2-060 to -064 (QS-04, the TDS3014B);
3. both are summarised in that release's reports, which name the cases and
   requirements excepted in items 1 and 2 as not performed for want of their
   instrument, with no result claimed for them;
4. the PPK2 with a load is on the bench and used by the cases that need it.

If `v0.05.0000` slips, this deviation is reviewed at the release review
(ETB-MAN3-001 §10.2), and either extended with a new date or the gap raised as
a problem.

At the `v0.05.0000` release review it was extended to `v0.06.0000` (§3, §4;
ETB-MAN3-002 §7.8). Item 4 could not be met on this bench for the USB serial
adapter and the TDS3014B (§4). On 2026-12-14 the owner instructed: "Narrow ETB-DEV-004 §7 as needed" (#488). Items 1, 2 and 4 were narrowed to the instruments the bench has:
the cases and requirements that need the USB serial adapter or the TDS3014B no
longer hold this deviation open. They are not performed and not qualified, and
each release's reports say so (item 3). If either instrument is brought to the
bench, they are performed then, and recorded.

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
| ETB-SYS4-001 | Embedded Test Bench System Integration & Integration Test | 0.20 |
| ETB-SYS5-001 | Embedded Test Bench System Qualification Test | 0.21 |
| ETB-SYS5-002 | Embedded Test Bench System Qualification Test Report | 1.19 |
| ETB-MAN3-001 | Embedded Test Bench Project Management Plan | 0.17 |
