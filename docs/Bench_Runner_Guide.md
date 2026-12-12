# Bench Runner Guide

How to write a test specification and a bench configuration, and how to run them.

| Field | Value |
|---|---|
| Document ID | BENCHTOOLS-GUIDE-001 |
| Version | 3.8 |
| Date | 2026-11-17 |
| Applies to | `benchtools` 0.03.0000 (release `v0.03.0000`) |

---

## 1. The two files, and why they are separate

| File | Answers | Changes when |
|---|---|---|
| **Test specification** | What to do, and what counts as a pass | The test changes |
| **Bench configuration** | Which instruments exist, and where | The rig changes |

Keeping them apart is what makes a specification portable. The same suite runs on
the lab rig, on a second rig with different addresses, or entirely against
simulators, with no edit to the test.

Both can be YAML (needs the `spec` extra: `pip install benchtools[spec]`) or JSON
(needs nothing).

---

## 2. Bench configuration

```yaml
name: Lab bench 1
description: Clock distribution test rig.

instruments:
  scope:
    driver: tek3014b
    resource: 192.168.1.50      # or vxi11://192.168.1.50/gpib0,1
    timeout: 15.0

  psu:
    driver: gpd3303d            # GW Instek GPD-3303D, over its USB-serial port
    resource: /dev/ttyUSB0      # COM4 on Windows
    options:
      baudrate: 9600            # must match the supply's front-panel setting

  dmm:
    driver: generic             # no dedicated driver yet: identify and raw SCPI
    resource: 192.168.1.60

  probe:
    driver: jlink               # a debug probe is a bench instrument too
    resource: jlink://          # or jlink://bench-pc:2331 for a probe elsewhere
    device: nRF52840_xxAA
    elf: build/app.elf
    core_clock_hz: 64000000

  dongle:
    driver: ble-dongle          # and so is a BLE dongle
    resource: /dev/ttyACM0      # COM5 on Windows; a bare name means a serial port
    options:
      firmware: firmware/nordic_dongle/_build   # the build it should be running
      update_firmware: false                    # true to refresh it when it is not
```

Keys a driver does not recognise are passed to it, which is how the probe gets
`device`, `elf` and `core_clock_hz`. A driver ignores what it does not use.

The alias on the left (`scope`, `psu`) is what a specification refers to.

Shorthand, when the defaults suffice:

```yaml
instruments:
  scope: tek3014b@192.168.1.50
  psu: gpd3303d@sim://
```

| Key | Meaning |
|---|---|
| `driver` | A registered driver name. `benchtools drivers` lists them. |
| `resource` | Address or resource string. Defaults to `sim://`. |
| `timeout` | I/O timeout in seconds. Defaults to 10. |
| `options` | Extra keyword arguments passed to the driver's `connect`. |
| `event` | The instrument's short name in the event log, e.g. `TEMP`. A specification's name for it wins. See [§6.3](#63-event-log-names-which-instrument-said-what). |

Instruments connect on **first use**, so a suite that only touches the scope does
not need the PSU powered up.

A bench file can also say which `benchtools` it was written for, with
`requires`, as a specification can: see
[§3.1](#requires-the-benchtools-a-file-was-written-for).

```yaml
name: Lab bench 1
requires:
  benchtools: ">=0.05.0000"
instruments:
  ...
```

---

## 3. Test specification

```yaml
name: Clock distribution timing
description: Verify the clock fan-out skew and period.
requirements: [SYS-REQ-042, SYS-REQ-043]

setup:                       # once, before all tests
  - do: scope.configure_channel
    with: {channel: 1, volts_per_div: 1.0, position_div: -4.0}
  - do: scope.set_time_per_div
    with: {seconds_per_div: 200.0e-9}
  - do: scope.configure_edge_trigger
    with: {source: 1, level: 1.65, slope: RISE, mode: NORMAL}

tests:
  - name: Rising-edge skew within 20 ns
    requirement: SYS-REQ-042
    steps:
      - do: scope.measure_channel_spread
        with: {channels: [1, 2, 3, 4], direction: RISE}
        expect:
          - name: rising_skew_spread
            measure: "1.spread"      # see §5
            unit: s
            scale: 1.0e9             # state the limit in ns
            display_unit: ns
            max: 20.0

teardown:                    # once, after all tests, whatever the outcome
  - do: scope.run
    with: {continuous: true}
```

### 3.1 Structure

| Key | Required | Meaning |
|---|---|---|
| `name` | yes | Suite name; appears in every report |
| `description` | no | Free text |
| `warning` | no | A hazard, printed before anything is energised; gates the run on real hardware |
| `requirements` | no | Requirements the suite as a whole addresses |
| `instruments` | no | Alias to driver name, declaring what kind of instrument each alias must be |
| `requires` | no | The `benchtools` versions the specification was written for; any other is refused when the file is loaded, before any instrument is opened. See [below](#requires-the-benchtools-a-file-was-written-for) |
| `setup` | no | Steps run once before the tests |
| `tests` | yes | One or more named tests |
| `teardown` | no | Steps run once after the tests, in a `finally` |

**A setup failure aborts the suite.** Every measurement taken after an unknown
setup would be meaningless, so none are attempted.

#### `warning`: a hazard the operator must see first

Some suites are dangerous to run with the bench in its normal state — they
energise outputs, put a meter on a current range, or drive a line that
something is connected to. `warning` says so, and the runner prints it
**before the bench is opened**, on the error stream so that redirecting the
output does not hide it:

```yaml
warning: |
  DISCONNECT EVERYTHING FROM THE INSTRUMENTS BEFORE RUNNING THIS TEST.
  This test energises the supply output.
```

On a bench that is not simulated the run then stops until the warning is
acknowledged:

* `--acknowledge` confirms it up front, which is how an unattended hardware run
  is done.
* At a terminal, the runner asks. Only the full word `yes` counts — `y` is not
  confirmation of a warning about damaging equipment.
* Refusing exits **3**, distinct from a test failure, and no instrument is
  opened.

A **simulated** run is never gated: nothing is energised, and there is nobody
to ask. That is what keeps a warned specification runnable in CI.

The reason the gate exists rather than a printed line alone is that the
consequence of ignoring this particular warning is silent — something wired to
the bench is damaged, and no report says so.

The `instruments` block states what each alias has to be:

```yaml
instruments:
  probe: jlink
  scope: tek3014b
```

It does two things. It makes `--simulate` work for a suite that spans more than one
kind of instrument — without it, every alias would be simulated as the same driver.
An entry can also name the instrument in the event log, as a mapping
(`pico2: {driver: pico2-test-board, event: TEMP}`), see
[§6.3](#63-event-log-names-which-instrument-said-what).

And it is checked against the bench before the first step runs, so pointing a suite
at the wrong rig is reported as

```
the specification wants instrument 'probe' to be a JLinkProbe,
but bench 'lab2' provides a Tek3014B
```

rather than failing four steps later on a method that does not exist. Driver
aliases are resolved before comparing, so `tds3014b` and `tek3014b` are the same
answer.

#### `requires`: the benchtools a file was written for

A specification, or a bench file, can name the `benchtools` versions it was
written and checked against (#239):

```yaml
requires:
  benchtools: ">=0.05.0000, <0.06.0000"
```

The value is one or more clauses separated by commas, each `==`, `>=` or `<`
and a version; a version satisfies the requirement when it satisfies every
clause. A version is written as the project writes it, `0.05.0000`, or as its
tag, `v0.05.0000`. Each part is compared as a number, so `0.10.0000` comes after
`0.09.0000`, and `0.5` is the same version as `0.05.0000`. `requires` takes no
key but `benchtools`, and is read as written: a parameter cannot stand for it.

The version compared is the one in the installed package, which changes only
when a release is made. A development checkout of `develop` or a feature branch
reports the last release's number, so `requires` can name only released
versions: a specification that needs a feature not yet released cannot say so
with `requires`, and `>=0.05.0000` refuses every development build until
`v0.05.0000` is made. The report tells such builds apart by the git commit
recorded beside the version ([§8.2](#82-which-benchtools-made-the-run)).

The installed version is checked when the file is loaded, before any instrument
is opened, and before anything else in the file is read, so a file written for
another version is refused with the versions rather than with whatever this one
cannot parse. A run under any other version is refused with both versions
named, and `benchtools run` exits with status 2:

```
error: specification specs/kepler.yaml requires benchtools >=0.05.0000,
but the installed benchtools is 0.04.0000
```

A malformed `requires` - an operator other than the three, a version that is
not numbers, a key other than `benchtools` - is a specification error, or a
bench error in a bench file. A file with no `requires` runs under any version.
`benchtools --version` prints the installed one.

### 3.2 A test

| Key | Required | Meaning |
|---|---|---|
| `name` | yes | Test name |
| `requirement` | no | Requirement verified; may be a list |
| `description` | no | Free text |
| `warning` | no | A hazard, printed before anything is energised; gates the run on real hardware |
| `steps` | yes | Steps executed in order |
| `skip` / `skip_reason` | no | Mark the test unrun, with a reason |

### 3.3 A step

| Key | Required | Meaning |
|---|---|---|
| `do` | yes | `<instrument>.<method>`, or a built-in action |
| `with` | no | Keyword arguments for the call (alias: `args`) |
| `expect` | no | Measurements to extract and check |
| `save` | no | Keep the result under this name |
| `description` | no | Free text |
| `warning` | no | A hazard, printed before anything is energised; gates the run on real hardware |

`do` names a **public** method of a bench instrument. Private names are refused: a
specification is data, possibly written by someone who is not reviewing the
driver. Get the method list from `benchtools scope --help`, from the driver's
docstrings, or by running a wrong name — the error lists what is available.

`do` may also name a **property** — a reading with no arguments, such as
`dongle.firmware_version`. It is read when the step runs, and `with:` is an
error:

```yaml
- do: dongle.protocol_is_compatible
  expect: [{name: compatible, equals: 1}]
- do: dongle.firmware_version
  save: firmware
```

Built-in actions not bound to an instrument:

| Action | Arguments | Purpose |
|---|---|---|
| `sleep` | `seconds` | A settling time, stated explicitly rather than hidden in a driver |

### 3.4 Values a test requires, from a file

A step's arguments do not have to be written in the specification. Where an
instrument supports it, a file can carry them — the S2-LP driver reads the
register values a test requires from a file of names and hex values:

```yaml
setup:
  - do: s2lp.apply_configuration
    with: {source: configs/s2lp_915_38k4_basic.regs}

tests:
  - name: The radio holds the values this suite requires
    steps:
      - do: s2lp.verify_configuration
        with: {source: configs/s2lp_915_38k4_basic.regs, strict: true}
        expect: [{name: configured, measure: matches, equals: 1}]
```

This keeps two things that change at different rates apart: the settings, worked
out by whoever characterised the radio, and the test, written by whoever decides
what must be proven. A relative path is found beside the specification first,
so the file means the same thing wherever the runner is started from - see
[§6.2](#62-relative-paths-and-where-the-runner-is-started).

`configs/` holds the shipped examples. See
[S2-LP Devkit Notes §3.3](../docs/s2lp/S2LP_Devkit_Notes.md) for the file format
and what it refuses.

### 3.5 A command and response document

A sensor's command set is written down before anyone tests it. Copying those
commands into a specification makes two things that must agree, and they stop
agreeing the first time someone adds a command to one of them. So the document
is the test: `dongle.run_script` reads it and runs it.

```markdown
## Identity

| Step | Command    | Expected response    | Notes |
|------|------------|----------------------|-------|
| 1    | rd version | /^[0-9]+\.[0-9]+\.[0-9]+$/ | The build decides which |
| 2    | rd id      | /^SENS-[0-9A-F]{6}$/ | Matches the advertising name |
| 3    | delay 100  |                      | |
| 4    | log start  |                      | Nothing promised |
```

Each `##` heading is a test; each row is a step. Extra columns are ignored, so a
document can carry notes and requirement references. Three kinds of step, and
only the first can fail:

| Row | Result |
|---|---|
| A command with an expected response | **pass** if the reply matches, **fail** if it does not or none arrives |
| `delay <milliseconds>` | **skip** — waiting is not a claim about the sensor |
| A command with an empty expected cell | **skip** — sent, and whatever comes back within a short window is recorded |

An expected response is matched exactly after trimming; written `/like this/` it
is a regular expression, for a reply carrying a value that varies. Anchor it
with `^` and `$` to require the whole reply. A pipe inside any cell is written
`\|` - `/^ACK = (ENABLED\|DISABLED)$/` - as in GitHub's markdown; an unescaped
one ends the cell.

The specification that runs the document holds no commands at all:

```yaml
- do: dongle.run_script
  with: {source: specs/sensor_commands.md, report: ble_commands.md}
  expect:
    - {name: command_steps_failed, measure: failed, equals: 0}
    - {name: command_steps_passed, measure: passed, minimum: 1}
```

`failed`, not `passed`, is the verdict: a run passes when no step failed. The
second expectation is what stops a document of delays and fire-and-forget
commands reading as a document that checked everything.

The report it writes has a row per step — test, step, command, response,
expected response, the time from the end of the command to the start of the
response at 10 ms resolution, and the result — and the session log
(`dongle.start_log`) carries the whole exchange with a note marking each test.
`specs/sensor_commands.md` and `specs/sensor_commands.yaml` are the worked
example; a document that would not parse, or would not pass against the
simulated sensor, fails the suite's own tests.

#### Variables, connecting, and running a document on its own

A document can take parameters and open its own link, so one file tests any
sensor it is pointed at. `specs/templates/ble_sensor_test.md` is the template
to copy.

```markdown
| Variable  | Default | Notes |
|-----------|---------|-------|
| SENSOR_ID |         | Required |
| SETTLE_MS | 500     |       |

## Connect and identify

| Step | Command              | Expected response      |
|------|----------------------|------------------------|
| 1    | connect ${SENSOR_ID} |                        |
| 2    | delay ${SETTLE_MS}   |                        |
| 3    | rd version           | /^ACK rd version = V11/ |
| 4    | disconnect           |                        |
```

- **Variables** are declared in a `| Variable | Default |` table before the first
  step and used as `${NAME}` in any command, expected response or delay. One
  with no default must be given a value. Using an undeclared variable, or
  giving a value for one, is an error naming the line.
- **`connect <sensor>`** scans for 10 s, selects the sensor by address or by a
  fragment of its advertised name (any case, strongest match), and opens the
  link, trying up to three times. A link the document opened is closed when
  the run ends, pass or fail.
- **`disconnect`** closes the link.
- **`<disconnect>`** as the expected response says the sensor will drop the
  link after the command - a reset. The command is sent without waiting for a
  reply, and the time to the disconnection is measured on the dongle's clock.
- A **Timeout** column, in milliseconds, sets how long a step waits: for a
  reply, a listening window, the link to drop, or a connect. Empty uses the
  timeout for the command's prefix (below), else the run's default
  (`--timeout-s`, 3 s). Some commands take longer than others; waits over 2 s
  need dongle firmware 1.3 (`cmd <hex> timeout=<ms>`).
- **Timeouts by command prefix** are declared in a
  `| Command prefix | Timeout (ms) |` table before the first step, for command
  families that answer at very different speeds - see below.
- A **Note** column is carried into the report beside the result.
- A **Frames** column says how many reply frames - notifications - a command
  must produce, usually `1`: a sensor that answers twice leaves every later
  command reading the previous one's reply. The step listens 0.5 s after the
  reply, fails on a different count naming the extra frames, and logs each as
  an `RX` event. A Frames cell is a claim even with no expected response.
- A **Save** column names a variable to keep the step's reply in; later steps
  use it as `${NAME}`, so a value read before an action can be compared with the
  one after it. A pattern's first named group - `(?P<value>...)` - saves just
  that part. Only a reply that passed its check, or had nothing expected of it,
  is saved; a step using a value that was never saved is an error. Inside a
  pattern the saved value is matched literally.
- Tables that name none of the step columns - a legend, a conversion table -
  are prose and are left alone.

Every step gets one result, the first of these that applies:

| Result | When |
|---|---|
| **ERROR** | The system returned a failure code: the dongle refused the command, a connect or disconnect failed, or no reply came where one was expected |
| **SKIP** | The expected cell is empty - a delay, a connect or disconnect that worked, or a command nothing was promised for |
| **FAIL** | The reply differs from the expected one, or the link stayed up after a `<disconnect>` step |
| **PASS** | The reply matches, or the link dropped as expected |

The run is **ERROR** if any step errored, else **FAIL** if any failed, else
**PASS**. The report has a row per step: command, expected, actual, response
time (to 10 ms), timeout, result and note.

#### Timeouts by command prefix

A sensor's writes can keep it busy for seconds while its reads answer at once.
Rather than write the same value into every row's Timeout cell, a document can
give a timeout to every command that starts with a prefix:

```markdown
| Variable      | Default |
|---------------|---------|
| WR_TIMEOUT_MS | 45000   |

| Command prefix | Timeout (ms)     |
|----------------|------------------|
| WR             | ${WR_TIMEOUT_MS} |
| ROUTINE        | 45000            |
| RD             | 500              |
| RD EOL         | 5000             |
```

- **Matching.** A prefix matches the start of a command sent to the sensor,
  ignoring case; it is plain text, so `RD` also matches `RDX`. The longest
  prefix that matches wins, whatever the order of the rows, so `rd eol` above
  waits 5 s and `rd version` 500 ms.
- **What it applies to.** The reply timeout of a command with an expected
  response, the listening window of a command with none, and the time allowed
  for a `<disconnect>`. Not to `connect`, `disconnect` or `delay` steps.
- **Precedence.** A step's own Timeout cell, then the longest matching prefix,
  then the run's default: `--timeout-s` for a reply or a `<disconnect>`,
  `--listen` for a listening window.
- **Values** are milliseconds from 100 to 60 000, and can be variables, which
  `--var` sets for the run. The table goes before the first step - before the
  first test is usual - and the variables it uses are declared above it.
- **Refused**, naming the line: a prefix given twice (ignoring case), an empty
  prefix, a value out of range or not a number, an undeclared variable, a
  `Command prefix` table without a `Timeout (ms)` column, or one after the
  first step.
- **For one run**, `--timeout PREFIX=MS` (repeatable) overrides the table's row
  for that prefix, ignoring case, or adds one: `--timeout WR=60000 --timeout
  "RD EOL=8000"`. It does not override a step's own Timeout cell. From a
  specification, pass `timeouts: {WR: 60000}` to `dongle.run_script`.

Each result says which timeout applied and why - `45000 ms, prefix WR
(document)`, `60000 ms, prefix WR (--timeout)`, `2000 ms, Timeout cell`,
`3000 ms, run default (--timeout-s)` or `500 ms, listening window (--listen)` -
in the report's Timeout column, in the JSON (`timeout_ms`, `timeout_from`) and
on the step's `TX` line in the event log. The report's header lists the
prefix timeouts the run used.

A document that connects runs on its own:

```
benchtools ble --resource COM10 script specs/templates/ble_sensor_test.md \
    --var SENSOR_ID=5C1712 --report results.md --events events.log
```

It prints the run as JSON and exits 0 when every checked step passed, 1 when one
failed or errored, or the run could not start. `--events` writes the event
log: one tab-separated line per event - `time`, `event`, `step`, `data`,
`result` - where the events are `TX`, `RX`, `DELAY`, `CONNECT`, `DISCONNECT` and
`ERROR`. The time is the host's, to the millisecond; each `RX` line carries the
dongle's own measurement of the exchange, to the microsecond. From a
specification, pass the values with `variables` and the log with `events`:
`{do: dongle.run_script, with: {source: ..., variables: {SENSOR_ID: 5C1712},
events: events.log}}`.

A `<disconnect>` whose reason is `0x08` was a supervision timeout: the sensor
went silent, and the measured time includes the dongle's 4 s wait to decide
the link had gone.

A link that drops without being asked - a sensor that crashes or resets -
is found before the next step, even when it happened during a delay. It is
logged once as a `DISCONNECT` event, with the reason and the dongle's time,
against the step during or after which it happened. Every step after it, up to
the next `connect`, is **ERROR** with that reason and is not sent; a `connect`
recovers and the run goes on.

The template's *Build identity* test reads the sensor's `rd id`, `rd sha`
(the firmware's git commit), `rd compiler` and `rd pcb`, and checks the ID
against `${SENSOR_ID}`. A pattern starting `(?i)` ignores case.

`${NAME}` is Robot Framework's variable syntax, and each row is one keyword
call; the template ends with the mapping, for when these documents move to
Robot Framework.

### 3.6 Values a later step takes from an earlier one

A bench test is rarely a list of independent actions. The identifier read off a
part decides which radio to connect to; the version a build produced decides
what the firmware must report. Write those into the specification and the test
asserts its own input: it passes on the wrong board, and it goes stale the day
someone rebuilds the firmware.

`save:` keeps a step's result under a name. Any later step can then use it —
as an argument, or as a limit — by writing `{from: <name>}`:

```yaml
- do: probe.read_integer
  with: {address: 0x10001081, size: 3, byteorder: big}
  save: sensor_id

- do: dongle.scan
  with:
    duration: 3.0
    name: {from: sensor_id, format: "{:06X}"}      # the dongle matches a name containing this
```

| Key | Meaning |
|---|---|
| `from` | The `save` name, optionally with a path into it: `build.version` |
| `format` | Optional [`str.format`](https://docs.python.org/3/library/string.html#formatstrings) template, for when the thing on the wire is a rendering of the value rather than the value |

The path after the name is the same dotted form as `measure` (§5), so
`{from: reading.voltage}` works on a step that saved a result object.

As a limit, a reference is what makes a comparison between two independently
established facts expressible:

```yaml
- do: probe.image_build          # what the build system recorded
  save: build

- do: dongle.command             # what the board says over the air
  with: {request: "rd version"}
  expect:
    - name: reported_version
      measure: text
      equals: {from: build.version}
```

A tolerance may accompany a numeric reference (`equals: {from: x}`,
`tolerance: 0.1`); a bound may not — use one or the other. A reference to a name
nothing has saved is an **error**, and the message lists what has been saved,
because a reference to a step that has not run yet is invisible in the
specification itself.

`specs/sensor_bringup.yaml` is the worked example: it reads a board's identifier
off the part, finds that board over the air by it, and compares what the board
reports with what was flashed onto it.

**Computing from saved values.** The built-in `compute` step makes one number
from two, for a limit on how two readings relate (#242):

```yaml
- do: compute
  with: {operation: difference, a: {from: unloaded.mean}, b: {from: loaded.mean}}
  save: drop
  expect:
    - {name: battery_drop, measure: "", unit: mV, min: 0, max: 200}
```

`operation` is `difference` (`a - b`), `absolute_difference`, `sum`, `product`
or `ratio` (`a / b`). A value read off a reply as text is read as a number; one
that is not a number is an error, and a ratio to zero is a measurement error.

### 3.7 Parameters: values named once, at the top

The values a reader is most likely to want to change - a tolerance, how many
readings, which sensor - belong where they can be found, not scattered through
the steps. A `parameters` block names them, and `{param: <name>}` stands for one
anywhere below: an argument, a bound, a tolerance.

```yaml
parameters:
  readings: 5
  mcu_vs_machine_c: 5.0
  alive_period_s: 10

setup:
  - do: dongle.command
    with:
      request: {param: alive_period_s, format: "WR ALIVE-PERIOD {}"}   # -> "WR ALIVE-PERIOD 10"

tests:
  - name: The MCU temperature agrees with the machine temperature
    steps:
      - do: rtt.rtt_samples
        with: {pattern: 'MCU Temperature:\s*(-?\d+)mC', count: {param: readings}, scale: 0.001}
        expect:
          - name: mcu_highest_from_machine
            measure: maximum
            equals: {from: ble.mean}
            tolerance: {param: mcu_vs_machine_c}
```

`format` renders the value into text, for a command that carries it. A name the
block does not define is refused, and the message lists those it does. The
values a run used are in its JSON record and at the top of its report, so a
result can always be read against the limits that produced it. An address is
always shown in hex: a whole-number parameter named `address` or ending
`_address` is reported as `0x10001080`, not `268439680` (#239). Give an
identifier or an address measured by a step `format: "0x{:08X}"` for the
same reason.
`specs/kepler_temperature.yaml` is the worked example.

### 3.8 Repeated readings

`dongle.sample_command`, `probe.rtt_samples` and `s2lp.dut_samples` each take
N readings of one quantity - a reply, a log line, a decoded frame field - and
return them with their statistics. A limit then applies to the set:

| `measure` | Meaning |
|---|---|
| `count` | readings taken; compare with how many were asked for, since a quiet source returns fewer rather than raising |
| `minimum`, `maximum`, `mean` | as named |
| `spread` | highest less lowest: how far the readings moved |

Bounding `minimum` and `maximum` against another source's `mean` puts every
reading inside the window, not just their average.

### 3.9 Radio frames: filters, intervals, copies, groups, census

A device's frames are decoded by its plugin (§6.6). These S2-LP actions work on
the decode, with no device knowledge of their own (#243). A field is a dotted
path into the decode: `mux`, `status.phase`, `values.2`.

**Choosing frames.** `s2lp.dut_frame` and `s2lp.dut_samples` take `where`, and
so do the measures below. Each path takes a value, or a list of values any of
which will do. Text matches ignoring case.

```yaml
- do: s2lp.dut_frame
  with: {decoder: kepler, frame_type: CONFIG, source: "5C1712", where: {mux: 8}}
  expect:
    - {name: rms_odr, measure: parameters.2.value, equals: 3200}
- do: s2lp.dut_samples
  with: {decoder: kepler, field: status.phase, frame_type: ALIVE, where: {status.live: true}}
```

**Over a window, or a packet log.** Four measures take every frame heard in
`window` seconds, or read `log`, an S2-LP packet log (an earlier step's `s2lp.start_packet_log`),
without touching the board. A log path is relative to
the specification, as other input files are (§6.2). A long soak is better
judged on its log than held in memory. A log written before #243 has no
`monotonic_s`, so it is timed by its `host_time`.

| Action | For | Measures (`measure:`) |
|---|---|---|
| `dut_intervals` | Time between transmissions of `frame_type` from `source` with `where`, each timed by its first copy. `burst_gap` joins a transmission closer than it to the one before into that burst (a command and its retries; a chain of close ones is one burst). `above` and `below` count the intervals beyond a bound. `clock: board` times by the S2-LP board's timer instead of the host's: no USB jitter, but not comparable with dongle events, and it restarts with the board | `count`, `minimum`, `maximum`, `mean`, `above`, `below`, `bursts`, `transmissions`, `largest_burst`, `runs`, `intervals` |
| `dut_census` | Every frame by type. `fields` lists each one's distinct values per type; with `expected`, any other type and any frame the decoder cannot read is `unexpected` | `frames`, `rejected`, `undecoded`, `unexpected`, `unexpected_types`, `type_names`, `types.<TYPE>.count`, `.transmissions`, `.lengths`, `.fields.<field>` |
| `dut_transmissions` | Every copy of each transmission (`count` of them, or the window's). `ignore_offsets` leaves bytes out of the comparison; `same_fields` must agree between copies; `ascending` must rise from one transmission to the next, and `restart_at` names a value that starts it afresh. `sequence` lists fields that tell sequences apart (`[axis, param.twfb]`: each waveform of a capture); without it, choose one sequence with `where`. With `positions: true`, the plugin's `frame_positions` hook places each copy's values in its sequence | `transmissions`, `copies`, `identical`, `not_identical`, `fields_differ`, `not_ascending`; with `positions`: `distinct_blocks`, `repeated_blocks`, `overlapping`, `sequences`, `covered`, `length`, `missing`, `conflicts` |
| `dut_distinct` | Whether `value` differs within each `group` (a run of transmissions with the same group value). Each item is a transmission, or each combination of the `item` fields. `wrap_after` and `wrap_to` allow a wrapping group counter | `groups`, `items`, `all_distinct`, `not_distinct`, `inconsistent`, `repeated_sets`, `not_incrementing`, `group_values` |

```yaml
- do: s2lp.dut_intervals
  with: {frame_type: CMD, source: "5C1712", window: 300, burst_gap: 1.0, above: 45}
  expect:
    - {name: cmd_sequences_30_s_apart, measure: minimum, min: 29.0, max: 31.0}
    - {name: no_steady_50_s, measure: above, max: 1}
- do: s2lp.dut_transmissions
  with: {frame_type: CONFIG, source: "5C1712", count: 12, window: 900,
         ignore_offsets: [9], where: {permute_method: polynomial}, positions: true}
  expect:
    - {name: each_copy_its_own_set, measure: repeated_blocks, equals: 0}
    - {name: every_parameter_carried, measure: missing, equals: 0}
- do: s2lp.dut_distinct
  with: {log: runs/soak/s2lp_packets.jsonl, frame_type: TWF, value: sync_attribute,
         group: group_id, item: [axis, param.twfb], wrap_after: 255, wrap_to: 1}
  expect:
    - {name: unique_per_capture, measure: not_distinct, equals: 0}
    - {name: new_set_each_capture, measure: repeated_sets, equals: 0}
```

Copies are grouped by the repeat number the decoder gives, per source and
type. A copy whose repeat number is not higher than the last, or that comes
more than `copy_gap` seconds after it (2 s unless the step says otherwise),
starts a new transmission. Each packet log written since #243 marks every
record with its run, and every `s2lp.start_packet_log` begins a new one. In a
file appended to by two runs nothing is measured across the join, so a
transmission lost there is not seen; `runs` in the result says how many
there were. A step that must cover a whole window should require
`{measure: runs, equals: 1}`. `first_s` and `last_s` can then be on
different clocks. A log timed by
`host_time` (one written before #243) is on the wall clock: across a clock
step its times can go backwards, and that is refused rather than measured.
On `clock: board`, a board that restarted mid-connection reads as a counter
wrap, an interval about 4295 s too long. `dut_transmissions` with `count`, live, receives until the first
copy of the transmission after the last one counted, so the last is complete.

**Timing a frame from a BLE event.** Every S2-LP packet and every dongle event
carries `monotonic_s`, the host's arrival time on one clock. `dut_frame`
returns its frame's time, and `dongle.link_times` returns `opened_s` and
`closed_s` for the last link. `compute` (§3.6) gives the difference:

```yaml
- do: dongle.close_link
- do: dongle.link_times
  save: link
- do: s2lp.dut_frame
  with: {frame_type: ALIVE, source: "5C1712", timeout: 120}
  save: alive
- do: compute
  with: {operation: difference, a: {from: alive.monotonic_s}, b: {from: link.closed_s}}
  expect:
    - {name: alive_after_disconnect, measure: "", unit: s, max: 2.0}
```

Both times are when the host read the line, not when the radio event
happened. The S2-LP kit reports a frame after reading it out of the radio,
and the dongle reports an event over USB. Each time therefore carries that
path's latency, which this bench has not measured.

---

## 4. Limits

A measured value on its own is not a result. The limit is the part a reviewer
reads.

| Form | Keys | Example |
|---|---|---|
| Upper bound | `max` | `max: 20.0` |
| Lower bound | `min` | `min: 1.0` |
| Both | `min`, `max` | `min: 0.9`, `max: 1.1` |
| Nominal, absolute window | `nominal`, `tolerance` | `nominal: 3.3`, `tolerance: 0.1` |
| Nominal, relative window | `nominal`, `tolerance_percent` | `nominal: 1.0`, `tolerance_percent: 1.0` |
| Exact | `nominal` alone | `nominal: 4` |
| Exact, text | `equals` with a string | `equals: "1.4.2"` |
| Text, any of a list | `one_of` | `one_of: [DETECT, IGNORE]` |
| Text, a pattern, with why | `matches`, `reason` | `matches: 'V11\.\d{2}\.\d{4}'`, `reason: "the build number changes"` |
| Text, any case | `ignore_case: true` beside `equals`, `one_of` or `matches` | `equals: {from: rd_version}`, `ignore_case: true` |
| Taken from an earlier step | `equals` with a reference | `equals: {from: build.version}` |
| A bound from an earlier step | `min` or `max` with a reference | `max: {from: unloaded}` |

`minimum`/`maximum`/`equals` are accepted as the long forms. Bounds are inclusive.
A failure states by how much the value missed:

```
rising_skew_spread: 25 is above the maximum 20
period: 1.02 is 0.02 from nominal 1, outside +/- 0.01
"1.3.9" != required "1.4.2"
```

A limit written as text compares as text: no scaling, exact on the stripped
value, and the report shows the text rather than a number. Exact on purpose —
a looser rule would pass `1.4.20` for `1.4.2`, which is the failure such a limit
exists to catch. See §3.6 for taking one from an earlier step.

Three looser text forms exist for what exact text cannot state (#242), and
each says so in the report:

- `one_of: [...]` passes any of the values listed; a number in the list is
  compared as a number, so `one_of: [1, 2]` passes `2.0`. Quote `ON`, `OFF`,
  `YES` and `NO`: YAML reads them as true and false, which are refused.
- `matches: <regex>` passes text the expression matches *whole*
  (`re.fullmatch`), and needs a `reason` saying why the exact text cannot be
  written down. Without one the specification does not load.
- `ignore_case: true` makes `equals`, `one_of` or `matches` compare without
  regard to case - a VERSION frame and `RD VERSION` spell the same version in
  different cases.

`min` and `max` may each take a value an earlier step saved, beside a bound
stated outright: "the loaded battery is no higher than the unloaded one" is

```yaml
- do: dongle.sample_command
  with: {request: "RD BATTERY", count: 3}
  save: unloaded
- do: dongle.sample_command
  with: {request: "RD BATTERY LOADED", count: 3}
  save: loaded
  expect:
    - {name: no_higher, measure: maximum, max: {from: unloaded.minimum}}
```

A saved bound that is not a number is an **error** naming it. For a
difference or a ratio, use `compute` (§3.6).

### 4.1 Units and `scale`

Write the limit in whatever unit reads naturally and use `scale` to get there:

```yaml
- name: skew
  measure: "1.spread"
  unit: s              # what the driver returns
  scale: 1.0e9         # multiply by this before checking
  display_unit: ns     # what the report shows
  max: 20.0            # so this is 20 ns
```

Both the scaled and the raw value are kept in the JSON record.

### 4.2 How the value reads: `format`

Some values are not decimal numbers to the person reading the report. An
identifier, an address, a register mask: 662316 and `0A1B2C` are the same value,
and only one of them can be compared with what is printed on the board.

```yaml
- name: sensor_id
  format: "{:06X}"       # how it is reported
  min: 1
  max: 16777214          # how it is checked
```

```
| sensor_id | 0A1B2C | >= 000001, <= FFFFFE | PASS |
```

`format` is presentation only. The limit is still checked against the number,
the bounds are rendered the same way so the two read together, and the number
stays in the JSON record as `raw_value` — a report a person reads and a record a
tool computes with want different things, and this is not a reason to give up
either. It applies after `scale`. A template that cannot be applied to the value
is an **error**, not a quiet fall back to the number: a broken specification
should not hide behind a result that looks right.

---

## 5. Addressing a value inside a result: `measure`

Driver methods return what suits them — a float, a dataclass, a dict keyed by
channel, or a tuple. `measure` is a dotted path applied left to right; each element
is tried as a mapping key, then a sequence index, then an attribute, then a
zero-argument method.

| `measure` | Resolves to | For a method returning |
|---|---|---|
| *(omitted)* | the whole result | a float, e.g. `measure_period` |
| `spread` | `result.spread` | a result object |
| `1.spread` | `result[1].spread` | `(waveforms, SpreadResult)` |
| `1.skews.3` | `result[1].skews[3]` | as above, then a channel-keyed dict |
| `1.peak_to_peak_jitter` | `result[1].peak_to_peak_jitter` | `(waveforms, PeriodResult)` |
| `length` | how many | a method returning a list, e.g. `dongle.scan` |

Dict keys are tried as text and then as an integer, because YAML gives `3` as a
string while a channel-keyed dict uses `int`.

A path that does not resolve is an **error**, not a failure, and the message names
the element that could not be resolved.

`length` is worth knowing for a step that returns a list: `measure: length` with
`min: 1` makes "the scan found the board" a limit that can fail. Addressing
element `0` instead would *error* on an empty list, and "nothing was found" is a
test result, not a broken bench. A mapping key or attribute of that name still
wins.

### 5.1 Useful paths for the oscilloscope

| Method | Returns | Useful paths |
|---|---|---|
| `measure_period`, `measure_frequency`, `measure_amplitude`, `measure_delay` | float | *(omit `measure`)* |
| `measure_channel_spread` | `(waveforms, SpreadResult)` | `1.spread`, `1.skews.<n>`, `1.earliest_channel`, `1.latest_channel`, `1.standard_deviation` |
| `measure_period_host` | `(waveforms, PeriodResult)` | `1.mean`, `1.minimum`, `1.maximum`, `1.standard_deviation`, `1.peak_to_peak_jitter`, `1.frequency`, `1.count` |
| `capture_single` | `{channel: Waveform}` | `<n>.peak_to_peak`, `<n>.mean`, `<n>.clipped_sample_count` |

### 5.2 Useful paths for the debug probe

| Method | Returns | Useful paths |
|---|---|---|
| `read_variable`, `read_word`, `read_u8`, `variable_address`, `evaluate` | a scalar | *(omit `measure`)* |
| `read_integer` | a scalar, `size` bytes in the `byteorder` given | *(omit `measure`)* — for a record whose width and byte order are its own, not the core's |
| `rtt_samples` | `SampleSet` | `count`, `minimum`, `maximum`, `mean`, `spread` (§3.8) |
| `measure_time_between` | `TimingResult` | `microseconds`, `milliseconds`, `cycles`, `spread`, `standard_deviation`, `minimum`, `maximum`, `count`, `is_trustworthy`, `halts_target`, `resolution_seconds` |
| `flash` | `FlashResult` | `bytes_written`, `verify.matched`, `seconds`, `sections` |
| `restore` | `RestoreResult` | `unchanged`, `verified`, `bytes_written`, `seconds`, `kept`; from a backup also `erased`, `backup`, `regions.<name>.matched`, `regions.<name>.sha256`, `pre_restore` |
| `backup` | `BackupResult` | `manifest` (what `restore` takes), `directory`, `checked`, `bytes_read`, `regions.length`, `files`, `seconds` |
| `verify` | `VerifyResult` | `matched`, `mismatched`, `sections` |
| `call_stack` | `[StackFrame]` | `0.function`, `0.line`, `0.file` — and the list itself for a depth limit |
| `wait_for_halt`, `halt` | `HaltInfo` | `reason`, `line`, `file`, `function`, `address`, `breakpoint_number` |
| `rtt_read_lines` | `[str]` | the list itself, or `length` |
| `rtt_lines_within` | how many lines arrived | *(omit `measure`)* — `min: 1` is "it is running" |
| `rtt_command`, `rtt_expect` | a regular-expression match | `1` for the first group, `0` for the whole match |
| `image_build` | `FirmwareBuild` | `version`, `built` — what the build system recorded about the image that was flashed |

On the `gdb` backend, a memory step (`read_word`, `read_u8`, `read_integer`,
`read_memory`, `write_word`, `write_memory` and the like) halts a running core
first, because GDB reads no memory while the core runs, and **leaves it
halted** (#239). A sensor then stops advertising. Follow the step with
`probe.run` or `probe.reset` when the target has to keep working.

Two of these are worth asserting on beside any timing limit:

```yaml
- do: probe.measure_time_between
  with: {start: sensor.c:40, end: sensor.c:75, method: CYCLE_COUNTER, repeat: 20}
  expect:
    - name: acquisition_time
      measure: milliseconds
      unit: ms
      max: 1.2
    - name: measurement_is_resolvable
      measure: is_trustworthy       # false if the method cannot resolve the interval
      equals: 1
    - name: firmware_kept_running
      measure: halts_target         # 0 requires a non-intrusive method
      equals: 0
```

A boolean is compared as `1` or `0`, since a limit is numeric throughout.

`probe.restore` puts a known image set back - a SoftDevice, bootloader,
application and settings, in the order given, or one combined image - while
keeping the nRF52's UICR, which holds the sensor ID. UICR is read before
anything is programmed and read again at the end; a difference is an error. It
belongs in a teardown, or as recovery after a failed update (#264):

```yaml
teardown:
  - do: probe.restore
    with:
      images: [images/s140.hex, images/bootloader.hex, images/app.hex, images/settings.hex]
    expect:
      - {name: uicr_unchanged, measure: unchanged, equals: 1}
      - {name: images_verified, measure: verified, equals: 1}
```

Each image path is found as any input file is (§6.2). The core is left running;
`run: false` leaves it halted.

`probe.backup` reads the target into a backup that `probe.restore` puts back
(#239): by default the nRF52840's whole flash and its UICR, each region read
twice with the core halted, written as an Intel HEX file, with a manifest of
their SHA-256 values (`jlink_backup.json`). `directory` is where the backup's
own directory is made, named by the UTC time, so a run never writes over an
earlier backup; like other outputs it is relative to where the run starts.
`regions` names others, as `[name, address, size]` or `name=address:size`.
`probe.restore` with `backup:` checks the files against the manifest before it
touches the part, backs up the part as it is now (`pre_restore` is that
backup's manifest; `backup_first: false` skips it), chip-erases the part,
programmes and verifies each file, UICR's first, and reads every region back
against its SHA-256. The erase is the default only for a backup of the whole
flash and UICR; from a backup of less, give `erase: true` or `erase: false`. The halt stops a SoftDevice's radio, so
close a BLE link first; both steps end with a reset that lets the core run.

The **restore check** is built from existing steps: save the replies that
identify the firmware before the backup, and compare each with its reply after
the restore. `specs/kepler_backup_restore.yaml` is the worked example, for a
Kepler sensor's `RD VERSION`, `RD SHA`, `RD ID` and `RD CONFIG`:

```yaml
- do: dongle.command
  with: {request: RD VERSION, timeout: 45.0}
  save: before_version                  # before the backup
# ... dongle.close_link, then:
- do: probe.backup
  with: {directory: results/kepler_backup}
  save: backup
  expect:
    - {name: backup_checked, measure: checked, equals: true}
# ... reflash, test ...
- do: probe.restore
  with: {backup: {from: backup.manifest}}
  expect:
    - {name: flash_as_backed_up, measure: regions.flash.matched, equals: true}
    - {name: uicr_as_backed_up, measure: regions.uicr.matched, equals: true}
# ... dongle.scan for the sensor, dongle.open_link, then:
- do: dongle.command
  with: {request: RD VERSION, timeout: 45.0}
  expect:
    - {name: version_as_before, measure: value, equals: {from: before_version.value}}
```

Before any of it, a specification that erases or reflashes a sensor should
check that the sensor on the probe is the one it names (#471). The example's
setup reads the probe's UICR ID and compares it with the sensor's `RD ID`:

```yaml
setup:
  - do: probe.read_integer
    with: {address: 0x10001081, size: 3, byteorder: big}
    save: probe_sensor_id
  # ... probe.reset {halt: true}, probe.run, dongle.scan, dongle.select,
  # dongle.open_link, then:
  - do: dongle.command
    with: {request: RD ID, timeout: 45.0}
    expect:
      - name: the_sensor_is_the_one_on_the_probe
        measure: value
        equals: {from: probe_sensor_id, format: "0x{:06X}"}
        ignore_case: true
```

A failed expectation in setup stops the run before any test. QS-01 and QS-01b
compare the UICR ID with a `sensor_id` parameter instead. On the simulated
bench run the example with `benches/simulated_kepler_bench.yaml`, whose probe
is on the simulated sensor 5C1712; on `simulated_bench.yaml` the probe holds
another ID and the guard stops the run.

A limit on a figure whose method cannot resolve it is not a test, so the runner
gives you the means to say so in the specification rather than in a comment.

### 5.3 Useful paths for the BLE dongle

| Method | Returns | Useful paths |
|---|---|---|
| `scan` | `[Sensor]` | `length`, `0.rssi`, `0.name`, `0.address` |
| `select`, `open_link` | `Sensor` | `address`, `name`, `rssi` |
| `measure_advertising_profile` | `AdvertisingProfile` | `mean_interval_s`, `minimum_interval_s`, `maximum_interval_s`, `spread_s`, `jitter_s`, `expected_jitter_s`, `rate_hz`, `count`, `missed_events`, `expected_events`, `duty_cycle`, `reception_ratio`, `is_complete`, `lost_reports` |
| `measure_response_time` | `ResponseTiming` | `milliseconds`, `seconds`, `minimum_s`, `maximum_s`, `spread_s`, `standard_deviation_s`, `count`, `is_trustworthy`, `quantisation_s` |
| `command` | `ResponseSample` | `text`, `dongle_us`, `host_s` |
| `poll_states` | `dict` | `sequence` (states in order, comma-joined), `states`, `times`, `count`, `polls`, `skipped`, `unmatched`, `failed` |
| `link_times` | `dict` | `opened_s`, `closed_s` (host-monotonic seconds, for `compute` against an S2-LP frame's `monotonic_s`, §3.9) |
| `send_package` | `DfuResult` | `result` (`Success`, `InvalidObject`, `ExtendedError`), `extended_error` (`HwVersionFailure`...), `stage`, `bytes_sent`, `seconds`, `succeeded` — BLE notes §2.5 |
| `write` | `int` | *(omit `measure`)* |

Three of these belong in a specification beside the limits, not in a comment:

```yaml
- do: dongle.measure_advertising_profile
  with: {duration: 5.0, expected_interval: 0.100}
  expect:
    - name: mean_interval
      measure: mean_interval_s
      unit: s
      scale: 1000.0
      display_unit: ms
      min: 99.0                 # a conforming sensor sits ABOVE nominal:
      max: 112.0                # advDelay adds 0-10 ms to every interval
    - name: missed_events
      measure: missed_events
      max: 0
    - name: capture_was_lossless
      measure: is_complete      # 0 means the host lost reports, so a missed
      equals: 1                 # beacon cannot be blamed on the sensor
```

A limit of "100 ms ± 1 ms" fails every conforming sensor, because the Bluetooth
specification *requires* a random 0-10 ms advertising delay. See
`docs/ble/BLE_Dongle_Notes.md` §4.1.

`poll_states` sends one command at an interval for a duration and keeps each
state its replies go through once, in order (#242). "RD PHASE goes DETECT,
then IGNORE, then DETECT" is

```yaml
- do: dongle.poll_states
  with: {request: "RD PHASE", interval: 1.0, duration: 120.0, pattern: 'PHASE = (\w+)'}
  expect:
    - {name: phases, measure: sequence, equals: "DETECT,IGNORE,DETECT"}
```

`pattern`'s first group is the state (the whole reply without one); a reply it
does not match is counted in `unmatched`. The polls are due every `interval` up
to and including `duration`; one whose time passed while a reply was slow is
skipped (`skipped`), and a command that fails is counted in `failed` with the
states seen kept.

### 5.4 Useful paths for the serial capture instrument

The serial capture instrument (driver `serial`, #247) records the lines a device
prints on its serial port - its console or a test UART - through a USB serial
adapter. It writes nothing to the port.

```yaml
# bench
uart:
  driver: serial
  resource: COM5                # the adapter's port
  options: {baudrate: 115200, char_format: 8N1}
```

It is driven with its command set, in the form of the Kepler sensor's BLE
console, through `command`, or with the methods the commands map onto:

| Command | Reply |
|---|---|
| `RD PORT`, `RD BAUD`, `RD FORMAT`, `RD WINDOW`, `RD PATTERN`, `RD LINES` | `ACK RD BAUD = 115200`; `RD PATTERN` is `OFF` with none |
| `RD COUNT`, `RD LINE <n>`, `RD MATCH`, `RD VALUE` | the last capture: `ACK RD VALUE = 3.30`, or `NACK RD VALUE NOT FOUND` |
| `WR BAUD <rate>` | `ACK WR BAUD 9600 Baud` (50 to 4 000 000) |
| `WR FORMAT <bits><parity><stop>` | `ACK WR FORMAT 7E1` |
| `WR WINDOW <ms>` | `ACK WR WINDOW 10000 ms` (1 to 3 600 000) |
| `WR PATTERN <regex>`, `WR PATTERN OFF` | `ACK WR PATTERN ^SELF TEST (PASS\|FAIL)` |
| `WR LINES ON`, `WR LINES OFF` | `ACK WR LINES ON` |
| `ROUTINE START CAPTURE` | `ACK ROUTINE START CAPTURE = Running` |
| `ROUTINE ABORT CAPTURE`, `ROUTINE ABORT ALL` | `ACK ROUTINE ABORT CAPTURE = Aborted` |
| `ROUTINE RESULTS CAPTURE` | `ACK ROUTINE RESULTS CAPTURE = Complete, 4 lines, Matched`, then `, 12 unshown` if live lines were dropped |

A refusal is `NACK <command> INVALID VALUE`, `OUT OF RANGE`, `BUSY` (a capture
is running) or `NOT FOUND`, and a command the set does not have is
`NACK Invalid Command`. The command words are not case sensitive, and the
reply echoes the command as it was sent.

A capture discards what the device printed before it, then records every line
until the window ends or a line matches the pattern, whichever comes first.
The pattern is searched for in each line, and its first group in the matching
line is the value. A capture that hears nothing completes with no lines, so
silence fails a limit rather than erroring. A line ends at CR, LF or CRLF;
a byte that is not ASCII is kept as `\xNN`. If the port fails - an adapter
unplugged - the capture ends `Aborted` and `error` says why.

| Method | Returns | Useful paths |
|---|---|---|
| `command` | `Reply` | `text`, `ok` (1 for `ACK`), `value` (after ` = `) |
| `capture` | `CaptureResult` | `status`, `count`, `matched`, `match`, `match_number`, `value`, `elapsed`, `error`, `unshown`, `lines.0.text`, `text` |
| `start_capture`, `wait_capture`, `abort_capture`, `results` | `CaptureResult` | as `capture` |
| `line` | `str` | *(omit `measure`)* |

`capture` takes `window_ms`, `pattern` and `timeout` (seconds beyond the
window), and returns when the capture ends:

```yaml
- do: uart.capture
  with: {window_ms: 10000, pattern: '^VBAT = ([0-9.]+) V'}
  expect:
    - {name: vbat_line_seen, measure: matched, equals: 1}
    - {name: vbat_v, measure: value, unit: V, min: 3.0, max: 3.6}
```

To power the device on after the capture has started - its boot output is
what is being checked - start it, switch the supply on, then wait:

```yaml
- do: uart.command
  with: {request: "ROUTINE START CAPTURE"}
- do: psu.output_on
  with: {channel: 2}
- do: uart.wait_capture
  expect:
    - {name: self_test, measure: match, matches: '.*PASS', reason: "the self test passed"}
```

Every captured line goes to the event log as a `line` record under the
instrument's name (`SERIAL` by default). `WR LINES ON` adds a live copy of
each line, `LINE <n> = <text>`, at INFO; it is off until switched on, and only
`WR LINES` switches it. `benchtools serial -r COM5 "WR LINES ON" "ROUTINE START
CAPTURE"` shows the same at the command line.

On the simulated bench (`uart` in `benches/simulated_bench.yaml`) the device
prints a short boot script when a capture starts; `simulated_lines` and
`simulated_interval` in the bench's `options` change it.
`specs/serial_capture.yaml` is a worked example.

### 5.5 Useful paths for the PICO2 Test Board

The PICO2 Test Board (driver `pico2-test-board`, alias `pico2` on the shipped
benches; the Pico 2 SHT30 Temperature Sensor, driver `pico-sht30`, before #330)
is a Pico 2 with a temperature sensor, three LEDs and a frequency generator.
Every public method of its driver is a step; the
[PICO2 Test Board User Manual §8](pico2_test_board/PICO2_Test_Board_User_Manual.md#8-test-sequences)
lists them, and `specs/pico2_test_board.yaml` is a worked example.

| Step | `measure` | Value |
|---|---|---|
| `pico2.temperature` | *(omitted)* | degrees Celsius |
| `pico2.read` | `temperature`, `text` | the reading, and the firmware's text |
| `pico2.set_led` (`colour`, `lit`), `pico2.led` (`colour`) | *(omitted)* | the state read back: `1` lit, `0` out |
| `pico2.name`, `pico2.version`, `pico2.sha` | *(omitted)* | text |
| `pico2.freq_status` (`channel`) | `status`, `wave`, `frequency` | `Not Started`, `Running`, `Aborted` or `Complete`; the waveform; hertz |
| `pico2.rd` (`option`, `channel`) | *(omitted)* | the value as text, e.g. `1000.00` |

The LED argument is `lit`, not `on`: YAML reads a bare `on` key as `true`.

### 5.6 Useful paths for the PPK2

The Nordic Power Profiler Kit II (driver `ppk2`, alias `ppk` on the shipped
benches, event name `PPK`) measures the current a device draws. Every public
method of its driver is a step; `specs/ppk2.yaml` is a worked example. The
bench option `voltage_limit` caps the voltage a step may set: a step asking
for more is an error, and nothing is sent. The run holds the kit's port from
start to end, so a device switched on by `ppk.power_on` stays powered for
every later step. The power lasts only while the port is open: it is cut when
the run closes the port, and `benchtools ppk2 power on` on the command line
cuts it when that command exits (#480). Put `ppk.power_off` in the
specification's `teardown`, so the device is switched off however the run
ended, rather than left to the port closing.

| Step | `measure` | Value |
|---|---|---|
| `ppk.set_mode` (`mode`: `source` or `ammeter`) | *(omitted)* | the mode; the DUT power is switched off first |
| `ppk.set_voltage` (`volts`) | *(omitted)* | volts set |
| `ppk.power_on`, `ppk.power_off`, `ppk.power` (`on`) | *(omitted)* | `1` on, `0` off |
| `ppk.measure` (`duration`; `threshold` with `release`, or `line`) | `average`, `peak`, `minimum` | amps |
| | `charge` | coulombs |
| | `samples`, `lost`, `duration` | how many; at least how many the kit's counter says never arrived (it is six bits, so a gap of 64 reads as none); seconds |
| | `pulses.count`, `pulses.incomplete` | whole pulses; pulses cut by the start or end |
| | `pulses.mean_width`, `pulses.min_width`, `pulses.max_width`, `pulses.mean_interval` | seconds |
| | `pulses.mean_charge`, `pulses.total_charge` | coulombs |
| `ppk.average_current` (`duration`) | *(omitted)* | amps |
| `ppk.info` | `mode`, `volts`, `voltage_limit` | the kit's settings |

Give `scale` to read amps as microamps or seconds as milliseconds (§4.1).
A pulse runs from the current rising to `threshold` until it falls below
`release` (the threshold when not given), or while logic input `line` (0 to 7)
is high.

### 5.7 Useful paths for the shaker

The shaker (driver `shaker`, event name `SHAKER`) is an exciter on one PICO2
Test Board generator channel (#246). It holds one sensor, so it has two modes:
`calibration`, with a reference accelerometer on it, which measures and saves a
calibration; and `use`, with the device under test on it and no reference,
which sets a velocity from the calibration, open loop, at any frequency
within the bench's limits, with its expected deviation. A project's
specification runs in the use mode. Every public method of its driver is a
step; `specs/shaker.yaml` is a worked example of the calibration mode. Its bench
options:

| Option | Meaning | Default |
|---|---|---|
| `mode` | `calibration` or `use` | `calibration` with a `reference` or on `sim://`, else `use` |
| `channel` | the generator channel driving the exciter | 2 |
| `amp_max_pct` | the highest amplitude any step may set, % of the generator's full scale | 50 |
| `freq_range_hz` | `[low, high]`, within 10 Hz to 12 kHz | `[10, 200]` |
| `on_limit_s` | each start is a run of `ceil(f × on_limit_s)` cycles, so a lost host leaves it shaking that long at most | 600 |
| `settle_s` | wait after a change before measuring | 2 |
| `tolerance_pct`, `max_iterations` | the calibration aid's loop: its tolerance and its most measurements | 5, 8 |
| `measure` | `tone` (the fundamental) or `band` (2 Hz to half the rate) | `tone` |
| `calibration` | the calibration file the use mode sets from, and `calibrate` saves to; relative to the bench file; need not exist yet | none |
| `calibration_max_age_days` | a calibration older than this is not valid; 0 for no limit | 90 |
| `repeats` | passes `calibrate` makes over its grid | 2 |
| `shaker_id` | the exciter's identity: required to calibrate and in the use mode; a calibration made on another, or naming none, is not valid | none |
| `mounted_mass_g` | the mass on the exciter: the reference's when calibrating, the device's in use | not known |
| `mounting` | how the reference is held on the exciter, recorded in the calibration | none |
| `mass_tolerance_pct` | a setting warns when the mounted mass differs from the calibration's by more | 20 |
| `reference_uncertainty_pct` | the reference's own uncertainty, added to the calibration's | not known, not included |
| `max_uncertainty_pct` | a warning threshold: a setting whose expected deviation is above this warns; nothing is refused | 10 |
| `mains_hz` | a warning threshold: a frequency within 2 Hz of a multiple of this warns, in use and calibrating; nothing is refused; 0 for none | 50 |
| `reference` | calibration mode: `{plugin: <name>, ...}`, the plugin providing the reference and its own options | the simulated reference on `sim://` |
| `check` | use mode, optional: the device's own accelerometer, by the same keys, read for comparison only | the simulated accelerometer on `sim://` |

A setting outside the limits is an error, and nothing is sent. The channel is
stopped when the shaker opens and closes and on any error; put `shaker.off` in
the specification's `teardown` as well. The specification needs a `warning`.

| Step | `measure` | Value |
|---|---|---|
| `shaker.on` (`frequency`, `amplitude`), `shaker.off`, `shaker.set_frequency`, `shaker.set_amplitude` | *(omitted)* | none |
| `shaker.state` | `on`, `frequency_hz`, `amplitude_pct` | the state |
| `shaker.measure` (`frequency`) | `velocity_rms_mm_s`, `band_velocity_rms_mm_s` | mm/s RMS, the tone and the band |
| | `acceleration_peak_g`, `acceleration_rms_g`, `tone_frequency_hz` | g; Hz |
| `shaker.calibration_status` | `valid`, `problems`, `warnings`, `file`, `sha256`, `created`, `age_days`, `calibrated_against`, `traceable`, `mounting`, `frequencies_hz`, `fits` | whether the use mode may set from the calibration, and why not; each fit's `max_velocity_mm_s`, `within_max_uncertainty` and `warning` |
| `shaker.expect` (`frequency`; `velocity`) | `amplitude_pct`, `uncertainty_pct`, `coverage_factor`, `basis`, `from_frequencies_hz` | nothing is sent: the setting and its expected deviation (about 95 %), and whether the frequency is `calibrated`, `interpolated` or `extrapolated`; without a velocity `amplitude_pct` is empty |
| | `table`, `max_velocity_mm_s`, `tone_frequency_deviation`, `calibration`, `calibrated_against`, `traceable`, `notes`, `warnings` | the velocity at each setting up to `amp_max_pct`, each beyond those measured with its extrapolation term; the tone frequency's deviation where measured; the calibration used; the note that U is within one mounting and excludes reproducibility between calibrations |
| `shaker.set_velocity` (`frequency`, `velocity`; `verify`) | `amplitude_pct`, `uncertainty_pct`, `basis` | the setting from the calibration, open loop, as `shaker.expect` gives it, and its expected deviation (about 95 %, Student's t), %; the shaker is left on |
| | `calibrated_against`, `traceable` | the reference the calibration was made against; `false` unless it is traceable to a national standard |
| | `calibration.file`, `calibration.sha256`, `calibration.created`, `warnings` | the calibration used; a mounted mass unlike the calibration's, a board serial that could not be matched, a deviation above `max_uncertainty_pct`, mains, an extrapolation (each also logged at WARNING) |
| | `checked`, `measured_mm_s`, `error_pct`, `within_uncertainty` | with `verify`: what the check (or, calibrating, the reference) read |
| `shaker.regulate` (`frequency`, `velocity`; `tolerance_pct`, `max_iterations`, `measure`) | `reached` | calibration mode only: `true` when within the tolerance; the shaker is then left on |
| | `velocity_mm_s`, `error_pct`, `amplitude_pct`, `iterations`, `started_from`, `reason` | the last measurement and why the loop stopped |
| `shaker.hold` (`duration`; `velocity`, `tolerance_pct`) | `held`, `worst_error_pct`, `minimum_mm_s`, `maximum_mm_s`, `mean_mm_s`, `count` | calibration mode only: every measurement of the reference within the tolerance; the spread |
| `shaker.calibrate` (`frequencies`, `amplitudes`, `path`, `repeats`) | `points`, `fits` | calibration mode only: the calibration, its fit and uncertainty at each frequency; saved to `path` or the bench's `calibration` |

Between calibrated frequencies the response is interpolated log-log, and the
expected deviation widened by the error the calibration shows when each of
its frequencies is predicted from its neighbours; outside them, and beyond
the measured velocities, it is extrapolated with a warning. A velocity that
`amp_max_pct` cannot reach, a frequency outside `freq_range_hz`, or no valid
calibration is an error and nothing is sent. The calibration holds for a
device of the reference's mass and mounting, on the same exciter, channel and
board: see `docs/shaker/Shaker_Notes.md` §4.

The reference on a real bench comes from a device plugin, so the bench loads
it (`plugins:`) or the run names it (`--plugin`). The Kepler plugin's reference
holds the dongle, so a specification using it cannot also use the bench's
`dongle` alias. The bench PC's shaker is therefore in bench files of its own:
`benches/bench_pc_shaker_calibrate.yaml` (calibration mode, 5C314E as the
reference) and `benches/bench_pc_shaker.yaml` (use mode), both on
`benches/calibration/bench_pc_shaker.json`.

---

## 6. Running

```bash
# Against simulators: no hardware, no bench file
benchtools run specs/clock_skew.yaml --simulate

# Against a rig
benchtools run specs/clock_skew.yaml --bench benches/lab1.yaml

# Several suites, with all three report formats
benchtools run specs/*.yaml --bench benches/lab1.yaml \
    --json results.json --markdown report.md --junit results.xml
```

| Option | Effect |
|---|---|
| `--bench PATH` | Bench configuration |
| `--simulate` | Replace every instrument with its simulator |
| `--json`, `--markdown`, `--junit` | Write reports (paths are suffixed per suite when several are given) |
| `--test NAME` | Run only the test case with this exact name; repeat for several. The rest are reported as skipped, "not selected"; setup and teardown still run. An unknown name is a usage error |
| `--control PORT` | Serve a control channel on 127.0.0.1:PORT (0 picks a free port) to pause, resume, abort or restart the run between steps; see §6.5 |
| `--stop-on-error` | Abandon the remaining tests after the first error |
| `-v`, `-vv` | Log each step, then full debug including SCPI traffic |

### 6.1 Exit status

| Status | Meaning |
|---|---|
| 0 | Everything passed |
| 1 | A test failed, or a step could not be executed |
| 2 | Usage or specification error |

So the command is usable directly as a CI step.

### 6.2 Relative paths, and where the runner is started

The runner is normally started in the repository of the firmware under test, not
in this one, so a specification or bench file cannot rely on the working
directory to find what it names (#116):

```bash
cd ~/firmware-under-test
benchtools run ~/EmbeddedTestBench/specs/radio_link.yaml --simulate     # finds configs/ in EmbeddedTestBench
benchtools run ~/EmbeddedTestBench/specs/sensor_bringup.yaml \
    --bench ~/EmbeddedTestBench/benches/lab1.yaml                       # finds ./build here
```

**Input files** - a file a driver reads - given as a relative path are looked for
in this order, and the first that exists is used:

1. the directory of the file that names it: the specification for a step
   argument, the bench file for a bench option;
2. the working directory;
3. the EmbeddedTestBench checkout (where `configs/`, `specs/` and `benches/simulated/`
   live).

An absolute path is used as given. A step argument found nowhere is an **error**
that lists every location searched. A bench option found nowhere is passed to the
driver unchanged, with the locations logged as a warning, because a simulator may
never read it; the driver that does read it reports what is missing.

Which arguments are input files is declared by each driver, not guessed:

| Driver | Input-file arguments |
|---|---|
| `s2lp` | `source` of `load_configuration`, `apply_configuration`, `verify_configuration` |
| `ble-dongle` | bench option `firmware`; `firmware` of `expect_firmware`, `check_firmware`, `update_firmware`, `ensure_firmware`; `source` of `run_script` |
| `jlink`, `jlink-rtt` | bench options `elf`, `firmware`; `elf` of `load_symbols`; `path` of `flash`, `image_build`, `verify` |
| `gpd3303d`, `tti1604`, `tek3014b`, `pico2-test-board`, `picoscope3000`, `ppk2` | none |

**Output files** - logs, reports, screenshots, `--json`/`--markdown`/`--junit` -
are written relative to the working directory, as before. A run started in the
firmware repository leaves its logs there.

A file beside the specification wins over one of the same name in the working
directory. To use a different register file from a shipped specification, copy
the specification, or give an absolute path.


### 6.3 Event-log names: which instrument said what

`--event-log PATH` writes every line each instrument sends and receives, and
each step the runner takes, as one JSON object per line. Each record's `source`
is the short name of the instrument it came from, so a supply's lines and a
thermometer's never look alike (#126):

```json
{"t": 1790600000.12, "source": "TEMP", "level": "DEBUG", "logger": "benchtools.instruments.pico2_test_board.thermometer", "text": ">> temp"}
```

The name is allocated in the setup:

| Where | How | Wins |
|---|---|---|
| Specification | `instruments:` entry as a mapping: `pico2: {driver: pico2-test-board, event: TEMP}` | Always |
| Bench | `event: TEMP` on the instrument | When the specification gives none |
| Driver default | `PSU`, `BLE`, `JLINK`, `RF`, `SCOPE`, `DMM`, `TEMP` (PICO2 Test Board), `SERIAL` (serial capture), `PSCOPE` (PicoScope), `PPK` (PPK2), `SHAKER` (shaker) | When neither does |

The runner's own records are `TEST`; anything not from an instrument is `BENCH`.

- A name is 1 to 8 characters: an upper-case letter, then `A`-`Z`, `0`-`9` or
  `_` (`TEMP`, `PSU2`, `RTT`).
- Two instruments a run uses may not share a name, **defaults included**: a
  specification using `probe` (jlink) and `rtt` (jlink-rtt) must name one of
  them. The shipped benches name `rtt` `RTT`. The run is refused before
  anything connects, naming the clash.
- Every line an instrument causes carries its name, including its transport's,
  from the moment it starts connecting.
- The report's Instruments table and the JSON record show each instrument's
  name, so a line in the log can be traced to the instrument that made it.
- Logs written before #126 use lower-case names (`psu`, `rf`); the Embedded Test Bench
  monitor reads both.

### 6.4 The runner's structured records

The runner's `TEST` records also carry a `kind` and a `data` object, so a
program can follow a run without parsing text (#135):

| `kind` | `data` |
|---|---|
| `run_start` | The whole plan: suite, bench, simulated, selection, parameters, setup and teardown steps, and every test case with its steps and whether it is selected |
| `case_start` | `case` (index), `name`, `requirement` |
| `step_start` | `phase` (`setup`, `test`, `teardown`), `case`, `step` (indices), `action`, `arguments` as written, `save` |
| `step_end` | As `step_start`, with the resolved `arguments`, `result`, `status`, `error`, `measurements` and `duration_s` |
| `case_end` | `case`, `name`, `status`, `error`, `skip_reason`, `duration_s`. A test case not selected has a `case_end` and no `case_start` |
| `run_end` | `status`, `setup_error`, `duration_s`, `totals` |

```json
{"t": 1790600001.5, "source": "TEST", "level": "DEBUG", "logger": "benchtools.runner.runner", "text": "step temp.read: PASS", "kind": "step_end", "data": {"phase": "test", "case": 0, "step": 2, "action": "temp.read", "result": 22.41, "status": "PASS", "...": "..."}}
```

`data` is always standard JSON: a value that is not finite is written as text,
bytes as hex, and a sequence longer than 256 items is cut short with a note.
Step records are at DEBUG level, which the event log always records.

### 6.5 Controlling a run: pause, resume, abort, restart

`--control PORT` lets another program - the test run viewer (#130) - steer a
run while it goes (#136). The channel listens on **127.0.0.1 only**: a run
drives the bench's supply, so it is never reachable from another machine. The
port in use is printed (`control channel on 127.0.0.1:PORT`) and written to the
event log as `control_listening`.

One JSON request per line, one JSON reply per line:

| Request | Effect |
|---|---|
| `{"cmd": "status"}` | `state` (`running`, `paused`, `idle`), `suite`, `phase`, `case`, `step` |
| `{"cmd": "pause"}` | Hold the run before its next step |
| `{"cmd": "resume"}` | Carry on |
| `{"cmd": "abort"}` | Stop after the current step. Teardown still runs. The interrupted test case is an error, "aborted by operator"; the rest are skipped with that rationale |
| `{"cmd": "restart_test"}` | Run the current test case again from its first step |
| `{"cmd": "restart_from", "case": 1, "step": 2}` | Carry on from that test case and step (both counted from 0), in order |

- Requests take effect **between steps**. A step in progress is never interrupted.
- **Teardown cannot be interrupted**, and a restart is refused during setup.
- A restart keeps the values saved so far, and does not reset any instrument.
  It is refused if a step from the target on uses a value that no step has
  saved; restart from the step that saves it. Test cases jumped over going
  forward are skipped, "skipped by operator".
- A refused request replies `{"ok": false, "error": "..."}` with the reason.
- Every request, and every action the runner takes on one, is in the event log
  (`control`, `control_applied`), so the evidence shows the intervention.

---

### 6.6 Device plugins: the device's own decoders and files

The bench carries no product code (#238). What belongs to one device - how its
radio frames decode, the S2-LP register file that receives them, its viewer
panel - comes from a **plugin**: a folder holding a Python package, usually a
checkout of the product's repository. Kepler's is `plugins/kepler` until it
moves to innovateuk-sensor.

A specification names the plugins its steps need, and a bench file can name
more, each as a folder relative to the file:

```yaml
plugins:
  - ../plugins/kepler
```

`benchtools run --plugin PATH` adds one from the command line, and so do
`benchtools s2lp --plugin` and `benchtools view --plugin`. All of them are
loaded before the run starts; one that cannot be loaded stops the run before
anything is energised.

A step names a plugin's decoder, and a plugin's file by `plugin:<name>/<file>`:

```yaml
setup:
  - do: s2lp.apply_configuration
    with: {source: plugin:kepler/s2lp_kepler_433_rx.regs, reset: defaults}
tests:
  - name: VERSION frame
    steps:
      - do: s2lp.dut_frame
        with: {decoder: kepler, frame_type: VERSION, source: "5C1712"}
```

`decoder` can be left out when exactly one plugin decoder is loaded.
`s2lp.dut_samples` takes a field from N transmissions the same way, and
`s2lp.check_preamble` takes `decoder` too. `s2lp.kepler_samples` and
`s2lp.kepler_frame` still work, for one release, as the same actions with
`decoder: kepler`. A specification written before #238 that names no plugin
still runs for that release: the deprecated names, and Kepler's old register
file path `configs/s2lp_kepler_433_rx.regs`, load the Kepler plugin from the
EmbeddedTestBench checkout with a warning saying what to write instead.

`plugins/kepler` is in the checkout, not in the installed package: run from a
clone of EmbeddedTestBench (as the Kepler repository does, from a release tag),
or name a plugin folder of your own.

Every report names each plugin loaded, its folder and the git commit it was at
(marked if the folder had uncommitted changes), so a result can be traced to the
product code that read it. A plugin is code: the runner and the viewer load only
the folders a specification, a bench file or the command line names. The viewer
does not load the plugins a log it follows names; it lists them as missing, and
`benchtools view --plugin PATH` shows that run's frames decoded.

## 7. Failure versus error — read this before interpreting a report

| Outcome | Meaning | What to do |
|---|---|---|
| **PASS** | Every measurement met its limit | — |
| **FAIL** | A measurement was outside its limit | The bench worked; the thing under test did not meet its requirement |
| **ERROR** | A step could not be executed | The test told you nothing. Fix the rig or the specification, then re-run |
| **SKIP** | Marked unrun | — |

The distinction is carried through the JSON record, the markdown report and JUnit
XML (`<failure>` versus `<error>`). Conflating them turns a broken rig into a pile
of apparent product defects and hides the real ones.

A requirement's outcome is the **worst** of its tests, so a requirement covered by
one passing and one skipped test is reported as SKIP: it is not fully verified.

---

## 8. Simulated runs are always disclosed

A run is recorded as simulated when `--simulate` is used **or** when no instrument
on the bench is real hardware, and every report says so:

> Run against simulated instruments. These results verify the specification and
> the tooling, **not** any physical hardware.

One real instrument makes it a hardware run. Do not present a simulated report as
a measurement result.

### 8.1 Which instruments made the measurements

Every run records what the bench actually was — driver, model, serial number,
resource, and the firmware build where the instrument reports one — for the
instruments the run *used*. It is recorded after the run rather than before, so
an instrument the suite refreshed in setup is recorded as the one that produced
the numbers, and an instrument that would not identify is recorded with its
error rather than dropped.

The markdown report carries it beside the verdict:

| Alias | Driver | Model | Firmware | Resource |
|---|---|---|---|---|
| dongle | NordicDongle | PCA10059 | 1.1.0 (built 2026-09-13T12:00:00Z) | /dev/ttyACM0 |

and the JSON record carries the same under `instruments`. A measurement without
the instrument that made it is not evidence; for anything programmable, the
firmware build decides whether the number means what it appears to mean.

### 8.2 Which benchtools made the run

Every run records the `benchtools` that ran it (#239), as it records the
plugins (§6.6): the code that drove the instruments and judged the limits is
part of the evidence too. The version number changes only at a release, so a
development checkout reports the last release's number; the git commit the
package is at, and whether it had uncommitted changes, are recorded beside it,
found as a plugin's are. Both describe the `benchtools` package folder, not the
whole checkout: a change to a test, a document or a specification does not mark
the run as made with uncommitted changes. An installed package that is not a git checkout is
recorded by its version alone. The `requires` the specification and the bench
file stated are recorded too.

| Where | What |
|---|---|
| JSON record | `benchtools` (the version), `benchtools_ref` (the commit, or `null`), `benchtools_dirty`, and `requires` (`specification` and `bench`, those stated) |
| `run_start` in the event log | the same four keys |
| Markdown report | a `benchtools` row, such as `0.04.0000 at 3d15c86a1b2c`, `..., with uncommitted changes to benchtools` or `0.04.0000 (not a git checkout)`, and a `Requires benchtools` row when a file stated one |
| JUnit XML | a `benchtools` property with the same text, and a `requires benchtools, specification` or `..., bench` property for each stated |
| Viewer's HTML report | `benchtools` and `Requires benchtools` rows in the Run table, read from the run's `run_start`. The line under the report's title names the `benchtools` that made the report, which can differ. A log written before these were recorded shows `not recorded` and `none stated` |

A reader of an older JSON record, which has none of these keys, is unaffected.

---

## 9. Developing a specification

1. Write it against `--simulate` first. Every driver ships a simulator, so the
   structure, paths and limits can be debugged with no hardware.
2. Run with `-vv` to see each step and the SCPI it produces.
3. A wrong method name lists the available methods; a wrong `measure` path names
   the element that failed to resolve.
4. Only then point it at a bench.

A specification that runs green against simulators is not evidence about hardware,
but it is evidence that the specification itself is sound — which is the part worth
debugging without a rig attached.

---

## 10. Adding an instrument to the runner

A new driver becomes available to specifications by registering it:

```python
from benchtools.runner import register_driver
from my_package import PowerSupply

register_driver("psu-1234", PowerSupply)
```

A bench configuration can then name `driver: psu-1234`. The driver must subclass
`benchtools.core.instrument.Instrument` — `ScpiInstrument` for anything speaking
SCPI, `Instrument` directly for anything that does not, as the J-Link driver does.
If it sets `SIMULATOR_CLASS`, it works against `sim://` immediately, and so does
every specification that uses it.

What the runner requires of a driver is only this: a `connect` classmethod, the
context-manager lifecycle, `identify`, and public methods that return plain values
or objects a dotted `measure` path can walk. Anything meeting that is a bench
instrument, whatever it speaks on the wire.

An argument that names a file the driver reads must be declared, so the runner
finds it from wherever it is started ([§6.2](#62-relative-paths-and-where-the-runner-is-started)):

```python
from benchtools.core.paths import input_paths

class PowerSupply(Instrument):
    @classmethod
    @input_paths("profile")          # beneath @classmethod / @staticmethod
    def connect(cls, resource, profile=None, **options): ...

    @input_paths("source")
    def load_sequence(self, source): ...
```

Do not declare an output path: it is written relative to the working directory.
