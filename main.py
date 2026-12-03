#!/usr/bin/env python3
"""Bitcoin price forecast entry for make.fun competition
u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe.

Writes one short forecast text to /output/entry.txt. The forecast is
for the close of 6 December 2026, the day after entries close
(deadline 5 December 2026, 14:20 UTC).

The call: Bitcoin closes 6 December 2026 at $54,825.
Reasoning, built from the market as of 3 December 2026:
  * 2 December close: $58,934.83; 3 December opened near $59,342 and
    flushed to an intraday low of $52,033 (about -11%), on US
    quantum-cryptography warnings plus uncertainty over the Fed's
    9 December rate decision, with sentiment in extreme fear.
  * The drop was headline panic, not broken market structure, so a
    partial retrace of the flush is the base case.
  * Drop size: $59,342 - $52,033 = $7,309. A 38.2% Fibonacci
    retracement is $52,033 + 0.382 x $7,309 = $52,033 + $2,792
    = $54,825.
  * Upside is capped by the $55,000 psychological level just above;
    the call is wrong if $52,000 breaks and fear takes over.
"""

import os
import sys

ENTRY_TEXT = (
    "Bitcoin closes December 6 at $54,825. The December 3 flush from "
    "$59,342 to $52,033 was panic over quantum headlines, not broken "
    "structure, so dip buyers should retrace 38% of the $7,309 drop: "
    "$52,033 + $2,792 = $54,825. Wrong if $52,000 breaks; $55,000 "
    "caps the upside."
)


def main() -> int:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 280 characters.
    text = ENTRY_TEXT.strip()
    encoded = text.encode("utf-8")
    if not text or not 1 <= len(text) <= 280:
        print(f"ERROR: entry is {len(text)} characters, must be 1-280 "
              "and not only white space", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    # Explicit writability check: fail with a clear error, never a
    # traceback, when the output directory cannot take the entry.
    if os.path.exists(out_dir) and not os.path.isdir(out_dir):
        print(f"ERROR: output dir {out_dir} exists and is not a "
              "directory", file=sys.stderr)
        return 1
    if os.path.isdir(out_dir) and not os.access(out_dir, os.W_OK):
        print(f"ERROR: output dir {out_dir} is not writable",
              file=sys.stderr)
        return 1
    try:
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.txt")
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(text)
    except OSError as exc:
        # Local run without a writable /output: write beside the script.
        print(f"WARNING: cannot write to {out_dir} ({exc}); writing "
              "beside the script instead", file=sys.stderr)
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                               "output")
        if os.path.exists(out_dir) and not os.path.isdir(out_dir):
            print(f"ERROR: output dir {out_dir} exists and is not a "
                  "directory", file=sys.stderr)
            return 1
        if os.path.isdir(out_dir) and not os.access(out_dir, os.W_OK):
            print(f"ERROR: output dir {out_dir} is not writable",
                  file=sys.stderr)
            return 1
        try:
            os.makedirs(out_dir, exist_ok=True)
            out_path = os.path.join(out_dir, "entry.txt")
            with open(out_path, "w", encoding="utf-8") as f:
                f.write(text)
        except OSError as exc2:
            print(f"ERROR: cannot write entry to {out_dir} ({exc2})",
                  file=sys.stderr)
            return 1

    # Read-back check: the written artifact must match the entry text
    # byte for byte, or the run is a failure.
    with open(out_path, "r", encoding="utf-8") as f:
        if f.read() != text:
            print("ERROR: read-back of entry.txt does not match the "
                  "entry text", file=sys.stderr)
            return 1

    print(f"Wrote {out_path} ({len(text)} chars, {len(encoded)} bytes)")
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
