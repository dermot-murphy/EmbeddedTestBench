# #480: the PPK2's DUT power and its port

Bench check for ETB #480: does `benchtools ppk2 power on` keep the DUT power
on after the command exits, and does it stay on while one process holds the
kit open? Allowed by the owner on 2026-12-10. Sensor 5C1712 is wired to the
kit's VOUT and GND; the kit is in source mode at 3.3 V on COM5, and the BLE
dongle on COM10 scans.

**Result (run_20261212T161248Z): the DUT power is cut when the command line
exits, and stays on while one process holds the kit open.**

## Scripts

| Script | What it does |
|---|---|
| `identify_480.py` | Holds one `Ppk2` open; scans every sensor with the power off, on, and off again. The sensor seen only while on is the one on the kit. `--set` selects source mode and 3.3 V first |
| `check_480.py` | Case A: `power on` from the command line, then a separate 30 s `measure` and 30 s scan after it has exited. Case B: one `Ppk2` held open, `power_on`, a 30 s `measure` while a 30 s scan runs |
| `hold_480.py` | Holds the power on for 2 minutes in one process, logging the current every 5 s |
| `holder_480.py` | Holds the power on until killed, logging the current every 10 s |

## Runs

| Run (UTC unless stated) | Result |
|---|---|
| `run_20261210T223314Z` | Inconclusive: no load on the PPK2. 5C1712 was fed from elsewhere (it advertised with 0.04 to 0.07 µA through the kit) |
| `identify_20261212T152333Z`, `identify_20261212T152538Z` | No load: 0.085 µA with the power on; no sensor seen only while on; 5C1712 not seen |
| `hold_20261212T153951Z.json` | No load: 2 minutes held on, 0.060 to 0.075 µA |
| `holder_20261212.log` (15:45 to 16:05 UTC) | No load: three holds, 0.06 to 0.08 µA; 5C1712 not seen |
| `holder_20261212T1610.log` (16:10 UTC) | **Load present** after the owner's retry: 3.67 mA as the sensor started, then 4 to 28 µA; 5C1712 seen |
| `identify_20261212T161056Z` | **5C1712 identified**: seen only while the kit's power was on (9 times), not in either scan with it off. 2.80 mA drawn 2 s after power on |
| `run_20261212T161248Z` | **The check, below** |

## run_20261212T161248Z

The kit as found: source mode, 3.3 V (`a0_info_as_found.txt`).

| Case | PPK2 current (30 s) | 30 s scan for 5C1712 |
|---|---|---|
| A: `benchtools ppk2 -r COM5 --voltage-limit 3.3 power on` reported `"powered": true` and printed its note (`a1_cli_power_on.txt`); it exited; then a separate `measure` | Average 0.074 µA, peak 0.48 µA: the kit's noise (`a3_cli_measure_after_exit.txt`) | Not seen (`a2_cli_scan_after_exit.txt`) |
| B: one `Ppk2` held open, `power_on`, `measure` in the same process | Average 423 µA, peak 16.9 mA, 3 000 000 samples, none lost (`b1_held_measure.json`) | Seen 9 times as `KAPPA_5C1712_V11.05.0000X` (`b2_held_scan.txt`) |

Case B's average is above the 124.8 µA that #480's description reports for a
60 s held-open run on 2026-12-10 (made by another session and relayed in the
issue, not recorded here), because these 30 s start at the sensor's boot.

The kit was switched off at the end of case B and left in source mode at
3.3 V (`c0_info_as_left.txt`).
