"""#480: hold the PPK2's DUT power on for 2 minutes in one process.

Source mode, 3.3 V. The average current over each second is logged every
5 s, so a person can check VOUT or the sensor while it runs.

    python hold_480.py <out_file>
"""
import json
import sys
import time

from benchtools.instruments.ppk2 import Ppk2

HOLD = 120.0
rows = []
with Ppk2.connect("COM5", voltage_limit=3.3) as ppk:
    ppk.set_mode("source")
    ppk.set_voltage(3.3)
    ppk.power_on()
    start = time.monotonic()
    print("power on at %s" % time.strftime("%H:%M:%S"), flush=True)
    while time.monotonic() - start < HOLD:
        amps = ppk.average_current(1.0)
        rows.append({"t_s": round(time.monotonic() - start, 1), "average_uA": amps * 1e6})
        print("%6.1f s  %10.3f uA" % (rows[-1]["t_s"], rows[-1]["average_uA"]), flush=True)
        time.sleep(4.0)
    ppk.power_off()
    print("power off at %s" % time.strftime("%H:%M:%S"), flush=True)
with open(sys.argv[1], "w", encoding="utf-8") as handle:
    json.dump(rows, handle, indent=2)
