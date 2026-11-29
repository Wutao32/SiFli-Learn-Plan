#!/usr/bin/env python3
"""Run one NSH command and capture output for a fixed duration.

Useful for long-running commands such as `ostest`, where a fixed `read()`
after N seconds would miss output. The script waits for `nsh>`, sends the
command, streams output to stdout and a log file, then optionally sends
Ctrl-C and closes the port.

Opening the CH340 port pulses RTS and resets the board, so the script waits
for the NSH prompt first.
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
    ap.add_argument("--wait", type=float, default=40.0,
                    help="seconds to wait for the NSH prompt")
    ap.add_argument("--settle", type=float, default=3.0,
                    help="seconds to wait after the prompt before sending")
    ap.add_argument("--command", required=True, help="NSH command to run")
    ap.add_argument("--duration", type=float, default=300.0,
                    help="seconds to capture after sending the command")
    ap.add_argument("--output", default="", help="optional log file")
    ap.add_argument("--no-ctrl-c", action="store_true",
                    help="do not send Ctrl-C at the end")
    args = ap.parse_args()

    s = serial.Serial(args.port, args.baud, timeout=0.2)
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

    if b"nsh>" not in buf:
        print("ERROR: NSH prompt not found; check power/RTS/baud",
              file=sys.stderr)
        s.close()
        return 1

    print("===== BOOT =====")
    print(buf.decode("utf-8", "replace"))
    print("===== COMMAND =====")
    print(args.command)

    if args.settle > 0:
        time.sleep(args.settle)
        s.reset_input_buffer()

    log = open(args.output, "w", encoding="utf-8") if args.output else None
    if log:
        log.write(f"# command: {args.command}\n")
        log.write(buf.decode("utf-8", "replace"))
        log.write("\n# ---- command output ----\n")
        log.flush()

    s.write((args.command + "\n").encode())
    start = time.time()
    try:
        while time.time() - start < args.duration:
            chunk = s.read(4096)
            if not chunk:
                continue
            text = chunk.decode("utf-8", "replace")
            sys.stdout.write(text)
            sys.stdout.flush()
            if log:
                log.write(text)
                log.flush()
    except KeyboardInterrupt:
        print("\n[interrupted by user]")

    if not args.no_ctrl_c:
        s.write(b"\x03")
        time.sleep(0.5)
        tail = s.read(65536)
        if tail:
            text = tail.decode("utf-8", "replace")
            sys.stdout.write(text)
            if log:
                log.write(text)

    if log:
        log.close()
    s.close()
    print("\n===== END =====")
    if args.output:
        print(f"log: {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
