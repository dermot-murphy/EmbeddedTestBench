# Nordic BLE Bench Dongle — Integration Notes

| Field | Value |
|---|---|
| Document ID | BENCHTOOLS-BLE-001 |
| Version | 1.3 |
| Date | 2026-12-04 |
| Element | `BLE-` — `benchtools.instruments.nordic_dongle` + `firmware/nordic_dongle` |
| Firmware target | nRF52840 USB dongle (PCA10059), S140 7.2.0, nRF5 SDK 17.1.0, SEGGER Embedded Studio |
| Status | Host driver verified against a simulated dongle. Firmware has 197 unit tests (§5.1), and builds, links and packages against nRF5 SDK 17.1.0 in CI (§5.4). It has been flashed and run on the bench dongle since 2026-10-04 (ETB-SYS5-002 §6.1; CON-07 of ETB-SWE1-001). Open on silicon: BLE-OPEN-02 and BLE-OPEN-03 (§5.3) |

The engineering note for the BLE dongle: why it needs firmware of its own, what
the protocol is, how to build and flash it, how to read the numbers it produces,
and what remains unproven.

---

## 1. Why custom firmware, and not `ble_connectivity`

Nordic ships a serialisation firmware (`ble_connectivity`) with a Python host
library (`pc-ble-driver-py`) that puts the whole BLE API on the host. It was
rejected, and the reason is the entire point of this element.

With that arrangement the BLE stack runs on the **host** side of a USB link. A
timestamp for an advertising report is taken when the host's Python gets around
to it: after USB polling (up to 1 ms), after the OS scheduler, after the
serialisation layer. That is a millisecond of noise with millisecond jitter, on
a quantity — the advertising interval — whose minimum legal value is 20 ms. The
measurement would be mostly instrument.

Custom firmware puts the timestamp in the radio event handler, on a 1 MHz timer,
a few microseconds after the packet arrived. The host then receives a figure it
cannot have distorted. Everything else about this element follows from that one
decision:

| Consequence | Why |
|---|---|
| A line protocol, not a serialised API | The host needs events with timestamps, not remote procedure calls |
| Filtering in the firmware | Forwarding a busy room over USB causes the drops that would be misread as a sensor missing beacons |
| Counters at both ends | So a lossy link is distinguishable from a quiet sensor |
| Queued output, never blocking the radio handler | Blocking would delay the next radio event, distorting the measurement being reported |

The cost is that this repository now contains embedded C. That cost is managed by
treating firmware and driver as one element with one interface artefact (AD-16):
`include/protocol.h` is the contract, and a test parses it.

## 2. The protocol

USB CDC ACM, 8N1, line-oriented, LF terminated. The rate is irrelevant (it is a
USB device) but is set anyway for the sake of converters that care.

```
host -> dongle    one command per line
dongle -> host    "ok ..." | "err <code> <text>" | "+<event> ..."
```

Every event carries `t=`, microseconds on the dongle's clock.

### 2.1 Commands

| Command | Meaning |
|---|---|
| `ver` | identity, **firmware version and build date**, protocol version, uptime, lines dropped |
| `scan start <ms> [name=] [addr=] [active=] [rssi=]` | scan, with firmware-side filtering |
| `scan stop` | stop scanning |
| `list` | one `+sensor` event per device found, then `ok sensors=<n>` |
| `select <index\|addr[/type]>` | choose the sensor for later commands |
| `selected` | report the selection |
| `connect [<addr[/type]>] [timeout=<ms>]` | connect to the selection, or to an address, listening for it for up to `timeout` ms (1000-60000, default 15000; protocol 1.2). Protocol 1.1 listens for a fixed 5 s at half duty, which misses sensors advertising every 9 s. While a connection is still being made, `connect` answers `err 7` (protocol 1.5) |
| `disconnect` | disconnect, or stop a connection still being made, reported as `+disc reason=cancelled` (protocol 1.5; before it, `err 6` and the connection went on being made) |
| `uart <hex>` | write to the sensor's UART service, no reply awaited |
| `cmd <hex> [timeout=<ms>]` | write, await the reply for up to `timeout` ms (100-60000, default 2000; protocol 1.3), report both timestamps and the round trip |
| `adv start [<addr>]` / `adv stop` / `adv stats` | advertising profile capture and its counters |
| `time` | the dongle's timestamp now, and its rate |
| `reset` | reset the dongle |
| `dfu` | answer, then restart into the bootloader so the host can refresh the firmware |
| `dfucp <hex> [timeout=<ms>]` | write a target's DFU Control Point, and answer with the response it notifies (`ok len= data=`); `err 8` when none came (protocol 1.7) |
| `dfupkt <hex>` | write a target's DFU Packet characteristic, split into pieces of the link's ATT MTU less 3, and answer `ok len= piece= pieces= att_mtu=`: the piece size used, the pieces written and the ATT MTU that write used (from protocol 1.8, #274); `err 7` when the GATT queue stayed full (protocol 1.7) |

### 2.2 Events

| Event | Fields |
|---|---|
| `+adv` | `t addr type rssi pdu ch name data` — one advertising report |
| `+sensor` | `t idx addr type rssi seen mfr sr name` — one entry of the scan result. From protocol 1.6: `mfr` is the company ID of a manufacturer-specific record in either payload (`0x0F55` for Sensoteq), empty if none; `sr` is the latest scan response in hex, only after an active scan; the name is kept up to 31 bytes (#241). An advertised name should hold no space: lines are split on spaces. The name is last here, so the host takes the rest of the line as the name. In `+adv` and the `select` and `selected` replies the name comes before the line's last field (`data=`, `known=`, `connected=`), so the host takes everything between `name=` and that field as the name, a word holding `=` included (#430); the `connect` reply carries no name. Only the line end comes off a line, so a trailing space is part of the name. The host warns (`ble_name_with_space`) for each sensor whose name holds a space (#415), and (`ble_repeated_field`) for any line that carries a key twice (#430). This is from the firmware sources and the simulator; no spaced name has been seen from a real dongle |
| `+rx` | `t len data` — bytes notified by the sensor |
| `+conn` | `t addr state interval_us` — `state=linked` then `state=ready` |
| `+disc` | `t reason` — HCI reason code; `timeout` when the connect window closed; `cancelled` when `disconnect` stopped a connection being made (1.5) |
| `+scan` | `t state` — `started` or `stopped` |
| `+drop` | `t count` — lines the dongle could not send since the last `+drop`. From firmware 1.9.0 (#396); earlier firmware counted them only in `ver` and `adv stats` |
| `+dfu` | `t state error att_mtu` — the link's DFU service: `ready`, `incomplete`, `failed`, or `error` for a queued write that failed (1.7); `att_mtu` is the link's effective ATT MTU, 0 with no link (1.8, #274) |

`+drop` is the important one. It is how the host knows its stream was lossy
rather than the sensor quiet, and it is why `AdvertisingProfile.is_complete`
exists. The main loop sends it once the queue has room again, so it arrives
after the burst that overflowed the queue, not in its place. The counts add up
to the `dropped=` total of `ver` and `adv stats`; the driver takes the larger
of the two, so it also reads a dongle older than 1.9.0 correctly.

### 2.3 Errors

| Code | Meaning | Code | Meaning |
|---|---|---|---|
| 1 | unknown command | 6 | not connected |
| 2 | wrong number of arguments | 7 | busy |
| 3 | bad argument value | 8 | the sensor did not reply |
| 4 | not valid in this state | 9 | payload too long |
| 5 | no sensor selected | 10 | the BLE stack refused the request |

The definitive list is `PROTOCOL_ERROR_TABLE` in `include/protocol.h`, which the
driver's `DongleError` mirrors and `test_firmware_protocol.py` checks.

From protocol 1.5, `connect` adds the SoftDevice's own code to error 10, as in
`err 10 the BLE stack refused the request nrf=0x8`.

### 2.4 Reconnecting after a sensor reset

Seen on hardware (#251): a write that resets the sensor (`wr mode`,
`ECURESET HARD`), or a J-Link flash, leaves nothing to acknowledge the
`disconnect` that follows. The dongle reports the end of the link only when the
4 s supervision timeout expires: 3.9 s after `disconnect`, with reason 0x08 or
0x22, against 0.06 s and 0x16 while the sensor runs. The driver used to wait
2 s, so that `+disc` was left unread; the next `open_link` took it as its own
failure, and the connection it had started went on being made in the dongle,
which refused every `connect` until it was reset by hand.

What the driver now does:

- `close_link` waits up to 6 s (`DISCONNECT_EVENT_TIMEOUT`) for the `+disc`.
- `open_link` reads what has already arrived before discarding old link
  events, and ignores a `+conn` or `+disc` stamped before the `connect`.
- A `connect` refused with error 4, 7 or 10 is recovered from: `disconnect`
  (which, from 1.5, stops a connection still being made), then, if it is still
  refused, `reset` and select the sensor again. Each step is a
  `ble_connect_recovery` record in the event log.
- `reset` reopens the port once the dongle is back on USB, and
  `reset(reselect=True)` keeps the selected sensor.

The first `connect` after a reset may still end with 0x3E while the sensor
boots; `open_link` tries that again (#180).

### 2.5 Updating a sensor's firmware over BLE (#244)

A sensor in its bootloader offers Nordic's Secure DFU service (0xFE59) instead
of the UART service. When a link's discovery finds it, the dongle turns on
Control Point notifications and reports `+dfu state=ready`; `dfucp` and
`dfupkt` then carry the transfer, and the host runs the procedure:

```yaml
- do: dongle.command_expecting_disconnect     # a Kepler sensor enters its bootloader
  with: {request: SESSION SWDL}
- do: dongle.send_package
  with: {package: images/app_OTA.zip, target: KAPPA_5C1712, timeout: 180}
  expect:
    - {name: updated, measure: result, equals: "Success"}
```

`target` is the bootloader's address, or the start of its name: the Kepler
V2.00.0000 bootloader advertises at the application's address + 1 as
`KAPPA_<id>-<pcb>DFU` (`_` instead of `-` when not entered from the
application). Each image of a package goes over its own link, because the
bootloader resets after executing one. A refusal is a result, not an error:

| `result` | `extended_error` | A Kepler bootloader means |
|---|---|---|
| `Success` | | updated |
| `InvalidObject` | | signed with a key it does not trust |
| `ExtendedError` | `FwVersionFailure` | a lower application version |
| `ExtendedError` | `HwVersionFailure` | a package for another PCB |
| `ExtendedError` | `SdVersionFailure` | a SoftDevice requirement it does not meet |

`stage` says where it stopped: `init` (the init packet, where version,
hardware and signature are checked), `firmware`, or `done`.

On 5C1712 (bootloader V2.00.0000, 2026-10-23) a V5 package was refused with
`HwVersionFailure` and a 298 KB V4X application package was sent in 108.8 s.
Three things were needed to get there, and are why the firmware does what it
does: Packet writes split to the link's MTU (the transfer starts before the
MTU exchange ends), written directly to the SoftDevice with a wait for a
transmit buffer, and flow control by the bootloader's receipts every 8
packets (it keeps 17 buffers, and without receipts data was lost). The link
runs at 7.5 ms; at 30 ms the same package took 190.7 s. The DFU is a
method of the dongle rather than a separate instrument: two instruments on one
serial port could not both open it.

The result also says what the links allowed (#274): `att_mtu` and
`piece_size`, taken together from the `dfupkt` reply with the smallest piece
(the `+dfu state=ready` value only until a write), each the smallest over the
transfer, and `links`, one entry per image. Both are in the `ble_dfu`
event-log record, and after each image a session-log note gives its link's.
On 5C1712 both bootloaders linked at the minimum, an ATT MTU of 23 and 20-byte
pieces, as the dongle reported on 2026-10-28 (BLE-OPEN-05). #271 could only
work this out from the receipts: with a receipt every 8 pieces they came every
160 bytes, or every 144 where a 4-byte tail piece fell in the window, and the
144-byte steps were first taken for losses. A dongle
before protocol 1.8 reports neither; both are then None, and the transfer is
unchanged. The MTU exchange can end after `+dfu state=ready`, so each
`dfupkt` reply also gives the ATT MTU that write used, and a link's `att_mtu`
and `piece_size` are taken together from its writes.

## 3. Building and flashing

### 3.1 Build

Either open the SES project, or build headlessly with the Makefile:

```
cd firmware/nordic_dongle
make SDK_ROOT=/path/to/nRF5_SDK_17.1.0 -j
make SDK_ROOT=/path/to/nRF5_SDK_17.1.0 dfu      # and package it
```

SES remains the reference; the Makefile exists because CI cannot licence an IDE.

**No long long formats.** The Makefile links newlib-nano (`--specs=nano.specs`),
whose `printf` has no `long long` support. Until firmware 1.5.1 every timestamp
was printed with a `%llu` conversion, and a Makefile image answered `ver` with
`uptime_us=lu` and a garbage `dropped=`; every `t=` was wrong in the same way
(#256). SES's library supports long long, so the bench never showed it. Write a
64-bit count with `timestamp_format_us()` and `%s`. The firmware workflow
fails on any long long conversion under `src/` or `include/`, because the host
unit tests link a full C library and cannot see it. Full newlib would also
work, at 125 KB of `text` against 53 KB.

1. Install nRF5 SDK 17.1.0 and SEGGER Embedded Studio for ARM.
2. Open `firmware/nordic_dongle/ses/nordic_dongle_pca10059.emProject`.
3. Set `SDK_ROOT` (Tools → Options → Building → Global macros), or build headless:

```
emBuild -config Release -D SDK_ROOT=/path/to/nRF5_SDK_17.1.0 \
        nordic_dongle_pca10059.emProject
```

`SDK_ROOT` has no default in the project, so one of the two must be set. Point
it at the folder that directly contains `components/` and `modules/`; the SDK
zip unpacks into a folder of the same name, so check for an extra level.
Verified on 2026-09-25 with SES 5.10 and SES 7.32a against SDK 17.1.0; the
output lands in `ses/Output/Release/Exe/`.

The project produces an application hex only. The SoftDevice and bootloader come
from the factory, which is why the application is linked at 0x27000.

A dongle that has had other firmware loaded, such as the nRF Sniffer, may no
longer carry the SoftDevice. Package the SoftDevice with the application so the
bootloader accepts it either way. S140 7.2.0 is `0x100` in
`nrfutil nrf5sdk-tools pkg generate --help`:

```
nrfutil nrf5sdk-tools pkg generate --hw-version 52 --application-version 1 \
    --application ses/Output/Release/Exe/nordic_dongle_pca10059.hex \
    --softdevice $SDK_ROOT/components/softdevice/s140/hex/s140_nrf52_7.2.0_softdevice.hex \
    --sd-req 0x00,0x100 --sd-id 0x100 dongle_dfu.zip
```

The dongle's bootloader presents a serial port (`nRF52 SDFU USB`), not a USB
drive, so an image cannot be copied onto it; program it with
`nrfutil device program --firmware dongle_dfu.zip` once it is in the
bootloader. A dongle already running this firmware gets there with its `dfu`
command; any other needs the RESET button.

`make manifest` (which `dfu` runs for you) writes `_build/firmware_manifest.json`
beside the image: version, build instant, protocol, model, hex, package and
SHA-256. That file is what the host compares a dongle against, so keep it with
the build; CI uploads it with the artefacts.

```
make SDK_ROOT=... identity          # version=1.1.0 built=2026-09-13T12:00:00Z
SOURCE_DATE_EPOCH=1757764800 make SDK_ROOT=... manifest   # reproducible date
```

A build that injects no date - an IDE build - falls back to the compiler's
`__DATE__`/`__TIME__`, which the firmware tags `local:`. The host will not order
those: they are local time in an awkward format, and two dongles built in
different timezones would compare wrongly. Such a dongle reports a build date
and still fails a comparison, which is the honest answer.

### 3.2 Flash

A PCA10059 has no onboard debugger: it is programmed over USB through its
bootloader. A dongle running this firmware enters it on the `dfu` command
(`NordicDongle.enter_dfu()`), which pulls the dongle's own reset pin. A dongle
running anything else needs the small RESET button on the side pressed — the
red LED pulses. Then:

```
cd firmware/nordic_dongle/scripts
./package_dfu.sh /dev/ttyACM0          # or: package_dfu.bat COM5
```

The script wraps the hex with `nrfutil pkg generate` and flashes it with
`nrfutil dfu usb-serial`. `--sd-req 0x100` is S140 7.2.0 (`0xCA` is 7.0.1); if a DFU is refused as
incompatible, list the identifiers with `nrfutil pkg generate --help` and use the
one matching the SoftDevice on the dongle.

The dongle's factory bootloader does not verify signatures, so no key is needed.
Set `DFU_KEY` if flashing a bootloader that does.

Install `nrfutil` pinned:

```
pip install 'nrfutil==6.1.7'
```

6.1.7 is the last release of the Python `nrfutil` that packages for the nRF5
SDK 17 bootloader, and it supports Python 3.10 at the newest. On a newer
interpreter `pip install nrfutil` resolves backwards instead of refusing, and
lands on a Python 2 era release that fails inside `pkg generate` with
`'dict' object has no attribute 'iteritems'`. The firmware workflow pins both
the version and a 3.10 interpreter for that reason.

### 3.3 Keeping the dongle and the build in step

Measurements taken with a stale dongle look perfectly plausible and answer a
different question. The driver checks, and can fix it:

```
python -m benchtools ble --resource /dev/ttyACM0 firmware firmware/nordic_dongle/_build
python -m benchtools ble --resource /dev/ttyACM0 firmware firmware/nordic_dongle/_build --update
```

Without `--update` it reports and exits 1 on a mismatch, so a build step stops
rather than publishing numbers taken with the wrong image. With it, the dongle is
asked into its bootloader (`dfu`), flashed with `nrfutil`, reconnected and
**re-read**: "the tool reported success" and "the dongle is running the image"
are different facts, and only the second is recorded.

Both the version and the build date are compared. During development every image
is `1.1.0`; comparing versions alone would call a week-old dongle up to date,
which is the case this exists for.

From a bench file, so every suite gets it without asking:

```yaml
instruments:
  dongle:
    driver: ble-dongle
    resource: /dev/ttyACM0
    options:
      firmware: firmware/nordic_dongle/_build
      update_firmware: false      # true to refresh automatically
```

and from a specification, as a step like any other:

```yaml
setup:
  - do: dongle.check_firmware
    save: dongle_firmware
```

The version and build date of every instrument the run used are recorded in the
run's JSON record and in the **Instruments** table of its markdown report,
whether or not the suite checked them.

### 3.4 First contact

```
python -m benchtools ble --resource /dev/ttyACM0 info
python -m benchtools ble --resource /dev/ttyACM0 --log ble.log scan --duration 5
```

If `info` times out: check the port is the dongle's (it enumerates as
`Nordic Semiconductor BenchTools BLE dongle`), and that nothing else has it open.

## 4. Reading the numbers

### 4.1 Advertising interval

A conforming sensor does **not** advertise at a fixed interval. The Core
specification adds a random delay of 0 to 10 ms to every advertising interval
(advDelay), so:

| Quantity | A healthy 100 ms sensor |
|---|---|
| Mean interval | ~105 ms |
| Minimum | 100 ms |
| Maximum | ~110 ms |
| Standard deviation | ~2.9 ms (`10/sqrt(12)`) |

`AdvertisingProfile.expected_jitter_s` states that figure, and
`within_specification()` allows for it. A limit written as "100 ms ± 1 ms" will
fail every conforming sensor; write it against the minimum, or use
`within_specification`.

Three more things worth knowing:

- **One advertising event is up to three packets** (channels 37, 38, 39). Reports
  within 5 ms are coalesced into one event, so the interval measured is between
  beacons. Without that, a scanner that heard two channels would report a 300 µs
  interval.
- **Missed events are counted against a nominal interval.** Supply it
  (`expected_interval=0.1`) when the specification names one; otherwise it is
  inferred from the capture, and `interval_was_measured` says so.
- **`is_complete` gates everything.** If the dongle sent more reports than the
  host received, missed beacons cannot be attributed to the sensor. The CLI adds
  a `warning` key in that case.

### 4.2 Response time

A reply cannot arrive between connection events. With a 30 ms connection
interval, a sensor that answers instantly still answers up to 30 ms later, and
the figure measured says where in the interval the write landed — not what the
firmware did. `ResponseTiming.is_trustworthy` is false whenever the latency is
below 1.5 connection intervals, and the CLI explains it.

To measure firmware latency properly: request a shorter connection interval, or
measure something that takes materially longer than one interval, or measure the
same operation over a range of intervals and take the difference.

The host's own round trip is recorded beside the dongle's. It is not the
measurement; it is the cross-check that shows what the host link contributes.

## 4.1 The command set as its own test

The sensor's command set is written down before anyone tests it.
`specs/sensor_commands.md` is that document, and the driver runs it:

```python
dongle.open_link()
run = dongle.run_script("specs/sensor_commands.md", report="ble_commands.md")
print(run.result, run.passed, run.failed, run.skipped)
```

A heading per test, a row per step, three kinds of step:

| Row | What happens | Result |
|---|---|---|
| `rd version` with an expected response | sent, and the reply compared | **pass** or **fail** |
| `delay 250` | waits 250 ms | **skip** — waiting claims nothing |
| a command with an empty expected cell | sent; anything arriving within `listen` seconds is recorded | **skip** — the document claimed nothing |

An expected response matches exactly after trimming, or as a regular expression
when written `/like this/`. A step whose reply never arrives **fails** — the
document said the sensor would answer — while a step that promised nothing is
skipped whether or not anything comes back.

**A skipped step is not a passed one.** A document of delays and fire-and-forget
rows passes while checking nothing, which is why a run reports how many steps
passed, failed *and* were skipped, and why the specification that runs it
asserts `passed >= 1` beside `failed == 0`.

The time in each row is the dongle's own figure for the exchange — end of
command to start of response — quoted to 10 ms with the measured microseconds
kept beside it. Every command goes through the ordinary command path, so
`start_log` captures the whole exchange with both clocks, with a note marking
each test as it begins.

## 5. Bench confirmation items

### 5.1 Firmware unit tests

```
cmake -S firmware/nordic_dongle/test -B build/firmware-tests
cmake --build build/firmware-tests
ctest --test-dir build/firmware-tests --output-on-failure
```

197 cases across eight binaries, one per `test_*.c` file. Unity is fetched at configure time; pass
`-DUNITY_DIR=/path/to/Unity` to use a local copy instead. Nothing else is
needed - no SDK, no toolchain, no dongle - because fake SDK headers sit at the
SDK boundary and the firmware's own sources are what run.

They found two defects on their first run, both of which compile perfectly: an
advertising line the queue refused was still counted as *reported*, so the
host's loss detection could never fire; and the tail of an over-long command
became a command of its own.

`test_cmd_parser` is worth knowing about if you change the protocol: it asserts
the exact shape of every reply, and the host driver's tests assert the same
shapes from the other side.

### 5.2 What the compiler has already said

The firmware **has now been compiled**, in the `canembed/canembed-arm` container
image, which carries `arm-none-eabi-gcc` 10.2.1, SEGGER Embedded Studio 4.16 and
nRF5 SDK **15.2.0**. The firmware targets SDK 17.1.0, which is not in the image
and cannot be fetched here (Nordic's download hosts are blocked by the network
policy), so this is a cross-version check:

```
docker run --rm -v "$PWD":/work:ro canembed/canembed-arm \
       bash /work/firmware/nordic_dongle/scripts/compile_check.sh
```

On GitHub, `.github/workflows/firmware.yml` does all of this on every push and
pull request that touches `firmware/**`: the unit tests first, then a real
cross-compile against SDK 17.1.0 with the hex, elf, map and DFU package uploaded
as artefacts. That workflow is the first place SDK 17.1.0 is actually used, and
it is **green**: see §5.4.

All six units compile with `-Wall -Wextra -O2` and **zero warnings**, apart from
four lines using SDK 17's GATT queue, which SDK 15.2 has no equivalent for. The
script lists those lines rather than skipping them silently.

It found seven defects, recorded as D-20 to D-26 in the SWE.4 report. Two are
worth repeating here because they are the kind that survive review:

- `CRITICAL_REGION_ENTER()` and `CRITICAL_REGION_EXIT()` are a **brace pair**.
  A `return` between them leaves the scope unbalanced - and would have left
  interrupts disabled on that path had it compiled.
- SDK 17's `ble_nus_c` and `ble_db_discovery` require a **GATT queue**
  (`nrf_ble_gq`). The firmware created none. That compiles and then fails at run
  time on the first characteristic discovery.

**What this establishes:** syntax, types, every SDK call that exists in both
versions, and the `sdk_config.h` keys the SDK's headers assert on. **What it does
not:** that the firmware links, fits in flash, or runs. Linking and flash are
§5.4; running is still open.

### 5.3 What remains

Treat the first real build as part of the work, not as a formality.

| ID | Item | How to discharge |
|---|---|---|
| BLE-OPEN-01 | ~~**First build against SDK 17.1.0, linked.**~~ | **Discharged** — see §5.4. It builds, links, fits and packages. The remaining unknowns were all in the build configuration, not the sources |
| BLE-OPEN-02 | **Behaviour under load.** The outgoing queue is 32 lines; a busy room may overflow it. The drop counter will say so — the question is whether the figures stay usable. | Scan with no address filter in a busy area and watch `adv stats` |
| BLE-OPEN-03 | **Timestamp accuracy.** The timestamp is taken at the top of the radio event handler, which is some microseconds after the packet. The offset is constant and so does not affect intervals, but it does affect any absolute comparison with another instrument. | Advertise from a second dongle at a known interval and compare |
| BLE-OPEN-04 | ~~**Connection parameters.**~~ | **Closed 2026-10-04** (ETB-SYS5-002 §9): sensor 5C1712 agreed `interval_us=30000` on every connection in the hardware qualification, and the latency figures there are quoted at it |
| BLE-OPEN-05 | ~~**DFU piece size and ATT MTU on hardware** (#274).~~ | **Closed 2026-10-28**: dongle 1.8.0 on COM10, 5C1712 put on V10.00.0000 and upgraded over the air. Bootloader V1.01.0000 (the bootloader package) and V2.00.0000 (the application package) each linked with `+dfu state=ready ... att_mtu=23`, and all 1985 `dfupkt` replies read `piece=20 ... att_mtu=23`. The sensor was restored from a full backup. Evidence: `docs/aspice/qualification/2026-10-28/274_dfu_piece_mtu/` |

Two smaller unknowns, recorded here rather than in the code: whether
`ble_advdata_search` returns the offset this firmware assumes for a name in a
scan response, and whether the dongle's bootloader accepts an unsigned DFU
package (§3.2). Both fail loudly rather than silently.

### 5.4 The first real build

`.github/workflows/firmware.yml` run 12, on commit `f66a248`, is the first green
build against nRF5 SDK 17.1.0: `arm-none-eabi-gcc` 10.3-2021.10, linked, sized
and packaged as `nordic_dongle_dfu.zip`. Both jobs pass and all five artefacts -
`.hex`, `.out`, `.map`, the DFU zip and `firmware_manifest.json` - are uploaded.

| | Bytes | Region | Used |
|---|---|---|---|
| Flash (`text` + `data`) | 51 652 | 0xd9000 = 888 832 (0x27000 up to the factory bootloader) | 5.8% |
| Static RAM (`data` + `bss`) | 12 636 | 0x3d518 = 251 160 above the SoftDevice | 5.0% |

`text` 49 800, `data` 1 852, `bss` 10 784. The 8 KiB stack and 2 KiB heap come
from `__STACK_SIZE` and `__HEAP_SIZE` in the build; the `.map` in the artefact is
the authority on where they sit relative to those numbers. The headroom is large
either way, which is what BLE-OPEN-01 was asking.

Eleven runs failed before it, and all of it was in the build configuration:
a source named that nrfx 2.x does not have and three that were never compiled
(D-37), seven missing `sdk_config.h` keys (D-38), and a GATT queue sized for
20-byte writes against a protocol that sends 96 (D-36). None of that was
reachable by reading the sources, which is the argument for the workflow.

The build date is pinned to the commit (`SOURCE_DATE_EPOCH`), so the image, the
manifest and the DFU package carry one identity and rebuilding a commit
reproduces it.

## 6. What this element does not do

| Not supported | Reason |
|---|---|
| More than one sensor connected at a time | One radio, one link. Two dongles are two instruments in the bench configuration |
| Extended advertising, coded PHY, 2 Mbit/s scanning | Primary channels at 1 Mbit/s only; the sensors in scope advertise there |
| Pairing, bonding, encryption | The bench talks to development firmware over an open link |
| A sensor whose console is not Nordic's UART Service | Would need a different GATT client in the firmware, not a driver change |
| Sniffing another device's connection | A different tool entirely (and different silicon) |
| RSSI statistics over a capture | Each report carries its RSSI; aggregate statistics were not required |

---

## Revision History

This note had no revision history before 1.3. Earlier changes are in the git
log of this file.

| Version | Date | Author | Description of Change |
|---|---|---|---|
| 1.3 | 2026-12-04 | Claude | #445: identification block and Status brought up to date (the firmware has been built, flashed and run since 2026-10-04); §5.1 case count 128 → 197, in eight binaries; this history added (#416 QA review F8). |
