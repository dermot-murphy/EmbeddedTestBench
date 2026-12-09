"""Calibration sweep of the bench PC's shaker across 10 Hz to 200 Hz (#246), 2026-12-09.

The owner approved #246 on 2026-12-09 with changes: every frequency within the
bench's limits is to be accepted in the use mode, 50 Hz included, the setting
for a frequency not calibrated estimated from its neighbours. This sweep gives
the calibration that estimate is made from. It runs the calibration mode with
Kepler unit 5C314E (E4:69:B9:0F:6B:3C) as the reference, held on the exciter
by a strong industrial magnet, read through the dongle (COM10) by the Kepler
plugin's reference (RD and ROUTINE SCREEN only). The exciter is on the PICO2
Test Board's generator channel 2 (COM14). It uses the driver's API, not the
runner.

Phases (each is an argument; run in this order):

    sweep    the calibration mode at 10, 15, 20, 25, 30, 40, 48, 50, 52, 60,
             80, 100, 120, 159.2 and 200 Hz, amp 20 % to 80 % in six steps,
             two passes, one frequency at a time; the merged calibration is
             saved after each frequency to sweep_partial.json here, and at the
             end to benches/calibration/bench_pc_shaker.json and a copy here
    restore  one recording with the screen settings 5C314E had before the
             first check of the day (400,16384,
             ../246_shaker/results_identify.json)

Every phase switches the generator off at its end, in a finally block. Results
go to results_<phase>.json beside this script, the BLE session to
ble_<phase>.log and the driver's records to events_<phase>.log.

    python bench_check.py sweep
"""

from __future__ import annotations

import json
import logging
import os
import shutil
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", "..", "..", ".."))
sys.path.insert(0, ROOT)

# pylint: disable=wrong-import-position
from benchtools.core.errors import BenchToolsError  # noqa: E402
from benchtools.core.plugins import load_plugin  # noqa: E402
from benchtools.instruments.nordic_dongle import NordicDongle  # noqa: E402
from benchtools.instruments.shaker import Calibration, Shaker  # noqa: E402

GENERATOR = "COM14"
DONGLE = "COM10"
ADDRESS = "E4:69:B9:0F:6B:3C"
CHANNEL = 2
AMP_MAX = 80.0                 # never above 80 % (the session's rule)
SHAKER_ID = "bench-pc-exciter-1"
MOUNTING = "strong industrial magnet between the sensor and the exciter's table"
FREQUENCIES = [10.0, 15.0, 20.0, 25.0, 30.0, 40.0, 48.0, 50.0, 52.0, 60.0, 80.0,
               100.0, 120.0, 159.2, 200.0]
AMPLITUDES = [20, 32, 44, 56, 68, 80]
REPEATS = 2
ATTEMPTS = 2
BENCH_FILE = os.path.join(ROOT, "benches", "calibration", "bench_pc_shaker.json")
COPY = os.path.join(HERE, "shaker_calibration.json")
PARTIAL = os.path.join(HERE, "sweep_partial.json")
FIRST = os.path.join(HERE, "..", "246_shaker", "results_identify.json")
OPTIONS = {"channel": CHANNEL, "amp_max_pct": AMP_MAX, "freq_range_hz": [10, 200],
           "settle_s": 2.0, "on_limit_s": 600, "shaker_id": SHAKER_ID,
           "mounting": MOUNTING}


def save(name, payload):
    with open(os.path.join(HERE, "results_%s.json" % name), "w", encoding="utf-8") as handle:
        json.dump(payload, handle, indent=2, default=str)
        handle.write("\n")


def sensor(dongle):
    return {"plugin": "kepler", "dongle": dongle, "address": ADDRESS, "axis": "z"}


def sweep(dongle, result):
    shaker = Shaker.connect(GENERATOR, mode="calibration", reference=sensor(dongle),
                            repeats=REPEATS, **OPTIONS)
    try:
        result["sensor"] = dict(shaker.reference.found)
        result["shaker"] = shaker.identity(refresh=True)
        merged = None
        failures = []
        for frequency in FREQUENCIES:
            for attempt in range(1, ATTEMPTS + 1):
                try:
                    part = shaker.calibrate([frequency], AMPLITUDES)
                    break
                except BenchToolsError as exc:
                    failures.append({"frequency_hz": frequency, "attempt": attempt,
                                     "error": str(exc)})
                    shaker.off()
                    if attempt == ATTEMPTS:
                        raise
            if merged is None:
                merged = part
            else:
                for point in part.points:
                    merged.add(point)
                merged.notes.extend(note for note in part.notes if note not in merged.notes)
            merged.save(PARTIAL)
        result["failures"] = failures
        merged.save(BENCH_FILE)
        shutil.copyfile(BENCH_FILE, COPY)
        loaded = Calibration.load(BENCH_FILE)
        result["calibration"] = {"file": "benches/calibration/bench_pc_shaker.json",
                                 "sha256": loaded.sha256, "created": loaded.created,
                                 "fits": [fit.as_dict() for fit in loaded.fits]}
        os.remove(PARTIAL)
        return shaker
    except BaseException:
        shaker.close()
        raise


def restore(dongle, result):
    plugin = load_plugin(os.path.join(ROOT, "plugins", "kepler"))
    reference = plugin.hooks["reference_accelerometer"](dongle=dongle, address=ADDRESS, axis="z")
    result["sensor"] = dict(reference.found)
    with open(FIRST, encoding="utf-8") as handle:
        first = json.load(handle)["sensor"]["screen-settings"]
    rate, count = first.rsplit("=", 1)[1].strip().split(",")
    reference.settings_found = (int(rate), int(count))
    result["restored"] = reference.restore_settings()
    result["after"] = reference.ask("RD SCREEN-SETTINGS").text.strip()
    result["as_found"] = result["after"] == first
    reference.close()


def main(phase):
    logging.basicConfig(filename=os.path.join(HERE, "events_%s.log" % phase), filemode="w",
                        level=logging.INFO,
                        format="%(asctime)s %(levelname)s %(name)s: %(message)s")
    load_plugin(os.path.join(ROOT, "plugins", "kepler"))
    result = {"phase": phase, "started": time.strftime("%Y-%m-%dT%H:%M:%S")}
    dongle = NordicDongle.connect(DONGLE, timeout=10.0)
    dongle.start_log(os.path.join(HERE, "ble_%s.log" % phase))
    shaker = None
    try:
        if phase == "sweep":
            shaker = sweep(dongle, result)
        elif phase == "restore":
            restore(dongle, result)
        else:
            raise SystemExit("unknown phase %r" % phase)
        result["finished"] = time.strftime("%Y-%m-%dT%H:%M:%S")
        save(phase, result)
    finally:
        if shaker is not None:
            shaker.close()               # stops the generator channel
        if phase != "restore":
            # The board itself, to be sure the channel is off.
            from benchtools.instruments.pico2_test_board import Pico2TestBoard  # pylint: disable=import-outside-toplevel
            board = Pico2TestBoard.connect(GENERATOR)
            board.abort_freq(CHANNEL)
            board.close()
        try:
            dongle.close_link()
        finally:
            dongle.close()


if __name__ == "__main__":
    main(sys.argv[1])
