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
(`benchtools/instruments/shaker/reference.py`, AD-35):

| Member | Meaning |
|---|---|
| `axis` | The axis measured, for example `z` |
| `capture(frequency_hz)` | An `AccelerationCapture`: the samples in g, the sample rate, the axis, the range, and anything else the reference reports (`details`) |
| `describe()` | A dict saying what the reference is, recorded in the shaker's identity and the calibration. It may give `mass_g` and `uncertainty_pct`, which the calibration then records |
| `close()` | Release what the reference opened |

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
lifted). Its uncertainty is the root sum of squares of:

- the **repeatability**: the relative standard deviation between passes at
  each setting, root mean square over the settings;
- the **interpolation** error: each setting's velocity predicted linearly from
  its neighbours (the origin below the first), root mean square. This is
  conservative: in use the neighbours are half as far apart;
- the **reference's own** uncertainty, when known. When it is not, it is left
  out and the fit says so;

expanded by a coverage factor of 2 (about 95 %).

**The use mode.** `set_velocity(frequency, velocity)` reads the `amp` setting
for the velocity from the fit, piecewise linearly, and switches the shaker on.
It sets only:

- at a calibrated frequency (within 0.1 %): the exciter resonates, and its
  response between calibrated frequencies is not known;
- within the velocities measured there: no extrapolation;
- within the bench's limits.

Anything else is refused with nothing sent. The result gives the setting, the
expected uncertainty at that frequency, and the calibration used: its file,
the SHA-256 of its bytes, its date and age, its reference, exciter and mass.
With `verify`, the check is read once set and compared; the setting is not
corrected from it, because the device is under test.

### 4.1 What invalidates a calibration

| Cause | What the driver does | Why |
|---|---|---|
| Another format version | Refuses (`calibration_status` says why) | A version 1 file has no passes or uncertainty: calibrate again |
| Another generator channel, board (serial) or exciter (`shaker_id`), when both are known | Refuses | The drive chain is part of what was calibrated |
| The other measure (tone or band) | Refuses | They differ by up to a factor of 3 (§5) |
| Older than `calibration_max_age_days` (90 by default; 0 for no limit), or an unreadable date | Refuses | An exciter's suspension and mounting drift |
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
reference, and they are refused.

**Safety.** The bench's `amp_max_pct` and `freq_range_hz` bound every setting,
checked before anything is sent. The channel is stopped on opening, on closing
and on any error while the shaker drives or measures. Each start is a finite
run of `ceil(f × on_limit_s)` cycles (600 s by default), because the board
keeps generating when its host goes away; a lost host leaves the exciter
shaking for that long at most. A specification using the shaker carries a
`warning`.

---

## 5. What the bench showed, 2026-12-09

Two checks, both with 5C314E on the exciter.

### 5.1 The two modes

The record is `docs/aspice/qualification/2026-12-09/246_shaker_modes/`. The
calibration `benches/calibration/bench_pc_shaker.json` (SHA-256 `af6b59b4…`),
two passes, tone velocity in mm/s RMS:

| amp % | 10 Hz | 50 Hz | 159.2 Hz |
|---|---|---|---|
| 20 | 1.516 | 0.768 | |
| 40 | 3.194 | 2.210 | 0.581 |
| 50 | 4.005 | 2.755 | 0.712 |
| 60 | 4.903 | | 0.863 |
| 70 | 5.569 | | 1.015 |
| 80 | | | 1.160 |
| **Uncertainty (k = 2)** | **6.1 %** | **67.7 %** | **3.0 %** |

Then the use mode from that file, with 5C314E as the check only:

- **10 Hz, 5 mm/s (V10-D D-02's stimulus):** set open loop at amp 61.46 %; the
  check read 5.067 mm/s (+1.3 %), and over 65 s 4.90 to 5.10 mm/s (worst
  -2.0 %), within the stated 6.1 %.
- **159.2 Hz, 1 mm/s:** set at 69.02 %; the check read 0.995 mm/s (-0.6 %),
  and over 79 s within 1.3 %, inside 3.0 %.
- **159.2 Hz, 5 mm/s** was refused, outside the calibrated 0.58 to 1.16 mm/s,
  and **20 Hz** as not calibrated; nothing was sent for either.
- **50 Hz:** the two passes disagreed by up to a factor of 2.3 at one setting,
  and the calibration says so, ±68 %. It is not fit to set a velocity from.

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

### 5.3 Tone against band

The sensor's `RD SCREEN-VEL-RMS` matches the driver's band value, not the tone:
with the tone at 4.9 mm/s at 10 Hz, the sensor reported about 6.2 mm/s. At
159.2 Hz and 69 % the band was about 3.2 mm/s against a tone of 1.0 mm/s: most
of it is not the drive frequency.

---

## 6. Open items

| ID | Item |
|---|---|
| SHAKER-OPEN-01 | An independent reference accelerometer. The bench's reference is a Kepler sensor, the kind of device the shaker is for, of unknown mass and uncertainty; calibrating for a Kepler sensor with a Kepler sensor proves little. |
| SHAKER-OPEN-02 | V10-D's 5 and 10 mm/s at 159.2 Hz: beyond this exciter within 80 % of the generator (1.16 mm/s there). Needs a stronger exciter or an amplifier. |
| SHAKER-OPEN-03 | `specs/shaker.yaml` on real instruments, with the engineer's acknowledgement of its warning (QS-19). |
| SHAKER-OPEN-04 | The exciter's response at 50 Hz does not repeat (±68 % in the calibration). Not investigated: the mounting, a resonance of the fixture, or the sensor's fit on the exciter are candidates. |
| SHAKER-OPEN-05 | The calibration's hold on a device of another mass or mounting: not measured. The masses of 5C314E and of the devices to be tested are not recorded. |

---

## 7. Using it

```bash
# simulated
python -m benchtools shaker --amp-max 80 calibrate -f 10 50 -a 20 40 60 80 --save cal.json
python -m benchtools shaker --amp-max 80 --mode use --calibration cal.json status
python -m benchtools shaker --amp-max 80 --mode use --calibration cal.json set 10 5.0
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
