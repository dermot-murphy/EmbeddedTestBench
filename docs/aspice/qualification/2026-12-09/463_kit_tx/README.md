# #463 on hardware: the ETB S2-LP kit firmware, transmitting

Run on 2026-12-09 on the bench PC:

- **Kit:** the S2-LP kit on COM4, a NUCLEO-L053R8 with the STEVAL-FKI433V2 (ST-LINK 066CFF515055657867182645).
- **Firmware:** `firmware/s2lp_kit` V1.01.0000, line protocol 2, on branch `feature/463-kit-firmware-tx`, built with STM32CubeIDE 2.1.1's arm-none-eabi-gcc 14.3 (`make manifest`). `firmware_manifest.json` is that build's manifest: `s2lp_kit.bin` SHA-256 `4ab45135…b05ae3`, `s2lp_kit.hex` `00800c05…3205e2`. The `built` time in it comes from an arbitrary `SOURCE_DATE_EPOCH`; CI builds the image the release keeps. Sections 2 to 5 are that build; section 6 is the build after review round 1 (`firmware_manifest_r1.json`: `s2lp_kit.bin` `c9a6324e…b7c9db`, `s2lp_kit.hex` `224068a7…9b9b7d`).
- **Host:** the driver on the same branch, CPython 3.14 on Windows 10.

Only the kit and its ST-LINK were used. No supply, J-Link, dongle or sensor was touched, and no sensor was commanded. The sensors heard are the ones already on air.

## 1. Before flashing

The kit ran ST's S2-LP CLI firmware: `benchtools s2lp -r COM4 --board STEVAL-FKI433V2 info` gave library 1.3.5, board 80, silicon 0xC1, EEPROM band 433 MHz (`before_info.json`). Its flash, 65 536 bytes from 0x08000000, read back over SWD with SHA-256 `c6e16813…f8e6b0`, the same as the backup kept outside this repository since #84 (`C:\Users\dermot.murphy\Documents\bench_backups\s2lp_kit\`, not published: ST's licence SLA0072).

## 2. The firmware, through `kit_tx.py` (`run1/`, `run1.stdout`)

`kit_tx.py` connects with the driver, power-cycles the radio, writes the 94 writable registers of `../../2026-11-14/84_kit_firmware/st_registers_writable.json` and reads each back, then:

| Step | Result |
|---|---|
| `id` | `ok etb-s2lp-kit V1.01.0000 proto=2 silicon=c1` |
| The driver's view | kit firmware, `can_transmit` true; identity `...,etb-s2lp-kit V1.01.0000,protocol 2` |
| Registers written; read back different | 94; 0. TXSOURCE 0 (FIFO) |
| Before any `tx` | READY, NELEM_TXFIFO 0, GPIO3_CONF `a2`, IRQ_MASK `00000000` |
| `tx` of 1 byte | `ok` in 3.0 ms; PCKTLEN1/0 `0001`; READY, TX FIFO 0 |
| `tx` of 20 bytes | `ok` in 7.9 ms; PCKTLEN1/0 `0014`; READY, TX FIFO 0 |
| `tx` of 128 bytes | `ok` in 36.1 ms; PCKTLEN1/0 `0080`; READY, TX FIFO 0 |
| The driver's `transmit` of 24 bytes | recorded as a `tx` packet of 24 bytes; READY, TX FIFO 0 |
| `tx` while receiving (`rx start` first) | `err receiving`; `stat` showed reception still running |
| `tx` with the radio in shutdown (`sdn 1`) | `err tx timeout` after 2992 ms, the firmware's 3 s limit; nothing was sent. From review round 1 the firmware answers `err shutdown` at once instead (section 6) |
| After `sdn 0` and the registers again | 0 differing; READY, TX FIFO 0 |
| Receive for 420 s after all of that | 151 frames, all decoded (ALIVE 36, CONFIG 30, VERSION 75, CMD 10) from 5BD456, 5C168B, 5C1705, 5C1805; 72 rejections; no overflow; no sequence gap; longest deaf time 346 µs |

GPIO3_CONF and IRQ_MASK read the same after every `tx` as before: the transmit is polled from IRQ_STATUS and leaves the interrupt routing of reception alone. With IRQ_MASK at 0, IRQ_STATUS still reported TX data sent.

**Found on the bench and fixed in the firmware.** The first build left NELEM_TXFIFO at 1 after the 20- and 128-byte sends. `tx_send` now flushes the TX FIFO after a send; that build is the one above, and every send ends with the FIFO at 0. The unit test `test_a_packet_is_sent_with_its_length` checks the flush (flush, TX, flush).

## 3. Receive straight after transmitting, through the driver (`run2/`, `run2.stdout`)

#179 was a receive refused after a transmit in the same session. `kit_tx_then_rx.py` sends 1, 20 and 128 bytes with the driver's `transmit` and then calls `stream` with no other command between:

| | Result |
|---|---|
| Transmitted | 3 packets, 1, 20 and 128 bytes, each recorded |
| Received in 300 s | 51 frames, all decoded (VERSION 41, ALIVE 6, CONFIG 3, TWF 1) from 5BD456, 5C1705, 5C1805, 5C314E; 71 rejections; no overflow; no sequence gap |
| Longest deaf time | 393 µs |

## 4. QS-07b's kit tests, through the runner (`qs07b_kit_only.*`)

`qs07b_kit_only.yaml` is `specs/qualification/qs07b_kit_firmware.yaml` on this branch less its last test, which needs the BLE dongle and sensor 5C1712. Run with `--bench benches/bench_pc.yaml`, without `--acknowledge`:

| Test | Result |
|---|---|
| The kit reports that it runs the project's kit firmware, and which version | PASS: `etb-s2lp-kit V1.01.0000` |
| A register file is programmed and every register it names reads back | PASS: 28 checked, 0 mismatched |
| Every register can be read | PASS |
| A register is written and reads back, then is restored | PASS |
| A packet is transmitted on the kit firmware and recorded | PASS: `can_transmit` true, 19 bytes sent |

5 passed of 5. This is not the QS-07b run ETB-SYS5-002 records.

## 5. Afterwards

The backup of ST's firmware was written (`STM32_Programmer_CLI -c port=SWD -w l053_flash_2026-11-14.bin 0x08000000 -v -rst`: "Download verified successfully"), and the whole flash read back with SHA-256 `c6e16813…f8e6b0`, the backup's. `benchtools s2lp -r COM4 --board STEVAL-FKI433V2 info` then answered as before: `after_restore_info.json` is identical to `before_info.json`. The kit was left on ST's firmware.

## 6. After review round 1 (`run3/`, `run3.stdout`)

The firmware was changed after the pre-push review: `tx_send` restores PCKTLEN1/0
after every send, and `tx` is refused, touching nothing, with the radio in
shutdown (`err shutdown`) or out of READY (`err not ready`). The driver waits
for `tx` at least 4 s, resynchronises on `id` after no answer, and maps each
refusal. Before flashing, the flash read back with the backup's SHA-256
`c6e16813…f8e6b0`. That build was flashed ("Download verified successfully"),
and `kit_tx_r1.py` run with the same register setup:

| Step | Result |
|---|---|
| `id` | `ok etb-s2lp-kit V1.01.0000 proto=2 silicon=c1` |
| PCKTLEN1/0 as the setup leaves it | `0014` |
| `tx` of 1, 20 and 128 bytes | `ok` each, in 3.2, 8.2 and 36.9 ms; PCKTLEN1/0 `0014` after each; READY, TX FIFO 0, GPIO3_CONF `a2`, IRQ_MASK 0 |
| The driver's `transmit`, 23 bytes | sent and recorded; PCKTLEN1/0 still `0014`, and the driver's configured length unchanged |
| `tx` while receiving | `err receiving` |
| `tx` with `sdn 1` | `err shutdown` in 3.0 ms; the driver's `transmit` raised "the radio is held in shutdown (sdn 1), so nothing was sent..." |
| `cmd 61` (RX), then `tx` | MC_STATE0 RX; `err not ready`; the driver's `transmit` raised "the radio is not in READY..." |
| `cmd 62` (READY), then `tx` | still RX, still `err not ready` |
| `cmd 67` (SABORT), then `tx` | `ok`; READY, TX FIFO 0 |
| Receive for 180 s straight after | 26 frames, all decoded (VERSION 20, TWF 3, ALIVE 3) from 5C168B, 5C1805, 5C314E; 44 rejections; no overflow; no sequence gap; longest deaf time 393 µs |

**Found on the bench.** The READY strobe does not take the radio out of RX; only
SABORT does. The first version of `kit_tx_r1.py` used `cmd 62` and the driver's
message said "Strobe READY first". Both now name SABORT, and the simulator
leaves RX only on `cmd 67`. Those first results are not kept.

**A first attempt that did not connect.** Straight after flashing, the first
connection read the end of ST's banner, left in the USB serial buffer, joined
to the `id` answer (`2-LP CLI test apok etb-s2lp-kit ...`). `probe` did not
recognise it and the driver took the kit for ST's firmware, which failed at its
first ST command. The second connection worked. That is the driver's `probe`
from #84, not this change; it is reported, not fixed, here.

Afterwards the backup of ST's firmware was written and verified, the flash read
back with SHA-256 `c6e16813…f8e6b0`, and `info` gave `after_restore_r1_info.json`,
identical to `before_info.json`. The kit was left on ST's firmware.

## What this does not show

- **That the packets arrived.** No second receiver was used, so the runs show that the radio reported each packet sent, not that a receiver decoded it. The transmit is therefore partly verified on hardware. The follow-up is a second receiver, or the Kepler sensor or the dongle hearing a packet the kit sent.
- **A `tx` that goes unanswered.** The host's resynchronisation on `id` is checked by the unit tests and the simulator only.
- **The TX FIFO error path.** It did not occur. It is checked by the unit tests and the simulator.
- **The rejections.** 71 and 72 rejections are CRC or filter failures of traffic on air, as the firmware reports them; they were not investigated here. Reception before #463 was not measured on the same day to compare.
