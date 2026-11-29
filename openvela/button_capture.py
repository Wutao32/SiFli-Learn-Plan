#!/usr/bin/env python3
"""Capture NSH button events for a fixed window.

Opens the CH340 port (which resets the board), waits for `nsh>`, starts the
`buttons` daemon, then prints all serial output for --duration seconds.
"""
from __future__ import annotations

import argparse
import sys
import time

import serial


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--port", default="/dev/ttyUSB0")
    ap.add_argument("--baud", type=int, default=1_000_000)
    ap.add_argument("--duration", type=float, default=300.0)
    ap.add_argument("--wait", type=float, default=45.0)
    args = ap.parse_args()

    s = serial.Serial(args.port, args.baud, timeout=0.3)
    s.setDTR(False)
    s.setRTS(False)
    s.reset_input_buffer()

    buf = b""
    deadline = time.time() + args.wait
    while time.time() < deadline:
        chunk = s.read(4096)
        if chunk:
            buf += chunk
            if b"nsh>" in buf:
                break
    sys.stdout.write(buf.decode("utf-8", "replace"))
    sys.stdout.flush()
    if b"nsh>" not in buf:
        print("ERROR: no NSH prompt", file=sys.stderr)
        s.close()
        return 1

    s.write(b"buttons\n")
    print("\n=== button capture started; press KEY1/KEY2 now ===", flush=True)
    end = time.time() + args.duration
    while time.time() < end:
        chunk = s.read(4096)
        if chunk:
            sys.stdout.write(chunk.decode("utf-8", "replace"))
            sys.stdout.flush()
    s.close()
    print("\n=== capture finished ===", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
