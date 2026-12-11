# #483 on hardware: the S2-LP kit's first ST command rejected

Run on 2026-12-11 on the bench PC:

- **Kit:** the S2-LP kit on COM4, a NUCLEO-L053R8 with the STEVAL-FKI433V2 (ST-LINK VCP 066CFF515055657867182645), running ST's CLI firmware (S2-LP library 1.3.5, board 80, silicon 0xC1), as left by #465.
- **Host:** CPython 3.14.7 with pyserial 3.5 on Windows 10.
- **Drivers compared:** `develop` at 4e5be81 (before the fix), exported with `git archive` to a directory outside the repository and run from there, and this branch. The session logs tell them apart: the fix notes `ending any partial command line the board holds` before `id`, `develop` does not. The branch's code changed during the work, so each fix run below names the code it ran:
  - **first fix** (uncommitted): the line end before `id` and the stop, without `drain` reading past a blank line;
  - **f7438dd**: the first commit, with that `drain` change;
  - **d71b128**: f7438dd plus local review F1, which changes only how `execute` attributes an interpreter error to its command. This is the code pushed.

Only the kit was used, over its serial port. Nothing was flashed. No supply, J-Link, PPK2, dongle or sensor was touched.

The `.txt`, `info.json`, `stderr.txt` and `session.log` files are the tools' output, kept verbatim. Every run is kept, failures included.

## The problem being checked

On 2026-12-10 the first connection of the day to the kit failed (`../../2026-12-10/465_kit_probe/README.md` §1):

```
error: could not connect to COM4: the firmware rejected SdkEvalRfboardIdentification: no such command
```

It had no session log. The issue listed three possible causes: a partial command left in ST's command line, a late answer to `id` read as the answer to the next command, and stale bytes in the serial buffer.

## 1. How ST's command line behaves (`cli_behaviour.py`, `cli_behaviour.txt`)

Raw pyserial, every byte printed with the host time it was read.

| Step | Sent | Answer |
|---|---|---|
| X1 | an empty line, `\n` | nothing |
| X2, X3 | `id`, then `\n` | `i` and `d` echoed as each arrived; then `\n\rno such command\r\n>` |
| X4, X5 | `S` alone, then `SdkEvalRfboardIdentification 0\n` | `S` echoed; then the whole command echoed and **`no such command`**: the line was `SSdkEval...` |
| X6 | `abc`, then `\n` | as X2, X3 |
| X7 | `id\nSdkEvalRfboardIdentification 0\n` in one write | the answers in order: `id`, `no such command`, the command's echo, its reply |
| X8 | `\r` alone | `\r\n>` |
| X9, X10 | `id\r\n`; the command ended by `\r` | answered as with `\n` |

So ST's firmware echoes each character as it arrives, answers each line in order, and answers an empty line with nothing. A partial line left on the board joins the next line sent (X4, X5). The echo of a line end is a blank line, and the answer comes after it.

## 2. States an earlier session can leave, with `develop`'s driver

`leave_board.py` opens the port, leaves the board in a state, and closes the port; `benchtools s2lp -r COM4 --board STEVAL-FKI433V2 --log ... info` then connects.

| Run | State left | Result |
|---|---|---|
| `run01_baseline` (the fix) | nothing | Passed. |
| `run03_partial_develop` | `S` in the command line | **Passed.** `id` joined the partial line, was answered `no such command`, and took the partial line with it. A partial line alone does not cause #483 on ST's firmware. |
| `run02_receiving_develop`, `run04_receiving_develop_again`, `run12_receiving_develop_1` to `_3` | inside ST's receive loop: `S2LPGetNBytes 20` sent, never stopped | **Failed, 5 of 5, with #483's message.** `id` got no answer within the probe's 1 s; the driver took the board for ST's firmware; the `S` of `SdkEvalRfboardIdentification` stopped the loop (`{{(StopCmd)} API call...}`) and the rest, echoed as `>dkEvalRfboardIdentification 0`, was refused: `no such command`. |

**Reproduced.** The cause is a board left inside ST's receive (or transmit) loop: there ST's firmware reads the port only for its stop character `S` and drops everything else, so `id` vanished and the next command lost its first letter. A session that ends without stopping a receive leaves the board in that state; what left it there on 2026-12-10 is not known.

A late answer to `id` and stale bytes in the buffer were not seen: X7 shows the answers come in order, and the logs show nothing in the buffer before `id`.

## 3. The fix (`run05` to `run11`, `run13` to `run17`)

`probe` now sends a line end before `id`, so `id` starts a line of its own, and drains its answer; when `id` gets no answer, it sends `S` and waits for `StopCmd`. `execute` matches an interpreter error to its command by the echo, and `drain` reads past a blank line.

| Run | State left | Result |
|---|---|---|
| `run05_receiving_fix`, `run06_receiving_fix_again` (first fix); `run10_receiving_fix2`, `run13_receiving_fix_1` to `_3` (f7438dd); `run15_receiving_d71b128` (d71b128) | inside ST's receive loop | **Passed, 7 of 7.** The log: `no answer to id: sending ST's stop character S ...`, `< {{(StopCmd)} API call...}`, `ST's firmware acknowledged the stop ...`, then `SdkEvalRfboardIdentification 0` answered. About 1.1 s more than an idle connection: the probe's 1 s wait and the stop. |
| `run07_partial_fix` (first fix) | `S` in the command line | Passed, but the log shows the line end's `no such command` read after `id` was sent: `drain` took the blank echo line of the line end for silence. Fixed by `drain` reading past a blank line. |
| `run09_partial_fix2` (f7438dd), `run16_partial_d71b128` (d71b128) | `S` in the command line | Passed with that fix: the line end's `no such command` drained before `id`, `id` answered cleanly. |
| `run08_idle_fix` (first fix), `run11_idle_fix2` (f7438dd), `run17_idle_d71b128` (d71b128) | nothing | Passed; the line end before `id` is answered with nothing. |
| `run14_after` (f7438dd) | nothing | Passed. `info.json` equals `run01_baseline/info.json` in every field but `log`, as does `run17_idle_d71b128/info.json`. |

## 4. Afterwards

The kit was left on ST's firmware, idle (`run17_idle_d71b128`). Nothing was written to its flash.

## What this does not show

- **The ETB kit firmware on hardware.** Every run here used ST's firmware. The kit firmware's path through the changed probe (the line end before `id`, which it answers with nothing) is covered by the simulator and the unit tests only.

- **What left the board in the loop on 2026-12-10.** The failure's mechanism is shown, not its history.
- **The kit firmware with a partial command line.** It would answer `xid` with `err unknown command` and be taken for ST's firmware without the line end. Not run on hardware, for the same reason. Covered by the unit tests (`SWE4-UT-S2LPKITHOST`, `test_the_kit_firmware_with_a_partial_line_left_is_still_found`).
- **A late answer to `id` matched by the echo.** Not seen on the bench; covered by the unit tests (`SWE4-UT-S2LPSESSION`, `TestMatchingAnErrorToItsCommand`).
