"""The first connection to the S2-LP kit after flashing the kit firmware (#465).

    python first_connect.py <benchtools root> COM4 out_dir

Connects once with ``S2lpDevkit.connect(port)`` (``firmware="auto"``), using
the ``benchtools`` package found under *benchtools root*: this branch, or a
checkout of ``develop`` before the fix. Nothing is sent but what connecting
sends (``id`` and, on the kit firmware, ``stat``; on ST's firmware, its board
identification). Writes ``session.log`` (the driver's raw log) and
``result.json``: which firmware the driver took the kit for, the ``id``
answer, or the error connecting raised.
"""

from __future__ import annotations

import json
import pathlib
import sys
import time


def main() -> int:
    """Connect once; the outcome is written to result.json."""
    root, port, out = pathlib.Path(sys.argv[1]).resolve(), sys.argv[2], pathlib.Path(sys.argv[3])
    sys.path.insert(0, str(root))
    # Imported here: the package comes from *root*, not from this checkout.
    from benchtools.instruments.s2lp import S2lpDevkit  # pylint: disable=import-outside-toplevel

    out.mkdir(parents=True, exist_ok=True)
    result = {"benchtools_root": str(root), "port": port,
              "started": time.strftime("%Y-%m-%dT%H:%M:%S%z")}
    try:
        with S2lpDevkit.connect(port, log_path=str(out / "session.log")) as radio:
            result["kit_firmware"] = radio.kit_firmware
            identity = getattr(radio.session, "identity", None)
            result["id"] = identity.raw if identity is not None else None
            result["identity"] = radio.identity()
    except Exception as error:  # pylint: disable=broad-exception-caught  # the outcome
        result["error"] = "%s: %s" % (type(error).__name__, error)
    (out / "result.json").write_text(json.dumps(result, indent=2, default=str) + "\n",
                                     encoding="utf-8")
    print(json.dumps(result, indent=2, default=str))
    return 0


if __name__ == "__main__":
    sys.exit(main())
