"""Receive straight after transmitting, on the ETB S2-LP kit firmware (#463).

    python kit_tx_then_rx.py COM4 registers.json out_dir --seconds 300

#179 was a receive refused after a transmit in the same session. This run
sends three packets through the driver's ``transmit`` (1, 20 and 128 bytes)
and then, with no other command in between, receives with ``stream``.

1. ``S2lpDevkit.connect(port)``: the driver must find kit firmware at line
   protocol 2.
2. ``power_cycle()`` and the registers of ``registers.json`` written and read
   back, as in ``kit_tx.py``.
3. ``transmit`` of 1, 20 and 128 bytes.
4. ``stream(decoder=<Kepler>, timeout=--seconds)`` straight after.
5. Writes ``summary.json``; the driver writes ``session.log`` and
   ``packets.jsonl``.

Only the kit is used.
"""

from __future__ import annotations

import argparse
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[5]
sys.path.insert(0, str(ROOT))

from benchtools.core import plugins  # noqa: E402
from benchtools.instruments.s2lp import S2lpDevkit  # noqa: E402

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from kit_tx import summarise, write_setup  # noqa: E402


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("port")
    parser.add_argument("registers")
    parser.add_argument("out")
    parser.add_argument("--seconds", type=float, default=300.0)
    args = parser.parse_args()
    out = pathlib.Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    plugins.load_plugin(str(ROOT / "plugins" / "kepler"))
    decoder = plugins.decoder("kepler")
    wanted = json.loads(pathlib.Path(args.registers).read_text())
    summary = {"port": args.port, "seconds": args.seconds}

    with S2lpDevkit.connect(args.port, log_path=str(out / "session.log"),
                            packet_log=str(out / "packets.jsonl")) as radio:
        summary["identity"] = radio.identity()
        if not (radio.kit_firmware and radio.can_transmit):
            raise SystemExit("the driver did not find kit firmware that can transmit")
        summary["registers_differing"] = write_setup(radio, wanted)
        sent = []
        for size in (1, 20, 128):
            packet = radio.transmit(bytes(range(size)), note="#463 then receive")
            sent.append({"direction": packet.direction, "bytes": packet.length})
        summary["transmitted"] = sent
        packets = list(radio.stream(decoder=decoder, timeout=args.seconds))
        summary["receive_straight_after"] = summarise(packets)
        summary["kit_counters"] = radio.kit_counters

    text = json.dumps(summary, indent=2, default=str)
    (out / "summary.json").write_text(text + "\n", encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
