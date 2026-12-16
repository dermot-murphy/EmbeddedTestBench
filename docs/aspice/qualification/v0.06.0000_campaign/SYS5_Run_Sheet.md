# SYS.5 Run Sheet - QS-01 to QS-20 (campaign v0.06.0000, #421)

Written by `python scripts/campaign.py sheet SYS.5` from
`specs/qualification/campaign_v0.06.0000.yaml`. Do not edit it by hand:
change the campaign file and write the sheet again (`tests/test_campaign.py`
fails while they disagree).

Prepared at the desk on 2026-12-13 for ETB-SYS5-001 §5 and §4.1. **Nothing on this sheet has
been run on hardware.** Each item is run with
`python scripts/campaign.py run <ID> --out <folder>`, which keeps the evidence
and refuses a run that breaks the owner's limits (see the campaign's
[README](README.md)). The bench rules of `docs/User_Manual.md` §4.3 and §8.2
apply to every item, whatever its own safety notes say.

Values marked TBD are not known yet; the runner refuses a hardware run
while an item still holds one. Times are planned minutes, not measured.

## Summary

| ID | Title | Day | Minutes | Needs | Owner present |
|---|---|---|---|---|---|
| QS-01 | Sensor bring-up, end to end | 2 | 60 | PREP-BACKUP | yes |
| QS-01b | Debug control and firmware state | 2 | 60 | PREP-BACKUP | yes |
| QS-02 | BLE command set as a document | 3 | 45 | PREP-RESTORE | - |
| QS-03 | The supply refuses what it cannot honour | 3 | 30 | - | - |
| QS-04 | A measurement with the scope | - | - | - | - |
| QS-05 | Evidence is sufficient to reproduce the run | - | - | - | - |
| QS-06 | The bench refuses rather than invents | 3 | 30 | - | yes |
| QS-07 | Sub-GHz link, on ST's firmware and on the kit firmware | 3 | 60 | - | yes |
| QS-08 | Build and standards | 3 | 10 | - | - |
| QS-09 | Multimeter | 3 | 45 | - | - |
| QS-10 | Bench identity | 3 | 20 | - | - |
| QS-11 | Inspection and analysis of the bench as built | - | - | - | - |
| QS-12 | Current drawn by the target | 4 | 45 | PREP-PPK2-LOAD | yes |
| QS-13 | A target's serial output | - | - | - | - |
| QS-14 | Analogue and logic together | 4 | 60 | PREP-PSCOPE | - |
| QS-15 | The reference test board | 4 | 30 | - | - |
| QS-16 | Advertising profile and firmware update over BLE | 5 | 60 | PREP-BACKUP | yes |
| QS-17 | Watch, control and warn | 4 | 45 | - | - |
| QS-18 | A device plugin | 4 | 30 | - | yes |
| QS-19 | The shaker | 5 | 45 | - | yes |
| QS-20 | The Kepler reference run (release record RR11) | 5 | 60 | - | yes |

Planned in all: 735 minutes (12.2 h).

## Not performed

ETB-DEV-004 §7 excepts the items that need the TDS3014B or a USB serial device (narrowed on 2026-12-14); this sheet does not change it.

- **QS-04**: TDS3014B not used on this bench (owner, 2026-12-13: "The tds3014b is also unused by kepler")
- **QS-05**: no independent engineer available (owner, 2026-12-13)
- **QS-13**: no USB serial device on the bench (owner, 2026-12-13: "There is no usb serial device or relay.  They are not needed by kepler and not yet implemented here.")

## Items

### QS-01 - Sensor bring-up, end to end

| | |
|---|---|
| Requirements | ETB-SYS2-001, ETB-SYS2-002, ETB-SYS2-004, ETB-SYS2-015, ETB-SYS2-020, ETB-SYS2-021, ETB-SYS2-030, ETB-SYS2-031, ETB-SYS2-034, ETB-SYS2-036, ETB-SYS2-040, ETB-SYS2-041, ETB-SYS2-045, ETB-SYS2-048, ETB-SYS2-049, ETB-SYS2-050, ETB-SYS2-070, ETB-SYS2-071, ETB-SYS2-072, ETB-SYS2-076, ETB-SYS2-078 |
| Day | 2 |
| Planned | 60 min |
| Needs | PREP-BACKUP |
| Owner at the bench | yes |
| Destructive | yes - the J-Link unit |

**Wiring and configuration.** The J-Link on 5C168B; the dongle on COM10.

**Steps.**

1. `python -m benchtools run specs/qualification/qs01_bringup.yaml`

**Expected.**

- The setup reads the UICR ID 0x5C168B; V10.01.2000 programmed and verified with the ID kept; RTT within 20 s; found over BLE by its ID; RD VERSION equals the manifest (#177 fixed, no workaround).

**Safety.**

- Erases the J-Link unit; PREP-BACKUP first, PREP-RESTORE after QS-01b. The image path is on the bench PC (U:/PrivateWork/...).

### QS-01b - Debug control and firmware state

| | |
|---|---|
| Requirements | ETB-SYS2-002, ETB-SYS2-030, ETB-SYS2-031, ETB-SYS2-033, ETB-SYS2-035, ETB-SYS2-036, ETB-SYS2-041 |
| Day | 2 |
| Planned | 60 min |
| Needs | PREP-BACKUP |
| Owner at the bench | yes |
| Destructive | yes - the J-Link unit |

**Wiring and configuration.** As QS-01.

**Steps.**

1. `python -m benchtools run specs/qualification/qs01b_debug.yaml`
2. Do: Run PREP-RESTORE now, before the day ends.

**Expected.**

- All five tests pass, 13 of 13 measurements, the PC after reset current (#178 fixed). Then PREP-RESTORE.

**Safety.**

- As QS-01.

### QS-02 - BLE command set as a document

| | |
|---|---|
| Requirements | ETB-SYS2-003, ETB-SYS2-042, ETB-SYS2-043, ETB-SYS2-044, ETB-SYS2-073, ETB-SYS2-074, ETB-SYS2-075, ETB-SYS2-076, ETB-SYS2-077, ETB-SYS2-080, ETB-SYS2-081, ETB-SYS2-082, ETB-SYS2-083 |
| Day | 3 |
| Planned | 45 min |
| Needs | PREP-RESTORE |

**Wiring and configuration.** The dongle on COM10; the J-Link unit on its own firmware, restored.

**Steps.**

1. `python -m benchtools run specs/qualification/qs02_kepler_commands.yaml with sensor_id=5C168B, document_report=qs02_document_report.md`

**Expected.**

- The document's result is PASS with every checked step passing, the delays and unchecked steps skipped, the unknown command refused, and the ECURESET HARD disconnection timed.

**Safety.**

- ECURESET HARD goes to the J-Link unit only; the document report is written into the run's folder, never over the 2026-10-04 evidence.

### QS-03 - The supply refuses what it cannot honour

| | |
|---|---|
| Requirements | ETB-SYS2-022, ETB-SYS2-023, ETB-SYS2-024, ETB-SYS2-025 |
| Day | 3 |
| Planned | 30 min |

**Wiring and configuration.** The GPD-3303D as wired; then nothing wired for the tracking half (as ETB-SIT-05).

**Steps.**

1. `python -m benchtools run specs/qualification/qs03_supply.yaml`
2. Do: Take the CH1 and CH2 leads off, then set SERIES tracking on the front panel.
3. `python -m benchtools run specs/integration/sit05_tracking.yaml with tracking=series`
4. Do: Set PARALLEL tracking.
5. `python -m benchtools run specs/integration/sit05_tracking.yaml with tracking=parallel`
6. Do: Set INDEPENDENT, check the OUTPUT lamp is off, wire the leads back.
7. `python -m benchtools psu -r COM11 status`

**Expected.**

- qs03_supply passes 4 of 4; in each tracking mode the CH2 write is refused by name and the supply's handling recorded; the safe state (output switch open) reached from each mode.

**Safety.**

- Series and parallel only with nothing wired. psu.reset() is never used (ETB-SYS2-025 is met by all_outputs_off, the owner's safe state).

### QS-04 - A measurement with the scope

| | |
|---|---|
| Requirements | ETB-SYS2-060, ETB-SYS2-061, ETB-SYS2-062, ETB-SYS2-063, ETB-SYS2-064 |
| Not performed | TDS3014B not used on this bench (owner, 2026-12-13: "The tds3014b is also unused by kepler") |

**Expected.**

- Not performed.

**Safety.**

- None.

### QS-05 - Evidence is sufficient to reproduce the run

| | |
|---|---|
| Requirements | ETB-SYS2-001, ETB-SYS2-015, ETB-SYS2-016, ETB-SYS2-078, ETB-SYS2-079 |
| Not performed | no independent engineer available (owner, 2026-12-13) |

**Expected.**

- Not performed.

**Safety.**

- None.

### QS-06 - The bench refuses rather than invents

| | |
|---|---|
| Requirements | ETB-SYS2-003, ETB-SYS2-004, ETB-SYS2-032, ETB-SYS2-036, ETB-SYS2-094 |
| Day | 3 |
| Planned | 30 min |
| Owner at the bench | yes |

**Wiring and configuration.** The J-Link on 5C168B (reads only), the dongle, the meter with inputs open.

**Steps.**

1. `python -m benchtools run specs/qualification/qs06a_missing_instrument.yaml`
2. `python -m benchtools run specs/qualification/qs06b_refusals.yaml`
3. `python -m benchtools jlink -r jlink:// -d nRF52840_xxAA --gdb C:/Users/dermot.murphy/tools/arm-gnu-toolchain-14.2/bin/arm-none-eabi-gdb.exe reset --run`

**Expected.**

- Every test ends in ERROR naming what was asked and why, except the one marked FAIL; none reports a value.

**Safety.**

- The probe only reads; reset after.

### QS-07 - Sub-GHz link, on ST's firmware and on the kit firmware

| | |
|---|---|
| Requirements | ETB-SYS2-046, ETB-SYS2-047 |
| Day | 3 |
| Planned | 60 min |
| Owner at the bench | yes |

**Wiring and configuration.** The S2-LP kit on COM4; the J-Link unit transmitting its VERSION frame after ECURESET HARD.

**Steps.**

1. `python -m benchtools run specs/qualification/qs07_subghz_link.yaml with sensor_id=5C168B, sensor_address=CE:CD:99:EE:91:C1`
2. Do: Flash the kit firmware (firmware/s2lp_kit/README.md, "Flash and roll back").
3. `python -m benchtools run specs/qualification/qs07b_kit_firmware.yaml with sensor_id=5C168B, sensor_address=CE:CD:99:EE:91:C1`
4. Do: Roll the kit back to ST's CLI firmware.

**Expected.**

- On ST's firmware every step passes, the receive after the transmit included (#179 fixed). On the kit firmware the kit is named with its version, the transmit is reported sent and the receive passes.

**Safety.**

- ECURESET HARD to the J-Link unit only. The ST image backup stays outside the repository.

### QS-08 - Build and standards

| | |
|---|---|
| Requirements | ETB-SYS2-090, ETB-SYS2-091, ETB-SYS2-092 |
| Day | 3 |
| Planned | 10 min |

**Wiring and configuration.** None.

**Steps.**

1. `gh run list --repo dermot-murphy/EmbeddedTestBench --branch develop --limit 20`
2. Check: The latest runs on the commit under test passed the firmware build (flash and RAM recorded) and the style check.

**Expected.**

- The latest runs on the release's commit pass the firmware build (flash and RAM recorded) and the style check.

**Safety.**

- None.

### QS-09 - Multimeter

| | |
|---|---|
| Requirements | ETB-SYS2-051, ETB-SYS2-052, ETB-SYS2-053 |
| Day | 3 |
| Planned | 45 min |

**Wiring and configuration.** The TTi 1604 on COM13, inputs open; then the references the bench test names, for DC volts, resistance, current and frequency.

**Steps.**

1. `BENCHTOOLS_TTI1604=COM13 BENCHTOOLS_TTI1604_REPORT=qs09_tti1604_bench_findings.md python -m pytest -p no:cacheprovider ./tests/bench/tti1604 -v --junitxml qs09.junit.xml`

**Expected.**

- Every check passes, the DC ranges and the frequency gate included, and the open input is reported as overrange (#181 fixed).

**Safety.**

- Inputs open unless a reference is named; never on a current range across a source.

### QS-10 - Bench identity

| | |
|---|---|
| Requirements | ETB-SYS2-010, ETB-SYS2-011, ETB-SYS2-012, ETB-SYS2-014, ETB-SYS2-015, ETB-SYS2-016, ETB-SYS2-070, ETB-SYS2-078, ETB-SYS2-079, ETB-SYS2-084 |
| Day | 3 |
| Planned | 20 min |

**Wiring and configuration.** Every instrument as wired.

**Steps.**

1. `python -m benchtools run specs/qualification/qs10_bench_identity.yaml with pico2_version=TBD-release-pico2-version`
2. `python -m benchtools run specs/qualification/qs10_bench_identity.yaml --simulate`
3. `python -m benchtools pscope -r pico://HT415/0202 info`
4. `python -m benchtools ppk2 -r ppk2://D527E1DA8DBA info`
5. `python -m benchtools jlink -r jlink:// -d nRF52840_xxAA --gdb C:/Users/dermot.murphy/tools/arm-gnu-toolchain-14.2/bin/arm-none-eabi-gdb.exe info`
6. `python -m benchtools jlink -r jlink:// -d nRF52840_xxAA --gdb C:/Users/dermot.murphy/tools/arm-gnu-toolchain-14.2/bin/arm-none-eabi-gdb.exe reset --run`

**Expected.**

- One report names each instrument's model, serial and firmware; the simulated run's report says it was simulated. The PicoScope, PPK2 and J-Link identities are added by the CLI steps.

**Safety.**

- Reads only; reset after the J-Link.

### QS-11 - Inspection and analysis of the bench as built

| | |
|---|---|
| Requirements | ETB-SYS2-013, ETB-SYS2-093, ETB-SYS2-095 |
| Record | docs/aspice/qualification/v0.06.0000_campaign/QS-11_Inspection.md |

**Expected.**

- Done at the desk on 2026-12-13, ETB-SYS2-093 again on 2026-12-16 - see the record.

**Safety.**

- None.

### QS-12 - Current drawn by the target

| | |
|---|---|
| Requirements | ETB-SYS2-026 |
| Day | 4 |
| Planned | 45 min |
| Needs | PREP-PPK2-LOAD |
| Owner at the bench | yes |

**Wiring and configuration.** As ETB-SIT-20, with each of the three loads in turn.

**Steps.**

1. Do: Fit the 3.3 kohm load.
2. `python -m benchtools run specs/qualification/qs12_ppk2_load.yaml with volts=3.3, load_ohms=3300.0, expected_ua=1000.0, tolerance_ua=20.0, pulse_charge_uc=50.0, pulse_charge_tolerance_uc=1.0`
3. Check: The TTi 1604 read 1.00 mA within its range's accuracy while the load was on; record its reading.
4. Do: Fit the 330 ohm load.
5. `python -m benchtools run specs/qualification/qs12_ppk2_load.yaml with volts=3.3, load_ohms=330.0, expected_ua=10000.0, tolerance_ua=200.0, pulse_charge_uc=500.0, pulse_charge_tolerance_uc=10.0`
6. Check: The TTi 1604 read 10.0 mA within its range's accuracy while the load was on; record its reading.
7. Do: Fit the 33 ohm load (rated 1 W).
8. `python -m benchtools run specs/qualification/qs12_ppk2_load.yaml with volts=3.3, load_ohms=33.0, expected_ua=100000.0, tolerance_ua=2000.0, pulse_charge_uc=5000.0, pulse_charge_tolerance_uc=100.0`
9. Check: The TTi 1604 read 100 mA within its range's accuracy while the load was on; record its reading.
10. Do: For the ammeter half, rewire as Bench_Preparation.md §2.3 with the 330 ohm load, only with the owner's word for this run.
11. `python -m benchtools run specs/qualification/qs12b_ppk2_ammeter.yaml with volts=3.0, expected_ua=9091.0, tolerance_ua=182.0 (needs --psu-output-approved)`
12. Do: Wire 5C1712 back to VOUT and GND.

**Expected.**

- 1, 10 and 100 mA within 2 % (the bench's acceptance, checked against the TTi 1604 in series); pulses marked by D0 with the generator's timing and the load's charge; 3.4 V refused; the ammeter half within 2 %.

**Safety.**

- As ETB-SIT-20. The 33 ohm resistor takes 0.33 W at 3.3 V; use one rated 1 W.

### QS-13 - A target's serial output

| | |
|---|---|
| Requirements | ETB-SYS2-037 |
| Not performed | no USB serial device on the bench (owner, 2026-12-13: "There is no usb serial device or relay.  They are not needed by kepler and not yet implemented here.") |

**Expected.**

- Not performed.

**Safety.**

- None.

### QS-14 - Analogue and logic together

| | |
|---|---|
| Requirements | ETB-SYS2-065 |
| Day | 4 |
| Planned | 60 min |
| Needs | PREP-PSCOPE |

**Wiring and configuration.** As ETB-SIT-18.

**Steps.**

1. `python -m benchtools run specs/qualification/qs14_picoscope.yaml with serial=HT415/0202`
2. `python -m benchtools pico2 -r COM14 wr freq 3 1k`
3. `python -m benchtools pico2 -r COM14 wr wave 3 square`
4. `python -m benchtools pico2 -r COM14 routine freq start 3`
5. `python -m benchtools pscope -r pico://HT415/0202 capture -c A B --range 5 --digital 0 --trigger B --level 1.65 --slope RISE --interval 1e-6 --samples 10000 --csv qs14.csv --plot qs14.png`
6. `python -m benchtools pico2 -r COM14 routine all abort`
7. `python scripts/campaign.py judge edges qs14.csv --logic D0 --analog B_volts --threshold 1.65 --max-samples 2`

**Expected.**

- As ETB-SIT-18.

**Safety.**

- None beyond the bench rules.

### QS-15 - The reference test board

| | |
|---|---|
| Requirements | ETB-SYS2-017 |
| Day | 4 |
| Planned | 30 min |

**Wiring and configuration.** The PICO2 Test Board on COM14; PicoScope A on the UDA1334A's left output; a reference thermometer beside the SHT30-D.

**Steps.**

1. Do: Read the reference thermometer and give its reading with --param reference_c=<reading> (if not given, the run stops on TBD).
2. `python -m benchtools run specs/qualification/qs15_pico2_test_board.yaml with expected_version=TBD-release-pico2-version, reference_c=TBD`
3. `python scripts/campaign.py judge freq qs15_channel_a.csv --column ch1_volts --nominal 1000 --tolerance-pct 1`

**Expected.**

- The board reports the version ETB-SVD-001 names; LEDs read back; temperature within 2 degC of the reference; the generator's 1 kHz within 1 % by the PicoScope.

**Safety.**

- None beyond the bench rules.

### QS-16 - Advertising profile and firmware update over BLE

| | |
|---|---|
| Requirements | ETB-SYS2-054, ETB-SYS2-055 |
| Day | 5 |
| Planned | 60 min |
| Needs | PREP-BACKUP |
| Owner at the bench | yes |
| Destructive | yes - the J-Link unit |

**Wiring and configuration.** The dongle on COM10; the J-Link unit on its own firmware.

**Steps.**

1. `python -m benchtools run specs/qualification/qs16_sensor_ble.yaml with sensor_address=CE:CD:99:EE:91:C1, expected_interval_s=TBD, mean_min_ms=TBD, mean_max_ms=TBD, spread_max_ms=TBD, min_events=TBD`
2. Do: Run PREP-BACKUP now if today's backup has not been taken.
3. `python -m benchtools run specs/qualification/qs16b_ble_dfu.yaml with sensor_address=CE:CD:99:EE:91:C1, sensor_name=KAPPA_5C168B, sensor_id=5C168B, package=TBD-kepler-v11.05.0000-dfu-package, expected_version=TBD`
4. Do: Run PREP-RESTORE now.

**Expected.**

- The profile within Kepler's specified interval and spread (decision D4), events with RSSI and channel, the capture complete; the package sent, every image executed, the new version reported.

**Safety.**

- DFU replaces the J-Link unit's application; backup before, restore after, owner present.

### QS-17 - Watch, control and warn

| | |
|---|---|
| Requirements | ETB-SYS2-085, ETB-SYS2-086 |
| Day | 4 |
| Planned | 45 min |

**Wiring and configuration.** Every instrument as wired.

**Steps.**

1. `python -m benchtools run specs/qualification/qs17_watch_control.yaml (no terminal, no --acknowledge: exit 3 expected)`
2. Do: Open the viewer (python -m benchtools view) in another terminal; the next step serves --control on port 8765.
3. `python -m benchtools run specs/qualification/qs17_watch_control.yaml --control 8765`
4. Check: The warning was printed before any instrument opened, and the run waited for "yes".
5. Check: In the viewer the run paused and resumed in the second test, restarted from its third step, and was aborted in the third test.
6. Check: After the abort the teardown ran - the LEDs went out - and the event log shows each request.

**Expected.**

- With no terminal and no --acknowledge the run is refused with exit 3; with the operator's "yes" it runs, and each viewer request takes effect and is logged.

**Safety.**

- The supply is only read. Never pass --acknowledge for the owner.

### QS-18 - A device plugin

| | |
|---|---|
| Requirements | ETB-SYS2-018 |
| Day | 4 |
| Planned | 30 min |
| Owner at the bench | yes |

**Wiring and configuration.** The dongle on COM10 and the S2-LP kit on ST's firmware on COM4; the J-Link unit on its own firmware.

**Steps.**

1. `python -m benchtools run specs/kepler_version.yaml with sensor_address=CE:CD:99:EE:91:C1, sensor_id=5C168B`
2. Check: The run's JSON and report name the Kepler plugin and its version.

**Expected.**

- The VERSION frame is decoded by the plugin's decoder and agrees with RD VERSION, RD SHA and RD BATTERY-LOADED; the run record names the plugin and its version.

**Safety.**

- ECURESET HARD to the J-Link unit only.

### QS-19 - The shaker

| | |
|---|---|
| Requirements | ETB-SYS2-066 |
| Day | 5 |
| Planned | 45 min |
| Owner at the bench | yes |

**Wiring and configuration.** As ETB-SIT-25.

**Steps.**

1. `python -m benchtools run specs/shaker.yaml --bench benches/bench_pc_shaker_calibrate.yaml`

**Expected.**

- As ETB-SIT-25.

**Safety.**

- As ETB-SIT-25.

### QS-20 - The Kepler reference run (release record RR11)

| | |
|---|---|
| Requirements | None of its own |
| Day | 5 |
| Planned | 60 min |
| Owner at the bench | yes |
| Destructive | yes - the J-Link unit |

**Wiring and configuration.** The J-Link on 5C168B; the dongle on COM10; the GPD-3303D left off; a clone of innovateuk-sensor at V11.05.0000 outside both repositories.

**Steps.**

1. `python ./scripts/kepler_reference.py --bench benches/bench_pc.yaml --kepler {kepler_clone} --sensor-id 5C168B --sensor-address CE:CD:99:EE:91:C1`

**Expected.**

- Exit status 0; summary.md names the benchtools, plugin and innovateuk-sensor refs and the firmware's SHA-256; the restore check equal.

**Safety.**

- specs/qualification/README.md "The Kepler reference run"; the owner answers each warning.
