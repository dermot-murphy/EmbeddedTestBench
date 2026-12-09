# Shaker — Interface Notes

Working notes for the `shaker` driver (#246): what the shaker is, how it is
driven, how the reference accelerometer is reached, its two modes, the
calibration and what invalidates it, what the bench showed, and what has not
been confirmed. They are in the form of the other instruments' notes
(`docs/ppk2/PPK2_Notes.md`, `docs/dmm/TTi1604_Notes.md`).

The bench's shaker is a small electrodynamic exciter wired to the PICO2 Test
Board's generator channel 2 (COM14). There is no amplifier under the bench's
control: the generator's `amp` setting is the only control. The exciter holds
**one sensor**. On 2026-12-09 its reference was Kepler sensor 5C314E (BLE
`E4:69:B9:0F:6B:3C`, battery powered, no J-Link), read through the dongle on
COM10. The bench files are `benches/bench_pc_shaker_calibrate.yaml` (the
calibration mode) and `benches/bench_pc_shaker.yaml` (the use mode); the
calibration is `benches/calibration/bench_pc_shaker.json`.

---

## 1. Sources

| Source | What it establishes | How it was read |
|---|---|---|
| `docs/pico2_test_board/PICO2_Test_Board_User_Manual.md` | The generator's commands (`wr wave/freq/amp/cycles`, `routine freq start/abort/results`), its range (10 Hz to 12 kHz), that `amp` is not proportional (50 % gives about 43 % of full output), that a continuous run must be aborted, and that the board does not stop when its host goes | Read 2026-12-09 |
| Kepler's firmware and test tools, `innovateuk-sensor` (read only) | The screen routine (`ROUTINE SCREEN START <rate> <count>`, `RESULTS`), `RD LIVEDATA-SAMP-SCALE`, `RD LIVEDATA-<axis>` (244-byte frames of big-endian int16 counts), `RD SCREEN-VEL-RMS`, `RD SCREEN-SETTINGS`; the rates (50 Hz to 3200 Hz), counts (1024 to 16384) and durations (2 s to 60 s) it takes; V10-D's stimuli (KEP-STP-BT-003) | Read 2026-12-09. No code was copied; the facts are in `plugins/kepler/reference.py` |
| The owner, 2026-12-09 | The shaker holds one sensor: it is calibrated with the reference in place, and in a project it carries the device under test with no reference | Instruction to the session |
| The bench, 2026-12-09 | The calibration, its uncertainty, the open loop, the closed loop, the band against the sensor's own figure | Measured (§5) |

---

## 2. How it is reached

| Part | Link | Driver |
|---|---|---|
| Generator | USB CDC to the PICO2 Test Board, its own line protocol | `Pico2TestBoard`, owned by the shaker (its transport adopted, so the event log names it `SHAKER`) |
| Exciter | Wires from generator channel 2 | None: the bench sees it only through the reference, or through the calibration |
| Reference (calibration mode) or check (use mode) | Whatever its plugin uses; for the Kepler reference, the dongle (USB CDC) and BLE | The plugin's `reference_accelerometer` hook |

The shaker opens the board's port itself. A specification that uses it cannot
also use an alias on the same port (`pico2` on the bench PC), and with the
Kepler reference it cannot use the dongle's alias either. That is why the bench
PC's shaker is in bench files of its own.

---

## 3. The reference interface

`benchtools` has no device code (#238), so the reference is an interface,
provided by a device plugin through the hook `reference_accelerometer`
(`benchtools/instruments/shaker/reference.py`, AD-35). It is written down as
the `typing.Protocol` `ReferenceAccelerometer`, **interface version 1**:

| Member | Meaning |
|---|---|
| `interface_version` | `"1"`: the version of this interface the reference was written to |
| `axis` | The axis measured, for example `z` |
| `capture(frequency_hz)` | An `AccelerationCapture`: the samples in g, the sample rate, the axis, the range, and anything else the reference reports (`details`) |
| `describe()` | A dict saying what the reference is, recorded in the shaker's identity and the calibration. It may give `mass_g` and `uncertainty_pct`, which the calibration then records, and `traceable`: `true` only for a reference whose calibration is traceable to a national standard; anything else is recorded as `false` |
| `close()` | Release what the reference opened; never raises |
| `restore_settings()` | Optional: put back what measuring changed on the device |

When the shaker opens a reference or a check, `check_reference` checks it:
a missing or uncallable member, or another interface version, is refused
naming what is wrong, and the object is closed.

The bench names the plugin and its options, as `reference` in the calibration
mode and, optionally, as `check` in the use mode:

```yaml
reference:
  plugin: kepler
  resource: COM10
  address: "E4:69:B9:0F:6B:3C"
  axis: z
```

The registry finds the hook with `Registry.hook_of("kepler",
"reference_accelerometer")` and calls it with the rest of the mapping. A plugin
not loaded, or without the hook, is refused naming what is loaded. Any device
plugin can provide a reference; an independent accelerometer needs only a
plugin for it.

### 3.1 The Kepler reference

`plugins/kepler/reference.py` reads a Kepler sensor's accelerometer with its
screen routine. It sends only requests starting `RD ` or `ROUTINE SCREEN `; any
other is refused before it is sent.

1. On opening: `RD ID`, `RD VERSION`, `RD SHA`, `RD MODE`, `RD SCREEN-SETTINGS`.
2. `ROUTINE SCREEN START <rate> <count>`, the rate the lowest the routine takes
   at or above ten samples a cycle and 200 Hz, the count the smallest power of
   two holding 5 s: 10 Hz → 200 Hz, 1024; 50 Hz → 800 Hz, 4096; 159.2 Hz →
   1600 Hz, 8192.
3. `ROUTINE SCREEN RESULTS`, answered when the recording ends.
4. `RD LIVEDATA-SAMP-SCALE` (range `8 << index` g), then `RD LIVEDATA-Z`: the
   samples as 244-byte notifications, counts × range / 32768 g. A short
   download is asked for once more with a longer window.
5. `RD SCREEN-VEL-RMS`, the sensor's own broadband figure, kept in the
   capture's details.

The screen routine replaces the sensor's last screen result and its
`RD SCREEN-SETTINGS`. `restore_settings()` records once more with the settings
found when the reference opened. It is not called on close, because a recording
of up to 60 s on close would surprise; the caller restores when it needs to.

---

## 4. The two modes, measuring and the calibration

**The modes.** The exciter holds one sensor, so the bench names the mode
(`mode`):

| | Calibration mode | Use mode |
|---|---|---|
| On the exciter | The reference accelerometer | The device under test |
| Reference | Required (`reference`) | None; one named is refused |
| What it does | `calibrate` (and the closed loop, `regulate` and `hold`, as aids) | `set_velocity`, open loop from the calibration |
| Optional | | `check`: the device's own accelerometer, read for comparison only |
| Bench PC | `benches/bench_pc_shaker_calibrate.yaml` | `benches/bench_pc_shaker.yaml` |

On `sim://` the simulated accelerometer is the reference in the calibration
mode (the default there) and the check in the use mode.

**Measuring.** After `settle_s` the reference (or the check) captures. The
driver removes the mean, fits a sine by least squares at 21 frequencies across
±0.5 % of the drive frequency, and refines the best by a parabola: the
**tone**, its peak in g and its velocity RMS, `A × 9.80665 / (2π f) / √2` in
mm/s. The **band** is the velocity RMS from 2 Hz to half the rate, from a
Hann-windowed spectrum with each bin divided by `2π f`. The calibration is of
the tone unless the bench asks for the band (`measure: band`).

**The calibration.** `calibrate(frequencies, amplitudes)` measures every
setting at every frequency, the whole grid `repeats` times (2 by default),
every setting checked before the shaker starts and the shaker stopped after
each frequency. It is saved as JSON (`etb-shaker-calibration`, version 2) with:

- the date (UTC), the measure and the number of passes;
- the generator's model, firmware, serial and channel, and the exciter
  (`shaker_id`);
- the reference's description, the mounted mass (`mounted_mass_g`, or the
  reference's `mass_g`) and the reference's own uncertainty
  (`reference_uncertainty_pct`, or the reference's `uncertainty_pct`), each
  `null` when not known;
- every point (frequency, setting, pass, tone velocity, peak acceleration, band
  velocity) and, for the reader, each frequency's fit.

**The fit and its uncertainty.** At each frequency the fit is the mean velocity
at each setting, made non-decreasing (a note says if a point had to be
lifted). Three standard uncertainties are combined in quadrature:

- the **repeatability** (Type A): the relative standard deviation between
  passes, pooled over the settings, with `sum(n - 1)` degrees of freedom (5 or
  6 for two passes over 5 or 6 settings). It enters as `s × √(1 + 1/n)`: the
  error of the mean of *n* passes that the fit is, plus the pass-to-pass
  scatter of the run that uses it;
- the **interpolation** error (Type B): each inner setting's velocity
  predicted linearly from the settings either side, the **largest** relative
  error. The origin is not used (the use mode never sets below the first
  setting, and `amp` is not proportional near 0), and settings below 0.2 mm/s
  are left out, because near the noise floor a relative error means nothing.
  This is conservative: in use the neighbours are half as far apart;
- the **reference's own** uncertainty (Type B), when known. When it is not, it
  is left out and the fit says so.

The effective degrees of freedom come from the Welch-Satterthwaite formula
(the Type B terms count as infinite), and the expanded uncertainty is the
combined uncertainty times **Student's t at 95 %** for them, not a fixed 2:
with two passes only, k = 2 would cover about 87 %. Each fit records its
degrees of freedom and coverage factor.

**Traceability.** A calibration is only as good as its reference. Measured
against a product sensor (5C314E on the bench PC), it is a calibration
**against 5C314E**, not a traceable one: every velocity it gives is relative to
what 5C314E reads, and its stated uncertainty leaves 5C314E's own error out.
The calibration file records `reference.traceable` (`false` for 5C314E), and
every fit, `calibration_status` and `set_velocity` result says what it was
calibrated against and that it is not traceable (`calibrated_against`,
`traceable`). A traceable reference accelerometer, with a calibration
certificate, is planned (SHAKER-OPEN-01).

**The use mode.** `set_velocity(frequency, velocity)` reads the `amp` setting
for the velocity from the fit, piecewise linearly, and switches the shaker on.
It sets only:

- at a calibrated frequency (within 0.1 %): the exciter resonates, and its
  response between calibrated frequencies is not known;
- where that frequency's expanded uncertainty is at most `max_uncertainty_pct`
  (10 % by default): above it the frequency is **not calibrated for use**;
- not within 2 Hz of a multiple of `mains_hz` (50 Hz by default; 0 for no
  check): there the exciter's response beat with mains on the bench PC (§5.3).
  In the calibration mode such a frequency is measured, with a warning in the
  calibration's notes;
- within the velocities measured there: no extrapolation;
- within the bench's limits.

Anything else is refused with nothing sent; `verify` with nothing to read is
refused before anything is sent as well. The use mode needs `shaker_id`. The
result gives the setting, the expected uncertainty at that frequency, what it
was calibrated against and whether that is traceable, and the calibration
used: its file, the SHA-256 of its bytes, its date and age, its reference,
exciter and mass. The file's bytes are its identity, so `.gitattributes` keeps
calibration files' line endings as committed.
With `verify`, the check is read once set and compared; the setting is not
corrected from it, because the device is under test.

### 4.1 What invalidates a calibration

| Cause | What the driver does | Why |
|---|---|---|
| Another format version | Refuses (`calibration_status` says why) | A version 1 file has no passes or uncertainty: calibrate again |
| Another generator channel, board (serial) or exciter (`shaker_id`) | Refuses | The drive chain is part of what was calibrated |
| No exciter named, in the calibration or the bench | Refuses (the use mode needs `shaker_id`; `calibrate` needs it too) | Otherwise a calibration of another exciter could be used |
| A board serial missing on either side | **Warns** (`warnings`) | The same board cannot be checked. The bench PC's PICO2 Test Board reports no serial to the driver, so its settings always carry this warning |
| The other measure (tone or band) | Refuses | They differ by up to a factor of 3 (§5) |
| Older than `calibration_max_age_days` (90 by default; 0 for no limit), an unreadable date, or a date more than 5 minutes in the future | Refuses | An exciter's suspension and mounting drift; a future date is a wrong clock |
| A frequency whose expanded uncertainty is above `max_uncertainty_pct` | That frequency is not calibrated for use; the rest of the calibration stands | A setting no better than that is not fit for a test |
| A frequency with fewer than two settings | Refuses | No fit, no interpolation error |
| A mounted mass unlike the calibration's by more than `mass_tolerance_pct` (20 % by default), or either mass not known | **Warns** in the result | The device's mass loads the exciter and moves its resonance. The driver cannot detect it, so the bench states the masses |
| The device mounted differently from the reference (a stud, a magnet, a clamp; its position on the table) | Cannot detect | The mounting is part of the mechanical path the calibration measured |

**The rule.** A calibration holds for a device of similar mass, mounted the
same way, on the same exciter, channel and board. Recalibrate:

- at least every 90 days (the bench's `calibration_max_age_days`);
- whenever the exciter is moved, remounted or repaired, the board or its
  firmware is changed, or the fixture changes;
- for a device whose mass differs by more than 20 % from the reference's;
- when a setting's check, where there is one, falls outside the stated
  uncertainty.

**The closed loop (calibration mode only).** `regulate` drives the reference to
a target: it starts from the calibration's setting (or a quarter of
`amp_max_pct`), stops within `tolerance_pct`, at the limit, or after
`max_iterations`, moving along the secant each step and at most doubling or
halving. `hold` measures again and again. They find the setting for a target
point while the reference is on, and check its stability; in use there is no
reference, and both are refused. They are in `closed_loop.py`, a mixin of the
driver.

**Safety.** The bench's `amp_max_pct` and `freq_range_hz` bound every setting,
checked before anything is sent. The channel is stopped on opening (with or
without `initialise`), on closing
and on any error while the shaker drives or measures. Each start is a finite
run of `ceil(f × on_limit_s)` cycles (600 s by default), because the board
keeps generating when its host goes away; a lost host leaves the exciter
shaking for that long at most. A specification using the shaker carries a
`warning`.

---

## 5. What the bench showed, 2026-12-09

Three checks, all with 5C314E on the exciter.

### 5.1 The two modes

The record is `docs/aspice/qualification/2026-12-09/246_shaker_modes/`. The
calibration `benches/calibration/bench_pc_shaker.json`, two passes, against
5C314E (not traceable), tone velocity in mm/s RMS. Its uncertainties were
recomputed from the stored points after the first review (Student's t, the
largest interpolation error; SHA-256 `27cfd539…`, was `af6b59b4…`):

| amp % | 10 Hz | 50 Hz | 159.2 Hz |
|---|---|---|---|
| 20 | 1.516 | 0.768 | |
| 40 | 3.194 | 2.210 | 0.581 |
| 50 | 4.005 | 2.755 | 0.712 |
| 60 | 4.903 | | 0.863 |
| 70 | 5.569 | | 1.015 |
| 80 | | | 1.160 |
| **Expanded uncertainty (95 %)** | **8.7 %** (k = 2.03) | **97 %** (k = 2.14): not calibrated for use, and mains | **3.5 %** (k = 2.02) |
| *as first stated (k = 2, RMS interpolation)* | *6.1 %* | *67.7 %* | *3.0 %* |

Then the use mode from that file, with 5C314E as the check only:

- **10 Hz, 5 mm/s (V10-D D-02's stimulus):** set open loop at amp 61.46 %; the
  check read 5.067 mm/s (+1.3 %), and over 65 s 4.90 to 5.10 mm/s (worst
  -2.0 %), within the 6.1 % stated then and the 8.7 % now.
- **159.2 Hz, 1 mm/s:** set at 69.02 %; the check read 0.995 mm/s (-0.6 %),
  and over 79 s within 1.3 %, inside 3.0 % then and 3.5 % now.
- **159.2 Hz, 5 mm/s** was refused, outside the calibrated 0.58 to 1.16 mm/s,
  and **20 Hz** as not calibrated; nothing was sent for either.
- **50 Hz:** the two passes disagreed by up to a factor of 2.3 at one setting,
  and the calibration says so (now ±97 %). The use mode now refuses it twice
  over: above `max_uncertainty_pct`, and mains (§5.3).

The check is the same sensor on the same mounting minutes later. It shows the
open loop reproduces the calibration; it says nothing about another device's
mass or the reference's own error.

### 5.2 The closed loop, earlier the same day

The record is `docs/aspice/qualification/2026-12-09/246_shaker/`, made with the
first design, before the owner's two-mode decision. With the reference on the
exciter the loop reached 5 mm/s at 10 Hz from no calibration in 3 measurements
and from the calibration in 1 (about 60 %), and held it within -3.6 % for 64 s;
reached 1 mm/s at 159.2 Hz and held it within 0.7 %; stopped at the 80 % limit
for 5 and 10 mm/s at 159.2 Hz (1.16 mm/s there); and did not settle at 50 Hz.
The exciter's response at 10 Hz and 159.2 Hz agrees with the later calibration
within 3 % at the settings both measured.

### 5.3 50 Hz is mains

After the first review, the same day (15:22 to 15:31 UTC), the calibration mode
was run at 48, 50 and 52 Hz, amp 10 % to 50 %, two passes, 5C314E as the
reference (`246_shaker_modes/mains_calibration.json`, not a bench calibration):

| Frequency | Repeatability between passes | Expanded uncertainty |
|---|---|---|
| 48 Hz | 1.1 % | 4.7 % |
| 50 Hz | 38 % (0.42 and 0.99 mm/s at 10 %; 1.13 and 2.34 at 30 %) | 124 % |
| 52 Hz | 1.3 % | 4.7 % |

The scatter is at 50 Hz alone and collapses 2 Hz either side. That is what a
drive at the mains frequency summing with mains pick-up at a slowly drifting
phase would give; which path the pick-up takes (the generator's output, the
exciter's wiring, or the sensor) is not established. Hence the use mode's
refusal near multiples of mains. 48 and 52 Hz measured clean, so the ±2 Hz
band is conservative.

### 5.4 Tone against band

The sensor's `RD SCREEN-VEL-RMS` matches the driver's band value, not the tone:
with the tone at 4.9 mm/s at 10 Hz, the sensor reported about 6.2 mm/s. At
159.2 Hz and 69 % the band was about 3.2 mm/s against a tone of 1.0 mm/s: most
of it is not the drive frequency.

---

## 6. Open items

| ID | Item |
|---|---|
| SHAKER-OPEN-01 | A traceable reference accelerometer, with a calibration certificate: planned. Until then every calibration is against 5C314E, a Kepler sensor - the kind of device the shaker is for - of unknown mass and uncertainty, and not traceable; calibrating for a Kepler sensor with a Kepler sensor proves little. Its plugin is the only code needed, its certificate's uncertainty goes in `reference_uncertainty_pct`, and its `describe()` gives `traceable: true`. |
| SHAKER-OPEN-02 | V10-D's 5 and 10 mm/s at 159.2 Hz: beyond this exciter within 80 % of the generator (1.16 mm/s there). Needs a stronger exciter or an amplifier. |
| SHAKER-OPEN-03 | `specs/shaker.yaml` on real instruments, with the engineer's acknowledgement of its warning (QS-19). |
| SHAKER-OPEN-04 | The exciter's response at 50 Hz does not repeat (38 % between passes), while at 48 and 52 Hz it repeats within 1.3 % (§5.3): mains beating is the likely cause, and the use mode refuses within 2 Hz of multiples of mains. Not established: the path of the pick-up (generator output, exciter wiring or the sensor), and whether the mounting or a resonance of the fixture adds to it. |
| SHAKER-OPEN-05 | The calibration's hold on a device of another mass or mounting: not measured. The masses of 5C314E and of the devices to be tested are not recorded. |

---

## 7. Using it

```bash
# simulated
python -m benchtools shaker --amp-max 80 --shaker-id x1 calibrate -f 10 20 -a 20 30 40 50 60 70 80 --save cal.json
python -m benchtools shaker --amp-max 80 --shaker-id x1 --mode use --calibration cal.json status
python -m benchtools shaker --amp-max 80 --shaker-id x1 --mode use --calibration cal.json set 10 5.0
# the bench PC, calibration mode: 5C314E on the exciter
python -m benchtools shaker -r COM14 --plugin plugins/kepler --mode calibration \
    --reference plugin=kepler --reference resource=COM10 \
    --reference address=E4:69:B9:0F:6B:3C --reference axis=z \
    --amp-max 80 --shaker-id bench-pc-exciter-1 \
    calibrate -f 10 159.2 -a 40 50 60 70 80 --save benches/calibration/bench_pc_shaker.json
# the bench PC, use mode: the device under test on the exciter
python -m benchtools shaker -r COM14 --mode use --amp-max 80 \
    --shaker-id bench-pc-exciter-1 --calibration benches/calibration/bench_pc_shaker.json \
    set 10 5.0 --hold 30
```

```python
from benchtools.instruments.shaker import Shaker

with Shaker.connect("COM14", mode="use", amp_max_pct=80, shaker_id="bench-pc-exciter-1",
                    calibration="benches/calibration/bench_pc_shaker.json") as shaker:
    setting = shaker.set_velocity(10.0, 5.0)
    print(setting.amplitude_pct, setting.uncertainty_pct, setting.calibration["sha256"])
    # ... the device under test is measured here ...
    shaker.off()
```

The runner's steps and `measure` paths are in the Bench Runner Guide §5.7.
