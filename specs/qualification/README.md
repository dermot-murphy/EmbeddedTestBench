# Hardware qualification — procedure (ETB-SYS5-001, #176)

These specifications are the hardware configuration of ETB-SYS5-001's
qualification scenarios. They run against `benches/bench_pc.yaml`, the Windows
bench PC. The results of the 2026-10-04 campaign and their evidence are in
ETB-SYS5-002 and `docs/aspice/qualification/2026-10-04/`.

**The `v0.06.0000` campaign (#421)** runs the integration cases and these
scenarios item by item from `campaign_v0.06.0000.yaml`, with
`python scripts/campaign.py run <ID> --out <folder>`. Its run sheets, bench
preparation, schedule and open decisions are in
`docs/aspice/qualification/v0.06.0000_campaign/`. The runner refuses a run
that breaks the limits below, but it does not replace reading a specification
before running it. The order in the table below is the 2026-10-04 campaign's;
the `v0.06.0000` order is the campaign file's.

## Safety limits, set by the owner

These rules apply while any sensor or the gateway is wired to the
GPD-3303D's outputs (owner, 2026-12-10, #471). Since 2026-12-04 channel 2
powers the J-Link unit 5C168B, 5C1805, 5C1705 and the gateway 5C4EE7 (Kepler
TX-1255); during the 2026-10-04 campaign it was 5C1712. While any is wired:

- the supply stays in **INDEPENDENT** tracking: series or parallel could put up
  to twice the intended voltage on the sensor;
- every voltage setpoint stays **between 2.8 V and 3.3 V**;
- **no output is switched on**;
- the driver's `psu.reset()` is not used, because it sets 0 V.

`qs03_supply.yaml` keeps to these limits. Before running any specification
that touches the supply, check that it does too.

## Before starting

1. Check the ports against the serial numbers in `benches/bench_pc.yaml`. The
   COM numbers can change when a device is re-plugged.
2. Leave the multimeter's inputs open; QS-09 depends on it.
3. **Back up the J-Link unit** before QS-01: the sensor the bench's J-Link is
   on, the only sensor approved for destructive tests (owner, 2026-12-10,
   #471). It is 5C168B since 2026-12-04, and was 5C1712 in the 2026-10-04
   campaign. QS-01 and QS-01b chip-erase it; their setup reads the probe's
   UICR ID first and stops unless it is `sensor_id`, `0x5C168B`.

   ```
   nrfjprog -f NRF52 --readcode 5C168B_full_backup.hex --readuicr
   nrfjprog -f NRF52 --reset
   ```

   Keep a second copy away from the session's scratch area.
4. Use a Python with pyserial and pyyaml. On the bench PC that is
   `C:\compilers\python\python311\python.exe`.

## Order, and what each run needs

Write each run's evidence beside the others:

`--event-log E/<id>.events.jsonl --markdown E/<id>.md --json E/<id>.json --junit E/<id>.junit.xml`

| Order | Scenario | Command | Needs |
|---|---|---|---|
| 1 | QS-01 | `benchtools run specs/qualification/qs01_bringup.yaml --bench benches/bench_pc.yaml` | The backup. Flashes V10.01.2000 |
| 2 | QS-01b | `... qs01b_debug.yaml ...` | Flashes the reference V11.00.0000-96 release build and loads its ELF |
| 3 | restore | see below | The backup |
| 4 | QS-02 | `... qs02_kepler_commands.yaml ...` | The sensor's own firmware, restored |
| 5 | QS-07 | `... qs07_subghz_link.yaml ...` | The S2-LP kit on COM4, running ST's CLI firmware |
| 5b | QS-07 | `... qs07b_kit_firmware.yaml ...` | The S2-LP kit on COM4, flashed with the project's kit firmware (`firmware/s2lp_kit/README.md`, "Flash and roll back"). Kit firmware V1.01.0000 or later, which transmits (#463); every test is expected to pass. Roll the kit back to ST's firmware afterwards (#457) |
| 6 | QS-03 | `... qs03_supply.yaml ...` | The supply in INDEPENDENT, outputs off |
| 7 | QS-06 | `... qs06a_missing_instrument.yaml ...` and `... qs06b_refusals.yaml ...` | Then reset the sensor (below) |
| 8 | QS-09 | `set BENCHTOOLS_TTI1604=COM13` and `set BENCHTOOLS_TTI1604_REPORT=E\qs09_tti1604_bench_findings.md`, then `python -m pytest tests/bench/tti1604 -v --junitxml=E\qs09.junit.xml` | Multimeter inputs open |
| 9 | QS-10 | `... qs10_bench_identity.yaml ...`, then the same with `--simulate` and `_simulated` in the evidence names | Every instrument except the J-Link |
| 10 | QS-08 | `gh run list --branch develop` | CI's latest runs on `develop` |

`...` stands for `python -m benchtools run specs/qualification/`, plus the bench
option and the evidence options above.

### Restoring the sensor (after QS-01b)

```
nrfjprog -f NRF52 --eraseall
nrfjprog -f NRF52 --program 5C168B_full_backup.hex --verify
nrfjprog -f NRF52 --readcode after_restore.hex --readuicr
nrfjprog -f NRF52 --reset
```

`after_restore.hex` must be byte-identical to the backup (`cmp`). Check that the
sensor answers `RD VERSION` with its own version again.

### After any run that attaches the J-Link

A GDB attach halts the sensor's SoftDevice, and after detach the sensor faults
and stops advertising (#95). Reset it:

```
nrfjprog -f NRF52 --reset
```

## The Kepler reference run (QS-20, release record RR11)

The bench is qualified against the Kepler firmware named for each release
from `v0.05.0000` (ETB-SUP8-001 §5.6, RR11; #239). The run is one command,
`scripts/kepler_reference.py`, made on the bench PC with the owner at the
bench (`docs/User_Manual.md` §8.2). It should take about an hour, most of
it Kepler's command documents (an estimate from Kepler's runs; not yet
measured).

| Step | What runs | Where |
|---|---|---|
| Refusal checks | The firmware's SHA-256, the clone's commit (the run file's full 40-character SHA) and that it has no change to a tracked file, every subset file present, the sensor ID against the run file's unit. Any one refuses the run (exit 2) before an instrument is opened | The script |
| Probe check | `benchtools jlink read 0x10001080 4`, then `reset --run`: the ID word in the probe's UICR must be a valid record of `--sensor-id`, or the run is refused (exit 2) before anything is backed up or programmed. On a simulated probe (`sim://`) the word expected is the simulator's own, `0A1B2C` | `0_probe/` |
| 1 | `kepler_reference.yaml`, with `--stop-on-error`. Its setup checks that the sensor at `--sensor-address` answers `RD ID` with `--sensor-id`; a setup step that does not pass stops the run before any test, so a wrong address is caught before the backup. Then `RD VERSION`, `RD SHA`, `RD ID`, `RD CONFIG` recorded; the J-Link backup (whole flash and UICR, checked); the reference image programmed and verified with the sensor ID word at `0x10001080` kept; the sensor found by its ID and checked to report the reference version | `1_before/` |
| 2 | Only if step 1 passed: each item of the run file's subset, in order, from the clone. A failing item does not stop the next | `2_kepler_<nn>_<name>/` |
| 3 | Whenever step 1 wrote a backup, whatever happened after it: `kepler_reference_restore.yaml` - the restore from that backup (a pre-restore backup of the reference image first, then a chip erase, every region programmed, verified and read back against the backup's SHA-256) and the restore check: the four replies equal those of step 1 | `3_restore/` |

Every folder is under the run's folder,
`results/kepler_reference/<UTC time>/` (git ignored), with `summary.md` and
`summary.json`: the `benchtools` version and commit, the Kepler plugin's ref,
the innovateuk-sensor ref and commit, the firmware and its SHA-256, each
step's result and the restore check. Copy the run's folder, less the backup's
HEX files (they are the sensor's own image; keep them on the bench PC), into
`docs/aspice/qualification/<date>/` for the RR11 record in ETB-SYS5-002.

### What the run file holds

`kepler_reference_run.yaml` is the run's parameters, and the file a release
changes: the firmware (path, SHA-256, the version `RD VERSION` reports), the
innovateuk-sensor ref and commit, the unit the subset is written for, and the
subset, each item with its path in the clone and why it is in. The two
specifications keep the simulated sensor's values, and the first names a
16-byte stand-in image beside it (`kepler_reference_simulated.hex`), so
that they pass on `benches/simulated_bench.yaml` in any checkout; the script writes copies with the run's
values into the run's folder and runs those.

For `v0.05.0000` (owner's decisions of 2026-12-09 on #239): Kepler
V11.05.0000 for PCB V4X, the RELEASE image with bootloader V2.00.0000 and
SoftDevice s140 7.2.0 in one HEX file
(`KAPPAX_APP_SDK17_PCB_V4X_RELEASE-plus-bl-and-softdevice.hex`, SHA-256
`75a14e8e...6a102`, from the tag's `KAPPAX_APP_SDK17_PCB_V4X_RELEASE.zip`),
innovateuk-sensor tag `V11.05.0000` (533434bb2), and this subset, on Kepler's
J-Link unit 5C168B:

| Item | Kind | Why it is in |
|---|---|---|
| `release_since_v10_00_0000/session_a_c.md` | Command document | Sessions A to C over BLE; Kepler also runs it on RELEASE (`run_release.sh` part b). The version and SHA are recorded, not judged |
| `release_since_v10_00_0000/session_e.md` | Command document | Session E's dongle-only cases, also run on RELEASE in part b |
| `release_since_v10_00_0000/session_v10.md` | Command document | The V10 session's dongle-only cases, also run on RELEASE in part b |
| `release_since_v10_00_0000/session_f_h_k.md` | Command document | OT-F-04, OT-H-05, OT-K-04, also run on RELEASE in part b. OT-F-04 needs no gateway answering: with the supply off the test gateway is off |
| `tx_988_routine_start_refusals_nack/` | Specification | Routine START refusals answer a NACK; the dongle only, no supply switched, no version checked |
| `tx_1289_iocntrl_release_on_disconnect/` | Specification | An IOCNTRL LED override ends at a disconnection; the dongle only, nothing written to NVM |

(Paths under `software/test/bench/` in the clone.) What is left out, and why:

| Left out | Why |
|---|---|
| `release_quick.yaml`, `run_release.sh` and its parts | Written for the DEBUG candidate: RTT (`FFT Captured:` in OT-E-18), the candidate's version pinned by `candidate_image.yaml` (`V11.04.0000-455-g343680195` at this tag), the supply switched, other units; part a reflashes the J-Link unit itself. About two days (owner's decision of 2026-12-09) |
| The other `tx_*` specifications of part a, `session_*.yaml`, `release_rf_encoding.yaml`, `session_eol.yaml` | Each switches the GPD-3303D (`psu` in its instruments). CH2 also feeds 5C1805, 5C1705 and the test gateway |
| `tx_1239`, `tx_1313`, `tx_1044` | Run on the PPK2 unit 5C1712 |
| `tx_1078_firmware_test_hooks`, `manual_ble_rf.yaml` | DEBUG test hooks; `manual_ble_rf.yaml` is written for DEBUG and checks the candidate version |
| `release_roping.yaml`, `release_legacy_*.yaml`, `release_ota.yaml`, `ot_k_16_*.yaml`, `dfu_*.yaml` | Program or update other images: the run programs the reference image only |
| `tap_*.yaml`, `power/`, the `*_5c1805.yaml` copies | Other units, the shaker, the PPK2, or the J-Link unplugged |
| `gateway_responses.py`, `fft_captures_per_wakeup.py` and the other judges | They judge the logs of specifications left out |

### Before the run

1. **The probe's sensor.** The J-Link has moved before (from 5C1712 to
   5C168B on 2026-12-04, Kepler TX-1255; #471). Read the ID word in its UICR,
   then let the core run again, because the read leaves it halted:

   ```
   python -m benchtools jlink -r jlink:// -d nRF52840_xxAA --gdb <gdb> read 0x10001080 4
   python -m benchtools jlink -r jlink:// -d nRF52840_xxAA --gdb <gdb> reset --run
   ```

   `<gdb>` is the `gdb_executable` of `benches/bench_pc.yaml`. For 5C168B the
   word is `0x8B165C00`: bytes `00 5C 16 8B`, ID `5C168B`. Take the sensor's
   BLE address from Kepler's `software/test/bench/bench_units.yaml` and
   `bench_sensors.md` (5C168B: `CE:CD:99:EE:91:C1`). If the probe is on any
   unit other than the run file's `unit`, stop: the subset is written for
   that unit, and the script refuses another `--sensor-id`. The script makes
   the same read itself before it backs anything up, and refuses the run if
   the probe's word is not `--sensor-id`; this manual read is so that a
   wrong probe is found before the run is started.
2. **The supply.** The J-Link powers its sensor; the GPD-3303D need not be on
   (owner, 2026-12-09). Leave it off: CH2 also feeds 5C1805, 5C1705 and the
   test gateway 5C4EE7, and OT-F-04 needs no gateway answering.
3. **The clone.** A clone of innovateuk-sensor at the run file's ref, outside
   both repositories' working folders, with the operator's own credentials.
   The script only reads it; never edit it, or the run is refused:

   ```
   git clone --branch V11.05.0000 https://github.com/Sensoteq/innovateuk-sensor.git <clone>
   ```
4. **The firmware.** The run file's `firmware.path`, unpacked from the
   release package; the script checks its SHA-256.
5. **The dongle.** On COM10 as `benches/bench_pc.yaml` says, with nothing
   else holding it: close any BLE monitor or viewer first.

### The run

```
python scripts/kepler_reference.py --bench benches/bench_pc.yaml --kepler <clone> ^
    --sensor-id 5C168B --sensor-address CE:CD:99:EE:91:C1
```

Each `benchtools run` shows its warning and asks for `yes` at the terminal:
the owner answers each one. `--acknowledge` answers them all up front, for an
unattended run the owner has agreed to. Exit status: 0 every step passed, 1
one did not, 2 refused before anything was backed up or programmed.

### If the script itself stops

If the script cannot finish its restore step (the PC stops, the terminal is
closed), restore by hand from the backup in `1_before/backup/<UTC time>/`,
then check the sensor's four replies against `1_before/report.md`:

```
python -m benchtools jlink -r jlink:// -d nRF52840_xxAA --gdb <gdb> restore --backup <run folder>/1_before/backup/<UTC time>
```

## Reading the results

Some tests are written to end in ERROR, because the requirement is that the
bench refuses. Their names say "(expected ERROR)" or "(expected FAIL)", and
ETB-SYS5-002 reads such an outcome as the pass.

When a run ends otherwise, keep its evidence under `attempts/` with a numbered
name, and record why in ETB-SYS5-002. Never overwrite it.
