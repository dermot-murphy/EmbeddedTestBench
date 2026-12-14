"""Bench check of the shaker's two modes (#246) on the bench PC, 2026-12-09.

The owner's design of 2026-12-09: the shaker holds one sensor, so it is
calibrated with a reference on it and then used open loop, with the device
under test on it and no reference. This check does both with the same mounted
sensor, Kepler unit 5C314E (E4:69:B9:0F:6B:3C), read through the dongle (COM10)
with the Kepler plugin's reference (RD and ROUTINE SCREEN only). The exciter is
on the PICO2 Test Board's generator channel 2 (COM14). It uses the driver's
API, not the runner.

Phases (each is an argument; run in this order):

    calibrate  the calibration mode, 5C314E as the reference: 10 Hz at amp 20
               to 70 %, 50 Hz at 10 to 50 %, 159.2 Hz at 40 to 80 %, two
               passes; saved to benches/calibration/bench_pc_shaker.json and a
               copy here
    use        the use mode from that file, 5C314E as a 'check' only (in a
               project there is none): 5 mm/s at 10 Hz set open loop, read,
               left on 60 s and read again; 1 mm/s at 159.2 Hz the same; and
               two targets the calibration does not cover, refused
    restore    one recording with the screen settings 5C314E had before the
               first check of the day (400,16384,
               ../246_shaker/results_identify.json)
    mains      added for review round 1 (M1): is the scatter at 50 Hz mains
               beating? The calibration mode at 48, 50 and 52 Hz, amp 10 to
               50 %, two passes, 5C314E as the reference; saved to
               mains_calibration.json here, not to the bench's calibration
    mains_restore  the restore phase again, after the mains phase

Every phase switches the generator off at its end, in a finally block.
Results go to results_<phase>.json beside this script, the BLE session to
ble_<phase>.log and the driver's records to events_<phase>.log.

    python bench_check.py calibrate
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
from benchtools.core.errors import ConfigurationError  # noqa: E402
from benchtools.core.plugins import load_plugin  # noqa: E402
from benchtools.instruments.nordic_dongle import NordicDongle  # noqa: E402
from benchtools.instruments.shaker import Calibration, Shaker  # noqa: E402

GENERATOR = "COM14"
DONGLE = "COM10"
ADDRESS = "E4:69:B9:0F:6B:3C"
CHANNEL = 2
AMP_MAX = 80.0                 # never above 80 % (the session's rule)
SHAKER_ID = "bench-pc-exciter-1"
GRID = [(10.0, [20, 30, 40, 50, 60, 70]),
        (50.0, [10, 20, 30, 40, 50]),
        (159.2, [40, 50, 60, 70, 80])]
REPEATS = 2
USE_TARGETS = [(10.0, 5.0), (159.2, 1.0)]
REFUSED_TARGETS = [(159.2, 5.0), (20.0, 1.0)]
MAINS_GRID = [48.0, 50.0, 52.0]
MAINS_AMPLITUDES = [10, 20, 30, 40, 50]
MAINS_FILE = os.path.join(HERE, "mains_calibration.json")
HOLD_S = 60.0
BENCH_FILE = os.path.join(ROOT, "benches", "calibration", "bench_pc_shaker.json")
COPY = os.path.join(HERE, "shaker_calibration.json")
FIRST = os.path.join(HERE, "..", "246_shaker", "results_identify.json")
OPTIONS = {"channel": CHANNEL, "amp_max_pct": AMP_MAX, "freq_range_hz": [10, 200],
           "settle_s": 2.0, "on_limit_s": 600, "shaker_id": SHAKER_ID}


def save(name, payload):
    with open(os.path.join(HERE, "results_%s.json" % name), "w", encoding="utf-8") as handle:
        json.dump(payload, handle, indent=2, default=str)
        handle.write("\n")


def sensor(dongle):
    return {"plugin": "kepler", "dongle": dongle, "address": ADDRESS, "axis": "z"}


def calibrate(dongle, result):
    shaker = Shaker.connect(GENERATOR, mode="calibration", reference=sensor(dongle),
                            repeats=REPEATS, **OPTIONS)
    try:
        result["sensor"] = dict(shaker.reference.found)
        result["shaker"] = shaker.identity(refresh=True)
        merged = None
        for frequency, amplitudes in GRID:
            part = shaker.calibrate([frequency], amplitudes)
            if merged is None:
                merged = part
            else:
                for point in part.points:
                    merged.add(point)
        merged.save(BENCH_FILE)
        shutil.copyfile(BENCH_FILE, COPY)
        loaded = Calibration.load(BENCH_FILE)
        result["calibration"] = {"file": "benches/calibration/bench_pc_shaker.json",
                                 "sha256": loaded.sha256, "created": loaded.created,
                                 "fits": [fit.as_dict() for fit in loaded.fits]}
        return shaker
    except BaseException:
        shaker.close()
        raise


def mains(dongle, result):
    shaker = Shaker.connect(GENERATOR, mode="calibration", reference=sensor(dongle),
                            repeats=REPEATS, **OPTIONS)
    try:
        result["sensor"] = dict(shaker.reference.found)
        calibration = shaker.calibrate(MAINS_GRID, MAINS_AMPLITUDES, path=MAINS_FILE)
        loaded = Calibration.load(MAINS_FILE)
        result["calibration"] = {"file": "mains_calibration.json", "sha256": loaded.sha256,
                                 "created": loaded.created, "notes": calibration.notes,
                                 "fits": [fit.as_dict() for fit in loaded.fits]}
        return shaker
    except BaseException:
        shaker.close()
        raise


def use(dongle, result):
    shaker = Shaker.connect(GENERATOR, mode="use", calibration=BENCH_FILE,
                            check=sensor(dongle), **OPTIONS)
    try:
        result["sensor"] = dict(shaker.check.found)
        result["shaker"] = shaker.identity(refresh=True)
        result["status"] = shaker.calibration_status()
        runs = []
        for frequency, target in USE_TARGETS:
            setting = shaker.set_velocity(frequency, target, verify=True)
            entry = {"setting": setting.as_dict()}
            uncertainty = min(max(setting.uncertainty_pct, 1.0), 50.0)
            entry["hold"] = shaker.hold(HOLD_S, velocity=target,
                                        tolerance_pct=uncertainty).as_dict()
            shaker.off()
            runs.append(entry)
        result["runs"] = runs
        refused = []
        for frequency, target in REFUSED_TARGETS:
            try:
                shaker.set_velocity(frequency, target)
                refused.append({"frequency_hz": frequency, "target_mm_s": target,
                                "refused": False})
                shaker.off()
            except ConfigurationError as exc:
                refused.append({"frequency_hz": frequency, "target_mm_s": target,
                                "refused": True, "reason": str(exc),
                                "on_after": shaker.state["on"]})
        result["refused"] = refused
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
        if phase == "calibrate":
            shaker = calibrate(dongle, result)
        elif phase == "use":
            shaker = use(dongle, result)
        elif phase == "mains":
            shaker = mains(dongle, result)
        elif phase in ("restore", "mains_restore"):
            restore(dongle, result)
        else:
            raise SystemExit("unknown phase %r" % phase)
        result["finished"] = time.strftime("%Y-%m-%dT%H:%M:%S")
        save(phase, result)
    finally:
        if shaker is not None:
            shaker.close()               # stops the generator channel
        if phase not in ("restore", "mains_restore"):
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
