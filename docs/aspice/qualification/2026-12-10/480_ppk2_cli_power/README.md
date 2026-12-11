# #480: the PPK2's DUT power and its port

Bench check for ETB #480: does `benchtools ppk2 power on` keep the DUT power
on after the command exits, and does it stay on while one process holds the
kit open? Allowed by the owner on 2026-12-10. The script is `check_480.py`;
each run's output is in its own `run_<UTC time>/` folder.

| Run | Result |
|---|---|
| `run_20261210T223314Z` | **Inconclusive: no load on the PPK2.** See below. |

## run_20261210T223314Z: inconclusive

The kit as found: source mode, 3.3 V, DUT power unknown (`a0_info_as_found.txt`).

| Case | PPK2 average current (30 s) | BLE scan of 5C1712 (30 s, dongle on COM10) |
|---|---|---|
| A: `power on` from the command line, exited; then a separate `measure` | 0.074 µA, peak 0.48 µA (`a3_cli_measure_after_exit.txt`) | Seen 11 times, `KAPPA_5C1712_V11.05.0000X`, −56 dBm (`a2_cli_scan_after_exit.txt`) |
| B: one `Ppk2` held open, `power_on`, then `measure` | 0.041 µA, peak 0.48 µA (`b1_held_measure.json`) | Seen 9 times, −56 dBm (`b2_held_scan.txt`) |

In both cases the kit measured only its own noise, yet 5C1712 advertised. So
5C1712 was not drawing its power from the PPK2's VOUT when this run was made,
and the run cannot show whether closing the port cuts the power. 5C1712 also
reported V11.05.0000X; it reported V11.04.0000X earlier on 2026-12-10, so it
had been changed since.

The kit was left in source mode, 3.3 V, DUT power off (`c0_info_as_left.txt`).

The owner's decision (2026-12-11): wait until 5C1712 is wired to the PPK2's
VOUT and GND again, then run the check again.
