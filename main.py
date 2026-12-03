#!/usr/bin/env python3
"""Bitcoin prediction for December 6 — single-line entry writer.

The call is frozen in the constants below: after the December 3 flush,
dip buyers retrace part of the drop and Bitcoin closes December 6 at
$54,825. Nothing here is fetched live; the program only renders the
frozen call and writes it to the entry file.
"""

import os
import sys

# --- the frozen call -------------------------------------------------------
CLOSE_DAY = "December 6"
FLUSH_DAY = "December 3"
TARGET = 54_825          # predicted close
FLUSH_TOP = 59_342       # where the flush started
FLUSH_BOTTOM = 52_033    # where the flush stopped
SLIDE = 7_309            # size of the drop
BOUNCE = 2_792           # retracement added back
INVALID_BELOW = 52_000   # call is wrong if this breaks
CAP = 55_000             # upside cap

OUT_DIR = os.environ.get("OUTPUT_DIR", "/output")
ENTRY_NAME = "entry.txt"


def render_call() -> str:
    """Render the prediction as one line."""
    opening = f"Bitcoin closes {CLOSE_DAY} at ${TARGET:,}."
    middle = (
        f"The {FLUSH_DAY} flush from ${FLUSH_TOP:,} to ${FLUSH_BOTTOM:,} "
        "was panic over quantum headlines, not broken structure, "
        f"so dip buyers should retrace 38% of the ${SLIDE:,} drop: "
        f"${FLUSH_BOTTOM:,} + ${BOUNCE:,} = ${TARGET:,}."
    )
    tail = f"Wrong if ${INVALID_BELOW:,} breaks; ${CAP:,} caps the upside."
    return " ".join([opening, middle, tail])


def check_output_dir(directory: str) -> None:
    """Make sure the output directory exists and accepts writes.

    Exits 1 with a clear message (no traceback) when the directory
    cannot be created or a probe file cannot be written inside it.
    """
    try:
        os.makedirs(directory, exist_ok=True)
    except OSError as err:
        print(f"check failed: cannot create output directory {directory}: {err}", file=sys.stderr)
        raise SystemExit(1)
    probe = os.path.join(directory, ".write-probe")
    try:
        with open(probe, "w", encoding="utf-8") as handle:
            handle.write("ok")
    except OSError as err:
        print(f"check failed: output dir {directory} is not writable: {err}", file=sys.stderr)
        raise SystemExit(1)
    finally:
        try:
            os.remove(probe)
        except OSError:
            pass


def main() -> int:
    text = render_call()
    check_output_dir(OUT_DIR)
    path = os.path.join(OUT_DIR, ENTRY_NAME)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    with open(path, "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != text:
        print(f"check failed: {path} does not match the rendered entry", file=sys.stderr)
        return 1
    print(f"Wrote {path} ({len(text)} chars, {len(text.encode('utf-8'))} bytes)")
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
