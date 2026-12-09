# #246 shaker, calibration sweep: bench check, 2026-12-09

The owner approved #246 on 2026-12-09 with changes: in the use mode every
frequency within the bench's limits is accepted, 50 Hz included, the setting
between calibrated frequencies estimated from them with an expected deviation
that covers the estimate. This sweep is the calibration that estimate is made
from, and the bench calibration from now on. It ran the calibration mode
through the driver's API (`bench_check.py`), not the runner: `specs/shaker.yaml`
carries a safety warning, and a Claude Code session does not acknowledge a
warning on the owner's behalf.

The calibration is **against 5C314E**, a product sensor: it is not traceable to
a national standard (none will be bought: the owner, 2026-12-09), and the
velocities it gives are relative to what 5C314E reads.

## What was used

| Item | Detail |
|---|---|
| Generator | PICO2 Test Board on COM14, channel 2, sine, driving the exciter (`shaker_id` `bench-pc-exciter-1`) |
| Sensor | Kepler sensor **5C314E** (BLE `E4:69:B9:0F:6B:3C`, battery, no J-Link) on the exciter, Z axis, read with its screen routine through the dongle on COM10 by the Kepler plugin's reference |
| Mounting | A strong industrial magnet between the sensor and the exciter's table (recorded as the calibration's `mounting`) |
| Sensor before | `RD VERSION` = `V11.05.0000-95-G2F34CCD99`, `RD SHA` = `2F34CCD99`, `RD MODE` = `NORMAL`, `RD SCREEN-SETTINGS` = `400,16384` (`results_sweep.json`) |
| Grid | 10, 15, 20, 25, 30, 40, 48, 50, 52, 60, 80, 100, 120, 159.2 and 200 Hz; `amp` 20, 32, 44, 56, 68 and 80 %; two passes; 180 measurements |
| Limits | `amp_max_pct` 80, `freq_range_hz` [10, 200], `on_limit_s` 600, `settle_s` 2 |
| Mass | 5C314E's mass is not known, so none is recorded |
| Nothing else | No supply, J-Link, 5C1712, S2-LP kit or other instrument was opened |

Requests sent to 5C314E, counted from the BLE logs:

- sweep: `RD ID`, `RD VERSION`, `RD SHA`, `RD MODE`, `RD SCREEN-SETTINGS` (1
  each), `RD LIVEDATA-SAMP-SCALE`, `RD LIVEDATA-Z`, `RD SCREEN-VEL-RMS`,
  `ROUTINE SCREEN RESULTS` and `ROUTINE SCREEN START` (180 each);
- restore: `RD ID`, `RD VERSION`, `RD SHA`, `RD MODE` (1 each),
  `RD SCREEN-SETTINGS` (2), `ROUTINE SCREEN START` and `RESULTS` (1 each).

Nothing else: no `WR`, `ECURESET`, `DFU`, `RD EOL`, mode change or factory
command. The generator was stopped after every frequency and in a `finally`.

| Phase | Time (UTC) | Files |
|---|---|---|
| sweep | 15:55 to 16:45 | `results_sweep.json`, `ble_sweep.log`, `events_sweep.log`, `shaker_calibration.json` |
| restore | 16:45 to 16:47 | `results_restore.json`, `ble_restore.log` |

## Result

`shaker_calibration.json` is byte-identical to the bench calibration
`benches/calibration/bench_pc_shaker.json` (SHA-256 `a12d29563ef55c0ee74ae4b58f50930bce98888f079e4a192b6af5b65e082808`). It
replaces the calibration of the two-mode check, which stays as evidence in
`../246_shaker_modes/shaker_calibration.json`.

| Frequency | Repeatability between passes | U (95 %) | k | Velocity at 80 % (mm/s) | Leave-one-out error | Tone frequency, largest deviation |
|---|---|---|---|---|---|---|
| 10 Hz | 1.9 % | 7.0 % | 2.05 | 6.59 | (end) | 0.035 % |
| 15 Hz | 1.0 % | 3.7 % | 2.04 | 17.55 | 16.3 % | 0.013 % |
| 20 Hz | 0.9 % | 4.1 % | 2.00 | 25.96 | 45.2 % | 0.009 % |
| 25 Hz | **46.6 %** | **181 %** | 2.03 | 19.35 | 26.9 % | 0.086 % |
| 30 Hz | 0.9 % | 3.1 % | 2.06 | 10.69 | 25.9 % | 0.007 % |
| 40 Hz | 0.9 % | 2.8 % | 2.21 | 6.33 | 5.8 % | 0.004 % |
| 48 Hz | 0.9 % | 5.3 % | 1.97 | 4.91 | 13.7 % | 0.004 % |
| 50 Hz | **27.0 %** | **82 %** | 2.29 | 4.88 | 14.7 % | 0.068 % |
| 52 Hz | 1.3 % | 5.2 % | 2.02 | 4.36 | 13.8 % | 0.004 % |
| 60 Hz | 1.2 % | 3.9 % | 2.22 | 3.59 | 3.6 % | 0.002 % |
| 80 Hz | 1.1 % | 3.2 % | 2.24 | 2.49 | 11.2 % | 0.002 % |
| 100 Hz | 4.2 % | **21 %** | 1.98 | 1.97 | 16.8 % | 0.032 % |
| 120 Hz | 0.8 % | 2.7 % | 2.06 | 1.63 | 14.7 % | 0.001 % |
| 159.2 Hz | 1.2 % | 4.1 % | 2.09 | 1.22 | 1.2 % | 0.001 % |
| 200 Hz | 2.0 % | 6.4 % | 2.13 | 0.94 | (end) | 0.008 % |

The leave-one-out error is each inner frequency predicted from its two
neighbours by the log-log interpolation, the largest relative error over its
settings: what the use mode adds, as the across-frequency term, between that
frequency and its neighbours. The tone frequency deviation is the fitted
tone's largest deviation from the frequency set, measured by 5C314E's own
sample clock.

What the use mode then expects between calibrated frequencies
(`shaker expect`, from this file):

| Between | Example | U (95 %) | Across-frequency term |
|---|---|---|---|
| 10 and 15 Hz | 12 Hz, 1 mm/s | 34.5 % | 16.3 % |
| 30 and 40 Hz | 35 Hz, 1 mm/s | 52.0 % | 25.9 % |
| 40 and 48 Hz | 45 Hz, 1 mm/s | 28.0 % | 13.7 % |
| 48 and 50 Hz | 49 Hz, 1 mm/s | 85.5 % | 14.7 % |
| 60 and 80 Hz | 70 Hz, 1 mm/s | 22.2 % | 11.2 % |
| 80 and 100 Hz | 90 Hz, 1 mm/s | 39.1 % | 16.8 % |
| 120 and 159.2 Hz | 140 Hz, 1 mm/s | 29.0 % | 14.7 % |
| 159.2 and 200 Hz | 180 Hz, 1 mm/s | 6.8 % | 1.2 % |

Findings:

- **25, 50 and 100 Hz do not repeat** (half, one and two times mains); the
  frequencies 2 Hz either side of 50 Hz repeat within 1.3 %. 50 Hz and 100 Hz
  carry the mains warning; all three carry the warning that U is above
  `max_uncertainty_pct`. The tone frequency deviation is largest at the same
  three frequencies.
- The exciter's response is far from smooth in frequency: the largest
  leave-one-out error is 45 % (20 Hz). Between calibrated frequencies the
  expected deviation is therefore 7 % to 85 %, and a project that needs a
  tighter one at a frequency calibrates that frequency.
- Against the two-mode check's calibration two hours earlier, the same
  setting gives 5 mm/s at 10 Hz at 61.38 % (61.46 % then) and 1 mm/s at
  159.2 Hz at 65.9 % (69.0 % then). At the common settings the 159.2 Hz curve
  is +4.3 % to +6.9 % higher than in the morning, beyond either calibration's
  U (3.5 %, 4.1 %); at 10 Hz the two agree within 1 %. **U is the deviation
  within one mounting and excludes the reproducibility between calibrations**
  (the owner, 2026-12-09: note now, measure later; SHAKER-OPEN-06): every
  setting and expectation says so.
- Review round 3: a calibrated frequency whose U is above
  `max_uncertainty_pct` (25, 50, 100 Hz) is no longer used to predict its
  neighbours. Between calibrated frequencies the expected deviation then
  becomes 35 Hz 23.2 % (was 52.0 %), 70 Hz 10.5 % (22.2 %), 140 Hz 8.5 %
  (29.0 %); 95 and 105 Hz 39.1 %, where the 100 Hz fit's own U dominates.
- Review round 4: nor is such a frequency a bracket more than 2 Hz from it;
  the frequency is interpolated across it from the next calibrated frequency
  either side. At 1 mm/s: 22 Hz 155 % (from 20 and 30 Hz; was 220 %), 24 Hz
  263 % and 26 Hz 227 % (within 2 Hz of 25 Hz, unchanged), 49 Hz 85.5 % and
  51 Hz 85.3 % (unchanged), 90, 95 and 105 Hz 10.3 % (from 80 and 120 Hz; was
  39.1 %). At 22 to 26 Hz 1 mm/s is below the velocities measured, so the
  velocity-extrapolation term adds to U.
  The table above is the evidence as first computed.
- V10-D's 10 mm/s at 10 Hz is beyond this exciter at 80 % (6.59 mm/s); its
  5 and 10 mm/s at 159.2 Hz remain beyond it (1.22 mm/s).

**The magnet, as a hypothesis only.** 5C314E was held by a strong industrial
magnet. A magnet mount's own contact resonance is normally far above 200 Hz,
so it is not expected to shape the response at 50 Hz. Two ways it could
matter are not ruled out: a magnet that rocks or creeps on the table under the
drive would change the coupling between passes, and a magnet in the exciter's
field could carry mains-frequency force or pick-up into the sensor. The sweep
argues for mains rather than the mounting, because the scatter falls at 25,
50 and 100 Hz (half, one and two times mains) and not at 48, 52 or the other
frequencies, but neither has been tested: it would take a run with a stud or
adhesive mount, or with the exciter's mains path changed.

## Restored

`results_restore.json`: one screen recording with the settings found before
the first check of the day; `RD SCREEN-SETTINGS` read back `400,16384`,
`as_found` true. The sweep itself had left `3200,16384`.
