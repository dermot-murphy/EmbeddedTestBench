"""#480: hold the PPK2's DUT power on until the process is killed.

One Ppk2 is held open on COM5, source mode, 3.3 V, and the average current
over one second is printed every 10 s. Run it in the background, scan from
another process, and end it by killing the process; then switch the kit off
(set_mode("source"), power_off()).

    python holder_480.py > holder.log
"""
import os, time
from benchtools.instruments.ppk2.ppk2 import Ppk2
print("pid", os.getpid(), flush=True)
with Ppk2.connect("COM5", voltage_limit=3.3) as ppk:
    ppk.set_mode("source")
    ppk.set_voltage(3.3)
    ppk.power_on()
    print(time.strftime("%H:%M:%S"), "power on", flush=True)
    while True:
        print(time.strftime("%H:%M:%S"), "%.3f uA" % (ppk.average_current(1.0) * 1e6), flush=True)
        time.sleep(10)
