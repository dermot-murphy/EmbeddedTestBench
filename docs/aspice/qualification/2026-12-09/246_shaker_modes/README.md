# #246 shaker, two modes: bench check, 2026-12-09

> **Superseded as the bench calibration.** `shaker_calibration.json` here
> (SHA-256 `27cfd539…`) was `benches/calibration/bench_pc_shaker.json` until
> the calibration sweep of the same afternoon replaced it
> (`../246_shaker_sweep/`, SHA-256 `a12d2956…`). It stays as the evidence of
> this check. The use mode's refusals recorded below (20 Hz, 50 Hz) were the
> first design's; since the owner's approval of 2026-12-09 every frequency
> within the bench's limits is set, with warnings.

The owner decided on 2026-12-09 that the shaker holds one sensor: it is
calibrated with a reference accelerometer on it, and in a project it is used
with the device under test on it and no reference, the drive set open loop from
the calibration. This check exercises both modes of the driver
(`benchtools.instruments.shaker`) on the bench PC, through its Python API
(`bench_check.py`), not the runner: `specs/shaker.yaml` carries a safety
warning, and a Claude Code session does not acknowledge a warning on the
owner's behalf.

The same sensor, Kepler unit 5C314E, was the reference in the calibration mode
and the *check* in the use mode: the check is not independent of the
reference. In a project there is no check; it is here only to show what the
open loop gives. The calibration is **against 5C314E**, a product sensor: it is
not traceable to a national standard, and the velocities it gives are relative
to what 5C314E reads.

## What was used

| Item | Detail |
|---|---|
| Generator | PICO2 Test Board on COM14, channel 2, sine, driving the exciter (`shaker_id` `bench-pc-exciter-1`) |
| Sensor | Kepler sensor **5C314E** (BLE `E4:69:B9:0F:6B:3C`, battery, no J-Link) on the exciter, Z axis, read with its screen routine through the dongle on COM10 by the Kepler plugin's reference (`plugins/kepler/reference.py`) |
| Sensor before | `RD VERSION` = `V11.05.0000-95-G2F34CCD99`, `RD SHA` = `2F34CCD99`, `RD MODE` = `NORMAL`, `RD SCREEN-SETTINGS` = `400,16384` (`results_calibrate.json`) |
| Limits | `amp_max_pct` 80, `freq_range_hz` [10, 200], `on_limit_s` 600, `settle_s` 2 |
| Mass | 5C314E's mass is not known, so none is recorded; every setting warns of it |
| Nothing else | No supply, J-Link, 5C1712, S2-LP kit or other instrument was opened |

Requests sent to 5C314E, counted from the five BLE logs: `RD ID`, `RD VERSION`,
`RD SHA`, `RD MODE` (5 each), `RD SCREEN-SETTINGS` (7), `RD LIVEDATA-SAMP-SCALE`,
`RD LIVEDATA-Z`, `RD SCREEN-VEL-RMS` (75 each), `ROUTINE SCREEN START` (77) and
`ROUTINE SCREEN RESULTS` (77). Nothing else: no `WR`, `ECURESET`, `DFU`, `RD
EOL`, mode change or factory command.

| Phase | Time (UTC) | Files |
|---|---|---|
| calibrate | 14:38 to 14:47 | `results_calibrate.json`, `ble_calibrate.log`, `events_calibrate.log`, `shaker_calibration.json` |
| use | 14:47 to 14:51 | `results_use.json`, `ble_use.log`, `events_use.log` |
| restore | 14:51 to 14:52 | `results_restore.json`, `ble_restore.log` |
| mains (after the first review) | 15:22 to 15:31 | `results_mains.json`, `ble_mains.log`, `events_mains.log`, `mains_calibration.json` |
| mains_restore | 15:31 to 15:32 | `results_mains_restore.json`, `ble_mains_restore.log` |

`shaker_calibration.json` is byte for byte the bench's calibration,
`benches/calibration/bench_pc_shaker.json`: SHA-256
`27cfd539f66cd393bc4955410ad0d8c7a619c3f50e9a6ca4a8c4fcd5cfadc821`. Both were
rewritten together after the first review (below); as the calibrate phase
first saved them, their SHA-256 was
`af6b59b466411250ff7e3598501e0cbaa7d8ad956421e2c426dcdcab2478d42d`, the value
`results_calibrate.json` and `results_use.json` record. `.gitattributes` keeps
these files' bytes as committed, so the hash holds on any checkout.

The generator channel was stopped at the end of each frequency, each setting
and each phase, in `finally` blocks (`shaker off` in the events logs), and
aborted once more on the board itself at the end of each phase.

## The calibration (calibration mode)

`benches/calibration/bench_pc_shaker.json`, made 2026-12-09T14:38:27Z against
5C314E: two passes over each frequency's settings. Tone velocity, mm/s RMS, the
mean of the two passes:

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

**Recomputed after the first review.** The first review (pre-push) found the
uncertainty under-covered: two passes give few degrees of freedom, so k = 2
covers well under 95 %, and the interpolation term was a root mean square that
included the origin. The driver now pools the repeatability with its degrees of
freedom, takes it as `s × √(1 + 1/n)`, takes the largest interpolation error
between measured settings, and expands by Student's t at 95 % for the
Welch-Satterthwaite degrees of freedom. The calibration was recomputed from its
stored points (no new measurement): the points and the date are unchanged;
`reference.traceable` (`false`) and the calibration-mode note that 50 Hz is at
mains were added.

| Frequency | Repeatability (dof) | Interpolation (largest) | dof | k | Expanded uncertainty (95 %) | As first stated (k = 2) | Range set in use |
|---|---|---|---|---|---|---|---|
| 10 Hz | 2.27 % (6) | 3.29 % | 34.5 | 2.03 | **8.7 %** | 6.1 % | 1.52 to 5.57 mm/s |
| 50 Hz | 28.6 % (5) | 29.0 % | 14.2 | 2.14 | **97 %**: not calibrated for use (above `max_uncertainty_pct` 10 %), and mains | 67.7 % | none |
| 159.2 Hz | 0.85 % (5) | 1.41 % | 40.1 | 2.02 | **3.5 %** | 3.0 % | 0.58 to 1.16 mm/s |

The reference's own uncertainty is not known and is not included (the file
says so). At 50 Hz the two passes disagreed by up to a factor of 2.3 (3.08 and
1.34 mm/s at 40 %); the mains phase below shows why.

## The use mode

The shaker opened in the use mode from that file (`calibration_status`: valid,
age 0.01 days), with 5C314E named as the `check`.

| Target | Set open loop | Check, once set | Check over the hold |
|---|---|---|---|
| 10 Hz, 5 mm/s (V10-D D-02's stimulus) | amp 61.46 %, ±6.1 % as stated then (±8.7 % recomputed) | 5.067 mm/s, +1.3 %, within either | 64.8 s, 7 readings, 4.90 to 5.10 mm/s, mean 5.00, worst -2.0 % |
| 159.2 Hz, 1 mm/s | amp 69.02 %, ±3.0 % then (±3.5 % recomputed) | 0.995 mm/s, -0.6 %, within | 78.6 s, 4 readings, 0.999 to 1.013 mm/s, worst +1.3 % |
| 159.2 Hz, 5 mm/s (D-06) | refused: "5 mm/s at 159.2 Hz is outside the calibrated 0.581 mm/s to 1.16 mm/s"; nothing sent, the shaker off | | |
| 20 Hz, 1 mm/s | refused: "20 Hz is not a calibrated frequency; the calibration has 10, 50, 159.2 Hz"; nothing sent | | |

Each setting's result names the calibration (file, SHA-256 `af6b59b46641…` as
it then was, date) and warns that neither the reference's mass nor the mounted
device's is known. The fits recomputed do not move the settings: the means are
the same, so 5 mm/s at 10 Hz is still amp 61.46 %.

The hold readings were taken with `hold()` and the check in the use mode, as
the driver then allowed. After the first review `hold()` is the calibration
mode's aid only and is refused in the use mode; `bench_check.py use` would
now stop there. The readings stand as measurements.

**What this shows and what it does not.** The open loop reproduced the
calibration within its stated uncertainty minutes later, with the same sensor
on the same mounting. It does not show that the calibration holds for a device
of another mass, after the exciter is remounted, or days later; and the check
is the same sensor as the reference, so it cannot reveal the reference's own
error (SHAKER-OPEN-01).

## 48, 50 and 52 Hz: mains (after the first review)

The review asked whether the scatter at 50 Hz is mains beating. The
calibration mode was run at 48, 50 and 52 Hz, amp 10 % to 50 %, two passes,
5C314E as the reference, saved to `mains_calibration.json` here (not a bench
calibration). Each frequency carries the calibration mode's warning that it is
within 2 Hz of mains.

| Frequency | Mean velocity, 10 % to 50 %, mm/s | Repeatability (dof) | Interpolation | Expanded uncertainty (95 %) |
|---|---|---|---|---|
| 48 Hz | 0.600, 1.218, 1.788, 2.416, 2.997 | 1.06 % (5) | 1.98 % | 4.7 % |
| 50 Hz | pass 1: 0.99, 0.97, 1.13, 2.74, 2.48; pass 2: 0.42, 1.70, 2.34, 3.11, 2.38 | 38.3 % (5) | 28.7 % | 124 % |
| 52 Hz | 0.538, 1.090, 1.605, 2.172, 2.682 | 1.25 % (5) | 1.72 % | 4.7 % |

The scatter is at 50 Hz alone and collapses 2 Hz either side: the exciter
repeats there as well as at 10 Hz and 159.2 Hz. A drive at the mains frequency
summing with mains pick-up at a slowly drifting phase would do this; the path
of the pick-up is not established (SHAKER-OPEN-04). The use mode now refuses a
frequency within 2 Hz of a multiple of `mains_hz`; 48 and 52 Hz, at the edge of
that band, measured clean.

## End state

- 5C314E: `RD SCREEN-SETTINGS` restored to `400,16384`, as found, after the
  first three phases (`results_restore.json`) and again after the mains phase
  (`results_mains_restore.json`), `as_found` true both times. Its version,
  mode and configuration were only read.
- The generator channel: stopped.
