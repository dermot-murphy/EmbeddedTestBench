"""#480: which sensor does the PPK2 feed?

One Ppk2 is held open throughout (the command line cuts the power when it
exits). The DUT power is switched off and every sensor in range is scanned,
then switched on and scanned again, then off and scanned a third time. The
sensor seen only while the power is on is the one on the kit.

    python identify_480.py <out_dir> [--set]

--set selects source mode and sets 3.3 V first.
"""
import json
import pathlib
import subprocess
import sys
import time

from benchtools.instruments.ppk2 import Ppk2

PPK = "COM5"
DONGLE = "COM10"
SECONDS = 30
OUT = pathlib.Path(sys.argv[1])
OUT.mkdir(parents=True, exist_ok=True)


def scan(name):
    argv = ["ble", "-r", DONGLE, "scan", "--duration", str(SECONDS)]
    done = subprocess.run([sys.executable, "-m", "benchtools"] + argv,
                          capture_output=True, text=True, check=False)
    (OUT / (name + ".txt")).write_text(
        "$ benchtools %s\nexit %d\n%s%s" % (" ".join(argv), done.returncode, done.stdout,
                                           done.stderr), encoding="utf-8")
    try:
        return {s["name"]: s["seen"] for s in json.loads(done.stdout)["sensors"]}
    except (ValueError, KeyError):
        return {}


record = {}
with Ppk2.connect(PPK, voltage_limit=3.3) as ppk:
    record["info"] = ppk.info()
    if "--set" in sys.argv:
        record["set_mode"] = ppk.set_mode("source")
        record["set_voltage"] = ppk.set_voltage(3.3)
    ppk.power_off()
    time.sleep(5.0)
    record["off_1"] = scan("i1_scan_power_off")
    ppk.power_on()
    time.sleep(2.0)
    record["on_current_A"] = ppk.average_current(1.0)
    record["on"] = scan("i2_scan_power_on")
    ppk.power_off()
    time.sleep(5.0)
    record["off_2"] = scan("i3_scan_power_off_again")
record["only_while_on"] = sorted(set(record["on"]) - set(record["off_1"]) - set(record["off_2"]))
(OUT / "identify.json").write_text(json.dumps(record, indent=2, default=str) + "\n",
                                   encoding="utf-8")
print(json.dumps(record, indent=2, default=str))
