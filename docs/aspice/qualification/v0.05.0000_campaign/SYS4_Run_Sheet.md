# SYS.4 Run Sheet - ETB-SIT-01 to -25 (campaign v0.05.0000, #421)

Written by `python scripts/campaign.py sheet SYS.4` from
`specs/qualification/campaign_v0.05.0000.yaml`. Do not edit it by hand:
change the campaign file and write the sheet again (`tests/test_campaign.py`
fails while they disagree).

Prepared at the desk on 2026-12-13 for ETB-SYS4-001 §5 and §5.2. **Nothing on this sheet has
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
| ETB-SIT-03 | The supply answers, identifies itself and takes a setpoint | 1 | 15 | - | - |
| ETB-SIT-04 | The STATUS? reply decodes as the driver expects | 1 | 15 | - | - |
| ETB-SIT-05 | The supply in series and in parallel tracking, nothing wired | 1 | 20 | - | yes |
| ETB-SIT-06 | The J-Link GDB server and the driver's MI exchanges | 1 | 15 | PREP-BACKUP | yes |
| ETB-SIT-07 | An image programmed and verified; run, halt, breakpoint and step | 1 | 30 | PREP-BACKUP | yes |
| ETB-SIT-08 | UICR 0x10001080 reads back the ID in address order | 1 | 10 | - | - |
| ETB-SIT-09 | RTT read from a running target for the length of a run | 1 | 10 | - | - |
| ETB-SIT-10 | The dongle runs this project's firmware and answers the protocol | 1 | 10 | - | - |
| ETB-SIT-11 | Dongle-side and host timestamps, and their difference | 1 | 20 | - | - |
| ETB-SIT-14 | The S2-LP kit on ST's firmware; register reset values | 1 | 20 | - | - |
| ETB-SIT-24 | The S2-LP kit on the project's kit firmware | 1 | 20 | - | yes |
| ETB-SIT-17 | The PicoScope opens, reports its variant and serial, and keeps its settings | 1 | 20 | - | - |
| ETB-SIT-19 | The PPK2 found by its serial, its metadata, a stream without loss | 1 | 15 | - | - |
| ETB-SIT-21 | The TTi 1604's stream, a key press, an overrange | 1 | 30 | - | - |
| ETB-SIT-22 | The PICO2 Test Board answers, identifies itself, and its functions work | 1 | 20 | - | - |
| ETB-SIT-12 | A real target's advertising name carries its UICR ID, and the dongle connects | 1 | 15 | - | - |
| ETB-SIT-13 | rd version over BLE equals the programmed image's manifest | 1 | 10 | - | - |
| ETB-SIT-01 | The TDS3014B over VXI-11, its identity, a setting on the front panel | 2 | 15 | PREP-TDS3014B | - |
| ETB-SIT-02 | A capture over VXI-11 matches the display in scale and record length | 2 | 20 | PREP-TDS3014B | - |
| ETB-SIT-15 | Scope measurements against the probe's timing methods | 2 | 45 | PREP-TDS3014B | - |
| ETB-SIT-18 | Analogue and logic in one acquisition; the generator's stimulus | 2 | 30 | PREP-PSCOPE | - |
| ETB-SIT-20 | The PPK2 measures a known load, as its supply and in its supply line | 2 | 45 | PREP-PPK2-LOAD | yes |
| ETB-SIT-23 | A target's serial output captured through the adapter, nothing written | 2 | 15 | PREP-SERIAL | - |
| ETB-SIT-25 | The shaker - calibration with the reference, then open loop | 2 | 45 | - | yes |
| ETB-SIT-16 | CI consumes a hardware run's machine-readable results | 2 | 20 | - | - |

Planned in all: 530 minutes (8.8 h).

## Preparation items

### PREP-BACKUP - Back up the J-Link unit's flash and UICR

| | |
|---|---|
| Day | 1 |
| Planned | 10 min |
| Owner at the bench | yes |

**Wiring and configuration.** The J-Link on 5C168B, as it is.

**Steps.**

1. Check: No other session uses the J-Link, the sensor or COM10 (User Manual §8.2).
2. `python -m benchtools jlink -r jlink:// -d nRF52840_xxAA --gdb C:/Users/dermot.murphy/tools/arm-gnu-toolchain-14.2/bin/arm-none-eabi-gdb.exe read 0x10001080 4`
3. Check: The read gives "hex" "005c168b", the J-Link unit 5C168B. If not, stop and tell the owner.
4. `python -m benchtools jlink -r jlink:// -d nRF52840_xxAA --gdb C:/Users/dermot.murphy/tools/arm-gnu-toolchain-14.2/bin/arm-none-eabi-gdb.exe backup {backups}`
5. `python -m benchtools jlink -r jlink:// -d nRF52840_xxAA --gdb C:/Users/dermot.murphy/tools/arm-gnu-toolchain-14.2/bin/arm-none-eabi-gdb.exe reset --run`
6. Check: The backup's directory is named in the JSON printed, and a second copy is kept away from the run's folder.

**Expected.**

- The UICR word reads 005c168b.
- A backup directory with the flash and UICR HEX files and a manifest of their SHA-256 values.

**Safety.**

- Owner at the bench. The probe halts the sensor while it reads; the command ends with a reset.

### PREP-TDS3014B - Bring the TDS3014B onto the bench network

| | |
|---|---|
| Procedure | Bench_Preparation.md §4 |

**Expected.**

- The scope answers `benchtools scope -r <address> idn`; its address is in benches/bench_pc.yaml.

**Safety.**

- None beyond the bench rules.

### PREP-PSCOPE - Wire PicoScope channels B and C and logic input D0

| | |
|---|---|
| Procedure | Bench_Preparation.md §5 |

**Expected.**

- B and D0 on GP15, C on the PicoScope's generator output, the logic GND on the Pico's GND.

**Safety.**

- None beyond the bench rules.

### PREP-PPK2-LOAD - Make up the PPK2 loads and the D0 marker wiring

| | |
|---|---|
| Procedure | Bench_Preparation.md §2 |

**Expected.**

- Three resistors (3.3 kohm, 330 ohm, 33 ohm rated 1 W) with their measured values recorded; D0 and the logic GND wired to GP15 and the Pico's GND.

**Safety.**

- 5C1712 is unwired from VOUT for the load runs and wired back after.

### PREP-SERIAL - Fit the USB serial adapter to the target's UART

| | |
|---|---|
| Procedure | Bench_Preparation.md §3 |

**Expected.**

- The adapter's port and USB serial number recorded; RX and GND to the target, TX not wired; the target named (decision D2).

**Safety.**

- 3.3 V logic levels only.

### PREP-RESTORE - Restore the J-Link unit from the backup, and check it

| | |
|---|---|
| Day | 1 |
| Planned | 20 min |
| Owner at the bench | yes |
| Destructive | yes - the J-Link unit |

**Wiring and configuration.** The J-Link on 5C168B.

**Steps.**

1. Do: The backup's directory from PREP-BACKUP is given as --param backup=<directory>.
2. `python -m benchtools jlink -r jlink:// -d nRF52840_xxAA --gdb C:/Users/dermot.murphy/tools/arm-gnu-toolchain-14.2/bin/arm-none-eabi-gdb.exe restore --backup {backup}`
3. `python -m benchtools ble -r COM10 cmd --addr CE:CD:99:EE:91:C1 "RD VERSION"`
4. `python -m benchtools ble -r COM10 cmd --addr CE:CD:99:EE:91:C1 "RD SHA"`
5. `python -m benchtools ble -r COM10 cmd --addr CE:CD:99:EE:91:C1 "RD ID"`
6. `python -m benchtools ble -r COM10 cmd --addr CE:CD:99:EE:91:C1 "RD CONFIG"`
7. Check: The four replies equal those recorded before the first flash of the day.

**Expected.**

- The restore verifies every region against the backup and resets the sensor.
- RD VERSION, RD SHA, RD ID and RD CONFIG as before the flash.

**Safety.**

- If the restore fails after the erase, re-run the same command; if that fails too, stop and tell the owner (User Manual §8.7).

## Items

### ETB-SIT-03 - The supply answers, identifies itself and takes a setpoint

| | |
|---|---|
| Interface | ETB-SIF-02 |
| Requirements | ETB-SYS2-010, ETB-SYS2-015, ETB-SYS2-020, ETB-SYS2-021 |
| Day | 1 |
| Planned | 15 min |

**Wiring and configuration.** The GPD-3303D on COM11, as wired; CH2 feeds 5C168B, 5C1705, 5C1805 and 5C4EE7.

**Steps.**

1. `python -m benchtools psu -r COM11 info`
2. `python -m benchtools psu -r COM11 set 1 --voltage 3.3 --current 0.1`
3. Check: The front panel shows CH1 set to 3.30 V, and the OUTPUT lamp is off.
4. `python -m benchtools psu -r COM11 read`

**Expected.**

- info names GW Instek GPD-3303D, SN GER916893, firmware V1.09, 9600 baud.
- The CH1 setpoint reads back 3.30 V and the front panel shows it; the output stays off.

**Safety.**

- The setpoint is in 2.8 to 3.3 V and the output is not switched on (User Manual §4.3).

### ETB-SIT-04 - The STATUS? reply decodes as the driver expects

| | |
|---|---|
| Interface | ETB-SIF-02 |
| Requirements | ETB-SYS2-022 |
| Day | 1 |
| Planned | 15 min |

**Wiring and configuration.** As ETB-SIT-03.

**Steps.**

1. `python -m benchtools psu -r COM11 status`
2. Check: The decoded tracking (independent), output (off) and per-channel CC/CV bits match the front panel's lamps.

**Expected.**

- The status word decodes to INDEPENDENT tracking with the output off (PSU-OPEN-01); the tracking bits in series and parallel are read in ETB-SIT-05.

**Safety.**

- Read only.

### ETB-SIT-05 - The supply in series and in parallel tracking, nothing wired

| | |
|---|---|
| Interface | ETB-SIF-02, ETB-SIF-09 |
| Requirements | ETB-SYS2-023, ETB-SYS2-024 |
| Day | 1 |
| Planned | 20 min |
| Owner at the bench | yes |

**Wiring and configuration.** NOTHING wired to the GPD-3303D: the CH1 and CH2 leads come off its terminals first. The J-Link keeps 5C168B's rail up; 5C1705, 5C1805 and the gateway 5C4EE7 go off until the leads are back.

**Steps.**

1. Do: Take the CH1 and CH2 leads off the supply's terminals, then set SERIES tracking on its front panel.
2. `python -m benchtools run specs/integration/sit05_tracking.yaml with tracking=series`
3. Do: Set PARALLEL tracking on the front panel.
4. `python -m benchtools run specs/integration/sit05_tracking.yaml with tracking=parallel`
5. Do: Set INDEPENDENT tracking on the front panel, check the OUTPUT lamp is off, then wire the CH1 and CH2 leads back.
6. `python -m benchtools psu -r COM11 status`
7. Check: Tracking reads independent and the output is off, with the leads back on.

**Expected.**

- Each run reads the mode set on the front panel; the CH2 write is refused by the driver, naming the tracking (expected ERROR); the raw VSET2 is recorded, with VSET1?, VSET2? and STATUS? before and after (PSU-OPEN-05); the output switch is open at the end.
- After the runs the supply is INDEPENDENT with the output off and the leads back.

**Safety.**

- Series and parallel only with nothing wired (User Manual §4.3). INDEPENDENT again before the leads go back.
- The raw setpoint is 3.000 V, in the owner's window. psu.reset() is never used.

### ETB-SIT-06 - The J-Link GDB server and the driver's MI exchanges

| | |
|---|---|
| Interface | ETB-SIF-03 |
| Requirements | ETB-SYS2-030, ETB-SYS2-031, ETB-SYS2-032, ETB-SYS2-033, ETB-SYS2-034, ETB-SYS2-035 |
| Day | 1 |
| Planned | 15 min |
| Needs | PREP-BACKUP |
| Owner at the bench | yes |

**Wiring and configuration.** The J-Link on 5C168B.

**Steps.**

1. `python -m benchtools jlink -r jlink:// -d nRF52840_xxAA --gdb C:/Users/dermot.murphy/tools/arm-gnu-toolchain-14.2/bin/arm-none-eabi-gdb.exe info`
2. `python -m benchtools jlink -r jlink:// -d nRF52840_xxAA --gdb C:/Users/dermot.murphy/tools/arm-gnu-toolchain-14.2/bin/arm-none-eabi-gdb.exe halt`
3. `python -m benchtools jlink -r jlink:// -d nRF52840_xxAA --gdb C:/Users/dermot.murphy/tools/arm-gnu-toolchain-14.2/bin/arm-none-eabi-gdb.exe run`
4. `python -m benchtools jlink -r jlink:// -d nRF52840_xxAA --gdb C:/Users/dermot.murphy/tools/arm-gnu-toolchain-14.2/bin/arm-none-eabi-gdb.exe reset --run`

**Expected.**

- info reports the probe (S/N 682395790), the GDB server's version and the target halted or running as asked; each MI exchange parses (JLINK-OPEN-01, -02).

**Safety.**

- A GDB attach halts the SoftDevice; the last step resets the sensor so it runs (#95).

### ETB-SIT-07 - An image programmed and verified; run, halt, breakpoint and step

| | |
|---|---|
| Interface | ETB-SIF-03, ETB-SIF-08 |
| Requirements | ETB-SYS2-030, ETB-SYS2-031, ETB-SYS2-036 |
| Day | 1 |
| Planned | 30 min |
| Needs | PREP-BACKUP |
| Owner at the bench | yes |
| Destructive | yes - the J-Link unit |

**Wiring and configuration.** The J-Link on 5C168B.

**Steps.**

1. `python -m benchtools run specs/qualification/qs01b_debug.yaml`

**Expected.**

- The setup reads the UICR ID 0x5C168B before anything is erased; the reference V11.00.0000-96 image programs and verifies; halt, step and a breakpoint at main behave; the PC after a reset is current (#178 fixed).

**Safety.**

- Erases the J-Link unit. PREP-BACKUP first. The sensor stays on this image for ETB-SIT-08, -09, -12 and -13; PREP-RESTORE follows them the same day.

### ETB-SIT-08 - UICR 0x10001080 reads back the ID in address order

| | |
|---|---|
| Interface | ETB-SIF-08 |
| Requirements | ETB-SYS2-048, ETB-SYS2-049, ETB-SYS2-050 |
| Day | 1 |
| Planned | 10 min |

**Wiring and configuration.** The J-Link on 5C168B.

**Steps.**

1. `python -m benchtools jlink -r jlink:// -d nRF52840_xxAA --gdb C:/Users/dermot.murphy/tools/arm-gnu-toolchain-14.2/bin/arm-none-eabi-gdb.exe read 0x10001080 4`
2. `python -m benchtools jlink -r jlink:// -d nRF52840_xxAA --gdb C:/Users/dermot.murphy/tools/arm-gnu-toolchain-14.2/bin/arm-none-eabi-gdb.exe reset --run`

**Expected.**

- "hex": "005c168b": the validity byte 00, then 5C, 16, 8B in address order (the word 0x8B165C00).

**Safety.**

- Read only; reset after.

### ETB-SIT-09 - RTT read from a running target for the length of a run

| | |
|---|---|
| Interface | ETB-SIF-04 |
| Requirements | ETB-SYS2-034 |
| Day | 1 |
| Planned | 10 min |

**Wiring and configuration.** The J-Link on 5C168B, running the ETB-SIT-07 image.

**Steps.**

1. `python -m benchtools jlink -r jlink:// -d nRF52840_xxAA --gdb C:/Users/dermot.murphy/tools/arm-gnu-toolchain-14.2/bin/arm-none-eabi-gdb.exe rtt --duration 30 --log sit09_rtt.log`
2. `python -m benchtools jlink -r jlink:// -d nRF52840_xxAA --gdb C:/Users/dermot.murphy/tools/arm-gnu-toolchain-14.2/bin/arm-none-eabi-gdb.exe reset --run`

**Expected.**

- RTT lines arrive within 20 s and keep arriving for the 30 s; every one is in sit09_rtt.log.

**Safety.**

- Reset after the attach.

### ETB-SIT-10 - The dongle runs this project's firmware and answers the protocol

| | |
|---|---|
| Interface | ETB-SIF-05 |
| Requirements | ETB-SYS2-040, ETB-SYS2-041, ETB-SYS2-054, ETB-SYS2-055, ETB-SYS2-091 |
| Day | 1 |
| Planned | 10 min |

**Wiring and configuration.** The PCA10059 dongle on COM10.

**Steps.**

1. `python -m benchtools ble -r COM10 info`
2. `python -m benchtools ble -r COM10 firmware {dongle_manifest}`
3. Check: The flash and RAM figures in the manifest equal those in the CI build of the same commit.

**Expected.**

- The dongle reports the firmware ETB-SVD-001 names for v0.05.0000, equal to its manifest; nothing is flashed (no --update).

**Safety.**

- No update without the owner's word.

### ETB-SIT-11 - Dongle-side and host timestamps, and their difference

| | |
|---|---|
| Interface | ETB-SIF-05 |
| Requirements | ETB-SYS2-042, ETB-SYS2-043 |
| Day | 1 |
| Planned | 20 min |

**Wiring and configuration.** The dongle on COM10; the J-Link unit advertising.

**Steps.**

1. `python -m benchtools ble -r COM10 --json sit11_profile.json profile --addr CE:CD:99:EE:91:C1 --duration 30 --events`
2. `python -m benchtools ble -r COM10 --json sit11_cmd.json cmd --addr CE:CD:99:EE:91:C1 --repeat 10 "RD VERSION"`

**Expected.**

- Every event and reply carries both the dongle's microsecond time and the host's; the host-minus-dongle difference is bounded by USB and scheduling, analysed from the JSON in the record.

**Safety.**

- Scanning and reads only.

### ETB-SIT-14 - The S2-LP kit on ST's firmware; register reset values

| | |
|---|---|
| Interface | ETB-SIF-06 |
| Requirements | ETB-SYS2-046, ETB-SYS2-047 |
| Day | 1 |
| Planned | 20 min |

**Wiring and configuration.** NUCLEO-L053R8 + STEVAL-FKI433V2 on COM4, on ST's CLI firmware.

**Steps.**

1. `python -m benchtools s2lp -r COM4 info`
2. `python -m benchtools s2lp -r COM4 registers --plain`
3. Check: The register dump after a kit reset matches the documented reset values (S2LP-OPEN-01 to -05).

**Expected.**

- info reports ST's firmware and the board STEVAL-FKI433V2; every register reads its reset value.

**Safety.**

- Read only.

### ETB-SIT-24 - The S2-LP kit on the project's kit firmware

| | |
|---|---|
| Interface | ETB-SIF-19 |
| Requirements | ETB-SYS2-046, ETB-SYS2-047 |
| Day | 1 |
| Planned | 20 min |
| Owner at the bench | yes |

**Wiring and configuration.** The S2-LP kit on COM4, flashed with firmware/s2lp_kit at the version ETB-SVD-001 names, by ST-LINK (firmware/s2lp_kit/README.md, "Flash and roll back").

**Steps.**

1. Do: Back up the kit's ST firmware if no backup exists, then flash the kit firmware (README "Flash and roll back").
2. `python -m benchtools s2lp -r COM4 info`
3. `python -m benchtools run specs/qualification/qs07b_kit_firmware.yaml with sensor_id=5C168B, sensor_address=CE:CD:99:EE:91:C1`
4. Do: Roll the kit back to ST's CLI firmware.
5. `python -m benchtools s2lp -r COM4 info`

**Expected.**

- info names etb-s2lp-kit and its version; receive is on the interrupt and the deaf time is reported; after the rollback info names ST's firmware.

**Safety.**

- The ST image backup stays outside the repository (SLA0072). ECURESET HARD goes to the J-Link unit only.

### ETB-SIT-17 - The PicoScope opens, reports its variant and serial, and keeps its settings

| | |
|---|---|
| Interface | ETB-SIF-12 |
| Requirements | ETB-SYS2-010, ETB-SYS2-065 |
| Day | 1 |
| Planned | 20 min |

**Wiring and configuration.** The PicoScope 3405D on USB; channel A on the PICO2 Test Board's generator channel 1.

**Steps.**

1. `python -m benchtools pscope -r pico://HT415/0202 info`
2. `python -m benchtools run specs/qualification/qs14_picoscope.yaml --test "The PicoScope identifies itself" with serial=HT415/0202`

**Expected.**

- info reports the 3405D MSO and serial HT415/0202.

**Safety.**

- Reads only.

### ETB-SIT-19 - The PPK2 found by its serial, its metadata, a stream without loss

| | |
|---|---|
| Interface | ETB-SIF-14 |
| Requirements | ETB-SYS2-010, ETB-SYS2-026 |
| Day | 1 |
| Planned | 15 min |

**Wiring and configuration.** The PPK2 on USB (COM5), its DUT power off.

**Steps.**

1. `python -m benchtools ppk2 list`
2. `python -m benchtools ppk2 -r ppk2://D527E1DA8DBA info`
3. `python -m benchtools ppk2 -r ppk2://D527E1DA8DBA measure --duration 1`

**Expected.**

- list and info name D527E1DA8DBA; 100 000 samples in 1 s, none lost. The DUT power is not switched on.

**Safety.**

- {'No power on': '5C1712 on VOUT stays off.'}

### ETB-SIT-21 - The TTi 1604's stream, a key press, an overrange

| | |
|---|---|
| Interface | ETB-SIF-16 |
| Requirements | ETB-SYS2-051, ETB-SYS2-052, ETB-SYS2-053 |
| Day | 1 |
| Planned | 30 min |

**Wiring and configuration.** The TTi 1604 on COM13, inputs OPEN (before it goes into the PPK2 load circuit).

**Steps.**

1. `BENCHTOOLS_TTI1604=COM13 BENCHTOOLS_TTI1604_REPORT=sit21_tti1604_bench_findings.md python -m pytest -p no:cacheprovider ./tests/bench/tti1604 -v --junitxml sit21.junit.xml`

**Expected.**

- The link, key echo, frame decoding and reading rate pass; the open input on ohms is reported as overrange (#181 fixed).

**Safety.**

- Inputs open; nothing wired to the meter.

### ETB-SIT-22 - The PICO2 Test Board answers, identifies itself, and its functions work

| | |
|---|---|
| Interface | ETB-SIF-17 |
| Requirements | ETB-SYS2-017 |
| Day | 1 |
| Planned | 20 min |

**Wiring and configuration.** The PICO2 Test Board on COM14.

**Steps.**

1. `python -m benchtools pico2 -r COM14 info`
2. `python -m benchtools run specs/pico2_test_board.yaml`

**Expected.**

- info names PICO2 Test Board and the version ETB-SVD-001 names; LEDs, temperature and generator pass against the board's readback.

**Safety.**

- None beyond the bench rules.

### ETB-SIT-12 - A real target's advertising name carries its UICR ID, and the dongle connects

| | |
|---|---|
| Interface | ETB-SIF-07 |
| Requirements | ETB-SYS2-045, ETB-SYS2-048, ETB-SYS2-049, ETB-SYS2-050, ETB-SYS2-054 |
| Day | 1 |
| Planned | 15 min |

**Wiring and configuration.** The dongle on COM10; the J-Link unit on the ETB-SIT-07 image.

**Steps.**

1. `python -m benchtools ble -r COM10 scan --name 5C168B --duration 10`
2. `python -m benchtools ble -r COM10 cmd --select 5C168B "RD ID"`

**Expected.**

- The scan finds a name carrying 5C168B, the ID ETB-SIT-08 read; the link opens and RD ID answers 5C168B.

**Safety.**

- Reads only.

### ETB-SIT-13 - rd version over BLE equals the programmed image's manifest

| | |
|---|---|
| Interface | ETB-SIF-07 |
| Requirements | ETB-SYS2-036, ETB-SYS2-041 |
| Day | 1 |
| Planned | 10 min |

**Wiring and configuration.** As ETB-SIT-12.

**Steps.**

1. `python -m benchtools ble -r COM10 cmd --select 5C168B "RD VERSION"`
2. Check: The version equals specs/qualification/firmware/v11.00.0000-96/firmware_manifest.json, the image ETB-SIT-07 programmed.

**Expected.**

- RD VERSION equals the manifest's version.

**Safety.**

- Then PREP-RESTORE.

### ETB-SIT-01 - The TDS3014B over VXI-11, its identity, a setting on the front panel

| | |
|---|---|
| Interface | ETB-SIF-01 |
| Requirements | ETB-SYS2-010, ETB-SYS2-060 |
| Day | 2 |
| Planned | 15 min |
| Needs | PREP-TDS3014B |

**Wiring and configuration.** The TDS3014B on the bench network (Bench_Preparation.md §4); CH1 and CH2 on GP15 through a tee, CH3 on the UDA1334A's left output.

**Steps.**

1. `python -m benchtools scope -r TBD-tds3014b-address idn`
2. `python -m benchtools run specs/qualification/qs04_scope.yaml --test "The scope identifies itself and takes its settings"`
3. Check: The front panel shows CH3 at 200 mV/div and the trigger at 1.65 V on CH1, rising.

**Expected.**

- The portmapper answers, the VXI-11 link opens, idn names the TDS3014B with its serial and firmware; the settings show on the front panel.

**Safety.**

- None beyond the bench rules.

### ETB-SIT-02 - A capture over VXI-11 matches the display in scale and record length

| | |
|---|---|
| Interface | ETB-SIF-01 |
| Requirements | ETB-SYS2-061, ETB-SYS2-064 |
| Day | 2 |
| Planned | 20 min |
| Needs | PREP-TDS3014B |

**Wiring and configuration.** As ETB-SIT-01, with GP15 running a 1 kHz square wave.

**Steps.**

1. `python -m benchtools pico2 -r COM14 wr freq 3 1k`
2. `python -m benchtools pico2 -r COM14 wr wave 3 square`
3. `python -m benchtools pico2 -r COM14 routine freq start 3`
4. `python -m benchtools scope -r TBD-tds3014b-address capture -c 1 --vdiv 1 --tdiv 0.0004 --record-length 10000 --trigger-source 1 --trigger-level 1.65 --csv sit02.csv --screenshot sit02.png`
5. `python -m benchtools pico2 -r COM14 routine all abort`
6. Check: The CSV's record length (10 000 points), volts per division and time span agree with the screenshot and the front panel.

**Expected.**

- The record has 10 000 points over 4 ms; its high and low levels agree with the screen's within a division's tenth.

**Safety.**

- None beyond the bench rules.

### ETB-SIT-15 - Scope measurements against the probe's timing methods

| | |
|---|---|
| Interface | ETB-SIF-10 |
| Requirements | ETB-SYS2-035, ETB-SYS2-062 |
| Day | 2 |
| Planned | 45 min |
| Needs | PREP-TDS3014B |

**Wiring and configuration.** As ETB-SIT-01. The probe's half needs a target signal both see (decision D3), TBD.

**Steps.**

1. `python -m benchtools run specs/qualification/qs04_scope.yaml --test "The scope identifies itself and takes its settings" --test "The period, measured by the instrument and by the host, agree" --test "Two channels on one edge switch within the stated spread"`
2. Check: Blocked until decision D3 names a target signal the J-Link can time and the scope can see.

**Expected.**

- The scope's two period methods agree within 1 us; the spread of two channels on one edge is within 5 ns. The probe comparison is blocked until D3.

**Safety.**

- None beyond the bench rules.

### ETB-SIT-18 - Analogue and logic in one acquisition; the generator's stimulus

| | |
|---|---|
| Interface | ETB-SIF-13 |
| Requirements | ETB-SYS2-065 |
| Day | 2 |
| Planned | 30 min |
| Needs | PREP-PSCOPE |

**Wiring and configuration.** PicoScope A on the UDA1334A's left output, B and D0 on GP15, C on the PicoScope's generator output (Bench_Preparation.md §5).

**Steps.**

1. `python -m benchtools run specs/qualification/qs14_picoscope.yaml with serial=HT415/0202`
2. `python -m benchtools pico2 -r COM14 routine freq start 3`
3. `python -m benchtools pscope -r pico://HT415/0202 capture -c A B --range 5 --digital 0 --trigger B --level 1.65 --slope RISE --interval 1e-6 --samples 10000 --csv sit18.csv`
4. `python -m benchtools pico2 -r COM14 routine all abort`
5. `python scripts/campaign.py judge edges sit18.csv --logic D0 --analog B_volts --threshold 1.65 --max-samples 2`

**Expected.**

- One block holds A, B and D0 on one time base; D0's rising edge and B's crossing of 1.65 V are within 2 samples of each other; channel C captures the generator's 1 Vpp sine within 0.1 V.

**Safety.**

- None beyond the bench rules.

### ETB-SIT-20 - The PPK2 measures a known load, as its supply and in its supply line

| | |
|---|---|
| Interface | ETB-SIF-15 |
| Requirements | ETB-SYS2-026 |
| Day | 2 |
| Planned | 45 min |
| Needs | PREP-PPK2-LOAD |
| Owner at the bench | yes |

**Wiring and configuration.** Bench_Preparation.md §2. The resistor on VOUT/GND with the TTi 1604 in series (mA jack), D0 on GP15. 5C1712 unwired.

**Steps.**

1. `python -m benchtools run specs/qualification/qs12_ppk2_load.yaml with volts=3.0, load_ohms=330.0, expected_ua=9091.0, tolerance_ua=182.0, pulse_charge_uc=454.5, pulse_charge_tolerance_uc=9.1`
2. Check: The TTi 1604 read 9.09 mA within its range's accuracy while the load was on.
3. Do: For the ammeter half, rewire as Bench_Preparation.md §2.3, only with the owner's word for this run.
4. `python -m benchtools run specs/qualification/qs12b_ppk2_ammeter.yaml with volts=3.0, expected_ua=9091.0, tolerance_ua=182.0 (needs --psu-output-approved)`

**Expected.**

- 9.09 mA (3.0 V over 330 ohm) within 2 %, as the TTi 1604 reads it; 9 or 10 pulses marked by D0, 50 ms wide, 454.5 uC each; 3.4 V refused; under 1 uA once off.

**Safety.**

- The PPK2's voltage_limit is 3.3 V. The ammeter half closes the GPD-3303D's one output switch, which also powers CH2's units at CH2's setpoint - only with the owner's word for that run (User Manual §4.3).
- The 330 ohm resistor takes about 27 mW at 3.0 V.

### ETB-SIT-23 - A target's serial output captured through the adapter, nothing written

| | |
|---|---|
| Interface | ETB-SIF-18 |
| Requirements | ETB-SYS2-037 |
| Day | 2 |
| Planned | 15 min |
| Needs | PREP-SERIAL |

**Wiring and configuration.** Bench_Preparation.md §3. The adapter's RX and GND on the target's TX and GND; the adapter's TX not wired.

**Steps.**

1. `python -m benchtools serial -r TBD-adapter-port "RD PORT" "RD BAUD" "RD FORMAT"`
2. `python -m benchtools run specs/qualification/qs13_serial_capture.yaml with value_pattern=TBD, value_min=TBD, value_max=TBD, end_pattern=TBD, end_value=TBD`
3. Check: The adapter's TX lamp (if it has one) stayed dark for the whole run.

**Expected.**

- Every line the target printed after its reset is in the event log, in order; the capture ends at the pattern; a capture with no match ends at its window.

**Safety.**

- The adapter's TX is left unwired, so nothing can reach the target.

### ETB-SIT-25 - The shaker - calibration with the reference, then open loop

| | |
|---|---|
| Interface | ETB-SIF-20, ETB-SIF-21 |
| Requirements | ETB-SYS2-066 |
| Day | 2 |
| Planned | 45 min |
| Owner at the bench | yes |

**Wiring and configuration.** The exciter on the PICO2 Test Board's generator channel 2, with 5C314E on it as the reference (benches/bench_pc_shaker_calibrate.yaml).

**Steps.**

1. `python -m benchtools run specs/shaker.yaml --bench benches/bench_pc_shaker_calibrate.yaml`

**Expected.**

- A calibration measured and valid; 5 mm/s RMS at 10 Hz set open loop and read by the reference within the calibration's uncertainty; the shaker off at the end.

**Safety.**

- Amplitude at most 80 %, 10 Hz and up; on the reference only RD and ROUTINE SCREEN; restore its settings after (User Manual §8.2).

### ETB-SIT-16 - CI consumes a hardware run's machine-readable results

| | |
|---|---|
| Interface | ETB-SIF-11 |
| Requirements | ETB-SYS2-079 |
| Day | 2 |
| Planned | 20 min |

**Wiring and configuration.** None.

**Steps.**

1. `python scripts/campaign.py judge junit ../ETB-SIT-22/02_pico2_test_board.junit.xml`
2. Check: The record pull request carries this day's JUnit and JSON, and its CI run of tests/test_qualification_records.py passes on them.

**Expected.**

- The judge reads the JUnit of a hardware run (ETB-SIT-22's specification run) and agrees with its JSON; CI does the same for every committed record.

**Safety.**

- None.
