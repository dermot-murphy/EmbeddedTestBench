# #246 shaker driver: bench check, 2026-12-09

The shaker driver (`benchtools.instruments.shaker`) on the bench PC, run through
its Python API by `bench_check.py`, not through the runner: `specs/shaker.yaml`
carries a safety warning, and this check was made by a Claude Code session,
which does not acknowledge a warning on the owner's behalf.

**Superseded by `../246_shaker_modes/`; still evidence for `regulate` and
`hold`, the calibration aids.** This check exercised the first design, in which
the shaker regulated in a closed loop on the reference in use. Later the same
day the owner decided that the shaker holds one sensor, so it is calibrated
with the reference and then used open loop with the device under test and no
reference; that design's check, the calibration in use and the open loop, is
`../246_shaker_modes/`. The driver of this check is the earlier one, and its
calibration file (`shaker_calibration.json`, version 1) is not read by the
present driver; `bench_check.py` here no longer runs against it.

What this record still verifies, because the code it exercised is unchanged in
substance (moved to `closed_loop.py`, the calibration mode's aid):

- `regulate` with the reference on the exciter: the secant loop reaching a
  target within its tolerance (5 mm/s at 10 Hz in 3 measurements from no
  calibration, in 1 from a calibration; 1 mm/s at 159.2 Hz in 1), stopping at
  the `amp_max_pct` limit when the target is out of reach (5 and 10 mm/s at
  159.2 Hz), and giving up after `max_iterations` (2 mm/s at 50 Hz);
- `hold`: repeated measurements of the reference at one setting (64.5 s within
  -3.6 % at 10 Hz; 78.5 s within 0.7 % at 159.2 Hz);
- the channel stopped after each loop, hold and frequency and on closing;
- the Kepler reference's requests (`RD` and `ROUTINE SCREEN` only), the band
  velocity against the sensor's own `RD SCREEN-VEL-RMS`, and the restore of
  its screen settings.

It does not verify the calibration file, its uncertainty, or anything of the
use mode.

## What was used

| Item | Detail |
|---|---|
| Generator | PICO2 Test Board on COM14, firmware `Pico 2/SHT30 V1.00.0000 (9955ed5)`, channel 2, sine, driving the exciter |
| Reference | Kepler sensor **5C314E** (BLE `E4:69:B9:0F:6B:3C`, battery, no J-Link) on the exciter, Z axis, read with its screen routine through the dongle on COM10 by the Kepler plugin's reference (`plugins/kepler/reference.py`) |
| Sensor as found | `RD VERSION` = `V11.05.0000-95-G2F34CCD99`, `RD SHA` = `2F34CCD99`, `RD MODE` = `NORMAL`, `RD SCREEN-SETTINGS` = `400,16384` (`results_identify.json`) |
| Limits | `amp_max_pct` 80, `freq_range_hz` [10, 200], `on_limit_s` 600, `settle_s` 2, tolerance 5 %, at most 8 measurements a loop |
| Nothing else | No supply, J-Link, 5C1712, S2-LP kit or other instrument was opened |

Requests sent to 5C314E, counted from the four BLE logs: `RD ID`, `RD VERSION`,
`RD SHA`, `RD MODE` (5 each), `RD SCREEN-SETTINGS` (7), `RD LIVEDATA-SAMP-SCALE`,
`RD LIVEDATA-Z`, `RD SCREEN-VEL-RMS` (46 each), `ROUTINE SCREEN START` (48) and
`ROUTINE SCREEN RESULTS` (48). Nothing else. No download needed a second request.

## Phases

| Phase | Started | Files |
|---|---|---|
| identify | 13:50 | `results_identify.json`, `ble_identify.log` |
| calibrate | 13:51 | `results_calibrate.json`, `shaker_calibration.json`, `ble_calibrate.log`, `events_calibrate.log` |
| regulate | 13:57 | `results_regulate.json`, `ble_regulate.log`, `events_regulate.log` |
| restore, first run | 14:04 | `results_restore_first.json`, `ble_restore_first.log` |
| restore | 14:05 | `results_restore.json`, `ble_restore.log` |

The generator channel was stopped after each frequency, at the end of each
loop and hold, and on closing, in `finally` blocks (`shaker off` in each events
log). The first restore run recorded with the settings its own session found
(`1600,8192`, left by the last regulate capture), not those found at
identify; `bench_check.py` was corrected and the restore run again with
`400,16384`. `RD SCREEN-SETTINGS` then read `400,16384`, as found.

## Calibration (tone velocity, mm/s RMS, Z)

| amp % | 10 Hz | 50 Hz | 159.2 Hz |
|---|---|---|---|
| 10 | 0.742 | 0.440 | 0.140 |
| 20 | 1.428 | 1.346 | 0.300 |
| 30 | 2.256 | 2.609 | 0.434 |
| 40 | 2.952 | 2.666 | 0.578 |
| 50 | 3.993 | 2.642 | 0.715 |
| 60 | 4.994 | - | 0.882 |
| 70 | 5.724 | - | 1.010 |
| 80 | - | - | 1.157 |

10 Hz and 159.2 Hz were extended above 50 % because their targets needed it;
10 Hz stopped at 70 %, 10 % above the estimate for 5 mm/s. 50 Hz is flat above
30 %, about 2.6 mm/s.

## Loop results (tolerance 5 %)

| Target | Start | Measurements | Result | Hold |
|---|---|---|---|---|
| 10 Hz, 5 mm/s, no calibration | 20 % (a quarter of 80 %) | 3: 20 %, 40 %, 61.4 % | **Reached**: 5.062 mm/s (+1.2 %) | - |
| 10 Hz, 5 mm/s, from the calibration | 60.1 % | 1 | **Reached**: 4.931 mm/s (-1.4 %) | **Held** 64.5 s, 7 measurements, 4.819 to 4.972 mm/s, mean 4.903, worst -3.6 % |
| 50 Hz, 2 mm/s, from the calibration | 25.2 % | 8 | **Not reached**: 1.860 mm/s (-7.0 %) after 8; switched off | - |
| 159.2 Hz, 1 mm/s, from the calibration | 69.2 % | 1 | **Reached**: 1.019 mm/s (+1.9 %) | **Held** 78.5 s, 4 measurements, 0.997 to 1.007 mm/s, worst +0.7 % |
| 159.2 Hz, 5 mm/s (V10-D D-06) | 80 % | 1 | **Not reached**: 1.158 mm/s at the 80 % limit; switched off | - |
| 159.2 Hz, 10 mm/s (V10-D D-01) | 80 % | 1 | **Not reached**: 1.157 mm/s at the 80 % limit; switched off | - |

At 50 Hz the exciter did not repeat itself: 37.9 % gave 2.743 mm/s and 38.0 %
gave 1.860 mm/s in the same loop, against 2.609 mm/s at 30 % in the
calibration six minutes earlier. The loop stopped after its 8 measurements and
switched the shaker off, as designed. The cause is not known.

## The sensor's own figure

`RD SCREEN-VEL-RMS` (Z) after each recording is the sensor's broadband value.
It agrees with the driver's band value (for example 5.11 against 5.122 mm/s at
10 Hz and 50 %, 6.13 to 6.20 against 6.06 to 6.33 mm/s during the 10 Hz hold),
and is about 25 % above the tone at 10 Hz: with the loop holding the tone at
4.9 mm/s, the sensor reported about 6.2 mm/s. X and Y read 0.5 to 1.0 mm/s
throughout, the sensor's floor.

## Re-running

From the worktree root, with the instruments as above:

    python docs/aspice/qualification/2026-12-09/246_shaker/bench_check.py identify
    python docs/aspice/qualification/2026-12-09/246_shaker/bench_check.py calibrate
    python docs/aspice/qualification/2026-12-09/246_shaker/bench_check.py regulate
    python docs/aspice/qualification/2026-12-09/246_shaker/bench_check.py restore
