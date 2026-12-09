"""The review round 1 build of kit firmware V1.01.0000 (#463), on hardware.

    python kit_tx_r1.py COM4 registers.json out_dir --seconds 180

The short checks of ``kit_tx.py`` again, on the build that restores the packet
length and refuses ``tx`` in shutdown and out of READY. Only the kit is used.

1. Connect, ``power_cycle()``, the registers of ``registers.json`` written and
   read back; PCKTLEN1/0 as that setup leaves it is recorded.
2. Raw ``tx`` of 1, 20 and 128 bytes: each ``ok``, with PCKTLEN1/0, the state,
   the TX FIFO count, GPIO3_CONF and IRQ_MASK read after.
3. The driver's ``transmit``; its configured length is unchanged.
4. ``tx`` while receiving: ``err receiving``.
5. ``tx`` with ``sdn 1``: ``err shutdown`` at once; the driver's ``transmit``
   the same, raised as an ``InstrumentError``. Then ``sdn 0`` and the
   registers again.
6. ``cmd 61`` (RX), then ``tx``: ``err not ready``, and the driver's
   ``transmit`` the same; ``cmd 62`` (READY), which does not leave RX, then
   ``tx``: still ``err not ready``; ``cmd 67`` (SABORT), then ``tx``: ``ok``.
7. A receive straight after: ``stream`` for --seconds, Kepler-decoded.
8. ``summary.json``; the driver writes ``session.log`` and ``packets.jsonl``.
"""

from __future__ import annotations

import argparse
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[5]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))

from benchtools.core import plugins  # noqa: E402
from benchtools.core.errors import InstrumentError  # noqa: E402
from benchtools.instruments.s2lp import S2lpDevkit  # noqa: E402
from kit_tx import radio_state, summarise, timed, write_setup  # noqa: E402


def driver_transmit(radio, data):
    """The driver's transmit: what it recorded, or the error it raised."""
    try:
        packet = radio.transmit(data, note="#463 review round 1")
        return {"sent": packet.length}
    except InstrumentError as error:
        return {"error": str(error)}


def main():  # pylint: disable=too-many-statements
    parser = argparse.ArgumentParser()
    parser.add_argument("port")
    parser.add_argument("registers")
    parser.add_argument("out")
    parser.add_argument("--seconds", type=float, default=180.0)
    args = parser.parse_args()
    out = pathlib.Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    plugins.load_plugin(str(ROOT / "plugins" / "kepler"))
    decoder = plugins.decoder("kepler")
    wanted = json.loads(pathlib.Path(args.registers).read_text())
    summary = {"port": args.port, "seconds": args.seconds}

    with S2lpDevkit.connect(args.port, log_path=str(out / "session.log"),
                            packet_log=str(out / "packets.jsonl")) as radio:
        session = radio.session
        summary["id"] = timed(session, "id")[0]
        summary["can_transmit"] = radio.can_transmit
        summary["registers_differing"] = write_setup(radio, wanted)
        summary["pcktlen_setup"] = session.ask("rd 31 2")
        raw = []
        for size in (1, 20, 128):
            answer, took = timed(session, "tx " + bytes(range(size)).hex())
            raw.append({"bytes": size, "answer": answer, "round_trip_ms": took,
                        "PCKTLEN1/0_after": session.ask("rd 31 2"),
                        "after": radio_state(session)})
        summary["raw_tx"] = raw
        length_before = radio._payload_length  # pylint: disable=protected-access
        summary["driver_transmit"] = driver_transmit(radio, b"ETB #463 review round 1")
        summary["driver_length_unchanged"] = (
            radio._payload_length == length_before)  # pylint: disable=protected-access
        summary["pcktlen_after_driver"] = session.ask("rd 31 2")

        session.rx_start([])
        summary["tx_while_receiving"] = timed(session, "tx 01")
        session.rx_stop()

        session.ask("sdn 1")
        answer, took = timed(session, "tx 01")
        summary["tx_in_shutdown"] = {"answer": answer, "round_trip_ms": took}
        summary["driver_in_shutdown"] = driver_transmit(radio, b"x")
        summary["registers_differing_after_shutdown"] = write_setup(radio, wanted)

        summary["cmd_rx"] = timed(session, "cmd 61")[0]
        summary["state_after_cmd_rx"] = radio_state(session)["state"]
        summary["tx_not_ready"] = timed(session, "tx 01")
        summary["driver_not_ready"] = driver_transmit(radio, b"x")
        summary["cmd_ready"] = timed(session, "cmd 62")[0]
        summary["tx_after_ready"] = timed(session, "tx 01")
        summary["cmd_abort"] = timed(session, "cmd 67")[0]
        summary["tx_after_abort"] = timed(session, "tx 01")
        summary["after"] = radio_state(session)

        packets = list(radio.stream(decoder=decoder, timeout=args.seconds))
        summary["receive_after_transmit"] = summarise(packets)
        summary["kit_counters"] = radio.kit_counters

    text = json.dumps(summary, indent=2, default=str)
    (out / "summary.json").write_text(text + "\n", encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
