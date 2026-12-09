#!/usr/bin/env python3
"""ETH Tomorrow: Sharpest Price Call Wins.

Writes one price call on ETH for the next trading day (10 Dec 2026) to
/output/entry.txt.

The call is a fixed string embedded below: no network, no clock, no
randomness, so two runs write byte-identical text. The grader runs the
program with no network and requires deterministic output.

The call (180 chars): short ETH into the 10 Dec US November core CPI
print (13:30 UTC, forecast 2.9% y/y vs 2.6% prior), which keeps the Fed
hawkish after its December decision, while ETH is already down 14% in a
week. Invalidation is one exact price: $1,467, the 8 Dec high — a trade
above it proves the short wrong, with no range and no approximation.
"""

import os
import sys

CALL = (
    "Short ETH for Dec 10: November core CPI lands 13:30 UTC, forecast "
    "2.9% y/y vs 2.6% prior, keeping the Fed hawkish while ETH is down "
    "14% in a week. Wrong if ETH trades above $1,467."
)

MAX_LEN = 240


def output_dir():
    """First writable candidate: MAKEFUN_OUTPUT_DIR, else /output."""
    for cand in (os.environ.get("MAKEFUN_OUTPUT_DIR"), "/output"):
        if cand:
            try:
                os.makedirs(cand, exist_ok=True)
                probe = os.path.join(cand, ".write-test")
                with open(probe, "w") as f:
                    f.write("ok")
                os.remove(probe)
                return cand
            except OSError:
                continue
    fallback = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
    os.makedirs(fallback, exist_ok=True)
    return fallback


def main():
    if not 1 <= len(CALL) <= MAX_LEN:
        print("call is %d chars; gate allows 1-%d" % (len(CALL), MAX_LEN),
              file=sys.stderr)
        return 1
    if CALL.count("$1,467") != 1:
        print("call must name exactly one invalidation price", file=sys.stderr)
        return 1
    out = os.path.join(output_dir(), "entry.txt")
    with open(out, "w", encoding="utf-8") as f:
        f.write(CALL)
    os.chmod(out, 0o644)
    with open(out, encoding="utf-8") as f:
        written = f.read()
    if written != CALL:
        print("written file does not match the call", file=sys.stderr)
        return 1
    print(CALL)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
