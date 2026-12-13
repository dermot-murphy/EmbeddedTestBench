# Bench Preparation for the v0.05.0000 Hardware Campaign (#421)

What the owner does to the bench before the campaign's bench days, and the
changes to `benches/bench_pc.yaml` and `docs/User_Manual.md` that follow.
Written at the desk on 2026-12-13. **None of it has been done yet.** The bench
file and the User Manual are not changed by this pull request: §6 and §7 hold
the text to apply, marked **pending**, once the hardware is in place.

The bench rules of `docs/User_Manual.md` §4.3 and §8.2 apply throughout. In
short: the GPD-3303D stays in INDEPENDENT tracking, every setpoint between
2.8 V and 3.3 V, no output switched on without the owner's word for that run,
no `reset` and no series or parallel while any unit is wired; the J-Link unit
5C168B is the only sensor that is reset, reflashed or tested destructively,
and it is backed up first.

## Contents

1. What is needed, and when
2. The PPK2 with a known load (ETB-SIT-20, QS-12)
3. The USB serial adapter on a target UART (ETB-SIT-23, QS-13)
4. The TDS3014B (ETB-SIT-01, -02, -15, QS-04)
5. PicoScope channels B and C and logic input D0 (ETB-SIT-18, QS-14)
6. Pending: `benches/bench_pc.yaml`
7. Pending: `docs/User_Manual.md` §4.2 and §8.1

## 1. What is needed, and when

| Section | Item of the campaign | Needed by | Parts |
|---|---|---|---|
| §2 | PREP-PPK2-LOAD | Day 2 (ETB-SIT-20), day 4 (QS-12) | Resistors 3.3 kΩ (0.25 W), 330 Ω (0.25 W), 33 Ω (1 W); jumper leads; the TTi 1604's mA input |
| §3 | PREP-SERIAL | Day 2 (ETB-SIT-23), day 4 (QS-13) | A 3.3 V USB serial adapter (FTDI or CP210x); a target with a UART that prints at start-up (decision D2) |
| §4 | PREP-TDS3014B | Day 2 (ETB-SIT-01, -02, -15), day 4 (QS-04) | The TDS3014B with its Ethernet card; two 10x probes and a BNC tee or two probe tips on one node |
| §5 | PREP-PSCOPE | Day 1 (ETB-SIT-17), day 2 (ETB-SIT-18), day 4 (QS-14) | A PicoScope probe for B, a BNC lead from the generator output to C, the MSO logic lead |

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

## 3. The USB serial adapter on a target UART (ETB-SIT-23, QS-13)

**Decision D2 (open): which target, and which UART.** The PICO2 Test Board's
firmware has its UART output switched off, and the Kepler PCB's UART pins are
not recorded here. The specification captures what the target prints after a
reset, and its patterns are TBD until the target is named.

```
Adapter RX  ◄── target UART TX
Adapter GND ◄── target GND
Adapter TX      not wired
Adapter VCC     not wired (the target has its own supply)
```

1. Use a 3.3 V adapter. A 5 V adapter's RX threshold is wrong for a 3.3 V
   target and its TX, if it were wired, would overdrive it.
2. Leave the adapter's TX unwired. The serial capture instrument writes
   nothing to the line, and an unwired TX makes that true whatever it does.
3. Plug it in and record its port and USB serial number:
   `python -m serial.tools.list_ports -v`.
4. Check: `python -m benchtools serial -r <port> "RD PORT" "RD BAUD" "RD FORMAT"`
   names the port and the line settings. Set the target's rate with
   `--baudrate` if it is not 115 200.
5. Record in the campaign file the target's start-up lines: one line with a
   value (`value_pattern`, `value_min`, `value_max`) and one that ends the
   start-up (`end_pattern`, `end_value`). Replace the TBD values in
   `specs/qualification/campaign_v0.05.0000.yaml` for ETB-SIT-23 and QS-13.

## 4. The TDS3014B (ETB-SIT-01, -02, -15, QS-04)

The driver (`tek3014b`) talks VXI-11 over Ethernet with no VISA install
(`docs/tek3014b/VISA_Determination_Report.md`). The scope has never been on
this bench.

1. Fit the Ethernet card (TDS3EM) if it is not fitted, and connect the scope
   to the bench PC's network.
2. On the scope: Utility, I/O, Ethernet Network Settings. Give it a fixed
   address in the bench PC's subnet (or a DHCP reservation), and switch on
   the instrument's network access. Record the address.
3. From the bench PC: `ping <address>`, then
   `python -m benchtools scope -r <address> idn`. Record the model, serial and
   firmware the reply gives.
4. Wiring for the campaign:
   - CH1 and CH2: both on the PICO2 Test Board's GP15 (generator channel 3,
     3.3 V square), through a BNC tee or two probe tips on one node, ground
     clips on the Pico's GND. Equal probes, both 10x, compensated.
   - CH3: the UDA1334A's left output (generator channel 1); the PicoScope's
     channel A stays on it as well.
5. Put the address in the campaign file's `resources: scope:` and in
   `benches/bench_pc.yaml` (§6).

**Decision D3 (open)**: the probe-timing half of ETB-SIT-15 needs a target
signal that the J-Link can time and the scope can see, for example a GPIO on
the J-Link unit that its firmware toggles. Until it is named, that half is
recorded as blocked; the scope's own period, frequency and channel-spread
checks run.

## 5. PicoScope channels B and C and logic input D0 (ETB-SIT-18, QS-14)

Channel A is wired to the UDA1334A's left output (owner, 2026-11-13). Add:

| PicoScope input | Wired to | Why |
|---|---|---|
| B | GP15 (generator channel 3, 3.3 V square) | An analogue edge to compare with D0's |
| D0 (MSO lead) | GP15 as well; MSO GND to the Pico's GND | The logic edge on the same node |
| C | The PicoScope's own generator output (BNC) | The generator's stimulus, 1 Vpp sine |

Check: `python -m benchtools pscope -r pico://HT415/0202 info` names the 3405D
MSO and its serial.

## 6. Pending: `benches/bench_pc.yaml`

**Pending - apply only once §3 and §4 are done and checked**, in its own
commit on the campaign's record branch, with the port, serial and address read
on the bench:

```yaml
  # Tektronix TDS3014B over VXI-11 (#421). Address set on the scope's
  # Utility > I/O menu on <date>; model, serial and firmware from `scope idn`.
  scope:
    driver: tek3014b
    resource: <address>          # TBD, Bench_Preparation.md §4
    timeout: 15.0

  # USB serial adapter <make>, USB serial <number>, on <target>'s UART TX and
  # GND, its TX not wired (#421, Bench_Preparation.md §3).
  uart:
    driver: serial
    resource: <COM port>         # TBD
    timeout: 5.0
    options:
      baudrate: 115200           # the target's rate (decision D2)
      char_format: 8N1
```

and in the header comment's port list:

```
#   COM<n>  USB serial adapter <make>          <USB serial number>
#   LAN    Tektronix TDS3014B                 <address>, SN <serial>
```

and remove the sentence "The Tektronix TDS3014B driver has no unit on this
bench, so there is no `scope` entry". Once `scope` is there, QS-06a no longer
has a missing instrument to ask for: the campaign runner refuses it until
`qs06a_missing_instrument.yaml` asks for one the bench lacks.

## 7. Pending: `docs/User_Manual.md` §4.2 and §8.1

**Pending - apply with §6.** In §4.2's table, add:

```
| `scope` | Tektronix TDS3014B, SN <serial>, firmware <version> | `<address>` (VXI-11, Ethernet) | — |
| `uart` | USB serial adapter <make>, 3.3 V, RX on <target>'s UART TX, TX not wired | <COM port> | `<serial>` |
```

replace "There is **no oscilloscope** on this bench. A specification that
needs `scope` stops at connect and names the missing alias (ETB-SYS5-002
§6.7)." with:

```
*Note, <date> (#421):* the TDS3014B is on the bench network as `scope`
(Bench_Preparation.md §4 of the v0.05.0000 campaign); its CH1 and CH2 are on
GP15 and its CH3 on the DAC's left output. The PicoScope's B and D0 are on
GP15 and its C on its own generator output. The PPK2's loads and the serial
adapter are wired only for their runs.
```

and in §8.2's list of what must never be done, add:

```
- Wire the serial adapter's TX to a target. It captures; it never writes.
```

§8.1 needs no change: it already sends the reader to `benches/bench_pc.yaml`
and to `docs/tek3014b/`.
