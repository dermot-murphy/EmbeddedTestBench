"""Command line for the shaker: ``benchtools shaker``.

Runs against the simulated exciter and reference (``--resource sim://``, the
default). On hardware, ``-r`` is the frequency generator's port and the
reference comes from a device plugin, named with ``--plugin`` and
``--reference plugin=<name>`` and its options as ``key=value``.

Examples::

    benchtools shaker info
    benchtools shaker --amp-max 80 regulate 10 5.0
    benchtools shaker --amp-max 80 calibrate -f 10 50 -a 10 20 30 40 50 --save cal.json
    benchtools shaker -r COM14 on 10 30
    benchtools shaker -r COM14 off

``on``, ``regulate`` and ``calibrate`` move the exciter. Check what is mounted
on it first. ``on`` leaves it running until ``off`` or ``--on-limit``
seconds; the other commands stop it before they exit.

Traces to: SHAKER-FR-011, SHAKER-DD-CLI.
"""

from __future__ import annotations

import argparse
import json
import logging
import sys
import time
from typing import Any, Dict, List, Optional, Sequence

from ...core.errors import BenchToolsError
from ...core.plugins import load_plugin
from .constants import DEFAULT_AMP_MAX_PCT, DEFAULT_CHANNEL, DEFAULT_FREQ_RANGE_HZ, \
    DEFAULT_ON_LIMIT_S
from .shaker import Shaker

_EXIT_OK = 0
_EXIT_ERROR = 1
_EXIT_USAGE = 2


def _emit(payload: object, path: Optional[str]) -> None:
    text = json.dumps(payload, indent=2, sort_keys=True, default=str)
    print(text)
    if path:
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(text + "\n")


def _options(pairs: List[str]) -> Dict[str, Any]:
    """``key=value`` pairs as a dictionary; a value that is a number becomes one."""
    found: Dict[str, Any] = {}
    for pair in pairs:
        key, separator, value = pair.partition("=")
        if not separator or not key:
            raise ValueError("--reference takes key=value, not %r" % pair)
        try:
            found[key] = float(value) if "." in value else int(value)
        except ValueError:
            found[key] = value
    return found


def build_parser() -> argparse.ArgumentParser:
    """The argument parser."""
    parser = argparse.ArgumentParser(
        prog="benchtools shaker",
        description="Drive the shaker: an exciter on a frequency generator, regulated "
                    "on a reference accelerometer.",
        epilog="Use --resource sim:// (the default) for the simulated exciter. on, regulate "
               "and calibrate move the exciter.")
    parser.add_argument("-r", "--resource", default="sim://",
                        help="the generator (PICO2 Test Board) port, or sim:// (default)")
    parser.add_argument("--channel", type=int, default=DEFAULT_CHANNEL,
                        help="generator channel (default %d)" % DEFAULT_CHANNEL)
    parser.add_argument("--amp-max", type=float, default=DEFAULT_AMP_MAX_PCT,
                        help="highest amp setting, percent (default %g)" % DEFAULT_AMP_MAX_PCT)
    parser.add_argument("--freq-range", type=float, nargs=2, metavar=("LOW", "HIGH"),
                        default=list(DEFAULT_FREQ_RANGE_HZ),
                        help="frequencies allowed, Hz (default %g %g)" % DEFAULT_FREQ_RANGE_HZ)
    parser.add_argument("--on-limit", type=float, default=DEFAULT_ON_LIMIT_S,
                        help="seconds a start runs before it stops by itself (default %g)"
                             % DEFAULT_ON_LIMIT_S)
    parser.add_argument("--calibration", metavar="PATH", help="calibration file to start from")
    parser.add_argument("--measure", choices=("tone", "band"), default="tone",
                        help="regulate the tone at the frequency (default) or the band")
    parser.add_argument("--plugin", action="append", default=[], metavar="PATH",
                        help="load the device plugin in this folder (repeatable)")
    parser.add_argument("--reference", action="append", default=[], metavar="KEY=VALUE",
                        help="reference option, plugin=<name> first (repeatable)")
    parser.add_argument("--json", metavar="PATH", help="also write the result to PATH")
    parser.add_argument("-v", "--verbose", action="count", default=0)
    commands = parser.add_subparsers(dest="command", required=True)

    commands.add_parser("info", help="identify the generator and the reference")
    on = commands.add_parser("on", help="start a sine: frequency (Hz) and amp (percent)")
    on.add_argument("frequency", type=float)
    on.add_argument("amplitude", type=float)
    commands.add_parser("off", help="stop the generator channel")
    measure = commands.add_parser("measure", help="start, measure the reference, stop")
    measure.add_argument("frequency", type=float)
    measure.add_argument("amplitude", type=float)
    regulate = commands.add_parser("regulate", help="regulate to a velocity, then stop")
    regulate.add_argument("frequency", type=float)
    regulate.add_argument("velocity", type=float, help="target, mm/s RMS")
    regulate.add_argument("--tolerance", type=float, help="percent of the target")
    regulate.add_argument("--iterations", type=int, help="most measurements")
    regulate.add_argument("--hold", type=float, default=0.0,
                          help="seconds to hold and measure once reached")
    calibrate = commands.add_parser("calibrate", help="measure velocity against amp")
    calibrate.add_argument("-f", "--frequencies", type=float, nargs="+", required=True)
    calibrate.add_argument("-a", "--amplitudes", type=float, nargs="+", required=True)
    calibrate.add_argument("--save", metavar="PATH", help="write the calibration to PATH")
    return parser


def _run(shaker: Shaker, args: argparse.Namespace) -> Dict[str, Any]:
    if args.command == "info":
        return {"identity": shaker.identity(), "limits": shaker.limits, "state": shaker.state}
    if args.command == "on":
        return shaker.on(args.frequency, args.amplitude)
    if args.command == "off":
        return shaker.off()
    try:
        if args.command == "measure":
            shaker.on(args.frequency, args.amplitude)
            time.sleep(shaker.settle_s)
            return shaker.measure(args.frequency).as_dict()
        if args.command == "regulate":
            result: Dict[str, Any] = {"regulation": shaker.regulate(
                args.frequency, args.velocity, args.tolerance, args.iterations).as_dict()}
            if args.hold > 0 and result["regulation"]["reached"]:
                result["hold"] = shaker.hold(args.hold).as_dict()
            return result
        return shaker.calibrate(args.frequencies, args.amplitudes, args.save).as_dict()
    finally:
        shaker.off()


def main(argv: Optional[Sequence[str]] = None) -> int:
    """Entry point."""
    args = build_parser().parse_args(argv)
    logging.basicConfig(level=logging.WARNING if not args.verbose else logging.INFO,
                        format="%(levelname)-8s %(name)s: %(message)s")
    try:
        reference = _options(args.reference) if args.reference else None
    except ValueError as exc:
        print("error: %s" % exc, file=sys.stderr)
        return _EXIT_USAGE
    try:
        for folder in args.plugin:
            load_plugin(folder)
        shaker = Shaker.connect(args.resource, channel=args.channel, amp_max_pct=args.amp_max,
                                freq_range_hz=args.freq_range, on_limit_s=args.on_limit,
                                calibration=args.calibration, measure=args.measure,
                                reference=reference)
    except BenchToolsError as exc:
        print("error: could not connect to %s: %s" % (args.resource, exc), file=sys.stderr)
        return _EXIT_ERROR
    try:
        _emit(_run(shaker, args), args.json)
        return _EXIT_OK
    except (BenchToolsError, ValueError) as exc:
        print("error: %s" % exc, file=sys.stderr)
        return _EXIT_ERROR
    finally:
        if args.command == "on":
            shaker.detach()          # leave it running, as asked, until its on-limit
        else:
            shaker.close()


if __name__ == "__main__":  # pragma: no cover
    sys.exit(main())
