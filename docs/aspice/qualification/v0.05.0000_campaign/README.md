# The v0.05.0000 Hardware Campaign: Preparation (#421)

The SYS.4 integration cases ETB-SIT-01 to -25 (ETB-SYS4-001 §5) and the SYS.5
qualification scenarios QS-01 to QS-20 (ETB-SYS5-001 §5), prepared to be run
on the bench PC. This campaign is what closes ETB-DEV-004.

**Status, 2026-12-13: prepared at the desk. Nothing here has been run on
hardware, and the bench is not wired for it yet.** The owner's decision on
#421 of 2026-12-13 was "Prep only now": procedures, run sheets and scripts
now, and no bench runs until the owner books at least five bench days.
ETB-DEV-004 is unchanged by this preparation.

## Contents

| File | What it is |
|---|---|
| [SYS4_Run_Sheet.md](SYS4_Run_Sheet.md) | ETB-SIT-01 to -25, with the preparation items: wiring, steps, expected results, minutes, safety |
| [SYS5_Run_Sheet.md](SYS5_Run_Sheet.md) | QS-01 to QS-20, the same way |
| [Bench_Preparation.md](Bench_Preparation.md) | What the owner wires before the bench days, and the pending changes to `benches/bench_pc.yaml` and the User Manual |
| [QS-11_Inspection.md](QS-11_Inspection.md) | QS-11, done at the desk on 2026-12-13 |
| `specs/qualification/campaign_v0.05.0000.yaml` | The one source of the run sheets: every item's steps, needs, day and minutes |
| `scripts/campaign.py` | Runs an item, keeps its evidence, refuses a run that breaks the owner's limits; writes the run sheets |

The run sheets are generated: change the campaign file, then
`python scripts/campaign.py sheet SYS.4 --output docs/aspice/qualification/v0.05.0000_campaign/SYS4_Run_Sheet.md`
(and SYS.5). `tests/test_campaign.py` fails while a sheet and the file
disagree.

## Running an item

```
python scripts/campaign.py list --day 1
python scripts/campaign.py run ETB-SIT-03 --out E:/campaign/2026-12-xx
python scripts/campaign.py run QS-12 --out E:/campaign/2026-12-xx --owner-present --psu-output-approved
```

- `--out` is the day's evidence folder. Each item gets `<folder>/<ID>/`, with
  every step's evidence numbered by step: `02_qs12_ppk2_load.events.jsonl`,
  `.md`, `.json` and `.junit.xml` for a specification, `01_cli.txt` for a
  command, and `run.json`, the record of the run: the git commit and whether
  the checkout was clean, the parameters given, each step's command, exit
  status and the operator's answers.
- Running an item again moves the earlier folder to
  `<folder>/attempts/<ID>_<n>/`: a failed attempt is kept, never overwritten.
- `--param name=value` gives a value the item needs: `backups` and `backup`
  for PREP-BACKUP and PREP-RESTORE, `kepler_clone` for QS-20,
  `dongle_manifest` for ETB-SIT-10, `scope` once the TDS3014B has its
  address, or a
  specification parameter such as `expected_ua` for a measured resistor.
- `--owner-present` and `--psu-output-approved` record the owner's word; they
  are not to be given without it. `--acknowledge` passes a specification's
  warning without the prompt, and likewise needs the owner's word.
- `--simulate` runs the item's steps on the simulated bench with the
  specifications as shipped. It exercises the steps, not the hardware;
  `tests/test_campaign.py` runs it on a few items.

The runner refuses a hardware run (exit 2), before anything is opened, when:

- the item is not performed (QS-05), is an inspection (QS-11) or is
  preparation by hand (PREP-TDS3014B, PREP-PSCOPE, PREP-PPK2-LOAD, PREP-SERIAL);
- a value it uses is still TBD, or a `{name}` has no value;
- the item needs the owner at the bench and `--owner-present` is missing;
- a specification needs an instrument the bench file does not have;
- a specification would break the supply limits: `psu.reset`,
  `psu.output_off` or `psu.set_output` (each sets 0 V), a setpoint outside
  2.8 V to 3.3 V, a raw `TRACK`, `OUT1` or `*RST`, or the output switched on
  without the step's `psu_output` mark and `--psu-output-approved`;
- a specification, or the command document it runs, sends `ECURESET HARD`,
  `SESSION SWDL` or `WR MODE` to a sensor other than the J-Link unit 5C168B,
  or sends `RD EOL START` at all.

These checks are a second line, not the first: the operator still reads each
specification before running it (`specs/qualification/README.md`).

## What changed in the specifications for this campaign

- New: `qs04_scope.yaml` (QS-04, ETB-SIT-01, -02, -15),
  `qs12_ppk2_load.yaml` and `qs12b_ppk2_ammeter.yaml` (QS-12, ETB-SIT-20),
  `qs13_serial_capture.yaml` (QS-13, ETB-SIT-23), `qs14_picoscope.yaml`
  (QS-14, ETB-SIT-17, -18), `qs15_pico2_test_board.yaml` (QS-15),
  `qs16_sensor_ble.yaml` and `qs16b_ble_dfu.yaml` (QS-16),
  `qs17_watch_control.yaml` (QS-17), and `specs/integration/sit05_tracking.yaml`
  (ETB-SIT-05).
- `qs02_kepler_commands.yaml` takes its sensor as a parameter, `sensor_id`.
  Its command document sends `ECURESET HARD`, which is for the J-Link unit
  only (User Manual §4.3), and its default, 5C1712, is now on the PPK2. The
  campaign runs it, QS-07 and QS-18 on 5C168B.
- `qs10_bench_identity.yaml` takes the PICO2 Test Board's firmware version
  as the parameter `pico2_version`, default V1.00.0002. The step had
  V1.00.0000 written into it, so it would have failed on the board as it is.
- `scripts/campaign.py`, and `tests/test_campaign.py` and
  `tests/test_qualification_records.py`. The second is ETB-SIT-16's CI half:
  it reads every committed `docs/aspice/qualification/**/*.junit.xml` as CI
  would, and checks it against the JSON beside it.

## Decisions the owner still has to make

| | Decision | Blocks | Until then |
|---|---|---|---|
| D1 | The bench days, at least five (MAN3 §8.1) | Everything on hardware | Nothing runs |
| D2 | Which target and UART the serial adapter is on, and what it prints at start-up | ETB-SIT-23, QS-13 | TBD in the campaign file; refused |
| D3 | A target signal the J-Link can time and the scope can see | The probe half of ETB-SIT-15 and QS-04 | Recorded as blocked; the scope's own checks run |
| D4 | Kepler's specified advertising interval, and the limits on it | QS-16, part a | TBD; refused |
| D5 | The Kepler DFU package for the release (V11.05.0000 or the one named), and the version it reports | QS-16, part b | TBD; refused |
| D6 | The TDS3014B's network address | ETB-SIT-01, -02, -15, QS-04, QS-10 | TBD; refused |
| D7 | A reference thermometer and its reading for QS-15 | QS-15 | TBD; refused |
| D8 | The owner's word for each run that switches the supply's output on | The ammeter half of ETB-SIT-20 and QS-12 | Refused without `--psu-output-approved` |

Two values come from the release itself rather than from a decision: the
dongle firmware manifest ETB-SIT-10 compares against (`--param
dongle_manifest=<manifest or build directory>`), and the PICO2 Test Board
firmware version QS-10 and QS-15 expect (TBD in the campaign file until the
release names it; `qs10_bench_identity.yaml` now takes it as the parameter
`pico2_version`, as it had been written into the step as V1.00.0000).

QS-05, "Evidence is sufficient to reproduce the run", is **not performed: no
independent engineer available (owner, 2026-12-13)**. It stays not performed
in ETB-SYS5-002 and is a known gap of the release.

## Schedule

Five bench days, from the campaign file. Minutes are planned, from MAN3 §8.1
and ETB-SYS4-001 §5; the first day of each kind is likely to run over.

| Day | Items | Planned | Before it |
|---|---|---|---|
| Before | Bench_Preparation.md §2 to §5 (PPK2 loads, serial adapter, TDS3014B, PicoScope B/C/D0) | owner's time | The parts in Bench_Preparation.md §1 |
| 1 | PREP-BACKUP; ETB-SIT-03, -04, -05, -06, -07, -08, -09, -10, -11, -14, -24, -17, -19, -21, -22, -12, -13; PREP-RESTORE | 305 min | J-Link unit backed up first; ETB-SIT-05 with the supply unwired |
| 2 | ETB-SIT-01, -02, -15, -18, -20, -23, -25, -16; QS-01, QS-01b; PREP-RESTORE | 375 min | TDS3014B on the network (D6); PPK2 loads made up; adapter fitted (D2) |
| 3 | QS-02, -03, -06, -07, -09, -10, -08 | 240 min | SYS.4 passed (the entry criterion of ETB-SYS5-001 §4.1), or the owner's decision to go on |
| 4 | QS-04, -12, -13, -14, -15, -17, -18 | 285 min | As day 2; reference thermometer (D7) |
| 5 | QS-16, -19, -20; reruns | 165 min and the rest | D4, D5; the Kepler clone for QS-20 |

The order inside a day follows the wiring:

- **ETB-SIT-05 with nothing wired to the supply**, since it puts the supply
  in series and parallel. The leads come off after ETB-SIT-04 and go back
  only once the supply is INDEPENDENT again.
- **ETB-SIT-07 erases the J-Link unit**, and ETB-SIT-08, -09, -12 and -13 use
  the image it programs; PREP-RESTORE ends day 1, so the unit never stays
  overnight on a test image. QS-01 and QS-01b do the same on day 2, and so
  does QS-16's DFU on day 5, each followed by PREP-RESTORE.
- **ETB-SIT-21 and QS-09 need the meter's inputs open**; they come before
  ETB-SIT-20 and QS-12, which put the TTi 1604 in series with the PPK2 loads.
- **5C1712 comes off the PPK2** for ETB-SIT-20 and QS-12 and goes back at the
  end of QS-12.
- **QS-17** runs from the viewer (`benchtools view`) and its steps only read
  instruments, so it can run while the owner watches the control buttons.

The SYS.4 cases add up to 530 minutes with ETB-SIT-25, more than MAN3 §8.1's
one day of 485 minutes for 24 cases, so SYS.4 takes day 1 and most of day 2.
QS-01 and QS-01b fill the end of day 2, which leaves day 5 with room for
reruns.

## After each day

1. Commit the day's evidence folders under
   `docs/aspice/qualification/<date>/` on a record branch, through a pull
   request into `develop`. CI's `tests/test_qualification_records.py` then
   reads its JUnit files (ETB-SIT-16).
2. Record each case in ETB-SYS4-001 §8.1 and each scenario in ETB-SYS5-002,
   using the execution record of ETB-TMPL-002.
3. Raise a problem for each failure (`bug` with its `severity:`), and link it
   from the record.

## Overlap with #344

#344 (the PPK2 with real loads) asks for the measurements of
Bench_Preparation.md §2 and ETB-SIT-20. Whichever runs first records the
result against both, and the other refers to it.
