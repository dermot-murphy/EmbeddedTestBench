"""Bench check of the shaker driver (#246) on the bench PC, 2026-12-09.

Drives the PICO2 Test Board's generator channel 2 (COM14), the exciter on it,
and reads Kepler unit 5C314E (E4:69:B9:0F:6B:3C) on the exciter through the
dongle (COM10) as the reference accelerometer, with the Kepler plugin's
reference (read-only: RD and ROUTINE SCREEN only). Uses the driver API
directly, not the runner.

Phases (each is an argument; run in this order):

    identify   link to 5C314E and record RD ID, VERSION, SHA, MODE, SCREEN-SETTINGS
    calibrate  amp 10 to 50 % at 10, 50 and 159.2 Hz; extended to 80 % at a
               frequency whose target needs more than 50 %
    regulate   the loop to 5 mm/s at 10 Hz (from no calibration, then from
               the calibration), 2 mm/s at 50 Hz, 1, 5 and 10 mm/s at
               159.2 Hz; each target reached is held 60 s
    restore    one recording with the screen settings identify found, shaker off
               (a first run restored those its own phase found, 1600,8192:
               results_restore_first.json)

Every phase switches the generator off at its end, in a finally block.
Results go to results_<phase>.json beside this script, the calibration to
shaker_calibration.json, the BLE session to ble_<phase>.log and the driver's
records to events_<phase>.log.

    python bench_check.py identify
"""

from __future__ import annotations

import json
import logging
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", "..", "..", ".."))
sys.path.insert(0, ROOT)

# pylint: disable=wrong-import-position
from benchtools.core.plugins import load_plugin  # noqa: E402
from benchtools.instruments.nordic_dongle import NordicDongle  # noqa: E402
from benchtools.instruments.shaker import Calibration, Shaker  # noqa: E402

GENERATOR = "COM14"
DONGLE = "COM10"
ADDRESS = "E4:69:B9:0F:6B:3C"
CHANNEL = 2
AMP_MAX = 80.0                 # never above 80 % (the session's rule)
CAL_AMPS = [10, 20, 30, 40, 50]
EXTRA_AMPS = [60, 70, 80]
FREQUENCIES = [10.0, 50.0, 159.2]
TARGETS = [(10.0, 5.0), (159.2, 10.0), (159.2, 5.0)]
# The calibration shows 50 Hz saturating near 2.6 mm/s and 159.2 Hz reaching
# 1.16 mm/s at 80 %: the V10-D targets there are attempted to show the loop
# stopping at the limit, and reachable targets show it regulating.
REG_TARGETS = [(10.0, 5.0), (50.0, 2.0), (159.2, 1.0), (159.2, 5.0), (159.2, 10.0)]
TOLERANCE = 5.0
HOLD_S = 60.0
CAL_FILE = os.path.join(HERE, "shaker_calibration.json")


def save(name, payload):
    with open(os.path.join(HERE, "results_%s.json" % name), "w", encoding="utf-8") as handle:
        json.dump(payload, handle, indent=2, default=str)
        handle.write("\n")


def open_all(phase):
    plugin = load_plugin(os.path.join(ROOT, "plugins", "kepler"))
    dongle = NordicDongle.connect(DONGLE, timeout=10.0)
    dongle.start_log(os.path.join(HERE, "ble_%s.log" % phase))
    reference = plugin.hooks["reference_accelerometer"](dongle=dongle, address=ADDRESS,
                                                        axis="z")
    return dongle, reference


def main(phase):
    logging.basicConfig(filename=os.path.join(HERE, "events_%s.log" % phase), filemode="w",
                        level=logging.INFO,
                        format="%(asctime)s %(levelname)s %(name)s: %(message)s")
    started = time.strftime("%Y-%m-%dT%H:%M:%S")
    dongle, reference = open_all(phase)
    result = {"phase": phase, "started": started, "sensor": dict(reference.found)}
    shaker = None
    try:
        if phase == "identify":
            return save(phase, result)
        if phase == "restore":
            # The settings found before the first phase, not those this phase
            # found: every earlier phase recorded with other settings.
            with open(os.path.join(HERE, "results_identify.json"), encoding="utf-8") as handle:
                first = json.load(handle)["sensor"]["screen-settings"]
            rate, count = first.rsplit("=", 1)[1].strip().split(",")
            reference.settings_found = (int(rate), int(count))
            result["restored"] = reference.restore_settings()
            result["after"] = reference.ask("RD SCREEN-SETTINGS").text.strip()
            result["as_found"] = result["after"] == first
            return save(phase, result)
        shaker = Shaker.connect(GENERATOR, channel=CHANNEL, amp_max_pct=AMP_MAX,
                                freq_range_hz=[10, 200], settle_s=2.0,
                                tolerance_pct=TOLERANCE, max_iterations=8,
                                calibration=CAL_FILE if phase == "regulate" else None)
        shaker.reference = reference
        result["shaker"] = shaker.identity(refresh=True)
        if phase == "calibrate":
            calibration = shaker.calibrate(FREQUENCIES, CAL_AMPS)
            for frequency, target in TARGETS:
                estimate = calibration.amplitude_for(frequency, target)
                if estimate is None or estimate > CAL_AMPS[-1]:
                    extra = [amp for amp in EXTRA_AMPS
                             if estimate is None or amp <= min(estimate + 10, AMP_MAX)]
                    if frequency not in result.setdefault("extended", []) and extra:
                        more = shaker.calibrate([frequency], extra)
                        for point in more.points:
                            calibration.add(point)
                        result["extended"].append(frequency)
            calibration.save(CAL_FILE)
            result["calibration"] = calibration.as_dict()
        elif phase == "regulate":
            runs = []
            cal = shaker.calibration
            shaker.calibration = None
            first = shaker.regulate(10.0, 5.0)                     # no calibration
            runs.append({"label": "10 Hz, 5 mm/s, no calibration",
                         "regulation": first.as_dict()})
            shaker.off()
            shaker.calibration = cal
            for frequency, target in REG_TARGETS:
                regulation = shaker.regulate(frequency, target)
                entry = {"label": "%g Hz, %g mm/s, from the calibration" % (frequency, target),
                         "regulation": regulation.as_dict()}
                if regulation.reached:
                    entry["hold"] = shaker.hold(HOLD_S).as_dict()
                shaker.off()
                runs.append(entry)
            result["runs"] = runs
        save(phase, result)
    finally:
        if shaker is not None:
            shaker.close()               # stops the generator channel
        else:
            # The board itself, to be sure the channel is off.
            from benchtools.instruments.pico2_test_board import Pico2TestBoard  # pylint: disable=import-outside-toplevel
            if phase != "identify":
                board = Pico2TestBoard.connect(GENERATOR)
                board.abort_freq(CHANNEL)
                board.close()
        try:
            dongle.close_link()
        finally:
            dongle.close()
    return None


if __name__ == "__main__":
    main(sys.argv[1])
