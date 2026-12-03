<img src="../../assets/brand/svg/logos/embeddedtestbench-logo-compact.svg" alt="Embedded Test Bench" width="240">

# Industry C Coding Standards — Applicability to Embedded Test Bench

*Automotive SPICE® PAM v4.0 | SUP.1 Quality Assurance — Technical Study*

---

## 1. Document Identification & Control

| Field | Value | Field | Value |
|---|---|---|---|
| **Document ID** | ETB-STD-001 | **Version** | [latest, §2](#2-revision-history) |
| **Project** | Embedded Test Bench | **Date** | [latest, §2](#2-revision-history) |
| **Status** | [by location, ETB-SUP1-001 §6.3](EmbeddedTestBench_SUP1_Quality_Assurance_Plan.md#63-document-status) | **Classification** | Internal |
| **Author** | Claude | **Reviewer** | Dermot Murphy |
| **Approver** | Dermot Murphy | **Related Process** | SUP.1 |

> Reviewer and Approver are the same person; see ETB-DEV-002.

---

## 2. Revision History

| Version | Date | Author | Description of Change |
|---|---|---|---|
| 0.1 | 2026-09-19 | Claude | Initial |
| 0.2 | 2026-10-04 | Claude | #183: product renamed to Embedded Test Bench - document file name prefix `EmbeddedTestBench_`, identifier prefix `ETB-` (was `TB-`), product name in prose. Earlier revision rows keep the names in use when they were written. |
| 0.3 | 2026-10-05 | Claude | #204: Review & Approval table points to the merge of the pull request that last changed the document, which is the review and approval (ETB-SUP8-001 §5.7); no per-change signatures or dates. |
| 0.4 | 2026-10-05 | Claude | #194: the compact brand logo added above the title, the same line in every controlled document (ETB-SUP8-001 §6.3). |
| 0.5 | 2026-10-06 | Claude | #229: §7 - CStyleCheck is now `@v1.6.1`. |
| 0.6 | 2026-10-25 | Claude | #210: Version and Date in the identification table are links to the last revision history row, which holds them (ETB-SUP8-001 §6.2). |
| next | 2026-11-17 | Claude | #371: the Status cell links to the status rule, ETB-SUP1-001 §6.3. A document's status follows from where it is in the repository (Released, Agreed, In review, In work) and is not written in by hand. |
| next | 2026-11-17 | Claude | #377: Referenced Documents cite each controlled document at the version of its last numbered revision row, kept by `scripts/doc_versions.py` (ETB-SUP8-001 §6.2). |
| next | 2026-11-17 | Claude | #379: §6.1, §7, §7.1 and §9: a Cppcheck MISRA C:2012 check runs in CI and the compiler adds `-Wextra` on the project's sources. The gap is narrower, not closed: the addon is not certified and does not check every rule or any directive. |
| next | 2026-12-03 | Claude | #420: the CStyleCheck pin is v2.0.0. |

---

## 3. Purpose & Scope

### 3.1 Purpose

ETB-STD-002 and ETB-STY-001 state the rules Embedded Test Bench's C obeys. This document
says **where those rules come from**, which published standards were considered,
which were adopted and to what depth, and — the part that is easiest to skip and
most worth writing — which were *not* adopted, with the reason.

A coding standard whose provenance is unstated invites two bad readings: that
every rule is somebody's taste, or that the whole of MISRA is being claimed.
Neither is true here.

### 3.2 Referenced Documents

| Document ID | Title | Version |
|---|---|---|
| ETB-STD-002 | Embedded Test Bench Embedded C Coding Standard | 0.7 |
| ETB-STY-001 | Embedded Test Bench Embedded C Style Guide | 0.7 |
| ETB-SYS2-001 | Embedded Test Bench System Requirements Specification | 0.10 |
| ETB-SUP1-001 | Embedded Test Bench Quality Assurance Plan | 0.5 |
| ETB-ACQ4-001 | Embedded Test Bench Supplier Monitoring Plan | 0.11 |
| CSC-STD-001 | CStyleCheck — Industry C Coding Standards Comparative Analysis | 1.2 |

CSC-STD-001 holds the rule-by-rule coverage matrix for the checker used here.
It is cited rather than copied: which rules CStyleCheck implements is a property
of CStyleCheck, and restating it in this repository would create a second copy
free to go stale.

### 3.3 Scope

The C source owned by this project — `firmware/nordic_dongle/src/` and its
headers. Vendor SDK sources are out of scope (ETB-STD-002 §1.3).

---

## 4. What Embedded Test Bench's C Actually Is

The scope matters to which standards make sense, so it is stated first:

| Property | Value |
|---|---|
| Size | One firmware application: a BLE bench dongle |
| Target | nRF52840, Cortex-M4F, single core |
| Platform | nRF5 SDK 17.1.0 with the S140 SoftDevice — an event-driven callback architecture, no RTOS scheduler of this project's own |
| Concurrency | Interrupt and SoftDevice callback context against main context; no threads |
| Allocation | Static; no `malloc` |
| Safety classification | **None.** A test tool; carries no ASIL and ships in no product (ETB-SYS2-102) |
| Lifetime | Long — a bench tool outlives the products it tests |

Two consequences run through everything below. First, the standards written for
*delivered* safety-related software apply as **engineering guidance**, not as
compliance obligations: there is no safety case to support and no assessor to
satisfy. Second, the SDK's own idioms are in the file next to ours, so a rule
that the vendor's code cannot follow is a rule about our code only, and is
written that way.

---

## 5. Standards Surveyed

| # | Standard | Publisher | Availability | Stance for Embedded Test Bench |
|---|---|---|---|---|
| S1 | **MISRA C:2012 (+AMD2/2023)** | MISRA Consortium | Paid | **Primary normative source.** Adopted as a subset — §6 |
| S2 | **Barr-C:2018** | Barr Group | Free | **Adopted for style.** ETB-STY-001's naming, layout and comment rules follow it where it and MISRA do not conflict |
| S3 | **SEI CERT C** | CMU SEI | Free | **Adopted selectively** — the rules about undefined behaviour and integer handling, which are the ones a bench tool gets wrong quietly |
| S4 | **NASA/JPL Power of Ten** | NASA/JPL | Free | **Adopted in spirit.** Static allocation, bounded loops, checked returns, assertion density — all already true of this firmware |
| S5 | ESA BSSC 2000-1 | ESA | Free | **Not adopted.** Its distinctive content is about space-system process and C++; its C rules are a subset of MISRA's |
| S6 | JSF AV C++ | Lockheed Martin | Free | **Not applicable.** C++ |
| S7 | Linux kernel style | Linux community | Free | **Partially adopted, deliberately:** tabs at eight columns, braces mandatory, functions that fit on a screen. The kernel's naming and its `goto`-based cleanup are not adopted |
| S8 | AUTOSAR C++14 | AUTOSAR | Partial | **Not applicable.** C++; its C-applicable content is in MISRA C |
| S9 | IEC 61508-3 | IEC | Paid | **Not applicable.** No SIL claim. Defers to MISRA for C in any case |
| S10 | DO-178C | RTCA | Paid | **Not applicable.** No airborne software. Requires *a* documented standard, which ETB-STD-002 is |
| S11 | ISO 26262 | ISO | Paid | **Not applicable as a compliance obligation** — no ASIL (ETB-SYS2-102). Its §6.4.5 recommendation that a project *have* naming conventions and a style guide is met |
| S12 | FACE Technical Standard | The Open Group | Members | **Not applicable.** API portability capability sets; no style rules |
| S13 | CWE Top 25 | MITRE | Free | **Consulted, not adopted as rules.** A weakness taxonomy; the C-relevant entries map onto CERT C |

### 5.1 Standards That Mandate a Standard

S9, S10 and S11 share a shape worth naming: each requires that a project have a
documented coding standard and none defines one. Citing them as "standards
Embedded Test Bench follows" would be close to meaningless. What Embedded Test Bench takes from them
is the obligation itself — have a written standard, enforce it, record
deviations — which ETB-STD-002, `.github/workflows/style.yml` and §72 of that
document discharge.

---

## 6. MISRA C:2012 — Depth of Adoption

Embedded Test Bench adopts a **subset**, and says which, because claiming MISRA compliance
without a compliance matrix and a deviation register is the single most common
untruth told about embedded C.

| Category | Stance |
|---|---|
| **Mandatory** rules | Adopted in full. No deviation is permitted |
| **Required** rules | Adopted, with deviations permitted only through ETB-STD-002 §72 and recorded in the deviation register |
| **Advisory** rules | Adopted where mechanically checkable or cheap at review; not claimed otherwise |
| Directives | Adopted where they concern documented behaviour and traceability; the ones requiring a full development-environment argument are not claimed |

### 6.1 What Is Not Claimed

| Not claimed | Why |
|---|---|
| Full MISRA C:2012 compliance | The MISRA checker in CI, Cppcheck's `misra` addon, is not certified and does not check every rule or directive; what it checks passes, with the deviations of ETB-STD-002 §72.5 |
| A complete compliance matrix | Rule-by-rule status has not been established for every rule; §7 says what *is* established |
| Compliance of SDK and SoftDevice sources | Vendor code, out of scope (ETB-STD-002 §1.3), and it would not pass |
| Tool qualification of the compiler | Not applicable (ETB-STD-002 §7.5) |

Stating this plainly costs nothing here and prevents a reader downstream from
inheriting a claim Embedded Test Bench never made.

---

## 7. Enforcement — Who Checks What

| Layer | Enforces | Runs |
|---|---|---|
| Compiler (`-Wall -Wextra -Werror` on the project's sources) | The overlap between MISRA's type and control-flow rules and what GCC diagnoses | Every build, locally and in CI |
| **CStyleCheck** `@v2.0.0` | The mechanically checkable subset of ETB-STY-001 and the naming, structure and sign-compatibility rules of ETB-STD-002 — see CSC-STD-001 for its matrix | Every push, `.github/workflows/style.yml`, no baseline |
| **Cppcheck** `misra` addon | The MISRA C:2012 rules the addon implements, over `src/` and `include/` of each firmware tree, with Cppcheck's own style checks; deviations in ETB-STD-002 §72.5 | Every push, `.github/workflows/style.yml` (#379) |
| AStyle configuration | Formatting, where a file is reformatted | On demand |
| Review | Everything the tools cannot see: whether a rule was followed in substance, and whether a deviation is justified | ETB-TMPL-001 §6.5 |

### 7.1 The Honest Gap

Since #379 a MISRA checker runs in CI: Cppcheck's `misra` addon, which fails
the style job on any finding. It narrows the gap this section recorded, and
does not close it. The addon is not a certified checker, it does not implement
every rule or any directive, and it reads the dongle firmware against
stand-ins for the nRF5 SDK headers and the PICO2 Test Board firmware without
the Pico SDK's. What it cannot see is still enforced by review alone, which is
weaker, and is recorded here as weaker. A commercial analyser would narrow it
further; that is a candidate change request, not a claim.

---

## 8. Rules Adopted From Outside MISRA

The rules in ETB-STD-002 and ETB-STY-001 that do **not** come from MISRA, with
their source, so that a reader can tell taste from citation:

| Rule area | Source | Note |
|---|---|---|
| Tabs at eight columns | S7 Linux kernel style | A project convention; either choice is defensible, and having one is what matters |
| Module prefix on public identifiers | S2 Barr-C | Makes the owning module visible at the call site |
| File header content and ordering | S2 Barr-C | |
| Function length and nesting depth limits | S4 Power of Ten, S2 Barr-C | |
| Assertion density and checked returns | S4 Power of Ten | Fits this project's own rule that code fails loudly rather than continuing |
| Explicit parentheses beyond precedence | S2 Barr-C, S1 MISRA advisory | |
| `volatile` and shared-data discipline | S3 CERT C, S1 MISRA | The rules that matter most in SoftDevice callback context |

---

## 9. Conclusions

1. **MISRA C:2012 is the normative source**, adopted as a subset that is stated
   rather than implied.
2. **Barr-C:2018 supplies the style layer**, with the Linux kernel's
   indentation convention and Power of Ten's structural limits.
3. **The functional-safety standards do not apply to this project** and are
   recorded as not applicable with reasons, rather than cited for weight.
4. **Enforcement is partial and the gap is named** (§7.1). A MISRA checker
   now runs in CI (#379); a certified analyser is what would most improve the
   strength of what ETB-STD-002 claims.
5. **No compliance claim is made that this project cannot evidence**, which is
   the same rule the rest of this document set runs on.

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
