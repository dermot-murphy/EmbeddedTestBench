# Bench Preparation for the v0.05.0000 Hardware Campaign (#421)

What the owner does to the bench before the campaign's bench days, and the
changes to `benches/bench_pc.yaml` and `docs/User_Manual.md` that follow.
Written at the desk on 2026-12-13. **None of it has been done yet.** The bench
file and the User Manual are not changed by this pull request: §4 and §5 hold
the text to apply, marked **pending**, once the wiring is in place.

There is no USB serial adapter and no relay board on this bench, and the
TDS3014B is not used on it. The owner, 2026-12-13: "There is no usb serial
device or relay.  They are not needed by kepler and not yet implemented
here." and "The tds3014b is also unused by kepler". ETB-SIT-01, -02, -15 and
-23, and QS-04 and QS-13, are therefore not performed, and need no
preparation.

The bench rules of `docs/User_Manual.md` §4.3 and §8.2 apply throughout. In
short: the GPD-3303D stays in INDEPENDENT tracking, every setpoint between
2.8 V and 3.3 V, no output switched on without the owner's word for that run,
no `reset` and no series or parallel while any unit is wired; the J-Link unit
5C168B is the only sensor that is reset, reflashed or tested destructively,
and it is backed up first.

## Contents

1. What is needed, and when
2. The PPK2 with a known load (ETB-SIT-20, QS-12)
3. PicoScope channels B and C and logic input D0 (ETB-SIT-18, QS-14)
4. Pending: `benches/bench_pc.yaml`
5. Pending: `docs/User_Manual.md` §4.2

## 1. What is needed, and when

| Section | Item of the campaign | Needed by | Parts |
|---|---|---|---|
| §2 | PREP-PPK2-LOAD | Day 2 (ETB-SIT-20), day 4 (QS-12) | Resistors 3.3 kΩ (0.25 W), 330 Ω (0.25 W), 33 Ω (1 W); jumper leads; the TTi 1604's mA input |
| §3 | PREP-PSCOPE | Day 1 (ETB-SIT-17), day 2 (ETB-SIT-18), day 4 (QS-14) | A PicoScope probe for B, a BNC lead from the generator output to C, the MSO logic lead |

The sections can be done in any order before the day that needs them. Each
ends with a check that needs no specification.

## 2. The PPK2 with a known load (ETB-SIT-20, QS-12)

The kit (alias `ppk`, USB serial `D527E1DA8DBA`, COM5) powers 5C1712 today.
For the load runs 5C1712 comes off VOUT and is wired back afterwards. This
answers PPK-OPEN-01 and PPK-OPEN-03 of `docs/ppk2/PPK2_Notes.md` §5; #344
asks for the same load measurement, so its result is recorded against both.

### 2.1 The loads

1. Measure each resistor with the TTi 1604 on its Ω range before fitting it,
   and record the readings in the day's record. The specifications' expected
   currents are the nominal values (3.3 V over 3.3 kΩ, 330 Ω and 33 Ω);
   correct `expected_ua` with `--param` if a resistor is off by more than 1 %.
2. The 33 Ω resistor dissipates about 0.33 W at 3.3 V: use one rated 1 W.

### 2.2 Source mode: the PPK2 supplies the load

```
PPK2 VOUT ──► TTi 1604 mA input ──► TTi 1604 COM ──► resistor ──► PPK2 GND
PPK2 D0   ◄── PICO2 Test Board GP15        PPK2 logic GND ◄── Pico GND
```

- Unwire 5C1712 from VOUT and GND first, with the kit's DUT power off
  (no process holding COM5: the kit cuts power when the holder exits, #480).
- The TTi 1604 in series is the reference: its reading is the check step of
  ETB-SIT-20 and QS-12. Use its mA input, not the 10 A one.
- D0 takes the generator's channel 3 square wave (GP15, 3.3 V logic); the
  specification sets 10 Hz, 50 % duty, so each marked pulse is 50 ms long.
- Check: `python -m benchtools ppk2 -r ppk2://D527E1DA8DBA info` answers; no
  voltage is applied by `info`.

### 2.3 Ammeter mode: the PPK2 in the supply line (the second half of ETB-SIT-20 and QS-12)

```
GPD-3303D CH1 + ──► PPK2 VIN    PPK2 VOUT ──► 330 Ω ──► GPD-3303D CH1 −
                                 PPK2 GND  ──────────────► GPD-3303D CH1 −
```

- **Only with the owner's word for that run.** The GPD-3303D has one output
  switch for both channels: switching it on also powers CH2, and so the four
  units on CH2, at CH2's setpoint. The specification
  (`qs12b_ppk2_ammeter.yaml`) checks first that the tracking is INDEPENDENT,
  the output is off and CH2's setpoint is inside 2.8 V to 3.3 V, and switches
  the output off again at the end with `all_outputs_off`, which keeps both
  setpoints. `scripts/campaign.py` refuses the run without
  `--psu-output-approved`.
- CH1 is set to 3.0 V with a 150 mA limit (`current_limit`). Nothing else is on CH1.
- Remove the TTi 1604 from the path for this half; the PPK2 is the meter.
- Afterwards: CH1 unwired, the output switch open, 5C1712 back on the kit's
  VOUT and GND (the last pause of QS-12).

## 3. PicoScope channels B and C and logic input D0 (ETB-SIT-18, QS-14)

Channel A is wired to the UDA1334A's left output (owner, 2026-11-13). Add:

| PicoScope input | Wired to | Why |
|---|---|---|
| B | GP15 (generator channel 3, 3.3 V square) | An analogue edge to compare with D0's |
| D0 (MSO lead) | GP15 as well; MSO GND to the Pico's GND | The logic edge on the same node |
| C | The PicoScope's own generator output (BNC) | The generator's stimulus, 1 Vpp sine |

Check: `python -m benchtools pscope -r pico://HT415/0202 info` names the 3405D
MSO and its serial.

## 4. Pending: `benches/bench_pc.yaml`

**Pending - apply only once §2 and §3 are done and checked**, in its own
commit on the campaign's record branch. No instrument is added: the loads are
wired only for their runs, and the PicoScope keeps its entry. Only the
comments above the `pscope` and `ppk` entries change, to record what their
inputs are wired to:

```yaml
  # PicoScope 3405D MSO: A on the UDA1334A's left output (owner, 2026-11-13);
  # B and logic input D0 on the PICO2 Test Board's GP15, C on its own
  # generator output (#421, Bench_Preparation.md §3).
```

```yaml
  # PPK2: VOUT and GND to 5C1712, except during ETB-SIT-20 and QS-12, when a
  # known load is fitted (#421, Bench_Preparation.md §2); D0 on GP15 for
  # those runs.
```

The sentence "The Tektronix TDS3014B driver has no unit on this bench, so
there is no `scope` entry" stays: the TDS3014B is not used on this bench
(owner, 2026-12-13: "The tds3014b is also unused by kepler").

## 5. Pending: `docs/User_Manual.md` §4.2

**Pending - apply with §4.** After the paragraph on the frequency generator,
add:

```
*Note, <date> (#421):* the PicoScope's B and D0 are on GP15 and its C on its
own generator output. The PPK2's loads are wired only for their runs
(ETB-SIT-20, QS-12), with 5C1712 off VOUT meanwhile.
```

§8.1 and §8.2 need no change.
