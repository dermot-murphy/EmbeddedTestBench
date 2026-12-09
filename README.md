<img src="assets/brand/svg/headers/embeddedtestbench-github-header.svg" alt="Embedded Test Bench" width="100%">

# EmbeddedTestBench — `benchtools`

<img src="assets/brand/svg/logos/embeddedtestbench-logo-horizontal.svg" alt="Embedded Test Bench logo" width="360">

Bench test tooling: instrument drivers, a debug probe driver, a BLE dongle with
its own firmware, analysis of captured records, and a declarative test runner
that drives a bench and produces pass/fail evidence.

**No VISA installation required, and no vendor Python package.** VXI-11 and GDB/MI
are implemented directly on the Python standard library, so the package has **no
mandatory third-party dependencies** — checked by a test that parses every module,
not just asserted here.

```bash
pip install -e ".[spec,plot]"
benchtools run specs/clock_skew.yaml --simulate --markdown report.md
```

Everything below runs with no hardware: `sim://` and `--simulate` drive in-process
instrument models.

**New here?** Start with the [User Manual](docs/User_Manual.md): installing, a first
run on the simulated bench, the real bench and its safety limits, and a section
for Claude Code sessions.

---

## At a glance

Embedded Test Bench is for engineers who test embedded devices, such as wireless
sensors, on a bench of real instruments. It drives the bench from a test
specification, or from Python, and records each result with the evidence behind
it, on a desk or in CI. A simulated twin of every instrument runs the same tests
with no hardware at all.

### What it drives

What has been shown on real hardware, and how. *Qualified* means a system
qualification campaign ([ETB-SYS5-002](docs/aspice/EmbeddedTestBench_SYS5_002_System_Qualification_Test_Report.md))
ran it. *Checked on the bench* means it ran on the real instrument, outside such
a campaign. *Simulated only* means it has run only against its simulator. Every
instrument also has a simulator.

| Instrument | On hardware |
|---|---|
| GW Instek GPD-3303D power supply | Qualified, with its outputs off: QS-03 passed, setting and reading back the limits of independent outputs. No output has been switched on in a test |
| TTi 1604 multimeter | Checked on the bench: QS-09 failed ([#181](https://github.com/dermot-murphy/EmbeddedTestBench/issues/181)); the fix was checked on 2026-10-28 with the inputs open. Nothing has been measured against a reference |
| SEGGER J-Link debug probe | Qualified: QS-01 passed; QS-01b failed ([#178](https://github.com/dermot-murphy/EmbeddedTestBench/issues/178)), fixed and checked again on the bench on 2026-10-05 |
| Nordic nRF52840 BLE dongle, with its own firmware | Qualified: QS-02 passed |
| ST S2-LP sub-GHz development kit | Checked on the bench: QS-07 ended in error ([#179](https://github.com/dermot-murphy/EmbeddedTestBench/issues/179), since fixed; not yet rerun), with register access passing and a transmission sent but not shown to arrive. Receiving was checked on the bench since |
| PICO2 Test Board: Raspberry Pi Pico 2 thermometer, LEDs and frequency generator | Its identity is qualified (QS-10). LEDs checked on the bench on 2026-11-12. The thermometer has read a plausible room temperature, with no reference. The generator has been seen only on a scope, in an unrecorded check |
| PicoScope 3000D mixed-signal oscilloscope | Seen working on the bench on 2026-11-13 (analogue channel A), during development, not in a recorded test run |
| Nordic Power Profiler Kit II | Checked on the bench, with nothing wired to it, on 2026-11-14 |
| Tektronix TDS3014B oscilloscope | Simulated only |
| Serial capture of a device's console or test UART | Simulated only |

Each instrument's notes list what is still unconfirmed on hardware.

### Getting started

The latest release is on the [releases page](https://github.com/dermot-murphy/EmbeddedTestBench/releases/latest).
Install it with pip, putting its tag, such as `v0.04.0000`, in place of `<tag>`:

```bash
pip install "benchtools[spec] @ git+https://github.com/dermot-murphy/EmbeddedTestBench@<tag>"
```

The table above describes the source this page was generated from. What each
release contains is in its [Software Version Description (ETB-SVD-001)](docs/aspice/EmbeddedTestBench_SVD_Software_Version_Description.md).

Then run a specification on the simulated bench:

```bash
benchtools run specs/clock_skew.yaml --simulate --markdown report.md
```

In another project's CI, use the bench runner as a GitHub Action, as shown in
[Using the bench runner as an action](README.md#using-the-bench-runner-as-an-action).

### Where to read more

- [User Manual](docs/User_Manual.md): installing, a first run, the real bench and its safety limits
- [Bench Runner Guide](docs/Bench_Runner_Guide.md): writing specifications and bench files
- [Documentation index](docs/README.md): every document, including the ASPICE work products
- [System qualification test report (ETB-SYS5-002)](docs/aspice/EmbeddedTestBench_SYS5_002_System_Qualification_Test_Report.md): what the bench was shown to do on hardware
- Known problems: those in the release are in [ETB-SVD-001 §7](docs/aspice/EmbeddedTestBench_SVD_Software_Version_Description.md#7-known-problems-and-limitations); those found since are the [open issues](https://github.com/dermot-murphy/EmbeddedTestBench/issues)

---

## Layout

```
benchtools/
├── core/          instrument-agnostic: transport, SCPI base, validation, simulator harness
├── analysis/      waveform scaling, edge/period/spread measurement, plotting
├── instruments/   one subpackage per instrument
│   ├── tek3014b/    Tektronix TDS3014B oscilloscope
│   ├── picoscope3000/  PicoScope 3000D MSO: 4 analogue + 16 digital, signal generator
│   ├── ppk2/        Nordic Power Profiler Kit II: current, charge and pulses
│   ├── shaker/      the shaker: an exciter on a generator channel, calibrated on a reference, used open loop
│   ├── jlink/       SEGGER J-Link debug probe (flash, RTT, breakpoints, timing)
│   ├── nordic_dongle/  Nordic BLE dongle (scan, UART over BLE, advertising profile)
│   ├── gpd3303d/    GW Instek GPD-3303D bench power supply
│   ├── tti1604/     TTi 1604 bench multimeter over RS-232
│   ├── s2lp/        ST S2-LP sub-1 GHz development kit (registers, TX, RX, logs)
│   ├── pico2_test_board/  PICO2 Test Board: Pico 2 thermometer, LEDs and frequency generator, with its own firmware
│   ├── serial_capture/  a device's serial output, captured and checked
│   └── generic.py   anything answering *IDN?
├── runner/        declarative bench test runner
└── viewer/        test run viewer: watch and control a run in a browser
```

Dependencies point one way only — **core → analysis → instruments → runner → viewer** — and
that is enforced by a test, not a convention. `benchtools.core` contains no
reference to any instrument and imports on its own, which is what keeps it
reusable as instruments are added.

A bench instrument does not have to speak SCPI. `core.instrument.Instrument`
carries the lifecycle (connect, initialise, identify, close, simulate);
`ScpiInstrument` adds SCPI on top. The J-Link driver is an `Instrument` driven over
GDB/MI, and the runner treats it like any other instrument.

| Directory | Contents |
|---|---|
| `firmware/` | Embedded firmware that is part of an instrument, with its own unit tests — currently the BLE dongle |
| `specs/` | Example test specifications |
| `benches/` | Example bench configurations |
| `configs/` | Instrument register configurations a test can require |
| `examples/` | Runnable Python examples |
| `docs/` | ASPICE V4 CL2 work products: SYS.2–SYS.5, SWE.1–SWE.6, the management and support plans, and the C coding standards |

---

## Does this need VISA? — short answer

**No — but a plain TCP socket will not work either.**

The TDS3014B's Ethernet port runs an **ONC-RPC VXI-11 server**. It has no raw SCPI
socket (port 4000 exists on *later* Tektronix scopes, not this generation). What
you need is a VXI-11 client, and VISA is only one way to get one; `benchtools`
contains its own in about 320 lines of standard-library Python.

| Approach | Dependencies | Works on a TDS3014B |
|---|---|---|
| **Built-in VXI-11** (default) | **none** | **Yes** |
| `pyvisa` + `pyvisa-py` | 2 pure-Python | Yes |
| `pyvisa` + NI-VISA / TekVISA | 1 Python + large native install | Yes |
| Raw TCP socket | none | **No — no such service** |

Both paths are verified against the same protocol server in the test suite, so
"VISA is optional" is a measured statement. Full analysis:
[docs/tek3014b/VISA_Determination_Report.md](docs/tek3014b/VISA_Determination_Report.md).

---

## Installation

```bash
pip install -e .                      # drivers + analysis + runner; no third-party deps
pip install -e ".[spec]"              # + pyyaml, for YAML specs (JSON needs nothing)
pip install -e ".[plot]"              # + matplotlib, for host-side plots
pip install -e ".[visa]"              # + pyvisa/pyvisa-py, if your site standardises on VISA
pip install -e ".[test]"              # everything, for the test suite
```

Requires Python 3.8 or later.

---

## The bench runner

Two files: a **specification** (what to do, what counts as a pass) and a **bench
configuration** (which instruments, where). Separating them means the same suite
runs on any rig, or against simulators, unchanged.

```yaml
# specs/clock_skew.yaml (abridged)
name: Clock distribution timing
requirements: [SYS-REQ-042]

setup:
  - do: scope.configure_channel
    with: {channel: 1, volts_per_div: 1.0, position_div: -4.0}
  - do: scope.configure_edge_trigger
    with: {source: 1, level: 1.65}

tests:
  - name: Rising-edge skew within 20 ns
    requirement: SYS-REQ-042
    steps:
      - do: scope.measure_channel_spread
        with: {channels: [1, 2, 3, 4], direction: RISE}
        expect:
          - name: rising_skew_spread
            measure: "1.spread"
            scale: 1.0e9
            display_unit: ns
            max: 20.0
```

```bash
benchtools run specs/clock_skew.yaml --simulate                      # no hardware
benchtools run specs/clock_skew.yaml --bench benches/lab1.yaml       # real rig
benchtools run specs/*.yaml --bench benches/lab1.yaml \
    --json results.json --markdown report.md --junit results.xml
```

Exit status is **0** pass, **1** failure or error, **2** usage — so it works
directly as a CI step.

**A step can use what an earlier step established.** `save:` keeps a result;
`{from: ...}` takes it, as an argument or as a limit. That is what lets a test
chain rather than repeat itself:

```yaml
- do: probe.read_integer           # the identifier programmed into the part
  with: {address: 0x10001081, size: 3, byteorder: big}
  save: sensor_id

- do: dongle.scan                  # find that board, by that identifier
  with: {duration: 3.0, name: {from: sensor_id, format: "{:06X}"}}

- do: dongle.command               # and ask it what it is running
  with: {request: "rd version"}
  expect:
    - name: reported_version
      measure: text
      equals: {from: build.version}     # what was flashed onto it, from its manifest
```

**A command set can be its own test.** `specs/sensor_commands.md` is a markdown
document of commands and expected responses — a heading per test, a row per
step — and the driver runs it:

```yaml
- do: dongle.run_script
  with: {source: specs/sensor_commands.md, report: ble_commands.md}
  expect: [{name: command_steps_failed, measure: failed, equals: 0}]
```

Out of a run come the per-step results (test, step, command, response, expected
response, the exchange time at 10 ms resolution, pass/fail), the session log of
every line in both directions, and the firmware's own RTT output. A `delay 250`
row waits and is skipped; a row with no expected response is sent and recorded
and skipped. Copying those commands into a specification instead would make two
things that must agree, and they would stop agreeing the first time someone
added a command to one of them.

Writing the identifier or the version into the specification instead would make
the test assert its own input: it would pass on the wrong board, and go stale the
day someone rebuilt the firmware. `specs/sensor_bringup.yaml` is the worked
example — supply, dongle firmware, flash, identity, RTT, radio, version — and it
runs end to end with no hardware:

```bash
benchtools run specs/sensor_bringup.yaml --bench benches/simulated_bench.yaml
```

**Failure and error are distinct throughout.** A measurement outside its limit is a
*failure* (the bench worked; the thing under test did not meet its requirement). A
step that could not run is an *error* (the test told you nothing). Conflating them
turns a broken rig into a pile of apparent product defects.

A run against simulators is disclosed in every report — whether `--simulate` was
passed or every configured resource simply happens to be a simulator.

Full guide: [docs/Bench_Runner_Guide.md](docs/Bench_Runner_Guide.md).

### Watching and controlling a run: the test run viewer

```bash
benchtools view                                  # then open http://127.0.0.1:8130/
benchtools view --event-log runs/events.jsonl    # follow a run started elsewhere
```

A browser page onto a run (#130). It shows the test specification, each test
case and each step in words with its live status, result and measurements, and
lets you pause, resume, abort, restart the current test case or restart from any
step. It can start a run - a specification, a bench or a simulated one, and the
test cases to run - or attach to one started with `benchtools run --event-log
PATH --control 0`. The Event log page lists every instrument's traffic, filtered
by source.

It replaces the tkinter Embedded Test Bench monitor (`tools/test_bench`), which is
**frozen** from 2026-10-04 and changes only to fix a defect (#142). The monitor
is kept for the three things the viewer does not do, because each needs no test
run: receiving from the S2-LP kit on its own (`--port`), reading a log written
by ST's GUI (`--log`), and a simulated kit (`--simulate`). See
[docs/test_bench/Embedded_Test_Bench_Monitor.md](docs/test_bench/Embedded_Test_Bench_Monitor.md).

It listens on 127.0.0.1 by default, needs nothing beyond the standard library,
and loads nothing from the internet. A run started from it writes its event log
and reports to `runs/`. Requests that change anything must carry a header that a
page from another site cannot add, so another site open in the same browser
cannot steer the bench.

To watch from another PC, bind it to the bench PC's address. It then prints an
address with an access token, and refuses anything without it:

```bash
benchtools view --bind 0.0.0.0 --read-only    # watch only; drop --read-only to control
```

Add `--tls-cert cert.pem --tls-key key.pem` on a network you do not trust, so the
token is not sent in clear. The runner's control channel stays on 127.0.0.1
either way; only the viewer is exposed.

---

## Oscilloscope driver

```python
from benchtools.instruments.tek3014b import Tek3014B

with Tek3014B.connect("192.168.1.50") as scope:      # or "sim://"
    scope.configure_channel(1, volts_per_div=1.0, position_div=-2.0, coupling="DC")
    scope.configure_channel(2, volts_per_div=1.0, position_div=1.0,  coupling="DC")
    scope.set_time_per_div(200e-9)
    scope.configure_edge_trigger(source=1, level=1.65, slope="RISE", mode="NORMAL")

    waveforms = scope.capture_single([1, 2])         # both from ONE acquisition
    scope.save_csv(waveforms, "capture.csv")
    scope.screenshot("screen.png")
```

### Spread in time of channels going high

```python
waveforms, spread = scope.measure_channel_spread([1, 2, 3, 4], direction="RISE")
print("spread: %.3f ns" % (spread.spread * 1e9))
print("first/last: CH%d / CH%d" % (spread.earliest_channel, spread.latest_channel))
```

Why host-side? An oscilloscope's `DELay` measurement takes **two** sources, so a
four-channel spread would need three measurements across three acquisitions —
measuring instrument repeatability as much as signal skew. One acquisition on a
common time base, with interpolated edge times, recovers injected skews to **~11 ps
on a 200 ps sample interval**.

### Command line

```bash
benchtools scope -r 192.168.1.50 spread -c 1,2,3,4 \
    --vdiv 1.0 --position=-4,-3,-2,-1 --tdiv 200e-9 --trigger-level 1.65 \
    --csv spread.csv --plot spread.png --screenshot screen.png

benchtools scope -r sim:// idn
benchtools drivers        # driver names a bench config can use
benchtools backends       # transport backends a resource string can select
```

> Pass negative values with `=`, as in `--position=-4,-3`. `argparse` otherwise
> reads a leading `-` as an option flag.

---

## Mixed-signal oscilloscope — PicoScope 3000D MSO

The bench's PicoScope 3405D MSO captures four analogue channels and sixteen
digital inputs in one block, on one time base, and has a signal generator. It
is driven through Pico Technology's `ps3000a` library with `ctypes`: install
PicoScope 7 or the PicoSDK; no Pico Python package is needed.

```bash
python -m benchtools pscope -r pico:// info
python -m benchtools pscope -r pico:// capture -c A B --range 2 --digital 0        --interval 1e-6 --trigger A --level 0 --csv block.csv --plot block.png
python -m benchtools pscope -r sim:// capture -c A B C D --digital 0 1   # no hardware needed
```

Analogue records come back as the same `Waveform`, in seconds and volts and
keyed by channel number (A is 1), as the TDS3014B's, so the analysis helpers
and `measure_channel_spread` work on either. Each digital bit is a `Waveform`
of 0 and 1:

```python
from benchtools.instruments.picoscope3000 import PicoScope3000

with PicoScope3000.connect("pico://HT415/0202") as scope:
    scope.configure_channel("A", range_volts=2.0)
    scope.configure_digital_port(0, threshold=1.5)
    scope.configure_edge_trigger("A", level=0.0)
    block = scope.capture()
    print(block.analog[1].peak_to_peak, block.bits(0)[:16])
```

The 3000D MSO has no digital outputs. What was measured on the unit, and what
is still unverified, is in the
[PicoScope 3000 Notes](docs/picoscope3000/PicoScope3000_Notes.md).

---

## Current profiler — Nordic Power Profiler Kit II

The bench's Nordic PPK2 measures the current a device draws, 100 000 times a
second, from under a microamp to about 1 A, with eight logic inputs sampled
alongside. It is the device's supply (source mode, 0.8 V to 5.0 V) or sits in
an outside supply's line (ammeter mode). The driver speaks the kit's own serial
protocol: no Nordic package is needed, only pyserial.

```bash
python -m benchtools ppk2 list
python -m benchtools ppk2 -r ppk2:// measure --duration 1
python -m benchtools ppk2 -r sim:// measure --duration 1 --threshold 0.001   # no hardware needed
```

Connecting changes nothing on the kit. A test sets the mode, the voltage and
the DUT power itself, and the bench's `voltage_limit` caps the voltage:

```python
from benchtools.instruments.ppk2 import Ppk2

with Ppk2.connect("ppk2://", voltage_limit=3.3) as ppk:
    ppk.set_mode("source")
    ppk.set_voltage(3.0)
    ppk.power_on()
    result = ppk.measure(1.0, threshold=0.001)
    print(result.average, result.charge, result.pulses.count, result.pulses.mean_width)
    ppk.power_off()
```

The protocol, what the bench's kit showed and what is still unconfirmed are in
the [PPK2 Notes](docs/ppk2/PPK2_Notes.md).

---

## Shaker — a known vibration, from a calibration

The shaker is an exciter driven by one channel of the PICO2 Test Board's
frequency generator (channel 2 on the bench PC). It holds one sensor, so it has
two modes. In the **calibration** mode a reference accelerometer is on it, and
the driver measures the velocity RMS against the generator's amplitude at each
frequency, over several passes, and saves a calibration with its date, what it
was made with, and its uncertainty. In the **use** mode the device under test
is on it and there is no reference: the driver sets the amplitude for a
velocity from the calibration, open loop, at any frequency within the bench's
limits - interpolated between the calibrated frequencies, with the expected
deviation widened to cover it - warns of a deviation above the bench's
threshold, of mains and of extrapolation, and reports which calibration it
used, what it was calibrated against, and the expected deviation. `expect`
gives the setting and expected deviation without moving anything. On the bench PC the reference is Kepler sensor 5C314E, so its
calibration is against 5C314E, not traceable to a national standard.
The bench file sets its amplitude and frequency limits, and anything outside
them is refused; the channel is stopped on close and on any error, and every
start is a finite run, so a lost host does not leave it shaking. The reference
comes from a device plugin: the Kepler plugin reads a Kepler sensor on the
exciter with its screen routine.

```bash
# simulated, no hardware
python -m benchtools shaker --amp-max 80 --shaker-id x1 calibrate -f 10 20 -a 20 30 40 50 60 70 80 --save cal.json
python -m benchtools shaker --amp-max 80 --shaker-id x1 --mode use --calibration cal.json set 10 5.0
python -m benchtools shaker --amp-max 80 --shaker-id x1 --mode use --calibration cal.json expect 15 5.0
# the bench PC: calibrate with 5C314E on the exciter, then use
python -m benchtools shaker -r COM14 --plugin plugins/kepler --mode calibration \
    --reference plugin=kepler --reference resource=COM10 \
    --reference address=E4:69:B9:0F:6B:3C --reference axis=z \
    --amp-max 80 --shaker-id bench-pc-exciter-1 calibrate -f 10 -a 20 30 40 50 60 70 --save cal.json
python -m benchtools shaker -r COM14 --mode use --calibration cal.json --amp-max 80 \
    --shaker-id bench-pc-exciter-1 set 10 5.0
```

`benches/bench_pc_shaker_calibrate.yaml` and `benches/bench_pc_shaker.yaml` are
the bench PC's shaker in its two modes, on
`benches/calibration/bench_pc_shaker.json`. What the bench measured, what
invalidates a calibration, and what is open, are in the
[Shaker Notes](docs/shaker/Shaker_Notes.md).

---

## Debug probe driver — SEGGER J-Link

Firmware state becomes an assertable quantity in a bench test: flash and verify,
run and halt, breakpoints, RAM, variables by name, RTT, the call stack, and the
time between two lines of code.

```python
from benchtools.instruments.jlink import JLinkProbe, TimingMethod

with JLinkProbe.connect("jlink://", device="nRF52840_xxAA", elf="build/app.elf",
                        core_clock_hz=64e6) as probe:
    result = probe.flash(verify=True)            # 17 280 bytes, 3 sections, verified
    probe.reset(halt=True)

    probe.rtt_start(log_path="rtt.log")          # RTT needs no halting
    probe.run_to("sensor.c:75")
    version = probe.rtt_command("version", r"(\d+\.\d+\.\d+)").group(1)

    print(probe.read_variable("sensor_mv"))      # 1234, by name, from DWARF
    for frame in probe.call_stack():
        print(frame)                             # #0 sensor_done at sensor.c:75

    timing = probe.measure_time_between("sensor.c:40", "sensor.c:75",
                                        method=TimingMethod.SWO_ITM, repeat=20)
    print(timing.microseconds, timing.is_trustworthy, timing.halts_target)
```

It talks to the **J-Link GDB Server** over TCP and to GDB over a pipe, using the
GDB machine interface. That choice is what gives `read_variable("sensor_mv")` and a
call stack with file and line: GDB's DWARF reader does the symbol work. No
`JLinkARM.dll`, no `pylink`, nothing to install in Python.

### Timing between two lines of code, four ways

| Method | Resolution | Halts the core | Needs |
|---|---|---|---|
| `CYCLE_COUNTER` | one core cycle (15.6 ns at 64 MHz) | yes | Cortex-M DWT |
| `SWO_ITM` | one trace cycle | **no** | SWO wired, firmware writing to an ITM port |
| `TARGET_TIMER` | one timer tick | yes | firmware capturing a timer |
| `HOST_CLOCK` | ≈ 1 ms | yes | nothing |

Every result reports the method, its resolution, whether it halted the target, and
whether the interval is large enough for the method to resolve:

```
CYCLE_COUNTER   1000.000 us  (64000 cycles, halts=True)
SWO_ITM         1000.000 us  (64000 cycles, halts=False)
HOST_CLOCK        93.574 us  (- cycles, halts=True)   <- below this method's resolution
```

The last line is the point. A figure a method cannot resolve is flagged rather than
quoted, and a specification can assert on the flag beside the limit.

### Command line

```bash
# Options that say *which* probe come before the sub-command; the sub-command's
# own arguments come after it.
python -m benchtools jlink --resource sim:// info
python -m benchtools jlink --resource jlink:// --device nRF52840_xxAA --elf build/app.elf flash
python -m benchtools jlink --resource sim:// var sensor_mv
python -m benchtools jlink --resource sim:// stack
python -m benchtools jlink --resource sim:// rtt --duration 5 --log rtt.log
python -m benchtools jlink --resource sim:// time sensor.c:40 sensor.c:75 --method swo_itm --repeat 20
```

Every sub-command emits JSON.

### Ready for Docker

The probe is USB, so USB pass-through into a container would be the awkward part —
and is not needed. Both links are TCP: run the GDB Server on the machine the probe
is plugged into, and point the driver at it.

```bash
# on the PC with the probe
JLinkGDBServerCL -device nRF52840_xxAA -if SWD -speed 4000 -nogui -silent -strict
# anywhere else, with no J-Link software at all
python -m benchtools jlink --resource jlink://bench-pc:2331 --elf build/app.elf info
```

See [J-Link Integration Notes](docs/jlink/JLink_Integration_Notes.md) for Windows
setup, the port map, choosing a timing method, and the bench confirmation items.

---

## BLE dongle — Nordic nRF52840, with its own firmware

Scan for sensors, pick one, drive its console over BLE UART, and measure what the
radio is actually doing.

```python
from benchtools.instruments.nordic_dongle import NordicDongle

with NordicDongle.connect("COM5", log_path="ble.log") as dongle:
    sensors = dongle.scan(3.0, name="SENS")           # firmware-side filtering
    dongle.select(sensors[0])

    profile = dongle.measure_advertising_profile(30.0, expected_interval=0.100)
    print(profile.mean_interval_s, profile.missed_events, profile.duty_cycle)
    print(profile.is_complete)        # False means the host lost reports

    dongle.open_link()
    reply = dongle.command("version")                 # -> "1.4.2"
    timing = dongle.measure_response_time("measure", repeat=10)
    print(timing.milliseconds, timing.is_trustworthy)
```

### The firmware is part of the instrument

`firmware/nordic_dongle/` is an nRF5 SDK 17 application for the PCA10059 dongle,
built with SEGGER Embedded Studio and flashed by DFU over USB. It exists for one
reason: **a radio measurement cannot be timed from the host side of a USB link.**

Nordic's stock `ble_connectivity` firmware with `pc-ble-driver-py` puts the BLE
stack on the host, so an advertising report is timestamped after USB polling and
OS scheduling — about a millisecond of noise, with millisecond jitter, on a
quantity whose smallest legal value is 20 ms. This firmware timestamps in the
radio event handler on a 1 MHz timer instead, and the host records its own
arrival time separately as a cross-check on the link.

Firmware and driver are **one element with one interface artefact**:
`include/protocol.h` defines the commands, events, error codes and size limits;
the firmware builds its dispatch table from it, and a test parses it and fails
the build if the driver has drifted.

### The dongle says which build it is running

A dongle flashed last week produces numbers that look perfectly plausible and
answer a different question. The firmware reports its version *and its build
date*, the build writes the same pair into `firmware_manifest.json`, and the
driver compares them — both, because during development every image is `1.1.0`
and comparing versions alone would call a stale dongle up to date.

```python
with NordicDongle.connect("COM5", firmware="firmware/nordic_dongle/_build") as dongle:
    status = dongle.check_firmware()
    print(status.describe())          # "1.1.0 built 2026-09-06T…, expected 2026-09-13T…"
    dongle.ensure_firmware()          # dfu, flash, reconnect, and check it took
```

```bash
python -m benchtools ble -r COM5 firmware firmware/nordic_dongle/_build           # exits 1 if stale
python -m benchtools ble -r COM5 firmware firmware/nordic_dongle/_build --update  # refresh it
```

The refresh is self-service: the dongle is asked into its bootloader over the
same link, flashed with `nrfutil`, reconnected and re-read — because "the tool
reported success" and "the dongle is running the image" are different facts.

Every run records what each instrument was, firmware build included, in its JSON
record and in the **Instruments** table of its markdown report.

### Reading an advertising profile honestly

Three things this gets right that a naive implementation does not:

| | |
|---|---|
| **One advertising event is up to three packets** (channels 37/38/39) | Reports within 5 ms are coalesced, so intervals are between beacons, not between channels |
| **The specification requires jitter** — advDelay adds a random 0–10 ms to every interval | A healthy 100 ms sensor shows a 105 ms mean and ~2.9 ms sd; a limit of "100 ms ± 1 ms" fails every conforming sensor |
| **A missed beacon and a lost USB line look identical** | The dongle counts what the radio delivered, the host counts what arrived, and `is_complete` says whether the two agree |

Response times get the same treatment: a reply cannot arrive between connection
events, so a latency inside one connection interval is flagged as not
trustworthy — it says where the write landed, not what the firmware did.

### Command line

```bash
python -m benchtools ble -r sim:// scan --duration 5
python -m benchtools ble -r COM5 --log ble.log profile --select SENS-0A1B2C --duration 30 --interval 0.1
python -m benchtools ble -r COM5 cmd measure --select 0a1b2c --repeat 10       # part of the name, any case
python -m benchtools ble -r COM5 cmd measure --addr E4:1C:7B:02:9A:11
python -m benchtools ble -r COM5 monitor --duration 60        # stream events to the log
```

`--select` takes an address, a name, or part of a name in any case, and chooses
the strongest sensor that matches; `--addr` takes an address. Give one or the
other, not both.

`--log` writes every line in both directions with host timestamps, flushed per
line. That file is the evidence; the JSON is the summary.

See [BLE Dongle Notes](docs/ble/BLE_Dongle_Notes.md) for the protocol, the build
and flash procedure, and what remains unproven — the firmware has not yet been
compiled or run.

---

## Sub-1 GHz radio — ST S2-LP development kit

Program and read every register, transmit, receive, and log everything — through
**ST's own firmware**. The kit arrives running the CLI firmware that ST's S2-LP
DK GUI drives, and this driver is a client of that interface, so nothing needs
flashing and the GUI still works.

```python
from benchtools.instruments.s2lp import S2lpDevkit

with S2lpDevkit.connect("/dev/ttyACM0",
                        log_path="session.log", packet_log="packets.jsonl") as radio:
    radio.configure_radio(frequency_hz=915_000_000, data_rate_bps=38_400)
    radio.write_field("PCKTCTRL3", "PCKT_FRMT", 0)     # one field, rest untouched
    radio.transmit(b"ping")

    capture = radio.capture(count=20, timeout=60.0)
    print(capture.describe())
```

```bash
python -m benchtools s2lp -r /dev/ttyACM0 registers --plain     # all 123, decoded
python -m benchtools s2lp -r /dev/ttyACM0 config configs/basic.regs --apply
python -m benchtools s2lp -r /dev/ttyACM0 tx 0x0102ff
python -m benchtools s2lp -r sim:// capture --count 10          # no kit needed
```

A register dump is the point of holding the device's map rather than a byte
count:

```
0x2E PCKTCTRL3              = 0xC0            PCKT_FRMT=3
0x2F PCKTCTRL2              = 0x07  (reset)   MBUS_3OF6_EN=1 MANCHESTER_EN=1 FIX_VAR_LEN=1
```

### The register values a test needs come from a file

A radio configuration is a list of register values, and it belongs in a file
rather than in a test — the person who works out the settings is rarely the
person writing the specification.

```
# configs/s2lp_915_38k4_basic.regs
PCKTCTRL3   0x20        # a space, '=', ':' or ',' all work; values are hex
PCKTCTRL2 = 0x00
MOD2: 27                ; comments after # ; or //
```

```yaml
- do: s2lp.apply_configuration
  with: {source: configs/s2lp_915_38k4_basic.regs}
- do: s2lp.verify_configuration
  with: {source: configs/s2lp_915_38k4_basic.regs, strict: true}
  expect: [{name: configured, measure: matches, equals: 1}]
```

`apply_configuration(..., reset="defaults")` writes every register back to its
documented default first, so a file naming a handful of registers still produces
a known radio rather than one that depends on what ran before. The reset is
confirmed by read-back before the file is written. Note that the device's reset
*strobe* does **not** do this — on this part it resets the digital section and
leaves every register as it was — so `power_cycle()` (shutdown and back) is the
real thing.

Verifying comes in two forms, and the difference is the point: the **loose**
check asks "is what this test needs set?", and the **strict** one adds "and is
nothing else set?" — which is what catches a register left behind by whatever
ran before. Applying writes and then reads back, because this radio's writes are
acknowledged by the firmware rather than by the radio. `config --save` captures a
working radio's settings into a file of the same shape, so a configuration
arrived at in ST's GUI can be replayed.

Every way a file can be wrong names the file and the line: an unknown register,
a value that does not fit a byte, a read-only register, a register set twice, a
line that is not a setting, an empty file.

### What the firmware cannot do, and what the driver does about it

| | |
|---|---|
| **Reception is polled** — the firmware arms the radio when asked, and hears nothing between calls | Every capture records how many times it re-armed. `is_continuous` is false when it did, so "nothing was transmitted" and "we were not listening" stay distinguishable. The default keeps the board in its own loop, with no gaps |
| **Timestamps are the board's millisecond timer**, not a radio timestamp | The field is called `board_time_ms`, so nobody quotes it as protocol timing |
| **The radio accepts a frequency the board cannot radiate** and reports it faithfully | A frequency outside the band the *board itself reported* is refused |

Two logs, because they answer different questions: `--log` records every line in
both directions (the evidence), `--packet-log` records one JSON object per packet
(the data).

See [S2-LP Devkit Notes](docs/s2lp/S2LP_Devkit_Notes.md) for the protocol, the
firmware investigation, the licence position, and five bench confirmation items.

---

## Power supply — GW Instek GPD-3303D

Two programmable channels, 30 V and 3 A each, over RS-232 or its USB-serial
port. It powers the board everything else on the bench is measuring, which is
why it comes with a warning rather than a feature list.

The supply's third output — the fixed 2.5 / 3.3 / 5 V rail — is outside the
driver on purpose: it is a front-panel switch that no command reaches, so
anything reported about it would be a repetition of what someone typed into a
bench file, not a reading.

```python
from benchtools.instruments.gpd3303d import Gpd3303D

with Gpd3303D.connect("/dev/ttyUSB0") as psu:      # COM4 on Windows
    psu.configure_channel(1, volts=3.3, current_limit=0.5)   # limit first
    psu.output_on(1)

    reading = psu.read_channel(1)
    print("%.3f V  %.3f A  %s" % (reading.voltage, reading.current, reading.mode))
    assert reading.regulated, "the board is pulling more than 500 mA"
```

### Four things this supply will otherwise lie to you about

| | |
|---|---|
| **It rejects what it cannot deliver, silently.** Ask for 35 V and it keeps its previous setting, sends no reply, and says so only through `ERR?` | The driver refuses an out-of-range setting *before* sending it, so a test cannot run at a setting it never asked for |
| **A channel in current limit is not at the voltage it was set to.** A 3.3 V rail with a 500 mA limit into a 1.5 A load reads 1.0 V — a real, plausible number describing a circuit nobody asked for | `ChannelReading` carries the CV/CC mode with the numbers, and `regulated` is the single line a specification should assert on |
| **One output switch, two channels.** There is no per-channel output command in the instrument | Per-channel control is emulated by parking a channel at 0 V, and every place a caller meets it says so. `output_off(1)` is **not** isolation and **not** an interlock; `all_outputs_off()` opens the real switch |
| **In series or parallel tracking, channel 2 is not a channel.** The supply drives it from channel 1 and *accepts and discards* anything sent to it — no error, and `VSET2?` answering with channel 1's setting | The driver reads the mode at the moment of the write and refuses, naming it. Channel 1, the global switch and `reset()` keep working in every mode, because a safe state must never be unreachable |

```bash
python -m benchtools psu -r /dev/ttyUSB0 set 1 -V 3.3 -I 0.5 --on
python -m benchtools psu -r /dev/ttyUSB0 read      # warns if a channel is in CC
python -m benchtools psu -r sim:// status          # no supply needed
```

`specs/sensor_rails.yaml` brings both rails up and asserts each is regulated.
Run it first: every other measurement on the bench is taken on a board this
supply is powering.

See [GPD-3303D Notes](docs/psu/GPD3303D_Notes.md) for the command set, the
status word, and the six bench confirmation items that need the instrument.

---

## Multimeter — TTi 1604

A 40,000-count bench meter on the 9-way RS-232 port at its back, through a USB
converter: DC and AC volts, DC and AC current on the mA and 10 A sockets,
resistance and frequency. It measures the sensor board's current (STK-18).

```python
from benchtools.instruments.tti1604 import Tti1604

with Tti1604.connect("/dev/ttyUSB0") as dmm:        # COM6 on Windows
    dmm.select_milliamps()                          # confirmed from the readings
    dmm.select_dc()
    reading = dmm.measure()                         # measured after this call
    print(reading.value, reading.unit, reading.range_label, reading.is_live)
```

### Four things this meter will otherwise lie to you about

| | |
|---|---|
| **The PC powers its interface.** DTR must be asserted and RTS not; at a serial library's defaults the meter is mute | The driver sets both as the port opens, and a meter that never echoes is reported with the handshake lines and the converter's levels named |
| **It streams, and never ends a message.** It sends a reading 2.5 times a second whether anyone reads or not, and the operating system keeps what nobody read | The driver reads whatever has arrived rather than waiting for an end-of-message (#115), and `measure()` discards everything waiting before it takes a reading |
| **A key press is not evidence.** Some keys toggle, and an echo can be lost after the meter acted, so a resend undoes it | Every function and range change is confirmed from the readings, which carry the meter's state, and raises naming what they show if it did not happen |
| **A reading is a picture of the display.** Hold, Min/Max recall and Null look like numbers; OFL does not; the kilohm annunciator is not in the frame | Every annunciator is decoded, `is_live` says whether the number is now, and the resistance multiplier is derived from the manual's resolution rather than assumed |

```bash
python -m benchtools dmm -r /dev/ttyUSB0 read -n 5 --reject-held
python examples/12_dmm_front_panel_check.py /dev/ttyUSB0        # operator confirms the panel
BENCHTOOLS_TTI1604=/dev/ttyUSB0 python -m pytest tests/bench/tti1604 -v
```

The last line is the bench test: outside the default run, it exercises the
driver against the real meter and writes a findings record. See
[TTi 1604 Notes](docs/dmm/TTi1604_Notes.md) for the wiring, the protocol, the
eight bench confirmation items, and the manufacturer's documents in
`docs/dmm/reference/`.

---

## PICO2 Test Board — Raspberry Pi Pico 2 thermometer, LEDs and frequency generator

A Raspberry Pi Pico 2 with its own firmware
([`firmware/pico2_test_board`](firmware/pico2_test_board), C for the Pico SDK,
written to MISRA C:2012), on the bench as `pico2` on COM14. It does three
things over one USB serial link:

- **Temperature** from a Sensirion SHT30-DIS on a DollaTek SHT30-D module
  (I2C, GP4/GP5, address 0x44). A reading that fails raises `NoReadingError`;
  it never returns the previous value.
- **Three LEDs**, red, yellow and green on GP18 to GP20, each set and read back.
- **A frequency generator**: channels 1 and 2 from an Adafruit UDA1334A I2S DAC
  (sine, square, triangle, sawtooth, or two sines summed), channel 3 a square
  wave on GP15, 10 Hz to 12 kHz. A sine has been seen on a scope; levels and
  the other waveforms are not yet measured.

```python
from benchtools.instruments.pico2_test_board import Pico2TestBoard

with Pico2TestBoard.connect("COM14") as board:          # /dev/ttyACM0 on Linux
    print(board.name, board.version)                     # PICO2 Test Board V1.00.0000
    print("%.2f °C" % board.temperature())
    board.set_led("green", True)
    board.start_freq(1, 1000, wave="sine", amp=50)       # 1 kHz sine on channel 1
    board.abort_all()
```

```bash
python -m benchtools pico2 -r COM14 info
python -m benchtools pico2 -r COM14 wr led-red on
python -m benchtools pico2 -r COM14 wr freq 5k            # channel 1 unless named
python -m benchtools pico2 -r COM14 routine freq start
python -m benchtools pico2 -r sim:// temp                 # no hardware needed
python -m benchtools run specs/pico2_test_board.yaml --bench benches/simulated_bench.yaml
```

It was named the Pico 2 SHT30 Temperature Sensor until #330, and `thermo`,
`pico-sht30` and `PicoSht30` still work. The
[PICO2 Test Board User Manual](docs/pico2_test_board/PICO2_Test_Board_User_Manual.md)
covers every command, the command line, the driver and test sequences; the
[PICO2 Test Board Notes](docs/pico2_test_board/PICO2_Test_Board_Notes.md) cover
wiring, building, the datasheet facts, the MISRA position and the bench
confirmation items.

---

## Serial capture — a device's console or test UART

The serial capture instrument records the lines a device prints on its serial
port, through a USB serial adapter, for a time window or until a line matches
a pattern. It writes nothing to the device. It is controlled with `RD`, `WR`
and `ROUTINE` commands, in the form of the Kepler sensor's BLE console: one
line each, answered `ACK <command> = <value>`, `ACK <command> [<unit>]` or
`NACK <command> <REASON>`.

```bash
python -m benchtools serial -r COM5 "WR WINDOW 10000" "WR PATTERN ^SELF TEST (PASS|FAIL)" \
                                    "WR LINES ON" "ROUTINE START CAPTURE"
python -m benchtools serial -r sim:// "WR LINES ON" "ROUTINE START CAPTURE"   # no hardware needed
```

Each line is shown as `LINE <n> = <text>` only after `WR LINES ON`, and
every line goes to the event log whether shown or not. In a specification,
`uart.capture` returns the count, the matching line and the value the
pattern's first group took from it:

```python
from benchtools.instruments.serial_capture import SerialCapture

with SerialCapture.connect("COM5", baudrate=115200) as uart:
    result = uart.capture(window_ms=10000, pattern=r"^VBAT = ([0-9.]+) V")
    print(result.summary(), result.value)       # Complete, 3 lines, Matched 3.30
```

See [Bench Runner Guide §5.4](docs/Bench_Runner_Guide.md#54-useful-paths-for-the-serial-capture-instrument)
for the whole command set.

---

## Addressing an instrument

| Resource string | Transport |
|---|---|
| `192.168.1.50` | VXI-11 (**default** for a bare address) |
| `vxi11://192.168.1.50/gpib0,1` | VXI-11 with a forced logical device name |
| `TCPIP::192.168.1.50::INSTR` | VXI-11 — a VISA-style *string*, not a VISA *library* |
| `visa://TCPIP::192.168.1.50::INSTR` | PyVISA |
| `socket://192.168.1.50:4000` | Raw socket (not a TDS3014B) |
| `sim://` | In-process simulator |

If a connection is refused, the instrument may want a different VXI-11 logical
device name. The driver probes `inst0`, `gpib0,1`, `hpib,7`, `inst`; run with `-v`
to see which was accepted, or force one with `vxi11://<host>/<name>`.

---

## Things worth knowing

**Watch for clipping.** If a trace runs off the graticule, the driver warns and
`Waveform.is_clipped` is `True`. Do not trust amplitude or any threshold-based
timing from a clipped record: level estimation is wrong, so the 50% threshold is
wrong, so the edge times are wrong. A 3.3 V signal at 1 V/div needs its position
within roughly ±1.5 divisions of centre.

**One link at a time.** The TDS3014B supports very few simultaneous VXI-11 links.
Always use a driver as a context manager so the link is released on an exception.

**Acquisition completion is polled, not `*OPC?`-ed.** On this family `*OPC?`
returns when the command is *parsed*, not when the acquisition finishes.

**`connect()` does not reset the instrument.** It only puts the response format
into a known state. Call `reset()` explicitly to clear the front-panel setup.

---

## Adding an instrument

```python
from benchtools.core.scpi import ScpiInstrument
from benchtools.core.simulator import SimulatedInstrument

class MySimulator(SimulatedInstrument):
    DEFAULT_IDN = "ACME,PSU-1,0,1.0"
    def _cmd_VOLTAGE(self, argument): ...

class PowerSupply(ScpiInstrument):
    SIMULATOR_CLASS = MySimulator      # makes sim:// work immediately
    MODEL_NAME = "ACME PSU-1"
    # add only this instrument's command vocabulary
```

The base supplies the link lifecycle, query primitives, identification, the error
queue and IEEE 488.2 block handling. For an instrument that does **not** speak SCPI
— a debug probe, a BLE dongle — subclass `benchtools.core.instrument.Instrument`
instead and implement `_open`, `_close`, `is_open` and `_read_identity`; the J-Link
driver is the worked example. Register either with
`benchtools.runner.register_driver("psu-1234", PowerSupply)` and bench
configurations can name it. New link types (serial, USBTMC, HTTP) register with
`benchtools.core.transport.register_backend`.

---

## Examples

| File | What it shows |
|---|---|
| [`examples/01_capture_and_plot.py`](examples/01_capture_and_plot.py) | Configure, trigger, capture; CSV, plot and screenshot |
| [`examples/02_channel_spread.py`](examples/02_channel_spread.py) | Four-channel skew, cross-checked against the instrument's own delay measurement |
| [`examples/03_period_and_jitter.py`](examples/03_period_and_jitter.py) | Period measured both ways, with jitter statistics |
| [`examples/04_run_bench_suite.py`](examples/04_run_bench_suite.py) | Driving the test runner from Python |
| [`examples/05_jlink_firmware.py`](examples/05_jlink_firmware.py) | Flash, verify, RTT, variables, call stack, and all four timing methods through a J-Link |
| [`examples/06_ble_sensor.py`](examples/06_ble_sensor.py) | Scan, select, advertising profile, and command/response timing through a BLE dongle |
| [`examples/07_supply_rails.py`](examples/07_supply_rails.py) | Bringing up two rails, and catching one that is in current limit |
| [`examples/08_s2lp_radio.py`](examples/08_s2lp_radio.py) | Dumping an S2-LP's registers, transmitting, and capturing to a packet log |
| [`examples/09_sensor_version.py`](examples/09_sensor_version.py) | Finding a sensor by part of its name, in any case, and reading its version over BLE UART |
| [`examples/10_psu_front_panel_check.py`](examples/10_psu_front_panel_check.py) | Stepping a GPD-3303D through ten states while an operator checks the front panel; the answers are logged as ETB-SIT-03 evidence |
| [`examples/11_pico_thermometer.py`](examples/11_pico_thermometer.py) | Identifying a Pico 2 thermometer by title and version, and logging temperature |
| [`examples/12_dmm_front_panel_check.py`](examples/12_dmm_front_panel_check.py) | Stepping a TTi 1604 through twelve states while an operator checks the front panel; the answers are logged |

Each takes an address (or bench file) and defaults to simulation:

```bash
python examples/02_channel_spread.py 192.168.1.50
python examples/02_channel_spread.py            # simulator
```

---

## Testing

```bash
python -m pytest tests/ --cov=benchtools --cov-report=term
```

**2 498 tests (2 497 pass, 1 skipped without `tkinter`), 95% statement coverage, no hardware required** — no oscilloscope,
no probe, no target, no GDB, no dongle, no BLE sensor, no power supply, no
sub-1 GHz kit, no Pico. The Pico firmware's own 140 unit tests run under CTest
(`firmware/pico2_test_board/test`). With
every optional extra removed: 1 807 pass, 40 skip, 0 fail.

The suite includes an independently implemented VXI-11 RPC server, a SCPI socket
server and a loopback TCP server standing in for the GDB Server's RTT and SWO
ports, so the protocol code is verified against something other than itself. The
simulated target puts two source lines exactly 64 000 cycles apart, so three
independent timing methods — a DWT register read, two firmware variables and a
decoded ITM stream — can be checked against the same injected 1.000 ms.

It also verifies the architecture, the documents and the firmware:
`test_layering.py` enforces the dependency direction and fails on any
module-level third-party import; `test_traceability.py` checks that every
requirement is traced and every identifier cited in a docstring is defined; and
`test_firmware_protocol.py` parses the dongle firmware's protocol header and
fails if the driver has drifted from it — as well as checking that every firmware
source carries its trace and allocates nothing dynamically.

---

## Continuous integration

Three workflows run in `.github/workflows/`:

| Workflow | What it does |
|---|---|
| `tests.yml` | The Python suite on 3.8, 3.9 and 3.12 on Linux and 3.14 on Windows, with coverage gated at 90% |
| `lint.yml` | `pylint` over `benchtools/`, `tests/` and `scripts/`, against a recorded baseline |
| `firmware.yml` | The dongle firmware's own Unity/CTest unit tests, then the real cross-compile against nRF5 SDK 17.1.0 and a DFU package |
| `style.yml` | `dermot-murphy/CStyleCheck@v2.0.0` over the dongle, PICO2 Test Board and S2-LP kit firmware and the dongle's unit tests, against `.cstylecheck.yml`, with no baseline; and Cppcheck's MISRA C:2012 check over the three firmware trees |
| `bench.yml` | The bench specifications, run through this repository's own action against the simulated bench |

`tests.yml` is the one that makes the others mean something: the traceability
check and the layering test live in the suite, so they now run where they can
block a merge rather than only on a developer's machine.

Both linters run against a **baseline** — the findings present when the check
was introduced — so a job fails on new findings rather than on existing debt.
What is in each baseline, and what closing it involves, is in the
[analysis report](docs/aspice/EmbeddedTestBench_Analysis_Report.md) §6.12 and §6.13.

### Using the bench runner as an action

This repository publishes a composite action, so another project can run its
bench specifications in CI:

```yaml
- uses: dermot-murphy/EmbeddedTestBench@v0.04.0000
  id: bench
  with:
    specs: |
      specs/sensor_bringup.yaml
      specs/sensor_commands.yaml
    bench:    benches/lab1.yaml   # or benches/simulated_bench.yaml
    simulate: 'false'
    junit:    results/bench.xml
    markdown: results/bench.md

- run: echo "${{ steps.bench.outputs.passed }} passed, ${{ steps.bench.outputs.failed }} failed"
```

It annotates each failed case inline with the measurement that missed and the
limit it missed by, writes a job summary listing every instrument's identity,
and publishes JUnit XML. Failure and error stay apart all the way to the exit
code — `fail-on: error` gates on the bench being able to measure, rather than on
the target passing — and a run with any simulated instrument says so in the
annotations, the summary and every report file.

`simulate: 'true'` also swaps in the simulators, but it supplies no bench
options, so a specification that checks firmware against a manifest needs
`benches/simulated_bench.yaml` instead — a manifest is a file whether the
instrument is real or not. With several specifications, `benchtools` numbers the
result files and the action reads all of them, reporting one summary per suite
and a combined total.

Full input and output reference: [`action.yml`](action.yml).

---

## Documentation

The documents below are also published, generated from `main` at each release:
the [wiki](https://github.com/dermot-murphy/EmbeddedTestBench/wiki) has every user
guide, instrument note and ASPICE document with a sidebar to move between them, and
the [home page](https://dermot-murphy.github.io/EmbeddedTestBench/) links to the
wiki, the latest release and the system qualification report. Both are generated
by `scripts/publish_docs.py` and are not edited by hand.

| Document | Contents |
|---|---|
| [Documentation index](docs/README.md) | Work-product map and identifier prefixes |
| [VISA Determination Report](docs/tek3014b/VISA_Determination_Report.md) | Whether VISA is required, with evidence and bench confirmation items |
| [PicoScope 3000D Driver Interface](docs/aspice/EmbeddedTestBench_IF002_PicoScope3000_Driver_Interface.md) | ETB-IF-002: how the bench drives the PicoScope, call by call, and its dependencies |
| [Shaker Notes](docs/shaker/Shaker_Notes.md) | The shaker: the exciter, the reference interface, the two modes, the calibration and its validity, what the bench measured, and what is open |
| [PPK2 Notes](docs/ppk2/PPK2_Notes.md) | The Nordic PPK2's serial protocol, command by command, what the bench's kit showed, and what is unconfirmed |
| [PicoScope 3000 Notes](docs/picoscope3000/PicoScope3000_Notes.md) | How the PicoScope is reached (ps3000a through ctypes), what was measured on the 3405D, and what is unverified |
| [J-Link Integration Notes](docs/jlink/JLink_Integration_Notes.md) | Why the GDB Server rather than the DLL, Windows and Docker, timing methods, probe confirmation items |
| [Bench Tools in a Container](docs/docker/Bench_Container_Investigation.md) | ETB-DOCK-001: what runs in a Docker image and what stays on the host, how instruments are reached, costs, and the J-Link test plan |
| [Bench Runner Guide](docs/Bench_Runner_Guide.md) | Writing specifications and bench configurations |
| [BLE Dongle Notes](docs/ble/BLE_Dongle_Notes.md) | Why the dongle needs firmware, the line protocol, building and flashing, reading a profile, and what is unproven |
| [S2-LP Devkit Notes](docs/s2lp/S2LP_Devkit_Notes.md) | Why ST's firmware is used unchanged, its CLI protocol, the register map, what a polled capture can and cannot be quoted as, and the licence position |
| [GPD-3303D Notes](docs/psu/GPD3303D_Notes.md) | The four ways this supply will mislead a test, its command set and status word, and the bench confirmation items |
| [TTi 1604 Notes](docs/dmm/TTi1604_Notes.md) | The multimeter's interface and protocol, why a key press is confirmed from the readings, the stream read, the derived resistance multiplier, the bench test and front-panel check, and the bench confirmation items; the manufacturer's documents in `docs/dmm/reference/` |
| [PICO2 Test Board User Manual](docs/pico2_test_board/PICO2_Test_Board_User_Manual.md) | Using the PICO2 Test Board: wiring, flashing, every serial command, `benchtools pico2`, the Python driver, test sequences and worked examples |
| [PICO2 Test Board Notes](docs/pico2_test_board/PICO2_Test_Board_Notes.md) | Wiring, building and flashing the board's firmware, datasheet facts, MISRA position, bench confirmation items; [reference documents](docs/pico2_test_board/References.md) |
| [SWE.1 Requirements](docs/aspice/EmbeddedTestBench_SWE1_SW_Requirements.md) | 177 functional and 18 non-functional requirements |
| [SWE.2 Architecture](docs/aspice/EmbeddedTestBench_SWE2_SW_Architecture.md) | Layering, elements, eighteen architectural decisions |
| [SWE.3 Detailed Design](docs/aspice/EmbeddedTestBench_SWE3_Detailed_Design.md) | Per-module design units |
| [SWE.4 Test Specification](docs/aspice/EmbeddedTestBench_SWE4_Unit_Verification.md) | Strategy, test groups, pass criteria |
| [SWE.4 Test Report](docs/aspice/EmbeddedTestBench_SWE4_Unit_Verification_Report.md) | Results, coverage, measured accuracy, forty defects found |
| [Traceability Matrix](docs/aspice/EmbeddedTestBench_Traceability_Matrix.md) | Bidirectional trace, stakeholder need to test |
| [System Requirements & Architecture](docs/aspice/EmbeddedTestBench_SYS2_System_Requirements.md) | What the whole bench must do, and the elements and interfaces that do it |
| [System Qualification](docs/aspice/EmbeddedTestBench_SYS5_System_Qualification_Test.md) | Eight scenarios, simulated and on hardware, and the gap between the two columns |
| [Repository Analysis Report](docs/aspice/EmbeddedTestBench_Analysis_Report.md) | What is measured here, what the checks do not reach, and what to do first |
| [Process Capability Records](docs/aspice/EmbeddedTestBench_PA2_Capability_Records.md) | Level 2 generic practices, rated against the evidence that exists |

The full index is [docs/README.md](docs/README.md).

Work products follow Automotive SPICE V4.0 at Capability Level 2 - SYS.2 to
SYS.5, SWE.1 to SWE.6, the management and support plans, and the C coding
standards. This is a test tool: it is not delivered vehicle software and carries
no ASIL classification. Capability Level 2 is **not** achieved, and
[ETB-PA2-001](docs/aspice/EmbeddedTestBench_PA2_Capability_Records.md) says which three
practices fall short and why.

---

## Status and limitations

Verification is against protocol simulators and independently implemented loopback
servers — **not against physical hardware**. That proves the protocol, the
arithmetic and the tooling; it does not prove firmware-specific behaviour. Before
using this for qualification work, discharge the bench confirmation items in the
[VISA report §5.1](docs/tek3014b/VISA_Determination_Report.md#51-limits-of-this-verification--read-this-before-the-bench),
notably the SCPI command spellings, which could not be transcribed from the
Tektronix programmer manual during development.

The J-Link driver is verified against a simulated probe and a simulated target. Its
confirmation items are in the [integration notes §4](docs/jlink/JLink_Integration_Notes.md#4-bench-confirmation-items);
the one that could change a reported number is the SWO/ITM timestamp scaling, so
treat SWO timing figures as provisional until they are compared against the cycle
counter on a real part. It has not yet been run on Windows, which is where it is
intended to run first.

**The BLE dongle firmware builds and links, but has never been flashed or run.**
It targets nRF5 SDK 17.1.0 and is built against it in CI. It also compiles
against SDK 15.2 headers in the `canembed/canembed-arm` image, with `-Wall
-Wextra` and zero warnings, apart from four lines using SDK 17-only API that the
script lists explicitly:

```bash
docker run --rm -v "$PWD":/work:ro canembed/canembed-arm \
       bash /work/firmware/nordic_dongle/scripts/compile_check.sh
```

That check found seven defects, including a critical-region misuse and a missing
GATT queue that would have failed on the first characteristic discovery.

The firmware also has **128 unit tests of its own** — Unity, CMake and CTest,
with fake SDK headers at the SDK boundary so its real sources are what run:

```bash
cmake -S firmware/nordic_dongle/test -B build/firmware-tests
cmake --build build/firmware-tests && ctest --test-dir build/firmware-tests
```

They found two more defects on their first run, both of which compile perfectly:
a refused advertising line still counted as *reported* (defeating the host's loss
detection), and the tail of an over-long command becoming a command of its own.

`.github/workflows/firmware.yml` runs the unit tests and a real build against
SDK 17.1.0 on every push and pull request that touches `firmware/**`, and uploads
the hex, elf, map, DFU package and build manifest as artefacts. It is green: the
image links in 51 652 bytes of flash and 12 636 of static RAM, around 6% of each
region. Getting there took eleven failing runs, and every fault was in the build
configuration rather than the sources — a source file nrfx 2.x does not have,
three that were never compiled, seven missing `sdk_config.h` keys, and a GATT
queue sized for 20-byte writes against a protocol that sends 96.

What remains is flashing it and running it: see
[BLE Dongle Notes §5](docs/ble/BLE_Dongle_Notes.md#5-bench-confirmation-items).
The host driver is fully verified against a simulated dongle.

Planned next, with no drivers yet: a programmable PSU for the sensor supply, a
multimeter for current over RS-232 (the serial transport it needs now exists),
and — under consideration — authoring tests in Markdown and translating them to
Robot Framework. The driver boundary returns plain types with that last one in
mind, but no translator exists.
