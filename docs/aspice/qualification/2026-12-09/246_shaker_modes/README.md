# #246 shaker, two modes: bench check, 2026-12-09

The owner decided on 2026-12-09 that the shaker holds one sensor: it is
calibrated with a reference accelerometer on it, and in a project it is used
with the device under test on it and no reference, the drive set open loop from
the calibration. This check exercises both modes of the driver
(`benchtools.instruments.shaker`) on the bench PC, through its Python API
(`bench_check.py`), not the runner: `specs/shaker.yaml` carries a safety
warning, and a Claude Code session does not acknowledge a warning on the
owner's behalf.

The same sensor, Kepler unit 5C314E, was the reference in the calibration mode
and an independent *check* in the use mode. In a project there is no such
check; it is here only to show what the open loop gives.

## What was used

| Item | Detail |
|---|---|
| Generator | PICO2 Test Board on COM14, channel 2, sine, driving the exciter (`shaker_id` `bench-pc-exciter-1`) |
| Sensor | Kepler sensor **5C314E** (BLE `E4:69:B9:0F:6B:3C`, battery, no J-Link) on the exciter, Z axis, read with its screen routine through the dongle on COM10 by the Kepler plugin's reference (`plugins/kepler/reference.py`) |
| Sensor before | `RD VERSION` = `V11.05.0000-95-G2F34CCD99`, `RD SHA` = `2F34CCD99`, `RD MODE` = `NORMAL`, `RD SCREEN-SETTINGS` = `400,16384` (`results_calibrate.json`) |
| Limits | `amp_max_pct` 80, `freq_range_hz` [10, 200], `on_limit_s` 600, `settle_s` 2 |
| Mass | 5C314E's mass is not known, so none is recorded; every setting warns of it |
| Nothing else | No supply, J-Link, 5C1712, S2-LP kit or other instrument was opened |

Requests sent to 5C314E, counted from the three BLE logs: `RD ID`, `RD VERSION`,
`RD SHA`, `RD MODE` (3 each), `RD SCREEN-SETTINGS` (4), `RD LIVEDATA-SAMP-SCALE`,
`RD LIVEDATA-Z`, `RD SCREEN-VEL-RMS` (45 each), `ROUTINE SCREEN START` (46) and
`ROUTINE SCREEN RESULTS` (46). Nothing else: no `WR`, `ECURESET`, `DFU`, `RD
EOL`, mode change or factory command.

| Phase | Time (UTC) | Files |
|---|---|---|
| calibrate | 14:38 to 14:47 | `results_calibrate.json`, `ble_calibrate.log`, `events_calibrate.log`, `shaker_calibration.json` (a copy of `benches/calibration/bench_pc_shaker.json`) |
| use | 14:47 to 14:51 | `results_use.json`, `ble_use.log`, `events_use.log` |
| restore | 14:51 to 14:52 | `results_restore.json`, `ble_restore.log` |

The generator channel was stopped at the end of each frequency, each setting
and each phase, in `finally` blocks (`shaker off` in the events logs), and
aborted once more on the board itself at the end of each phase.

## The calibration (calibration mode)

`benches/calibration/bench_pc_shaker.json`, SHA-256
`af6b59b466411250ff7e3598501e0cbaa7d8ad956421e2c426dcdcab2478d42d`, made
2026-12-09T14:38:27Z: two passes over each frequency's settings. Tone velocity,
mm/s RMS, the mean of the two passes:

| amp % | 10 Hz | 50 Hz | 159.2 Hz |
|---|---|---|---|
| 10 | | 0.490 | |
| 20 | 1.516 | 0.768 | |
| 30 | 2.280 | 1.492 | |
| 40 | 3.194 | 2.210 | 0.581 |
| 50 | 4.005 | 2.755 | 0.712 |
| 60 | 4.903 | | 0.863 |
| 70 | 5.569 | | 1.015 |
| 80 | | | 1.160 |

| Frequency | Repeatability | Interpolation | Expanded uncertainty (k = 2) | Range set in use |
|---|---|---|---|---|
| 10 Hz | 2.27 % | 2.01 % | **6.1 %** | 1.52 to 5.57 mm/s |
| 50 Hz | 28.6 % | 18.2 % | **67.7 %** | 0.49 to 2.75 mm/s |
| 159.2 Hz | 0.85 % | 1.22 % | **3.0 %** | 0.58 to 1.16 mm/s |

The reference's own uncertainty is not known and is not included (the file
says so). At 50 Hz the two passes disagreed by up to a factor of 2.3 (3.08 and
1.34 mm/s at 40 %): the exciter's response there does not repeat
(SHAKER-OPEN-04), and the calibration states it as a 68 % uncertainty rather
than hiding it.

## The use mode

The shaker opened in the use mode from that file (`calibration_status`: valid,
age 0.01 days), with 5C314E named as the `check`.

| Target | Set open loop | Check, once set | Check over the hold |
|---|---|---|---|
| 10 Hz, 5 mm/s (V10-D D-02's stimulus) | amp 61.46 %, ±6.1 % | 5.067 mm/s, +1.3 %, within the uncertainty | 64.8 s, 7 readings, 4.90 to 5.10 mm/s, mean 5.00, worst -2.0 % |
| 159.2 Hz, 1 mm/s | amp 69.02 %, ±3.0 % | 0.995 mm/s, -0.6 %, within | 78.6 s, 4 readings, 0.999 to 1.013 mm/s, worst +1.3 % |
| 159.2 Hz, 5 mm/s (D-06) | refused: "5 mm/s at 159.2 Hz is outside the calibrated 0.581 mm/s to 1.16 mm/s"; nothing sent, the shaker off | | |
| 20 Hz, 1 mm/s | refused: "20 Hz is not a calibrated frequency; the calibration has 10, 50, 159.2 Hz"; nothing sent | | |

Each setting's result names the calibration (file, SHA-256 `af6b59b46641…`,
date) and warns that neither the reference's mass nor the mounted device's is
known.

**What this shows and what it does not.** The open loop reproduced the
calibration within its stated uncertainty minutes later, with the same sensor
on the same mounting. It does not show that the calibration holds for a device
of another mass, after the exciter is remounted, or days later; and the check
is the same sensor as the reference, so it cannot reveal the reference's own
error (SHAKER-OPEN-01).

## End state

- 5C314E: `RD SCREEN-SETTINGS` restored to `400,16384`, as found
  (`results_restore.json`, `as_found` true). Its version, mode and
  configuration were only read.
- The generator channel: stopped.
