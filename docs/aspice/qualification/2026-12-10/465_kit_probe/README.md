# #465 on hardware: the S2-LP kit's first connection after flashing

Run on 2026-12-10 on the bench PC:

- **Kit:** the S2-LP kit on COM4, a NUCLEO-L053R8 with the STEVAL-FKI433V2 (ST-LINK 066CFF515055657867182645, STM32CubeProgrammer v2.22.0).
- **Kit firmware:** `firmware/s2lp_kit` V1.01.0000, line protocol 2, built on this branch with STM32CubeIDE 2.1.1's arm-none-eabi-gcc 14.3 (`make`). `s2lp_kit.bin` SHA-256 `c9a6324e…b7c9db` and `s2lp_kit.hex` `224068a7…9b9b7d`: the same images as #463's review round 1 build (`../../2026-12-09/463_kit_tx/firmware_manifest_r1.json`). `make manifest` stopped at its version check in this shell, so there is no manifest of this build; the hashes above were taken with `sha256sum`.
- **Host:** CPython 3.11 with pyserial 3.5 on Windows 10. The bench PC's CPython 3.14 has no pyserial today.
- **Drivers compared:** `develop` at 61e722a (before the fix), checked out apart, and this branch (the fix). Each script takes the `benchtools` root to import.

Only the kit and its ST-LINK were used. No supply, J-Link, dongle or sensor was touched.

The `.stdout`, `programmer.txt` and `session.log` files are the tools' output, kept verbatim, trailing spaces and blank lines included.

## The problem being checked

On 2026-12-09 (`../../2026-12-09/463_kit_tx/README.md` §6) the first connection after the kit firmware was flashed read `2-LP CLI test apok etb-s2lp-kit ...`: the end of ST's start-up banner, cut short with no line end, joined to the answer to `id`. `probe` wanted the answer at the start of the line, so the driver took the kit for ST's firmware and failed at its first ST command.

The fix (`kit_firmware.probe`): before `id`, drain the lines the board is sending and discard what is left in the receive buffer, a line cut short included (`Transport.discard_input`, which also empties the serial port's operating-system buffer); then accept the `id` answer anywhere in a line. Both are noted in the session log when they happen. ST's firmware never sends the kit firmware's `id` answer, so finding it inside a line cannot take ST's firmware for the kit firmware.

## 1. Before

| Step | Result |
|---|---|
| `benchtools s2lp -r COM4 --board STEVAL-FKI433V2 info`, first attempt | **Failed:** `could not connect to COM4: the firmware rejected SdkEvalRfboardIdentification: no such command` (`before_info_attempt1.txt`). Run without `--log`, so there is no session log; not explained. See "What this does not show". |
| The same, with `--log` | ST's CLI firmware: library 1.3.5, board 80, silicon 0xC1, EEPROM band 433 MHz (`before_info_attempt2/`; `info.json` is the console output, copied). `id` answered `no such command`, as #84 expects. |
| Flash read back over SWD, 0x10000 bytes from 0x08000000 | SHA-256 `c6e16813…f8e6b0`, the backup's (`C:\Users\dermot.murphy\Documents\bench_backups\s2lp_kit\`, not published: ST's licence SLA0072) |

## 2. First connection after flashing, `develop`'s probe (`runA1_develop` to `runA3_develop`)

`first_connect.py` with `develop`'s package. Run A1 followed the read-back above; runs A2 and A3 each wrote ST's firmware from the backup (`-v -rst`), waited 2 s, wrote the kit firmware (`-v -rst`) and connected.

| Run | Result |
|---|---|
| A1, A2, A3 | Kit firmware found at once: `ok etb-s2lp-kit V1.01.0000 proto=2 silicon=c1`, nothing before it in the log |

**Not reproduced by chance**, 3 of 3.

## 3. ST's banner held in the port (`runB1_develop`, `runB2_fix`)

`banner_in_buffer.py` opens the driver's port and reads nothing, writes ST's firmware with a reset (it prints its banner into the open port), waits 2 s, writes the kit firmware with a reset, then runs `initialise()` over the same port.

| Run | Driver | Result |
|---|---|---|
| B1 | `develop` | The banner was there, as two whole lines: `S2-LP CLI test application` and `{{(halGetResetInfo)} API call... {resetInfo:0000}}`. The session's opening drain read both; `id` answered cleanly; kit firmware found. |
| B2 | the fix | The same two lines drained; nothing left to discard; kit firmware found. |

Whole lines are already handled by the drain when the session starts, before and after the fix. The 2026-12-09 failure needs the banner **cut mid-line**, with no line end: the board reset while it was still printing, which these runs could not time on purpose. The cut line is covered by the unit tests: a faked serial port holding `2-LP CLI test ap` with no line end, which fails on `develop` and passes with the fix, and an `id` answer after leading garbage (`SWE4-UT-S2LPKITHOST`, `TestChoosingTheFirmware`).

## 4. First connection after flashing, the fix (`runC1_fix`, `runC2_fix`)

As runs A2 and A3, with this branch's package.

| Run | Result |
|---|---|
| C1, C2 | Kit firmware found at once, `id` answer as above. `probe` adds about 63 ms (the drain's quiet poll) between `asking which firmware the board runs` and `id`. |

## 5. ST's firmware, the fix (`runD1_fix_st`)

ST's firmware written from the backup (`-v -rst`); 2 s later `first_connect.py` with this branch's package. `id` answered `no such command`; the driver kept ST's session and identified `STMicroelectronics,S2-LP DK,S2-LP 0xC1,library 1.3.5,board 80,XTAL 49999561 Hz`.

## 6. Afterwards

The kit was left on ST's firmware. The flash read back with SHA-256 `c6e16813…f8e6b0`, the backup's. `info` with this branch (`after_restore_info.json`, its log `after_restore_info.log`) is the same as `before_info_attempt2/info.json` in every field but `log`.

## What this does not show

- **The cut banner on hardware.** It was not reproduced, by chance or on purpose. The fix for it is shown by the unit tests only.
- **The first `info` failure of section 1.** ST's firmware answered `SdkEvalRfboardIdentification 0` with `no such command` on one connection, with this branch's probe, before anything else was done to the kit that day. With no session log, it cannot be told whether something was left in the board's input line, in the serial buffer, or arrived late. It did not happen on the next three connections to ST's firmware (section 1, section 5, section 6).
