# Embedded Test Bench — User Manual

| | |
|---|---|
| Applies to | Release `v0.03.0000` and `develop` after it |
| Issue | #196 |
| Audience | An engineer new to the bench, and a Claude Code session working in this repository ([§8](#8-for-claude-code-sessions)) |

This manual takes you from nothing to a working run, then on to the real bench.
It does not repeat the reference material; it points to it:

| For | Read |
|---|---|
| Every key of a specification and a bench file | [Bench Runner Guide](Bench_Runner_Guide.md) |
| Setting up a PC for the real instruments | [Bench Self-Check Setup](Bench_Self_Check_Setup.md) |
| One instrument in depth | The notes under `docs/<instrument>/` (listed in [docs/README.md](README.md)) |
| What the release contains, and its known problems | ETB-SVD-001, [Software Version Description](aspice/EmbeddedTestBench_SVD_Software_Version_Description.md) |
| What has been shown on hardware | ETB-SYS5-002, [System Qualification Test Report](aspice/EmbeddedTestBench_SYS5_002_System_Qualification_Test_Report.md) |

Every command and output in this manual was run in the session that wrote it
(2026-10-05, Windows 10, Python 3.14, on the **simulated** bench), or read from
the code. Output is abbreviated with `...`. Nothing here was run against real
instruments; statements about the real bench are taken from the documents
cited beside them.

---

## Contents

1. [What it is](#1-what-it-is)
2. [Installing](#2-installing)
3. [The first run: the simulated bench, end to end](#3-the-first-run-the-simulated-bench-end-to-end)
4. [The real bench](#4-the-real-bench)
5. [Writing tests](#5-writing-tests)
6. [Viewing and reporting](#6-viewing-and-reporting)
7. [The command-line tools](#7-the-command-line-tools)
8. [For Claude Code sessions](#8-for-claude-code-sessions)
9. [Troubleshooting](#9-troubleshooting)

---

## 1. What it is

Embedded Test Bench is a Python package, `benchtools`, plus the material around
it:

- **Instrument drivers**: a GW Instek GPD-3303D supply, a TTi 1604 multimeter, a
  Tektronix TDS3014B oscilloscope, a SEGGER J-Link debug probe, a Nordic BLE
  dongle, an ST S2-LP sub-GHz kit and the PICO2 Test Board (a Raspberry Pi
  Pico 2 with a temperature sensor, three LEDs and a frequency generator).
- **A declarative test runner** (`benchtools run`). A *specification* says what
  to do and what counts as a pass. A *bench file* says which instruments are
  where. The runner produces JSON, Markdown and JUnit reports and an event log.
- **A browser viewer** (`benchtools view`) to watch, start and steer a run.
- **A GitHub Action** (`action.yml`) that runs specifications in CI.
- **Firmware** for two of the instruments: the Nordic dongle
  (`firmware/nordic_dongle`) and the PICO2 Test Board (`firmware/pico2_test_board`).
- **An ASPICE CL2 document set** under `docs/aspice/`.

The package has no mandatory third-party dependency. No VISA installation is
needed.

### The two modes

| | Simulated bench | Real bench |
|---|---|---|
| Instruments | In-process models, resource `sim://` | Hardware on serial ports, USB and LAN |
| How you choose it | `--bench benches/simulated_bench.yaml`, or `--simulate` | `--bench benches/bench_pc.yaml` (or your own copy of `benches/lab1.yaml`) |
| What a pass means | The specification and the tooling are sound | The thing under test met its requirement |
| Safety warnings | Printed, never gated | Printed, and the run waits for an acknowledgement ([§4.5](#45-the-bench-self-check-and-safety-warnings)) |
| Reports | Marked simulated in every format | Name each instrument's identity |

A simulated report is never evidence about hardware. Every report says which
kind it is, and nothing turns that off.

**`--simulate` and `simulated_bench.yaml` are not the same.** Both replace every
instrument with its simulator. Only the bench file also carries the instrument
*options*, such as where the firmware manifests are. A specification that
checks firmware against a manifest (`specs/sensor_bringup.yaml`) therefore
passes on `benches/simulated_bench.yaml` and fails with `--simulate`
([§9.2](#92-common-errors)).

---

## 2. Installing

Python **3.8 or later** (`requires-python = ">=3.8"` in `pyproject.toml`). CI
tests 3.8, 3.9 and 3.12 on Linux, and 3.14 on Windows.

### 2.1 From the release tag, without cloning

```sh
pip install "benchtools[spec] @ git+https://github.com/dermot-murphy/EmbeddedTestBench@v0.03.0000"
```

Add `serial` to the extras for a real bench ([§2.3](#23-the-extras)). Checked in a fresh virtual environment:

```
> benchtools --version
benchtools 0.03.0000
> pip show benchtools
Name: benchtools
Version: 0.3.0
```

`pip show` reports `0.3.0` because packaging normalises the version under PEP
440. Both name the same release (ETB-SVD-001 §5.1).

This installs the package only. The example specifications and bench files
(`specs/`, `benches/`, `configs/`) are in the repository, so for the first run
in [§3](#3-the-first-run-the-simulated-bench-end-to-end) use a checkout.

### 2.2 From a checkout

```sh
git clone https://github.com/dermot-murphy/EmbeddedTestBench
cd EmbeddedTestBench
git checkout v0.03.0000          # or stay on develop
pip install -e ".[spec,serial,test]"
```

A specification for a device names the device's plugin - its frame decoder,
register file and viewer panel - in `plugins:`; Kepler's is `plugins/kepler`.
See the Bench Runner Guide, section 6.6.

If you will change the documents, also switch on the merge driver that keeps
two revision history rows appended by different branches (ETB-SUP8-001 §6.2):

```sh
python scripts/doc_versions.py install-driver
```

It writes the driver into this clone's `git config`, naming the Python you ran
it with.

### 2.3 The extras

| Extra | Brings | Needed for |
|---|---|---|
| *(none)* | nothing | Drivers, analysis, runner, viewer, JSON specifications |
| `spec` | PyYAML ≥ 5.1 | Reading `.yaml` specifications and bench files — every shipped one |
| `serial` | pyserial ≥ 3.4 | The supply, multimeter, dongle, S2-LP kit, thermometer, serial capture instrument and PPK2 on a real port |
| `visa` | pyvisa, pyvisa-py | Only if your site routes instruments through VISA |
| `plot` | matplotlib ≥ 3.3 | Host-side plots (`scope spread --plot`) |
| `test` | all of the above plus pytest, pytest-cov | Running the test suite |

For the simulated bench, `spec` is enough. For the real bench, `spec,serial`.

### 2.4 Running the tools

The console script is `benchtools`. `python -m benchtools` is the same program;
it is the form to use from a checkout when another installed copy of the
package might be first on `PATH`.

```
> python -m benchtools --version
benchtools 0.03.0000
```

### 2.5 Firmware toolchains (only if you build instrument firmware)

You do not need these to run tests. Versions are those pinned in
`.github/workflows/firmware.yml` (ETB-SVD-001 §5.5).

| Firmware | Toolchain | Build | Details |
|---|---|---|---|
| Nordic dongle, `firmware/nordic_dongle` | GNU Arm Embedded 10.3-2021.10, nRF5 SDK 17.1.0, `nrfutil` 6.1.7 for DFU | `make SDK_ROOT=/path/to/nRF5_SDK_17.1.0` | [BLE Dongle Notes](ble/BLE_Dongle_Notes.md) |
| PICO2 Test Board, `firmware/pico2_test_board` | Arm GNU Toolchain 14.2.Rel1, Pico SDK 2.1.1 | `PICO_SDK_PATH=... cmake -S . -B build && cmake --build build`, then `benchtools pico2 -r COM14 flash build/pico2_test_board.uf2` | [PICO2 Test Board User Manual §4](pico2_test_board/PICO2_Test_Board_User_Manual.md#4-flashing-and-building), [Notes §3](pico2_test_board/PICO2_Test_Board_Notes.md#3-building-and-flashing) |

The J-Link driver needs two executables, not Python packages: SEGGER's J-Link
GDB Server and an ARM GDB (`arm-none-eabi-gdb`). See
[Bench Self-Check Setup §4](Bench_Self_Check_Setup.md#4-permissions-and-drivers)
and [J-Link Integration Notes](jlink/JLink_Integration_Notes.md).

### 2.6 Running CI's Python legs before pushing

CI runs the suite on Python 3.8, 3.9 and 3.12 on Linux and 3.14 on Windows
(`tests.yml`, #385), and pylint on 3.12 (`lint.yml`). A change that passes on
your Python can still fail on one of those: #281 passed on 3.14 and failed
collection on 3.8 and 3.9. The CI image, `docker/ci/Dockerfile`, holds the
four Linux legs, each with the library versions CI installs, so you can run
them first. It needs Docker (Docker Desktop on
Windows). The Windows leg is not in the image; the bench PC runs it natively.

Build it once, and again when `constraints/` or `docker/ci/` changes. It takes
about 4 minutes and makes an image of about 1.5 GB:

```sh
docker build -f docker/ci/Dockerfile -t etb-ci .
```

Then, from the root of the checkout, run every leg (PowerShell):

```powershell
docker run --rm -v "${PWD}:/src:ro" etb-ci
```

or from bash on Ubuntu:

```sh
docker run --rm -v "$PWD":/src:ro etb-ci
```

In Git Bash on Windows, prefix the bash form with `MSYS_NO_PATHCONV=1`, or Git
Bash rewrites `/src`.

Name legs to run only those, and put pytest options after `--`:

```sh
docker run --rm -v "$PWD":/src:ro etb-ci 3.8 3.9 -- -x tests/viewer
```

The legs are `3.8`, `3.9`, `3.12` and `lint`. Each runs CI's own command, with
the coverage floor, and the last line says which passed. The exit status is
non-zero if any failed.

The checkout is mounted read-only and copied into the container, so the run
writes nothing into it. The copy is what git would commit: tracked and
untracked files, not ignored ones, with uncommitted changes included and the LF
line endings a CI checkout has. To run a commit other than the one checked out,
export it and mount the export:

```sh
mkdir /tmp/at && git archive b392ab0 | tar -x -C /tmp/at
docker run --rm -v /tmp/at:/src:ro etb-ci 3.8
```

**The library versions** are pinned per Python in `constraints/py3.8.txt`,
`py3.9.txt`, `py3.12.txt`, `py3.14.txt` (resolved for Windows, for the
Windows leg) and `lint.txt`. CI installs from the same files, so
the image and CI cannot drift apart. The pylint version is stated in
`constraints/lint.in`. To take newer releases, or after changing a requirement
in `pyproject.toml`, regenerate them with the image and commit the result:

```sh
docker run --rm -v "$PWD":/src:ro -v "$PWD/constraints":/src/constraints etb-ci lock
```

On Linux, add `--user "$(id -u):$(id -g)"` so the files stay yours.
`tests/test_constraints.py` fails if a requirement of the `test` extra is
missing from any of the files.

The same lock also runs every Monday in `.github/workflows/constraints_refresh.yml`
(#284). Dependabot does not propose pip updates. When the pins move, the
workflow pushes them to `fix/constraints-refresh` and opens an issue, titled
"Constraints refresh: new library releases for CI". If that issue is already
open, it adds a comment instead. The issue lists each pin that moved. To test
the change, open a pull request from the branch into `develop`; CI runs on it
as usual. The schedule and the Run button on the Actions tab work only once
the workflow is on `main`, at the next release. Until then, a push that changes
the workflow, `docker/ci/`, `constraints/` or `pyproject.toml` runs it as a dry
run. The dry run reports what the lock would change, and pushes and opens
nothing.

3.9 and 3.12 are at the patch versions CI had when the image was made (3.9.25
and 3.12.15); 3.8 is 3.8.20, where CI has 3.8.18 (`docker/ci/Dockerfile`
says why). None of them is the runner's own build of Python, so a fault in one
particular build would not show up in the image.

---

## 3. The first run: the simulated bench, end to end

From the root of a checkout. Nothing here touches hardware.

### 3.1 Run a specification

`specs/sensor_bringup.yaml` is the worked example: power, dongle firmware, flash,
identity, RTT, radio and version, against `benches/simulated_bench.yaml`.

```sh
python -m benchtools run specs/sensor_bringup.yaml \
    --bench benches/simulated_bench.yaml \
    --json out/run.json --markdown out/run.md --junit out/run.xml \
    --event-log out/run.events.jsonl
```

(In PowerShell, put it on one line or continue lines with a backtick instead of
`\`.)

```
Sensor bring-up: PASS (simulated) - 7 passed, 0 failed, 0 errored, 0 skipped in 0.05 s
  JSON    : out/run.json
  Markdown: out/run.md
  JUnit   : out/run.xml
```

The exit status is the verdict (`benchtools/runner/cli.py`):

| Status | Meaning |
|---|---|
| 0 | Everything passed |
| 1 | A test failed, or a step could not be executed |
| 2 | Usage or specification error |
| 3 | A safety warning was not acknowledged on a real bench; nothing was opened |

Every shipped specification that does not need a Kepler sensor passes on the
simulated bench. Checked on 2026-10-05, one at a time:

| Specification | Simulated bench |
|---|---|
| `bench_self_check`, `clock_skew`, `dongle_firmware`, `firmware_timing`, `kepler_battery`¹, `radio_link`, `sensor_ble`, `sensor_bringup`, `sensor_commands`, `sensor_power_signal_and_link`, `sensor_rails` | PASS |
| `kepler_preamble`, `kepler_temperature`, `kepler_version` | ERROR at setup: `dongle.select` of the real sensor's address `D1:8D:3B:4C:19:96` is refused. They need hardware; each file says so |

¹ `kepler_battery` and `bench_self_check` carry a safety warning. On the
simulated bench it is printed and the run carries on.

To run a single test case, name it exactly; the others are reported as skipped:

```
> python -m benchtools run specs/sensor_bringup.yaml --bench benches/simulated_bench.yaml --test "The board identifies itself"
Sensor bring-up: PASS (simulated) - 1 passed, 0 failed, 0 errored, 6 skipped in 0.01 s
```

Several specifications in one command write one report each, suffixed `_1`,
`_2`, ...:

```
> python -m benchtools run specs/sensor_bringup.yaml specs/dongle_firmware.yaml --bench benches/simulated_bench.yaml --markdown out/multi.md
Sensor bring-up: PASS (simulated) - 7 passed, 0 failed, 0 errored, 0 skipped in 0.01 s
  Markdown: out/multi_1.md
BLE dongle firmware identity: PASS (simulated) - 3 passed, 0 failed, 0 errored, 0 skipped in 0.00 s
  Markdown: out/multi_2.md
```

### 3.2 Read the reports

**Markdown** — for a person. It opens with the verdict and the disclosure:

```markdown
# Bench test report: Sensor bring-up

| Field | Value |
|---|---|
| Result | **PASS** |
| Bench | Simulated bench (simulated) |
| Specification | specs/sensor_bringup.yaml |
...
> Run against simulated instruments. These results verify the specification and the tooling, **not** any physical hardware.

## Instruments

| Alias | Event | Driver | Model | Firmware | Resource |
|---|---|---|---|---|---|
| dongle | BLE | NordicDongle | PCA10059 | 1.9.1 (built 2026-11-18T12:00:00Z) | sim:// |
| probe | JLINK | JLinkProbe | J-Link V11 | V7.94e | sim:// |
| psu | PSU | Gpd3303D | GPD-3303D | V1.09 | sim:// |
...
### The board is powered at 3.2 V and is not in current limit

Result: **PASS** | Requirement: SYS-REQ-010 | Duration: 0.001 s

| Measurement | Value | Limit | Result |
|---|---|---|---|
| rail_voltage | 3.2 V | = 3.2 +/- 0.05 | PASS |
| rail_regulated | 1 | = 1 | PASS |
| rail_current | 0 A | <= 0.5 | PASS |
```

**JSON** — for a program. Top-level keys: `suite`, `bench`, `spec_source`,
`parameters`, `selection`, `simulated`, `status`, `started`, `finished`,
`duration_s`, `totals`, `instruments`, `requirements`,
`requirements_verified`, `setup_error`, `cases`. Each case has `name`,
`status`, `requirement`, `duration_s`, `error`, `skip_reason` and its `steps`
with their measurements.

```
"simulated": true, "status": "PASS",
"totals": {"total": 7, "passed": 7, "failed": 0, "errored": 0, "skipped": 0}
```

**JUnit XML** — for CI. One `<testcase>` per test; a FAIL is `<failure>`, an
ERROR is `<error>`; the bench and the simulated flag are properties:

```xml
<testsuite name="Sensor bring-up" tests="7" failures="0" errors="0" skipped="0" ...>
  <properties><property name="bench" value="Simulated bench" />
    <property name="simulated" value="true" /> ...
```

**Event log** (`--event-log`) — one JSON object per line: every instrument's
traffic and every runner step, each tagged with a `source` such as `PSU`,
`BLE`, `JLINK` or `TEST`. It is what the viewer reads. Its format is in the
[Bench Runner Guide §6.3–6.4](Bench_Runner_Guide.md#63-event-log-names-which-instrument-said-what).

**Read FAIL and ERROR differently.** FAIL: the bench worked and the thing under
test missed its limit. ERROR: a step could not run, so the test told you
nothing. See [Bench Runner Guide §7](Bench_Runner_Guide.md#7-failure-versus-error--read-this-before-interpreting-a-report).

### 3.3 Open the viewer

```
> python -m benchtools view
benchtools view: http://127.0.0.1:8130/  (Ctrl+C to stop)
```

Open the address in a browser. To look at the run you just made, give it the
event log:

```sh
python -m benchtools view --event-log out/run.events.jsonl --read-only
```

The Run page then shows "Sensor bring-up", PASS, and every step with its
result. `--read-only` refuses to start or control anything, which is right for
looking at a finished run. Stop the viewer with Ctrl+C.

You can also start a run from the viewer's **Start / attach** page: choose
`specs/sensor_bringup.yaml` and the bench `benches/simulated_bench.yaml`. Such a
run writes its event log, JSON and Markdown to `runs/` (change with `--runs`),
named `<date>-<time>-<spec>.*`, plus a `.console.txt` of the runner's output.
Checked: a run started this way on the simulated bench ended PASS.

That is the end-to-end path: run, report, view.

---

## 4. The real bench

### 4.1 The bench files

| File | What it is |
|---|---|
| `benches/bench_pc.yaml` | The Windows bench PC **as it exists**, qualified on 2026-10-04 (#176, ETB-SYS5-002). Use this one on that PC |
| `benches/lab1.yaml` | A commented example of every instrument. Copy it for a new bench and change the addresses |
| `benches/simulated_bench.yaml` | Every instrument simulated, with manifests. The one to use for [§3](#3-the-first-run-the-simulated-bench-end-to-end) and CI |
| `benches/simulated.yaml` | An older, smaller simulated bench: scope, probe and dongle |

A bench file names each instrument by an alias, with a `driver`, a `resource`,
a `timeout` and driver `options`. The format is in the
[Bench Runner Guide §2](Bench_Runner_Guide.md#2-bench-configuration);
`python -m benchtools drivers` lists the driver names.

### 4.2 The bench PC's instruments and ports

From `benches/bench_pc.yaml` and ETB-SYS5-002 §4.1:

| Alias | Instrument | Resource | USB serial number |
|---|---|---|---|
| `dongle` | Nordic PCA10059 BLE dongle, firmware 1.7.0 | COM10 | `D7FA0F34C85A` |
| `psu` | GW Instek GPD-3303D, SN GER916893, firmware V1.09, 9600 baud | COM11 (FTDI) | `A105X5XCA` |
| `dmm` | TTi 1604 multimeter | COM13 (FTDI FT232) | `A9LQ0R81A` |
| `pico2` | PICO2 Test Board (driver `pico2-test-board`): a Raspberry Pi Pico 2, `firmware/pico2_test_board` V1.00.0000, with the SHT30-D temperature sensor, three LEDs and a frequency generator on an Adafruit UDA1334A DAC (DIN GP6, BCLK GP7, WSEL GP8, VIN on VBUS); event-log name `TEMP`. Before #330: alias `temp`, the Pico 2 SHT30 Temperature Sensor, V1.02.0000 | COM14 | `AC5483CD0798FB0B` |
| `s2lp` | NUCLEO-L053R8 + STEVAL-FKI433V2, ST's CLI firmware | COM4 (ST-LINK VCP) | `066CFF515055657867182645` |
| `probe` | J-Link OB-SAM3U128-V2-NordicSem, S/N 682395790, on Kepler sensor **5C168B** (5C1712 until 2026-12-04, Kepler TX-1255; see [§8.7](#87-backing-up-and-restoring-the-j-link-sensor)) | `jlink://` (USB) | — |
| `rtt` | The same J-Link, RTT only, never halting the target | `jlink://127.0.0.1:2341` | — |

There is **no oscilloscope** on this bench. A specification that needs `scope`
stops at connect and names the missing alias (ETB-SYS5-002 §6.7).
The SHT30-D module is **not yet wired** to the Pico (ETB-SYS5-002 §3.3): the
thermometer identifies itself but measures nothing real. *Note, 2026-11-12
(#328):* the module is now wired, SDA on GP4 and SCL on GP5, and the
thermometer read about 23 °C; three indicator LEDs on GP18, GP19 and GP20 are
switched with `thermo wr` ([PICO2 Test Board Notes §7.2](pico2_test_board/PICO2_Test_Board_Notes.md#72-indicator-leds-and-the-sensor-connected-2026-11-12)).
The frequency generator of #202 (firmware `V1.02.0000`, protocol 2.2) drives
an Adafruit UDA1334A DAC board wired DIN to GP6, BCLK to GP7, WSEL to GP8 and
VIN to VBUS (5 V), with MUTE not connected ([PICO2 Test Board Notes §2.1](pico2_test_board/PICO2_Test_Board_Notes.md#21-frequency-generator-wiring-202)).
*Note, 2026-11-13 (#202):* a scope on the DAC outputs showed a 1 kHz sine on
channel 1 and a 2 kHz sine on channel 2; the rest of the generator is not yet
checked on hardware (PICO-OPEN-07). *Note, 2026-11-13 (#330):* the board is
now the **PICO2 Test Board**, alias `pico2` on the bench and `benchtools pico2`
on the command line, firmware `V1.00.0000`; its use is described in the
[PICO2 Test Board User Manual](pico2_test_board/PICO2_Test_Board_User_Manual.md).

**Ports and identification.** COM numbers can change when a device is
re-plugged. Before a session, match each port to its USB serial number
(`python -m serial.tools.list_ports -v`, see
[Bench Self-Check Setup §3](Bench_Self_Check_Setup.md#3-find-the-ports)).
Then let each instrument identify itself, for example
`python -m benchtools psu -r COM11 info` ([§7](#7-the-command-line-tools)).
Every run records each instrument's model, serial number and firmware in its
report and JSON. A report that does not name the instruments is not evidence.

Some instruments need particular line settings. The driver applies them; the
notes explain them:

- **TTi 1604**: the driver asserts DTR and clears RTS, which power the meter's
  interface. A three-wire cable will not work ([TTi 1604 Notes](dmm/TTi1604_Notes.md)).
- **GPD-3303D**: replies end in a carriage return; the line rate must match the
  front panel's; keep `command_interval: 0.05` ([GPD-3303D Notes](psu/GPD3303D_Notes.md)).
- **S2-LP kit**: name the board (`board: STEVAL-FKI433V2`) so a mismatch fails
  at connect ([S2-LP Devkit Notes](s2lp/S2LP_Devkit_Notes.md)).

#### The Kepler units and how each is powered

Checked over BLE on 2026-12-10 (#471). The supply split is the owner's,
confirmed the same day: four units on the GPD-3303D, one on the PPK2, two on
battery. The Kepler repository records the units by role in
`innovateuk-sensor/software/test/bench/bench_units.yaml`.

| Sensor | BLE address | Supply | `RD PCB` | `RD VERSION` on 2026-12-10 |
|---|---|---|---|---|
| 5C168B, the J-Link unit | `CE:CD:99:EE:91:C1` | GPD-3303D CH2 | V4X | V11.04.0000-455-G343680195 |
| 5C1705 | `D9:40:04:9C:22:AA` | GPD-3303D CH2 | V4X | V10.01.2000-323-g3ac582ae7 |
| 5C1805 | `E7:C0:C4:12:D9:EE` | GPD-3303D CH2 | V4X | V11.04.0000-455-G343680195 |
| 5C4EE7, the gateway | `C9:91:37:E4:C7:36` | GPD-3303D CH2 | V4X | V11.04.0000-455-G343680195 |
| 5C1712 | `D1:8D:3B:4C:19:96` | PPK2, source mode, 3.3 V | V4X | V11.04.0000-455-G343680195 |
| 5C314E, the shaker unit | `E4:69:B9:0F:6B:3C` | battery | V4X | V11.05.0000-95-G2F34CCD99 |
| 5BD456 | `D6:54:41:24:95:52` | battery | Unknown | V6.42.1000-12-g4103748e |

- **The CH2 units are wired together.** Changing CH2 changes all four,
  including the gateway.
- **The J-Link back-powers the CH2 rail.** While the J-Link is connected, it
  feeds the whole CH2 rail through 5C168B: with CH2 off, the four units kept
  running at 2.5 to 2.8 V. With the J-Link unplugged, they run only while CH2
  is on.
- **The PPK2 powers 5C1712 only while a process holds the kit open.** A
  `ppk2 power on` from the command line is cut when the command exits
  (#480).
- **Firmware changes often.** Read `RD VERSION` before relying on it.

### 4.3 Safety limits

These are rules set by the owner. They are not enforced by the software, so
they are yours to keep.

#### The supply, while any sensor or the gateway is wired to it

From `specs/qualification/README.md` and ETB-SYS5-002 §4.4. The rules apply
to every unit on the GPD-3303D, whichever it is (owner, 2026-12-10, #471).
Since 2026-12-04 channel 2 powers 5C168B, 5C1805, 5C1705 and the gateway
5C4EE7 (Kepler TX-1255); the Kepler repository records which units are on it
in `innovateuk-sensor/software/test/bench/bench_units.yaml`.

- The GPD-3303D stays in **INDEPENDENT** tracking. Never series or parallel:
  either could put up to twice the intended voltage on the sensor.
- Every voltage setpoint stays **between 2.8 V and 3.3 V**.
- **No output is switched on** unless the owner says otherwise for that run.
- **Never call `psu.reset()`**: it sets both channels to 0 V.

To switch the supply off, use `psu.all_outputs_off`: it opens the output
switch and leaves the setpoints alone.

Several shipped specifications break these limits. `specs/sensor_bringup.yaml`
sets 3.2 V **and switches the output on**. `specs/bench_self_check.yaml`
drives 1 V and switches it on. Read a specification's `psu` steps before you
run it on the bench PC. `specs/qualification/qs03_supply.yaml` is the example
that keeps within the limits.

#### The J-Link and the sensor

From `docs/jlink/JLink_Integration_Notes.md` §4.1–4.2,
`specs/qualification/README.md` and ETB-SYS5-002:

- **The J-Link unit is the only sensor approved for destructive tests**: the
  sensor the bench's J-Link is on, named by role as the Kepler repository
  names it (`jlink_unit` in `bench_units.yaml`), so that a move changes one
  place (owner, 2026-12-10, #471). It is 5C168B since 2026-12-04, and was
  5C1712 until then. The specifications that erase the part
  (`kepler_backup_restore.yaml`, QS-01 and QS-01b) check the probe's UICR ID
  before anything else, and stop if it is not the sensor named. On hardware
  on 2026-12-10 the check stopped a run naming 5C314E while the probe was on
  5C1712, before any backup, and let the run on 5C1712 pass
  (`docs/aspice/qualification/2026-12-10/471_472_bench/`).
- **Any sensor may have its configuration changed, but it must be restored
  when the test completes** (owner, 2026-12-10, #471). A specification that
  changes a setting stored in NVM, such as the alive period, puts it back in
  its teardown; if a run is cut short, put it back by hand.
- **Back up the sensor before any erase or flash** (code flash and UICR, with
  `nrfjprog --readcode ... --readuicr`). A chip erase also erases UICR, and with
  it the sensor ID. `jlink flash --preserve 0x10001080:4` keeps the ID across a
  flash.
- **A GDB attach halts the SoftDevice.** After detach, the sensor faults and
  stops advertising until `nrfjprog -f NRF52 --reset` (#95). End every run that
  attaches the probe with a reset. To read the log while talking to the sensor
  over BLE, use the `rtt` alias (`jlink-rtt`), which never attaches.
- **`probe` and `rtt` cannot hold the J-Link at the same time.** A suite uses one
  or the other.
- **Resetting with `reset(halt=False)` leaves the core halted** on a real probe
  (#177). Reset halted, then `run`.
- **Two backends.** `backend: gdb` (the default) needs `arm-none-eabi-gdb`;
  `backend: segger` in the probe's `options`, or `--backend segger`, uses only
  `JLink.exe` and `JLinkRTTLogger.exe` and offers `info`, `flash`, `verify`,
  `erase`, `read`, `write`, `reset`, `run`, `halt` and reading RTT. It refuses
  `var`, `stack`, `time` and RTT writes by name. Its bench check passed on
  5C1712 on 2026-11-14 (JLINK-OPEN-05, JLink_Integration_Notes §4.9), and it
  backed up and restored 5C168B on 2026-12-09 (JLINK-OPEN-06).
  **`halt` always fails on it**: each operation is a Commander run that
  ends, and on 5C1712 on 2026-11-14 a halt did not survive Commander's exit
  (JLINK-OPEN-05, JLink_Integration_Notes §4.9); the driver reads the core
  back and raises rather than report it halted. To keep
  a core halted, use `backend: gdb`. `write --no-read-back` is for `segger`
  only; on `gdb` it is refused.

#### Sensor commands with side effects

From the [Robot Keyword Catalogue §2.5](robot/Robot_Keyword_Catalogue.md#25-commands-a-sensor-treats-specially):

| Command | Effect |
|---|---|
| `RD EOL START 60 30` | **Crashes the sensor.** The link drops about 34 s later, and routine state is lost. Only on the J-Link unit (5C168B since 2026-12-04) |
| `wr mode ...` | Resets the sensor; the link drops |
| `ECURESET HARD` | MCU reset; the link drops |

### 4.4 Running on the real bench

```sh
python -m benchtools run specs/qualification/qs10_bench_identity.yaml --bench benches/bench_pc.yaml \
    --event-log E/qs10.events.jsonl --markdown E/qs10.md --json E/qs10.json --junit E/qs10.junit.xml
```

The qualification procedure in `specs/qualification/README.md` is the worked
example of a hardware session: order, backups, restores, evidence names.

### 4.5 The bench self-check and safety warnings

`specs/bench_self_check.yaml` asks, before a session, whether every instrument
can be reached, identified and driven. It is meant for a bench with
**nothing connected**: it drives the supply to 1 V at 100 mA with the output
on, and puts the meter on a current range. Setup is in
[Bench Self-Check Setup](Bench_Self_Check_Setup.md).

**Do not run it on the bench PC while the Kepler sensor is wired.** It breaks
the supply limits of [§4.3](#43-safety-limits). It also declares a `scope`,
which the bench PC does not have.

A specification, test or step can carry a `warning:`. The runner behaves as
software requirements RUN-FR-054 to RUN-FR-057 say:

| | Behaviour |
|---|---|
| RUN-FR-054 | The warning is printed before the bench is opened and before any setup step |
| RUN-FR-055 | It goes to the error stream, so redirecting the output does not hide it |
| RUN-FR-056 | On a real bench the run does not start until acknowledged: `--acknowledge` on the command line, or typing the full word `yes` at the prompt (`y` is not enough). With no terminal and no `--acknowledge`, the run is refused |
| RUN-FR-057 | A simulated run is never gated. A refusal exits **3**, distinct from a test failure |

On the simulated bench (checked):

```
> python -m benchtools run specs/bench_self_check.yaml --bench benches/simulated_bench.yaml

!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
SAFETY WARNING - Bench self-check
!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
DISCONNECT EVERYTHING FROM THE INSTRUMENTS BEFORE RUNNING THIS TEST.
...
Bench self-check: PASS (simulated) - 5 passed, 0 failed, 0 errored, 0 skipped in 0.01 s
```

`--acknowledge` is an operator's statement that the warning has been acted on.
Pass it only when that is true.

---

## 5. Writing tests

The full reference is the [Bench Runner Guide](Bench_Runner_Guide.md). This is
the shape of it.

### 5.1 A specification

```yaml
name: Sensor bring-up                  # required; appears in every report
description: ...
warning: |                             # optional; see §4.5
  ...
requirements: [SYS-REQ-010]
parameters:                            # optional; values named once, used as {param: name}
  readings: 5
instruments:                           # alias: driver; checked against the bench
  psu: gpd3303d
  probe: jlink
setup:                                 # once, before the tests; a failure aborts the suite
  - do: psu.configure_channel
    with: {channel: 1, volts: 3.2, current_limit: 0.5, output: true}
tests:
  - name: The board is powered at 3.2 V and is not in current limit
    requirement: SYS-REQ-010
    steps:
      - do: psu.read_channel
        with: {channel: 1}
        save: rail
        expect:
          - {name: rail_voltage, measure: voltage, nominal: 3.2, tolerance: 0.05}
teardown:                              # once, after the tests, whatever happened
  - do: psu.all_outputs_off
```

(Abridged from `specs/sensor_bringup.yaml`. That file powers the output on, so
see [§4.3](#43-safety-limits) before running it on hardware.)

### 5.2 Steps

- `do: <alias>.<method>` calls a public method or reads a property of the
  instrument with that alias. A wrong name is an error that lists the methods
  that exist. `do: sleep` with `seconds` is the one built-in action.
- `with:` gives keyword arguments.
- `save: <name>` keeps the result. A later step uses it as `{from: <name>.<path>}`,
  as an argument or as a limit. This is how a test compares two independent
  facts, such as the version flashed and the version reported, without writing
  either into the specification.
- A test can be marked `skip:` with a `skip_reason:`.

### 5.3 Expectations

Each `expect:` entry has a `name`, a `measure` path into the result (omit it
for a plain number; `length` for how many items a list has), and a limit:

| Limit | Keys |
|---|---|
| Bounds | `min`, `max` (inclusive) |
| Window | `nominal` with `tolerance` or `tolerance_percent` |
| Exact number | `nominal` alone |
| Exact text | `equals: "1.4.2"` |
| From an earlier step | `equals: {from: build.version}` |

`unit`, `scale` and `display_unit` present a value in a natural unit; `format`
changes only how it reads (`"{:06X}"` for an identifier). A path that does not
resolve is an **ERROR**, not a FAIL. Useful paths per instrument are in
[Bench Runner Guide §5](Bench_Runner_Guide.md#5-addressing-a-value-inside-a-result-measure).

### 5.4 Subsets of a run

- `--test NAME`, repeatable, runs only those test cases. Setup and teardown
  still run. An unknown name is a usage error (exit 2) that lists the names.
- The viewer's Start page offers the same choice of test cases.
- The `instruments:` block lets a suite use a subset of a bench. A suite naming
  an alias the bench lacks stops before any step and says which.

### 5.5 Command documents

A sensor's commands and expected replies can be a Markdown document, run by
`dongle.run_script` (see `specs/sensor_commands.yaml` and
`specs/sensor_commands.md`; template `specs/templates/ble_sensor_test.md`;
[Bench Runner Guide §3.5](Bench_Runner_Guide.md#35-a-command-and-response-document)).

### 5.6 Robot Framework keywords

[docs/robot/Robot_Keyword_Catalogue.md](robot/Robot_Keyword_Catalogue.md)
proposes Robot Framework keywords for the dongle, the J-Link, the GPD-3303D and
the S2-LP. **It is a proposal: no keyword library exists**, and Robot Framework
itself is undecided. It is still worth reading for the hardware behaviour that
set each keyword's defaults: timeouts, commands that reset the sensor, and
retries.

### 5.7 Developing a specification

1. Write it against the simulated bench first.
2. Run with `-v` (each step) or `-vv` (every line to and from the instruments).
3. Only then point it at the real bench, after checking it against
   [§4.3](#43-safety-limits).

---

## 6. Viewing and reporting

### 6.1 `benchtools view`

```
usage: benchtools view [-h] [--event-log PATH] [--control PORT]
                       [--bind ADDRESS] [--read-only] [--tls-cert PEM]
                       [--tls-key PEM] [--port PORT] [--specs DIR]
                       [--benches DIR] [--runs DIR] [--version]
```

| Option | Meaning |
|---|---|
| `--port` | Page port, default 8130; `0` picks one |
| `--event-log PATH` | Follow this run's event log from the start |
| `--control PORT` | The run's control port, if the event log does not give it |
| `--read-only` | Refuse to start, attach or control a run |
| `--bind ADDRESS` | Listen somewhere other than 127.0.0.1. It then prints an access token and refuses requests without it |
| `--tls-cert`, `--tls-key` | Serve HTTPS |
| `--specs`, `--benches`, `--runs` | Where it offers specifications and benches from, and where runs it starts write (defaults `specs`, `benches`, `runs`) |

Pages (`benchtools/viewer/static/index.html`):

| Page | Shows |
|---|---|
| Run | The specification, each test case and step with its live status, result and measurements, and the run controls. Click a step that has started to see the events recorded during it |
| Instruments | Each instrument's exchanges, the latest or those in a time window, with a panel per instrument |
| RF | S2-LP traffic: frames, latest data, configuration, identification, environment, ticks, TWF, diagnostics, sync, and an ST GUI register view |
| BLE | Devices, events, commands and replies |
| Graphs | Readings over time, and BLE advertising |
| Event log | Every instrument's traffic, filtered by source |
| Notes & report | A fault description and findings to save, and a report to download as HTML or print to PDF |
| Start / attach | Start a run (specification, bench or simulated, test cases), or attach to one already going |

**A step's events (#201).** On the Run page, click the text of a step that has
started. Below it open the step's measurements - each one's measured value next to
the limit it was checked against, the verdict and the reason - and every record the
event log holds between the step's start and its end: instrument commands and
replies, frames, readings, warnings and errors, each with its time from the step's
start (`+0.002 s`), its source and what it is. A step still running gathers its
events as they arrive. It works the same for a live run and for a finished run's
event log opened with `view --event-log` or Start / attach. Click the step again
to close it. The same is served as JSON at `/api/step?phase=test&case=0&step=2`
(`phase` is `setup`, `test` or `teardown`; `case` only for `test`).

### 6.2 Run control

A run started with `--control 0` serves a control channel on 127.0.0.1 and
prints its port:

```
> python -m benchtools run specs/sensor_bringup.yaml --bench benches/simulated_bench.yaml --event-log out/ev.jsonl --control 0
control channel on 127.0.0.1:50250
Sensor bring-up: PASS (simulated) - 7 passed, 0 failed, 0 errored, 0 skipped in 0.01 s
```

The viewer attaches to it (Start / attach, or `view --event-log out/ev.jsonl`)
and offers **Pause**, **Resume**, **Restart test case**, **Abort**, and a restart
from any step. A request takes effect between steps. Teardown cannot be
interrupted. Every intervention is written to the event log. The protocol is in
[Bench Runner Guide §6.5](Bench_Runner_Guide.md#65-controlling-a-run-pause-resume-abort-restart).

A run started from the viewer with a warned specification on a real bench must
be acknowledged on the page; the viewer then passes `--acknowledge`.

**Simulate on the Start page means `--simulate`.** For a specification that
needs manifests, such as `sensor_bringup.yaml`, choose the bench
`benches/simulated_bench.yaml` instead ([§1](#the-two-modes)).

### 6.3 Evidence

A result is evidence when someone else can see what was run, on what, and what
came back. For a run that matters, write all four records side by side under
one name:

```sh
--event-log E/<id>.events.jsonl --markdown E/<id>.md --json E/<id>.json --junit E/<id>.junit.xml
```

That is the convention of the 2026-10-04 qualification campaign, in
`docs/aspice/qualification/2026-10-04/` (ETB-SYS5-002 §5.3). Its rules:

- Keep a run that ended otherwise than intended under `attempts/` with a
  numbered name, and record why. **Never overwrite evidence.**
- A run with out-of-limit settings is kept, and marked as **not** evidence.
- Never present a simulated report as a measurement.

### 6.4 In CI: the GitHub Action

`action.yml` runs specifications in a workflow and publishes JUnit XML and a job
summary. `.github/workflows/bench.yml` runs `specs/sensor_bringup.yaml` and
`specs/sensor_commands.yaml` on `benches/simulated_bench.yaml` on every push. From
another repository:

```yaml
- uses: dermot-murphy/EmbeddedTestBench@v0.03.0000
  with:
    specs: specs/sensor_commands.yaml
    bench: benches/simulated_bench.yaml
```

---

## 7. The command-line tools

```
> python -m benchtools --help
Commands:
  run         run bench test specifications against a bench
  view        watch and control test runs in a browser (127.0.0.1 only)
  scope       control a Tektronix TDS3014B oscilloscope
  pscope      control a PicoScope 3000D MSO: analogue, digital, signal generator
  ppk2        measure current with a Nordic Power Profiler Kit II
  shaker      calibrate the shaker on a reference, then set it open loop
  jlink       control a target through a SEGGER J-Link debug probe
  ble         scan, drive and profile a BLE sensor through a Nordic dongle
  psu         control a GW Instek GPD-3303D bench power supply
  s2lp        drive an ST S2-LP sub-1 GHz development kit
  pico2       drive the PICO2 Test Board: identity, temperature, LEDs, generator
              (also: thermo, the name before #330)
  serial      capture the lines a device prints on a serial port (RD, WR, ROUTINE)
  drivers     list the instrument drivers a bench configuration can name
  backends    list the transport backends a resource string can select
```

There is also `dmm`, for the TTi 1604. The top-level help does not list it,
but it works.

Each tool takes `-r/--resource`. The default is `sim://`, the simulator, so
**a tool given no resource never touches hardware.** Options that say which
instrument come **before** the sub-command; the sub-command's own arguments
come after it. Results are printed as JSON, and `--json PATH` also writes them
to a file. `<tool> <sub-command> --help` gives each sub-command's options.

| Tool | Resource | Sub-commands | Tried on the simulator |
|---|---|---|---|
| `psu` (GPD-3303D) | `COM11`, `/dev/ttyUSB0`, `serial://COM4:57600`, `sim://` | `info`, `read`, `set <ch> -V -I [--on]`, `on`, `off`, `status` | `psu -r sim:// set 1 -V 3.3 -I 0.5 --on` → `"voltage": 3.3, "mode": "CV", "is_on": true` |
| `dmm` (TTi 1604) | `COM13`, `/dev/ttyUSB0`, `sim://` | `info`, `read`, `press`, `keys` | `dmm -r sim:// read` → `"value": 1.0, "unit": "V"` |
| `jlink` (J-Link) | `jlink://[host][:port]`, `sim://`; with `-d DEVICE`, `-e ELF`, `--gdb`, `--server`; `--backend segger` (with `--commander`, `--rtt-logger`) for SEGGER's own tools and no GDB | `info`, `flash [--preserve ADDR:SIZE]`, `verify`, `erase`, `reset [--run]`, `run`, `halt`, `read`, `write`, `var`, `stack`, `rtt`, `time` | `jlink -r sim:// info` → `"model": "J-Link V11", "halted": true` |
| `ble` (Nordic dongle) | `COM10`, `/dev/ttyACM0`, `serial://socket://host:4001`, `sim://` | `info`, `firmware`, `scan`, `select`, `profile`, `cmd`, `script`, `monitor` | `ble -r sim:// scan` → 3 sensors, first `SENS-0A1B2C` |
| `s2lp` (S2-LP kit) | `COM4`, `/dev/ttyACM0`, `sim://`; `--board`, `--setup REGS` | `info`, `registers`, `radio`, `config`, `tx`, `rx`, `capture`, `packets`, `stream`, `preamble`, `strobe` | `s2lp -r sim:// info` → `"library": "1.3.5"` |
| `serial` (serial capture) | `COM5`, `/dev/ttyUSB0`, `sim://`; `--baudrate`, `--format 8N1` | none: each argument is one command (`RD`, `WR`, `ROUTINE`), or they are read from standard input; replies are text, not JSON | `serial -r sim:// "WR LINES ON" "ROUTINE START CAPTURE"` → `LINE 1 = BOOT V1.00.0000` … `ACK ROUTINE RESULTS CAPTURE = Complete, 4 lines` |
| `pico2` (PICO2 Test Board; `thermo` before #330, still accepted) | `COM14`, `/dev/ttyACM0`, `sim://` | `info`, `rd`, `wr`, `routine`, `temp`, `status`, `sreset`, `ecureset`, `bootsel`, `flash` | `pico2 -r sim:// temp` → `"temperature_c": 22.5` |
| `scope` (TDS3014B) | IP address, VISA-style string, `sim://`; `-b` backend | `idn`, `screenshot`, `capture`, `spread`, `period`, `measure` | `scope -r sim:// idn` → `"model": "TDS 3014B"` |
| `pscope` (PicoScope 3000D MSO) | `pico://`, `pico://<serial>`, `sim://`; `--sdk-path` | `info`, `capture`, `siggen` | `pscope -r sim:// info` → `"variant": "3405DMSO"` |
| `shaker` (the shaker) | `COM14` (the PICO2 Test Board), `sim://`; `--mode calibration\|use`, `--channel`, `--amp-max`, `--freq-range`, `--on-limit`, `--calibration`, `--max-age`, `--shaker-id`, `--mass`, `--mounting`, `--max-uncertainty`, `--mains` (warning thresholds), `--measure`, `--plugin`, `--reference KEY=VALUE`, `--check KEY=VALUE` | `info`, `on`, `off`, `measure`, `status`, `set`, `expect`, `regulate`, `calibrate` | `shaker --amp-max 80 --shaker-id x1 --mode use --calibration cal.json set 10 5.0` → `"amplitude_pct"`, `"uncertainty_pct"`; `... expect 35 5.0` → the setting and expected deviation, nothing moved |
| `ppk2` (Nordic PPK2) | `ppk2://`, `ppk2://<serial>`, `COM5`, `sim://`; `--voltage-limit`, `--no-spike-filter` | `list`, `info`, `measure`, `mode`, `voltage`, `power` | `ppk2 -r sim:// measure --duration 1` → `"samples": 100000` |

Commands that change the instrument or the target: `psu set/on/off`,
`jlink flash/erase/reset/write`, `pico2 wr/routine/sreset/ecureset/bootsel/flash`,
`s2lp tx/config/registers` writes and `strobe`, `dmm press`, `ppk2 mode/voltage/power`,
`shaker on/measure/set/regulate/calibrate` (they shake the exciter; `shaker on` leaves it running until `off` or its on-limit). `jlink erase` also
erases UICR on an nRF52, and with it the sensor ID; its help says so. Pass a
real resource to these only within [§4.3](#43-safety-limits).

Each instrument's notes go further: [J-Link](jlink/JLink_Integration_Notes.md),
[BLE dongle](ble/BLE_Dongle_Notes.md), [GPD-3303D](psu/GPD3303D_Notes.md),
[TTi 1604](dmm/TTi1604_Notes.md), [S2-LP](s2lp/S2LP_Devkit_Notes.md),
[PICO2 Test Board](pico2_test_board/PICO2_Test_Board_User_Manual.md) (and its [notes](pico2_test_board/PICO2_Test_Board_Notes.md)),
[serial capture](Bench_Runner_Guide.md#54-useful-paths-for-the-serial-capture-instrument),
[TDS3014B](tek3014b/VISA_Determination_Report.md).

The tkinter Embedded Test Bench monitor (`tools/test_bench`) is frozen. The
viewer replaces it, except for three uses that need no test run
([Embedded Test Bench Monitor](test_bench/Embedded_Test_Bench_Monitor.md)).

---

## 8. For Claude Code sessions

This section is written for an AI agent working in this repository. Read it
before touching the bench. It does not replace `CLAUDE.md`; where they overlap,
`CLAUDE.md` governs the procedure.

### 8.1 Where the bench facts live

Do not rely on what you remember from an earlier session. Read these:

| Fact | Source |
|---|---|
| Which instruments exist, on which ports, with which serial numbers | `benches/bench_pc.yaml`, and ETB-SYS5-002 §4.1 |
| How each instrument behaves, its traps, its open items | `docs/<instrument>/*_Notes.md`: `jlink/`, `ble/`, `psu/`, `dmm/`, `s2lp/`, `pico2_test_board/`, `tek3014b/`, `picoscope3000/`, `ppk2/`, `shaker/` |
| How to drive the PICO2 Test Board (commands, CLI, driver methods as test steps) | `docs/pico2_test_board/PICO2_Test_Board_User_Manual.md` |
| The supply protocol, command by command | ETB-IF-001, `docs/aspice/EmbeddedTestBench_IF001_GPD3303D_Remote_Control_Interface.md` |
| How the PicoScope is driven, and what it depends on | ETB-IF-002, `docs/aspice/EmbeddedTestBench_IF002_PicoScope3000_Driver_Interface.md` |
| What has been shown on hardware, and what has not | ETB-SYS5-002, and its evidence in `docs/aspice/qualification/2026-10-04/` |
| The hardware session procedure and the owner's safety limits | `specs/qualification/README.md` |
| Sensor commands with side effects, timeouts | `docs/robot/Robot_Keyword_Catalogue.md` §2.5–2.6, §3.6, §4.3 |
| Known problems in this release | ETB-SVD-001 §7, and the open issues |
| Spec and bench file format | `docs/Bench_Runner_Guide.md` |

### 8.2 What must never be done on the real bench

- **Never use the J-Link, the sensor or any instrument while another session is
  testing it.** One serial port has one owner. The J-Link can be held by one
  process. A second session's command can reset the sensor under the first
  one's test, and neither report will say so. If you have not been told the
  bench is yours, use the simulated bench.
- **The supply** (while any unit is wired to it): INDEPENDENT tracking only;
  setpoints 2.8–3.3 V; no output on unless the owner says so for that run;
  never `psu.reset()`, never series or parallel. See [§4.3](#43-safety-limits).
- **Never run a specification on hardware without reading its steps first**,
  including the shipped ones. `sensor_bringup.yaml` and `bench_self_check.yaml`
  switch the supply on.
- **Never pass `--acknowledge` for someone else.** It states that a person has
  acted on the warning. If the owner has not said so, do not pass it.
- **J-Link**: back up flash and UICR before any erase or flash
  ([§8.7](#87-backing-up-and-restoring-the-j-link-sensor)); `restore --backup` backs up
  the part's present state itself before it erases, unless
  `--no-backup-first` is given; reset the
  sensor after any run that attaches the probe; use `rtt` (never attaches)
  while a BLE link is open.
- **Sensor commands**: `RD EOL START` crashes the sensor; `wr mode`,
  `ECURESET HARD` reset it. Only on the J-Link unit (5C168B since
  2026-12-04), and only when the test needs it.
- **The shaker**: amplitude at most what the bench file allows (80 % on the
  bench PC); 10 Hz and up; stop it at the end of every measurement. On the
  reference sensor, only `RD` and `ROUTINE SCREEN` requests; the screen
  routine replaces its last screen result, so restore its settings after.
  In the use mode there is no reference: the velocity is the calibration's,
  at any frequency within the bench's limits, within its stated expected
  deviation (`shaker expect` gives it first; read the warnings, 50 Hz above
  all), for a device of the reference's mass and mounting, and
  relative to the reference it was calibrated against (5C314E on the bench
  PC, not traceable).
- **No real resource by accident.** Each CLI tool defaults to `sim://`. Name a
  COM port only when you mean to drive that instrument.

### 8.3 Verify against the instrument, not memory

ETB-RISK-004 records the risk that a model with no memory between sessions
loses what was not written down. `CLAUDE.md` ("Verify, don't assert") draws the
consequence: state how a tool or instrument behaves only after checking it in
the current session. That means:

- Ask the instrument (`info`, `idn`, `status`, a read-back) rather than repeat a
  value from an earlier conversation. Ports, firmware versions and supply state
  change between sessions.
- Read the code or run `--help` before writing an option into a command or a
  document. Do not invent options.
- Check a simulator result against hardware before calling a behaviour real.
  The simulated probe does not model #177 or #178 (ETB-SYS5-002 §8, O1).
- If you could not check something, say that it is unverified.

### 8.4 The procedure in `CLAUDE.md`

Read `CLAUDE.md` itself. In short:

- The repository uses gitflow. Never commit to `main` or `develop`.
- Every change starts with an issue. Branch `feature/`, `docs/` or `fix/<topic>`
  from `develop`, and put the issue number in each commit message.
- Before starting, check that nobody else holds the ticket: no open pull
  request, unmerged branch or other session for it (`CLAUDE.md`, "Working a
  ticket").
- Push with `git push -u origin <branch>`. Open the pull request as soon as the
  ticket is complete, without asking; its base is **`develop`**, set explicitly.
  Release and hotfix branches are the only defined exceptions. Then ask the
  "PR Review" session to review it, at most 4 rounds (`CLAUDE.md`, "Review
  loop").
- **Merge only when the repository owner says so.**
- Stack pull requests only when told to, and follow `CLAUDE.md`'s retargeting
  procedure if you do.
- Update the issue with what was done. Close it once its pull request is merged
  and CI is green, or say that no workflow applies.
- A change to a controlled document under `docs/aspice/` appends one
  revision-history row as the last row, with the version `next`. The Version
  and Date in the identification table are links to that history and are not
  edited; the release branch numbers the rows (ETB-SUP8-001 §6, §6.2).
  `tests/test_doc_versions.py` and `tests/test_traceability.py` fail if a
  history is out of order.
- `CLAUDE.md` and ETB-SUP8-001 §5 are one configuration item: change both or
  neither.
- Before pushing, run
  `python -m pytest -q -p no:cacheprovider tests/test_traceability.py`.

### 8.5 How to report results

- Write the four records of [§6.3](#63-evidence) for every run you report.
- Quote the verdict line and the measurements that decide it. Say whether the
  run was **simulated** or **hardware**, and name the bench file.
- Keep FAIL and ERROR apart. An ERROR is a run that told you nothing.
- Keep failed attempts; never overwrite them.
- Report a problem in the bench as an issue, not a test failure of the product.
- Do not restate a simulated pass as a hardware result.

### 8.6 Known problems to expect

Five defects are open from the 2026-10-04 campaign. They are listed with their
workarounds in [§9.1](#91-known-problems-177-to-181). Check their state before
working around them: `gh issue view 177` and so on.

### 8.7 Backing up and restoring the J-Link sensor

The bench has one J-Link, and it is on one sensor: **5C168B**
(`CE:CD:99:EE:91:C1`) since 2026-12-04, and 5C1712 before that (Kepler
TX-1255). Which sensor it is on is recorded in the Kepler repository, as
`jlink_unit` in `innovateuk-sensor/software/test/bench/bench_units.yaml`.
Check it there before a session: if it has moved, the sensor in the commands
below moves with it.

That sensor's own image is backed up before anything erases or reflashes it,
and only with the owner at the bench. `benchtools jlink backup` and
`restore --backup` (#239) do it through the bench's probe; the facts behind
them are in `docs/jlink/JLink_Integration_Notes.md` §4.10. Both were run on
5C168B on 2026-12-09, on both backends (JLINK-OPEN-06): a backup took about
10 s and a restore 33 s on `gdb` and 47 s on `segger`.

1. Check that no other session uses the sensor, the J-Link or COM10.
2. Back up the flash and UICR. The backup goes into a new directory, named by
   the UTC time, under the one given; the JSON printed names it:

   ```
   python -m benchtools jlink -r jlink:// -d nRF52840_xxAA --gdb <arm-none-eabi-gdb> backup backups\5C168B
   ```

   The probe halts the sensor while it reads, which stops its radio; the
   command ends with a reset that lets it run again. Keep the backup's
   directory, and a second copy away from the session's scratch area.
3. Do the work that reflashes the sensor.
4. Restore it. The files are checked against the manifest first. The part's
   present state is then backed up beside the backup (a new directory,
   labelled `pre-restore` in its manifest; `--no-backup-first` skips it), and
   the part is chip-erased, programmed (UICR first), verified and read back
   region by region. The erase is the default only for a backup of the whole
   flash and UICR, which is what step 2 takes; for a backup of less, the
   restore refuses until `--erase` or `--no-erase` is given:

   ```
   python -m benchtools jlink -r jlink:// -d nRF52840_xxAA --gdb <arm-none-eabi-gdb> restore --backup backups\5C168B\<UTC time>
   ```

   If the restore fails after the erase, the sensor is erased and partly
   programmed, and its core is left halted, so it does not advertise. The
   error says so, and names the pre-restore backup. Re-run the same
   `restore --backup` command; when it succeeds it resets the sensor so that
   it runs. If it fails too, stop and tell the owner, with both backups'
   directories, and reset the sensor once it is recovered (`jlink reset
   --run`; [§8.2](#82-what-must-never-be-done-on-the-real-bench)).

5. Check that the sensor reports what it did before: `RD VERSION`, `RD SHA`,
   `RD ID` and `RD CONFIG` over BLE, before step 2 and after step 4. A
   specification does all of it in one run and compares the replies; see
   `specs/kepler_backup_restore.yaml` and the Bench Runner Guide §5.2.

   **That specification's parameters name the simulated sensor, 5C1712.**
   Set `sensor_address` and `sensor_id`, in a copy of the specification, to
   the J-Link unit (for 5C168B, `CE:CD:99:EE:91:C1` and `5C168B`) and run the
   copy; the run of 2026-12-09 did so. Its setup checks the parameters
   (#471): it reads the probe's UICR ID, CUSTOMER[0] at `0x10001080`, then
   asks the sensor at `sensor_address` for `RD ID`, and stops before the
   backup unless the two agree. To read the ID by hand, and reset the sensor
   so that it runs again:

   ```
   python -m benchtools jlink -r jlink:// -d nRF52840_xxAA --gdb <arm-none-eabi-gdb> read 0x10001080 4
   python -m benchtools jlink -r jlink:// -d nRF52840_xxAA --gdb <arm-none-eabi-gdb> reset --run
   ```

   For 5C168B the read gives `"hex": "005c168b"` (the word `0x8B165C00`).

`specs/qualification/README.md` still describes the same backup with
`nrfjprog`; either serves.

---

## 9. Troubleshooting

### 9.1 Known problems (#177 to #181)

From ETB-SYS5-002 §8 and ETB-SVD-001 §7. All five were open on 2026-10-05.

| Issue | Problem | Workaround |
|---|---|---|
| #177 | J-Link: `reset(halt=False)` leaves the target halted on a real probe. The simulator does not show it | Reset halted, then `probe.run` (as `specs/qualification/qs01_bringup.yaml` does) |
| #178 | J-Link: registers read just after `reset(halt=True)` are stale; the PC reads 0 | Do not trust a register read immediately after a reset. In QS-01b the PC read correctly after one instruction step (ETB-SYS5-002 §6.2) |
| #179 | S2-LP: receive refused after a transmit in the same session (GPIO3 reads 0) | Fixed in v0.03.0000: the cause was the defaults reset before the receive, not the transmit. Up to v0.02.0002, run the receive in its own session: `--test` on the receive case alone passed in QS-07 |
| #180 | BLE dongle: `open_link` makes one attempt and does not retry a link that fails to establish (reason 0x3E) | Re-run the test. The QS-07 attempts that hit it were re-run (ETB-SYS5-002 §6.8) |
| #181 | TTi 1604: frequency mode not recognised; the meter is lost afterwards; an open input on ohms reads blank, not overrange | Fixed in v0.03.0000. With no signal a 1604 in Hz sends nothing and ignores the link until V is pressed on its front panel: select frequency only with a signal on the input, and if the meter shows Hz, press V. Open-input ohms now reads 0FL: the blank frames were the meter auto-ranging. Up to v0.02.0002, use DC volts only (ETB-SYS5-002 §6.10) |

Other limits from ETB-SVD-001 §7:

- The Kepler specifications cannot run on the simulated bench: there is no
  simulated Kepler sensor (they error at `dongle.select`).
- No oscilloscope on the bench PC; the SHT30-D is not wired.
- After a GDB attach to the sensor it stops advertising until
  `nrfjprog -f NRF52 --reset` (#95).

### 9.2 Common errors

Each of these was reproduced, except where marked *(from docs)*.

| Message, or symptom | Cause | Fix |
|---|---|---|
| `error: no bench configuration given. Pass --bench PATH for real hardware, or --simulate ...` (exit 2) | Neither `--bench` nor `--simulate` | Add `--bench benches/simulated_bench.yaml` |
| With `--simulate`: `FAIL The dongle is running the build it should be` and `ERROR ... ConfigurationError: no firmware manifest found for '...'` | `--simulate` has no manifest options | Use `--bench benches/simulated_bench.yaml` |
| `error: no test case named 'nope'; the specification contains: ...` (exit 2) | `--test` names must match exactly | Copy a name from the list |
| `setup failed: setup step 'dongle.select': DongleCommandError: the dongle refused 'select D1:8D:3B:4C:19:96'` | A Kepler specification on the simulated bench | It needs the real sensor |
| `uses instrument(s) 'scope', which the bench ... does not define` *(from ETB-SYS5-002)* | The specification needs an alias the bench lacks | Use a bench with it, or drop it from the specification |
| `there is no terminal to confirm at. Re-run with --acknowledge ...` (exit 3) *(from code)* | A warned specification on a real bench, run unattended | Act on the warning, then `--acknowledge`, or run at a terminal |
| `reading ... needs pyyaml (pip install benchtools[spec])` *(from code)* | The `spec` extra is missing | `pip install -e ".[spec]"` |
| A port will not open *(from docs)* | The `serial` extra, a wrong COM number, another process holding the port, or (Linux) group permissions | [Bench Self-Check Setup §3–4](Bench_Self_Check_Setup.md#3-find-the-ports) |
| The meter answers nothing *(from docs)* | DTR/RTS not passed: three-wire cable | [TTi 1604 Notes](dmm/TTi1604_Notes.md) |
| The supply answers nothing *(from docs)* | Baud rate does not match the front panel | Utility > Baud on the supply |
| `pip show benchtools` reports `0.3.0` | PEP 440 normalisation of `0.03.0000` (`0.2.2` for `0.02.0002`) | Expected. `benchtools --version` gives the project's form |
| `pip show benchtools` reports `4.0.0` | Installed metadata from before the version scheme was set (ETB-SVD-001 §5.1) | Reinstall: `pip install -e ".[spec,serial,test]"`. A fresh editable install reports `benchtools 0.03.0000` |
| `benchtools` runs a different copy from your checkout | Another install is first on `PATH` | Use `python -m benchtools` from the checkout's root |
