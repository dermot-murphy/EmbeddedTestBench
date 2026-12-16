# QS-11 Inspection and Analysis of the Bench as Built (#421)

The record of QS-11 (ETB-SYS5-001 §5) for the v0.06.0000 campaign: the three
system requirements that are verified by inspection or analysis rather than by
a run. Done at the desk on 2026-12-13 by Claude, on `develop` at `d267d95`
(the base of branch `docs/421-hw-campaign-prep`), when the campaign was planned
for `v0.05.0000`. ETB-SYS2-093 was inspected again on 2026-12-16, against the
requirement as #489 revised it, on the branch after `develop` at `f6e2c11` was
merged into it (§2.1). No instrument was used.

| Requirement | Method | Result |
|---|---|---|
| ETB-SYS2-013 | Inspection of the simulators | Met |
| ETB-SYS2-093 | Inspection of the repository's contents | Met on 2026-12-16, as revised by #489: every vendor item held is listed in ETB-ACQ4-001 §4.6 (§2.1). Not met on 2026-12-13, against the requirement as it then stood (§2) |
| ETB-SYS2-095 | Analysis of the traceability | Met |

## 1. ETB-SYS2-013: the simulators model the instruments' behaviour

Inspected: each `simulator.py` under `benchtools/instruments/`, and the
simulated bench `benches/simulated_bench.yaml`.

- Each simulator keeps the instrument's state and refuses what the instrument
  refuses, rather than answering every request. Examples: the GPD-3303D's
  tracking mode is read from its status, and a channel 2 write is refused
  while it tracks; the PPK2's current depends on its mode and on whether its
  DUT power is on, and a voltage above its limit is refused; the serial
  capture device prints a configurable start-up script while the capture
  logic under test is the host's own code.
- The simulated bench is used by CI's `Simulated bench` job, so a simulator
  that drifted from its driver's protocol would fail there.
- Observation, carried forward from earlier inspections: the simulated probe
  does not model the J-Link problems #177 and #178. This is recorded, not a
  failure of ETB-SYS2-013, which asks that the simulators model behaviour the
  tests depend on.

## 2. ETB-SYS2-093: no vendor material is distributed (2026-12-13)

Inspected: `git ls-files` for binary and document types, and every tracked
text file for vendor copyright headers.

- **Not met.** Five vendor PDF documents are tracked under `docs/`: the TTi
  1604 manuals (added in `5853cd1`, 2026-09-30), the UDA1334ATS data sheet
  (`1cc28f7`, 2026-11-08, #202) and the Adafruit UDA1334A guide (`c12bbf2`,
  2026-11-08, #202). Raised as #489 (`bug`, `severity: S3`). The fix, which
  is to remove them and cite them as references, belongs to #489, not to
  this campaign.
- No other vendor material was found. The copyright headers outside `docs/`
  are the font's OFL licence and an MIT credit in
  `benchtools/instruments/tti1604/constants.py` that states no code was
  taken. `sdk_config.h` and the STM32 linker script are this project's own.
  No firmware binaries are tracked: only manifests and a 16-byte simulated
  HEX file.

### 2.1 Inspected again on 2026-12-16, as revised by #489

#489 (PR #495, merged into `develop` on 2026-12-14) revised ETB-SYS2-093 on
the owner's instruction of 2026-12-14: vendor-supplied source or documentation
may be held in the repository, each item listed in ETB-ACQ4-001 §4.6 with its
supplier, title, path and, where known, its issue and where it is published.
ST material stays excluded by SLA0072 (ETB-ACQ4-001 §4.2).

Inspected: `git ls-files` for binary, document, image and font types, against
the table of ETB-ACQ4-001 §4.6.

- **Met.** The six vendor items tracked are the six rows of §4.6, each with
  its supplier, title and path: the three TTi 1604 PDFs under
  `docs/dmm/reference/`, and the UDA1334ATS data sheet, the Adafruit
  UDA1334A guide and the Raspberry Pi Pico 2 pinout SVG under
  `docs/pico2_test_board/datasheets/`.
- No ST source or documentation text is tracked.
- The other binary files are the project's own: the brand assets under
  `assets/brand/` (the Inter font, under the OFL, is the one third-party file
  there and is not vendor-supplied source or documentation of an instrument
  or part), a measurement plot, the release firmware images under
  `docs/aspice/firmware_images/v0.05.0000/` built by the project's CI (#488,
  CA5), and the 16-byte simulated HEX file.

## 3. ETB-SYS2-095: every system requirement traces to its verification

Analysed: the RTM (ETB-RTM-001 §20, §21 and §24) against the system
requirements of ETB-SYS2-001.

- `python -m pytest -q -p no:cacheprovider tests/test_traceability.py`: 52
  passed.
- All 74 system requirements, ETB-SYS2-066 included, appear in the RTM's
  forward and backward tables.

## 4. What follows

- All three requirements are met on 2026-12-16. ETB-SYS2-093 was not met on
  2026-12-13 and was met once #489 was merged; ETB-SYS5-002's qualification
  summary for the campaign records QS-11 from this record. QS-11 is to be
  inspected again if anything it covers changes before the campaign.
- This record is the evidence; there is no run folder for QS-11.
  `scripts/campaign.py run QS-11` refuses and names this file.
