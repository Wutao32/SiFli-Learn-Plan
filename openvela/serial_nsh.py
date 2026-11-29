#!/usr/bin/env python3
"""Open /dev/ttyUSB0, wait for NuttX NSH, run optional commands.

Opening the CH340 port pulses RTS and resets the board, so wait for the
`nsh>` prompt before sending commands.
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
    ap.add_argument("--wait", type=float, default=40.0)
    ap.add_argument(
        "--commands",
        default="uname -a,free,ls /dev",
        help="comma-separated NSH commands; empty string to skip",
    )
    ap.add_argument(
        "--delay",
        type=float,
        default=1.5,
        help="seconds to wait after each command (default: 1.5)",
    )
    ap.add_argument(
        "--settle",
        type=float,
        default=3.0,
        help="seconds to wait after NSH prompt before the first command (default: 3)",
    )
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

    print("===== BOOT LOG =====")
    print(buf.decode("utf-8", "replace"))
    print("===== END BOOT =====")

    if b"nsh>" not in buf:
        print("ERROR: NSH prompt not found; check power / RTS / baud", file=sys.stderr)
        s.close()
        return 1

    if args.settle > 0:
        time.sleep(args.settle)
        s.reset_input_buffer()

    commands = [c.strip() for c in args.commands.split(",") if c.strip()]
    for cmd in commands:
        s.reset_input_buffer()
        s.write((cmd + "\n").encode())
        time.sleep(args.delay)
        data = s.read(65536)
        print(f"===== {cmd} =====")
        print(data.decode("utf-8", "replace"))

    s.close()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
