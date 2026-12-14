"""The Kepler reference run for v0.05.0000 (#488, RR11) by supply and BLE DFU.

A one-off driver, made because the J-Link is not on the bench (owner,
2026-12-14). It reuses scripts/kepler_reference.py for everything except the
J-Link steps:

* the same refusal checks: the run file's unit, the firmware HEX's SHA-256
  (the HEX and the OTA package come from the same release zip), the clone's
  commit and cleanliness, the subset's files; plus the OTA package's SHA-256;
* step 1: kepler_reference_dfu.yaml (supply on, BLE DFU, version checked)
  in place of the probe check, the backup and the J-Link flash;
* step 2: the same subset, by the same commands;
* step 3: supply_off.yaml in place of the restore (the owner: leave 5C168B
  on V11.05.0000).

Usage (from the repository root, PYTHONPATH set to it):
  python <this> --bench benches/bench_pc.yaml --kepler <clone>
      --sensor-id 5C168B --sensor-address CE:CD:99:EE:91:C1 --acknowledge
"""

import argparse
import datetime
import hashlib
import shutil
import sys
import traceback
from pathlib import Path

ROOT = Path.cwd()
sys.path.insert(0, str(ROOT / "scripts"))
import kepler_reference as kr  # noqa: E402  pylint: disable=wrong-import-position

HERE = Path(__file__).resolve().parent
DFU_SPEC = HERE / "kepler_reference_dfu.yaml"
OFF_SPEC = HERE / "supply_off.yaml"
PACKAGE = Path("U:/PrivateWork/Sensoteq/Kepler/reference_images/V11.05.0000/"
               "KAPPAX_APP_SDK17_PCB_V4X_RELEASE_OTA.zip")
PACKAGE_SHA = "76771d1147b579e01617cd7d7508bf3f4fac3f7d37f16f4ff2ce6322e1b2cf4c"


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--bench", required=True)
    parser.add_argument("--kepler", required=True)
    parser.add_argument("--sensor-id", required=True)
    parser.add_argument("--sensor-address", required=True)
    parser.add_argument("--run-file", default=str(kr.RUN_FILE))
    parser.add_argument("--results", default=str(kr.RESULTS))
    parser.add_argument("--acknowledge", action="store_true")
    args = parser.parse_args()

    run = kr.load_run(Path(args.run_file))
    kr.check_unit(run, args.sensor_id)
    bench = Path(args.bench).resolve()
    clone = Path(args.kepler).resolve()
    firmware_sha = kr.check_firmware(run)
    package_sha = hashlib.sha256(PACKAGE.read_bytes()).hexdigest()
    if package_sha != PACKAGE_SHA:
        print("refused: the OTA package's SHA-256 is %s, not %s" % (package_sha, PACKAGE_SHA))
        return 2
    commit = kr.check_kepler(run, clone)
    resource = kr.dongle_resource(bench)

    stamp = datetime.datetime.now(datetime.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    folder = Path(args.results).resolve() / stamp
    folder.mkdir(parents=True)
    for spec in (DFU_SPEC, OFF_SPEC, Path(__file__)):
        shutil.copy2(spec, folder / spec.name)
    summary = {
        "started": stamp, "run_folder": str(folder),
        "run_file": str(Path(args.run_file).resolve()), "bench": str(bench),
        "sensor": {"id": args.sensor_id.upper(), "address": args.sensor_address},
        "probe": {"id": "none: the J-Link is not on the bench (owner, 2026-12-14)",
                  "word": "-"},
        "firmware": {"name": run["firmware"].get("name", "") + "; sent as the application"
                     " package " + PACKAGE.name + " (SHA-256 " + package_sha + ") by BLE DFU",
                     "path": str(Path(run["firmware"]["path"])), "sha256": firmware_sha,
                     "version": run["firmware"]["version"]},
        "kepler": {"repository": run["kepler"].get("repository", ""),
                   "ref": run["kepler"]["ref"], "commit": commit, "clone": str(clone)},
        "backup": "none: no J-Link; the owner chose to leave 5C168B on V11.05.0000",
        "steps": [],
    }
    first_folder = folder / "1_dfu"
    first = None
    try:
        code = kr.run_child(kr._run_command(folder / DFU_SPEC.name, bench, args.acknowledge,  # pylint: disable=protected-access
                                            stop_on_error=True), first_folder)
        first = kr.read_record(first_folder / "result.json")
        summary["steps"].append({"step": "supply on, BLE DFU, version",
                                 "path": DFU_SPEC.name, "folder": str(first_folder),
                                 "exit": code, "result": kr._status(code)})  # pylint: disable=protected-access
        if code == 0:
            for index, item in enumerate(run["kepler"]["subset"], start=1):
                item_folder = folder / ("2_kepler_%02d_%s" % (index, Path(item["path"]).stem))
                item_code = kr.run_child(kr._item_command(item, clone, bench, resource, args),  # pylint: disable=protected-access
                                         item_folder)
                summary["steps"].append({"step": "Kepler %s" % item["kind"], "path": item["path"],
                                         "folder": str(item_folder), "exit": item_code,
                                         "result": kr._status(item_code)})  # pylint: disable=protected-access
        else:
            summary["steps"].append({"step": "Kepler subset", "path": "", "folder": "",
                                     "exit": None,
                                     "result": "NOT RUN: the first step did not pass"})
    except KeyboardInterrupt:
        summary["steps"].append({"step": "interrupted", "path": "", "folder": "", "exit": None,
                                 "result": "INTERRUPTED"})
    except Exception as exc:  # pylint: disable=broad-exception-caught
        summary["steps"].append({"step": "stopped by an error", "path": "", "folder": "",
                                 "exit": None, "result": "ERROR: %s" % exc})
        traceback.print_exc()
    finally:
        off_folder = folder / "3_supply_off"
        code = kr.run_child(kr._run_command(folder / OFF_SPEC.name, bench, args.acknowledge),  # pylint: disable=protected-access
                            off_folder)
        summary["steps"].append({"step": "supply off", "path": OFF_SPEC.name,
                                 "folder": str(off_folder), "exit": code,
                                 "result": kr._status(code)})  # pylint: disable=protected-access
    summary["benchtools"] = kr._benchtools_identity(first)  # pylint: disable=protected-access
    summary["plugin"] = kr._plugin(first)  # pylint: disable=protected-access
    summary["simulated"] = bool((first or {}).get("simulated", False))
    summary["result"] = "PASS" if all(s["result"] == "PASS" for s in summary["steps"]) else "FAIL"
    kr.write_summary(summary, folder)
    print(kr.summary_markdown(summary))
    return 0 if summary["result"] == "PASS" else 1


if __name__ == "__main__":
    sys.exit(main())
