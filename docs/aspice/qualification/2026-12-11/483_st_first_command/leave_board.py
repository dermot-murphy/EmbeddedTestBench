"""Leave ST's CLI firmware in a given state, then close the port (#483).

What an earlier session can leave behind when it ends without tidying up:

- ``partial TEXT``: TEXT sent with no line end, so it waits in the board's
  command line (its echo is read and dropped here, as a later session never
  sees it);
- ``receiving``: ``S2LPGetNBytes 20`` sent and never stopped, so the board is
  inside ST's receive loop, polling the port for ``S``;
- ``stop``: send ``S`` and print the answer, to end a receive left running.

Raw pyserial, every byte printed with its host time as Python's repr.

Usage: python leave_board.py COM4 partial|receiving|stop [TEXT]
"""

import sys
import time

import serial


def show(port, seconds):
    end = time.monotonic() + seconds
    while time.monotonic() < end:
        data = port.read(port.in_waiting or 1)
        if data:
            print("%.6f < %r" % (time.time(), data))


def main():
    port = serial.Serial(sys.argv[1], 115200, timeout=0.05)
    action = sys.argv[2]
    show(port, 0.3)
    if action == "partial":
        data = sys.argv[3].encode("ascii")
    elif action == "receiving":
        data = b"S2LPGetNBytes 20\n"
    elif action == "stop":
        data = b"S"
    else:
        raise SystemExit("unknown action %r" % action)
    print("%.6f > %r" % (time.time(), data))
    port.write(data)
    port.flush()
    show(port, 0.5)
    port.close()
    print("# closed")


if __name__ == "__main__":
    main()
