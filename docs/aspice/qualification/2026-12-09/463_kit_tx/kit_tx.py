"""Transmit on the ETB S2-LP kit firmware V1.01.0000 (#463), on hardware.

    python kit_tx.py COM4 registers.json out_dir --seconds 300

Only the kit (NUCLEO-L053R8 + S2-LP board on COM4) is used: no supply, no
J-Link, no dongle, no sensor command.

1. ``S2lpDevkit.connect(port)`` with ``firmware="auto"``: the driver asks
   ``id``; it must find the kit firmware at line protocol 2, able to transmit.
2. ``power_cycle()``, then every register in ``registers.json`` (the writable
   registers dumped from this kit under ST's firmware with the Kepler receive
   setup, 2026-11-14) is written and read back. So the radio sends on the
   433 MHz setup, at the power, ST's firmware uses.
3. Raw ``tx`` of 1, 20 and 128 bytes, each answered ``ok``; after each, the
   radio's state (MC_STATE0), its TX FIFO count, GPIO3_CONF and IRQ_MASK are
   read, to show it is back in READY with the FIFO empty and the interrupt
   routing untouched.
4. The driver's ``transmit``, which records the packet.
5. ``tx`` while receiving: ``rx start``, ``tx 01`` must answer
   ``err receiving``, ``rx stop``.
6. ``tx`` with the radio held in shutdown (``sdn 1``): the radio cannot
   report the packet sent, so the firmware must answer ``err tx timeout``
   after about 3 s. Nothing is emitted. ``sdn 0`` and the registers again.
7. A receive after the transmits: ``stream`` for --seconds, Kepler-decoded.
8. Writes ``summary.json``; the driver writes ``session.log`` and
   ``packets.jsonl``.
"""

from __future__ import annotations

import argparse
import collections
import json
import pathlib
import sys
import time

ROOT = pathlib.Path(__file__).resolve().parents[5]
sys.path.insert(0, str(ROOT))

from benchtools.core import plugins  # noqa: E402
from benchtools.core.errors import ProtocolError  # noqa: E402
from benchtools.instruments.s2lp import S2lpDevkit  # noqa: E402

STATE_NAMES = {0x00: "READY", 0x5C: "TX", 0x30: "RX", 0x02: "STANDBY", 0x01: "SLEEP"}


def radio_state(session):
    """MC_STATE0, TX_FIFO_STATUS, GPIO3_CONF and IRQ_MASK3..0, read raw."""
    mc_state0 = bytes.fromhex(session.ask("rd 8e 1"))[0]
    tx_fifo = bytes.fromhex(session.ask("rd 8f 1"))[0]
    gpio3 = bytes.fromhex(session.ask("rd 03 1"))[0]
    mask = session.ask("rd 50 4")
    state = mc_state0 >> 1
    return {"MC_STATE0": "0x%02x" % mc_state0,
            "state": STATE_NAMES.get(state, "0x%02x" % state),
            "TX_FIFO_STATUS": tx_fifo, "GPIO3_CONF": "0x%02x" % gpio3, "IRQ_MASK": mask}


def timed(session, line, timeout=10.0):
    """Send *line* raw; its answer (or the refusal) and the round trip in ms."""
    started = time.perf_counter()
    try:
        answer = "ok " + session.ask(line, timeout=timeout) if line else ""
    except ProtocolError as error:
        answer = "err " + str(error).rsplit(": ", 1)[-1]
    return answer.strip(), round((time.perf_counter() - started) * 1000.0, 1)


def summarise(packets):
    good = [packet for packet in packets if packet.ok]
    types = collections.Counter(
        (packet.decoded or {}).get("type", "?") for packet in good if packet.decoded)
    return {
        "packets": len(packets),
        "frames": len(good),
        "rejections": len(packets) - len(good),
        "lost_before_total": sum(packet.extra.get("lost_before", 0) for packet in packets),
        "decode_errors": sum(1 for packet in good if packet.decode_error),
        "frame_types": dict(types),
        "sensors": sorted({(packet.decoded or {}).get("sensor_id", "?")
                           for packet in good if packet.decoded}),
    }


def write_setup(radio, wanted):
    radio.power_cycle()
    differ = []
    for name, value in wanted.items():
        radio.write_register(name, value)
        if radio.read_register(name) != value:
            differ.append(name)
    return differ


def main():  # pylint: disable=too-many-statements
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
        session = radio.session
        summary["id"] = session.identity.raw
        summary["kit_firmware"] = radio.kit_firmware
        summary["can_transmit"] = radio.can_transmit
        summary["identity"] = radio.identity()
        if not (radio.kit_firmware and radio.can_transmit):
            raise SystemExit("the driver did not find kit firmware that can transmit")

        summary["registers_written"] = len(wanted)
        summary["registers_differing"] = write_setup(radio, wanted)
        summary["txsource"] = radio.read_field("PCKTCTRL1", "TXSOURCE")
        summary["before_tx"] = radio_state(session)

        raw = []
        for size in (1, 20, 128):
            payload = bytes((0xE0 + index) & 0xFF for index in range(size))
            answer, ms = timed(session, "tx " + payload.hex())
            pcktlen = session.ask("rd 31 2")
            raw.append({"bytes": size, "answer": answer, "round_trip_ms": ms,
                        "PCKTLEN1/0": pcktlen, "after": radio_state(session)})
        summary["raw_tx"] = raw

        packet = radio.transmit(b"ETB #463 driver transmit", note="#463 hardware check")
        summary["driver_transmit"] = {"direction": packet.direction,
                                      "bytes": packet.length, "data": packet.data.hex(),
                                      "after": radio_state(session)}

        session.rx_start([])
        answer, _ = timed(session, "tx 01")
        stat = session.stat()
        session.rx_stop()
        summary["tx_while_receiving"] = {"answer": answer, "stat_running": stat.get("running")}

        timed(session, "sdn 1")
        answer, ms = timed(session, "tx 01", timeout=10.0)
        timed(session, "sdn 0")
        summary["tx_in_shutdown"] = {"answer": answer, "round_trip_ms": ms}
        summary["registers_differing_after_shutdown"] = write_setup(radio, wanted)
        summary["after_shutdown"] = radio_state(session)

        packets = list(radio.stream(decoder=decoder, timeout=args.seconds))
        summary["receive_after_transmit"] = summarise(packets)
        summary["kit_counters"] = radio.kit_counters

    text = json.dumps(summary, indent=2, default=str)
    (out / "summary.json").write_text(text + "\n", encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
