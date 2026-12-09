# Shaker — Interface Notes

Working notes for the `shaker` driver (#246): what the shaker is, how it is
driven, how the reference accelerometer is reached, how the loop and the
calibration work, what the bench showed, and what has not been confirmed. They
are in the form of the other instruments' notes (`docs/ppk2/PPK2_Notes.md`,
`docs/dmm/TTi1604_Notes.md`).

The bench's shaker is a small electrodynamic exciter wired to the PICO2 Test
Board's generator channel 2 (COM14). There is no amplifier under the bench's
control: the generator's `amp` setting is the only control. Its reference on
2026-12-09 was Kepler sensor 5C314E (BLE `E4:69:B9:0F:6B:3C`, battery powered,
no J-Link) on the exciter, read through the dongle on COM10. The bench file is
`benches/bench_pc_shaker.yaml`.

---

## 1. Sources

| Source | What it establishes | How it was read |
|---|---|---|
| `docs/pico2_test_board/PICO2_Test_Board_User_Manual.md` | The generator's commands (`wr wave/freq/amp/cycles`, `routine freq start/abort/results`), its range (10 Hz to 12 kHz), that `amp` is not proportional (50 % gives about 43 % of full output), that a continuous run must be aborted, and that the board does not stop when its host goes | Read 2026-12-09 |
| Kepler's firmware and test tools, `innovateuk-sensor` (read only) | The screen routine (`ROUTINE SCREEN START <rate> <count>`, `RESULTS`), `RD LIVEDATA-SAMP-SCALE`, `RD LIVEDATA-<axis>` (244-byte frames of big-endian int16 counts), `RD SCREEN-VEL-RMS`, `RD SCREEN-SETTINGS`; the rates (50 Hz to 3200 Hz), counts (1024 to 16384) and durations (2 s to 60 s) it takes; V10-D's stimuli (KEP-STP-BT-003) | Read 2026-12-09. No code was copied; the facts are in `plugins/kepler/reference.py` |
| The bench, 2026-12-09 | The calibration, the loop, the band against the sensor's own figure | Measured (§5) |

---

## 2. How it is reached

| Part | Link | Driver |
|---|---|---|
| Generator | USB CDC to the PICO2 Test Board, its own line protocol | `Pico2TestBoard`, owned by the shaker (its transport adopted, so the event log names it `SHAKER`) |
| Exciter | Wires from generator channel 2 | None: the bench sees it only through the reference |
| Reference | Whatever its plugin uses; for the Kepler reference, the dongle (USB CDC) and BLE | The plugin's `reference_accelerometer` hook |

The shaker opens the board's port itself. A specification that uses it cannot
also use an alias on the same port (`pico2` on the bench PC), and with the
Kepler reference it cannot use the dongle's alias either. That is why the bench
PC's shaker is in a bench file of its own.

---

## 3. The reference interface

`benchtools` has no device code (#238), so the reference is an interface,
provided by a device plugin through the hook `reference_accelerometer`
(`benchtools/instruments/shaker/reference.py`, AD-35):

| Member | Meaning |
|---|---|
| `axis` | The axis measured, for example `z` |
| `capture(frequency_hz)` | An `AccelerationCapture`: the samples in g, the sample rate, the axis, the range, and anything else the reference reports (`details`) |
| `describe()` | A dict saying what the reference is, recorded in the shaker's identity |
| `close()` | Release what the reference opened |

The bench names the plugin and its options:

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

## 4. Measuring, the loop and the calibration

**Measuring.** After `settle_s` the reference captures. The driver removes the
mean, fits a sine by least squares at 21 frequencies across ±0.5 % of the drive
frequency, and refines the best by a parabola: the **tone**, its peak in g and
its velocity RMS, `A × 9.80665 / (2π f) / √2` in mm/s. The **band** is the
velocity RMS from 2 Hz to half the rate, from a Hann-windowed spectrum with
each bin divided by `2π f`. The loop regulates the tone unless asked for the
band (`measure: band`).

**The loop.** It starts from the calibration's setting for the target (same
measure only) or, without one, a quarter of `amp_max_pct`. After each
measurement it stops when within the tolerance; when at the limit and still
below the target; or after `max_iterations`. Otherwise it moves along the
secant through its last two points, or in proportion after the first, each step
at most doubling or halving the setting. Not reached, the shaker is switched
off. Reached, it is left on for a `hold` or the test.

**The calibration.** Measured at a list of frequencies and settings, every
setting checked before the shaker starts and the shaker stopped after each
frequency. Saved as JSON (`etb-shaker-calibration`, version 1). The setting for
a velocity is read piecewise linearly within a frequency, in proportion beyond
its last point, and on a logarithmic frequency scale between two calibrated
frequencies; outside them there is none.

**Safety.** The bench's `amp_max_pct` and `freq_range_hz` bound every setting,
checked before anything is sent. The channel is stopped on opening, on closing
and on any error while the shaker drives or measures. Each start is a finite
run of `ceil(f × on_limit_s)` cycles (600 s by default), because the board
keeps generating when its host goes away; a lost host leaves the exciter
shaking for that long at most. A specification using the shaker carries a
`warning`.

---

## 5. What the bench showed, 2026-12-09

The record is `docs/aspice/qualification/2026-12-09/246_shaker/`.

| amp % | 10 Hz | 50 Hz | 159.2 Hz |
|---|---|---|---|
| 10 | 0.742 | 0.440 | 0.140 |
| 30 | 2.256 | 2.609 | 0.434 |
| 50 | 3.993 | 2.642 | 0.715 |
| 70 | 5.724 | - | 1.010 |
| 80 | - | - | 1.157 |

Tone velocity, mm/s RMS, Z. Kepler's own measurement at 10 Hz and 50 %
(about 4.1 mm/s) agrees with 3.99.

- **10 Hz, 5 mm/s (V10-D D-02's stimulus):** reached from no calibration in 3
  measurements and from the calibration in 1, at about 60 %; held for 64 s
  within -3.6 %.
- **159.2 Hz:** 1 mm/s reached at 69 % and held within 0.7 %. 5 and 10 mm/s
  (D-06, D-01) are beyond this exciter: 1.16 mm/s at 80 %. A linear
  extrapolation puts 5 mm/s at about 350 %.
- **50 Hz:** flat above 30 % at about 2.6 mm/s in the calibration; in the loop
  the response did not repeat (2.74 mm/s at 37.9 %, then 1.86 mm/s at 38.0 %),
  and the loop stopped after 8 measurements, switched off.
- **Tone against band.** The sensor's `RD SCREEN-VEL-RMS` matches the driver's
  band value, not the tone: holding the tone at 4.9 mm/s at 10 Hz, the sensor
  reported about 6.2 mm/s. At 159.2 Hz and 69 % the band was about 3.3 mm/s
  against a tone of 1.0 mm/s: most of it is not the drive frequency.

---

## 6. Open items

| ID | Item |
|---|---|
| SHAKER-OPEN-01 | An independent reference accelerometer. The bench's reference is a Kepler sensor, the kind of device the shaker is for; checking a Kepler sensor against itself proves little. |
| SHAKER-OPEN-02 | V10-D's 5 and 10 mm/s at 159.2 Hz: beyond this exciter within 80 % of the generator. Needs a stronger exciter or an amplifier. |
| SHAKER-OPEN-03 | `specs/shaker.yaml` on real instruments, with the engineer's acknowledgement of its warning (QS-19). |
| SHAKER-OPEN-04 | The exciter's response at 50 Hz did not repeat from one setting to the next. Not investigated: the mounting, a resonance of the fixture, or the sensor's fit on the exciter are candidates. |

---

## 7. Using it

```bash
python -m benchtools shaker --amp-max 80 regulate 10 5.0 --hold 30     # simulated
python -m benchtools shaker -r COM14 --plugin plugins/kepler \
    --reference plugin=kepler --reference resource=COM10 \
    --reference address=E4:69:B9:0F:6B:3C --reference axis=z \
    --amp-max 80 --calibration benches/bench_pc_shaker_calibration.json \
    regulate 10 5.0
```

```python
from benchtools.core.plugins import load_plugin
from benchtools.instruments.shaker import Shaker

load_plugin("plugins/kepler")
with Shaker.connect("COM14", amp_max_pct=80,
                    calibration="benches/bench_pc_shaker_calibration.json",
                    reference={"plugin": "kepler", "resource": "COM10",
                               "address": "E4:69:B9:0F:6B:3C", "axis": "z"}) as shaker:
    result = shaker.regulate(10.0, 5.0)
    if result.reached:
        print(shaker.hold(30).as_dict())
    shaker.off()
```

The runner's steps and `measure` paths are in the Bench Runner Guide §5.7.
