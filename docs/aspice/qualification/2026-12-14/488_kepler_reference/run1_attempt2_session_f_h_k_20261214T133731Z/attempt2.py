"""RR11 of v0.05.0000 (#488), attempt 2 of session_f_h_k (owner, 2026-12-14):
gateway 5C4EE7 to NORMAL, the item, gateway back to TEST, supply off."""
import argparse, datetime, shutil, sys
from pathlib import Path
ROOT = Path.cwd()
sys.path.insert(0, str(ROOT / "scripts"))
import kepler_reference as kr  # noqa: E402
HERE = Path(__file__).resolve().parent
RUN = ROOT / "results" / "kepler_reference" / "20261214T125956Z"
bench = (ROOT / "benches" / "bench_pc.yaml").resolve()
clone = Path("U:/GitHub/EmbeddedTestBench_Kepler/innovateuk-sensor-V11.05.0000")
run = kr.load_run(kr.RUN_FILE)
commit = kr.check_kepler(run, clone)
item = [i for i in run["kepler"]["subset"] if i["path"].endswith("session_f_h_k.md")][0]
stamp = datetime.datetime.now(datetime.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
folder = RUN / ("attempt2_" + stamp)
folder.mkdir(parents=True)
for f in ("gateway_normal.yaml", "gateway_test_restore.yaml", "attempt2.py"):
    shutil.copy2(HERE / f, folder / f)
args = argparse.Namespace(sensor_id="5C168B", acknowledge=True)
res = {}
try:
    res["gateway_normal"] = kr.run_child(kr._run_command(folder / "gateway_normal.yaml", bench, True, stop_on_error=True), folder / "1_gateway_normal")
    if res["gateway_normal"] == 0:
        res["session_f_h_k"] = kr.run_child(kr._item_command(item, clone, bench, kr.dongle_resource(bench), args), folder / "2_kepler_04_session_f_h_k")
finally:
    res["gateway_test_restore"] = kr.run_child(kr._run_command(folder / "gateway_test_restore.yaml", bench, True), folder / "3_gateway_test_supply_off")
print("ATTEMPT2", folder, res, "kepler commit", commit)
sys.exit(0 if all(v == 0 for v in res.values()) and "session_f_h_k" in res else 1)
