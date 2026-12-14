"""#480 bench check: the PPK2's DUT power and its port.

Part A powers the kit from the command line, then measures and scans with
separate commands after it has exited. Part B holds one Ppk2 open in one
process, powers on, and measures while a BLE scan runs. Sensor 5C1712 is
wired to the kit's VOUT and GND (source mode, 3.3 V).

    python check_480.py <out_dir>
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
NAME = "5C1712"
OUT = pathlib.Path(sys.argv[1])
OUT.mkdir(parents=True, exist_ok=True)


def run(name, argv):
    started = time.strftime("%Y-%m-%dT%H:%M:%S")
    done = subprocess.run([sys.executable, "-m", "benchtools"] + argv,
                          capture_output=True, text=True, check=False)
    (OUT / (name + ".txt")).write_text(
        "started %s\n$ benchtools %s\nexit %d\n--- stdout\n%s--- stderr\n%s"
        % (started, " ".join(argv), done.returncode, done.stdout, done.stderr),
        encoding="utf-8")
    return done


def scan_process(name):
    handle = open(OUT / (name + ".txt"), "w", encoding="utf-8")
    argv = ["ble", "-r", DONGLE, "scan", "--duration", str(SECONDS), "--name", NAME]
    handle.write("started %s\n$ benchtools %s\n" % (time.strftime("%Y-%m-%dT%H:%M:%S"),
                                                   " ".join(argv)))
    handle.flush()
    return subprocess.Popen([sys.executable, "-m", "benchtools"] + argv,
                            stdout=handle, stderr=subprocess.STDOUT), handle


# As found.
run("a0_info_as_found", ["ppk2", "-r", PPK, "info"])

# Part A: the command line switches on, exits, then separate commands look.
run("a1_cli_power_on", ["ppk2", "-r", PPK, "--voltage-limit", "3.3", "power", "on"])
time.sleep(2.0)
scan, handle = scan_process("a2_cli_scan_after_exit")
run("a3_cli_measure_after_exit", ["ppk2", "-r", PPK, "measure", "--duration", str(SECONDS)])
scan.wait()
handle.close()

# Part B: one process holds the kit for the power, the measurement and a scan.
with Ppk2.connect(PPK, voltage_limit=3.3) as ppk:
    record = {"info_before": ppk.info()}
    record["power_on"] = ppk.power_on()
    time.sleep(0.5)
    scan, handle = scan_process("b2_held_scan")
    result = ppk.measure(float(SECONDS))
    scan.wait()
    handle.close()
    record["measure"] = result.as_dict()
    record["measure"].pop("pulses", None)
    record["power_off"] = ppk.power_off()
    record["info_after"] = ppk.info()
(OUT / "b1_held_measure.json").write_text(json.dumps(record, indent=2, default=str) + "\n",
                                          encoding="utf-8")

run("c0_info_as_left", ["ppk2", "-r", PPK, "info"])
