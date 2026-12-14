"""The S2-LP kit's first connection with ST's banner left in the serial buffer (#465).

    python banner_in_buffer.py <benchtools root> COM4 <STM32_Programmer_CLI> \
        <ST backup .bin> <kit firmware .bin> out_dir

Makes on purpose the condition seen by chance on 2026-12-09: the end of ST's
start-up banner unread in the serial buffer when the driver asks ``id`` of
the freshly flashed kit firmware.

1. The driver's serial port is opened, and nothing is read from it.
2. ST's CLI firmware is written from the backup and the board reset
   (``-w <backup> 0x08000000 -v -rst``): it prints its banner into the open
   port.
3. The kit firmware is written and the board reset (``... -v -rst``).
4. ``initialise()`` over the same port, with ``firmware="auto"``: the probe
   runs with the banner still waiting.

Uses the ``benchtools`` package under *benchtools root*: this branch, or a
checkout of ``develop`` before the fix. Writes ``session.log`` (the driver's
raw log), ``programmer.txt`` and ``result.json``. The kit is left on the kit
firmware.
"""

from __future__ import annotations

import json
import pathlib
import subprocess
import sys
import time


def program(cli: str, image: str, log) -> bool:
    """Write *image* at 0x08000000, verify it and reset; True if verified."""
    done = subprocess.run([cli, "-c", "port=SWD", "mode=UR", "-w", image, "0x08000000",
                           "-v", "-rst"], capture_output=True, text=True,
                          errors="replace", check=False)
    log.write("$ %s -w %s\n%s\n" % (cli, image, done.stdout))
    return "Download verified successfully" in done.stdout


def main() -> int:
    """Run the steps above; the outcome is written to result.json."""
    root, port, cli, backup, kit, out = sys.argv[1:7]
    out_dir = pathlib.Path(out)
    out_dir.mkdir(parents=True, exist_ok=True)
    sys.path.insert(0, str(pathlib.Path(root).resolve()))
    # Imported here: the package comes from *root*, not from this checkout.
    from benchtools.instruments.s2lp import S2lpDevkit  # pylint: disable=import-outside-toplevel

    result = {"benchtools_root": root, "port": port,
              "started": time.strftime("%Y-%m-%dT%H:%M:%S%z")}
    radio = S2lpDevkit.connect(port, log_path=str(out_dir / "session.log"), initialise=False)
    try:
        radio.session.transport.open()
        with open(out_dir / "programmer.txt", "w", encoding="utf-8") as log:
            result["st_written"] = program(cli, backup, log)
            time.sleep(2.0)
            result["kit_written"] = program(cli, kit, log)
        time.sleep(1.0)
        try:
            radio.initialise()
            result["kit_firmware"] = radio.kit_firmware
            identity = getattr(radio.session, "identity", None)
            result["id"] = identity.raw if identity is not None else None
            result["identity"] = radio.identity()
        except Exception as error:  # pylint: disable=broad-exception-caught  # the outcome
            result["error"] = "%s: %s" % (type(error).__name__, error)
    finally:
        radio.close()
        radio.session.transport.close()
    (out_dir / "result.json").write_text(json.dumps(result, indent=2, default=str) + "\n",
                                         encoding="utf-8")
    print(json.dumps(result, indent=2, default=str))
    return 0


if __name__ == "__main__":
    sys.exit(main())
