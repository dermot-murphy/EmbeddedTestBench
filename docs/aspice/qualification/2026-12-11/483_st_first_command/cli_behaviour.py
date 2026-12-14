"""How ST's CLI firmware treats line ends, partial lines and its echo (#483).

Raw pyserial, no benchtools: every byte the board sends is written to the
output with the host time it was read, as Python's repr, so a missing or extra
line end is visible.

Usage: python cli_behaviour.py COM4 > cli_behaviour.txt
"""

import sys
import time

import serial


def read_for(port, seconds):
    """Every byte received in *seconds*, as (time, bytes) chunks."""
    chunks = []
    end = time.monotonic() + seconds
    while time.monotonic() < end:
        data = port.read(port.in_waiting or 1)
        if data:
            chunks.append((time.time(), data))
    return chunks


def step(port, title, data, wait=0.5):
    """Send *data* as it is and print what comes back within *wait* seconds."""
    print("## %s" % title)
    print("%.6f > %r" % (time.time(), data))
    port.write(data)
    port.flush()
    chunks = read_for(port, wait)
    for when, chunk in chunks:
        print("%.6f < %r" % (when, chunk))
    print("   all: %r" % b"".join(chunk for _, chunk in chunks))
    print()


def main():
    port = serial.Serial(sys.argv[1], 115200, timeout=0.05)
    print("# opened %s" % sys.argv[1])
    for when, chunk in read_for(port, 0.5):
        print("%.6f < (before anything) %r" % (when, chunk))
    print()
    step(port, "X1 an empty line", b"\n")
    step(port, "X2 'id' with no line end: is the echo sent per character?", b"id")
    step(port, "X3 the line end that completes it", b"\n")
    step(port, "X4 a lone 'S' with no line end", b"S")
    step(port, "X5 then the first ST command, whole", b"SdkEvalRfboardIdentification 0\n")
    step(port, "X6 a line end after a partial 'abc'", b"abc")
    step(port, "X6b", b"\n")
    step(port, "X7 'id' and the ST command back to back", b"id\nSdkEvalRfboardIdentification 0\n")
    step(port, "X8 a carriage return alone", b"\r")
    step(port, "X9 'id' ended by CR LF", b"id\r\n")
    step(port, "X10 the ST command ended by CR", b"SdkEvalRfboardIdentification 0\r")
    port.close()
    print("# closed")


if __name__ == "__main__":
    main()
