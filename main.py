#!/usr/bin/env python3
"""One-line recipe for the perfect pancakes (make.fun entry).

The contest asks for a single line, at most 200 characters, that
someone could actually cook from: the flour-to-liquid ratio,
leavening plus acid, resting time, pan heat, the bubble cue for
flipping, and one memorable trick.

This entry's angle is restraint plus a hidden centre: the batter
is barely mixed so it stays lumpy and tall, and each cake gets a
dot of ricotta before the flip, so the middle sets custardy
instead of bready. The script validates the contest gate and
writes the line to /output/entry.txt (falling back to
./output/entry.txt when /output is not writable, e.g. locally).
"""

import os
import sys

LINE = (
    "Barely mix 125g flour, 2 tsp baking powder, \u00bd tsp soda, "
    "1 tbsp sugar, pinch salt, 180ml buttermilk, 1 egg, 1 tbsp oil; "
    "rest 10 min, fry medium-low, dot each with ricotta, "
    "flip when bubbles stay open."
)

MAX_CHARS = 200

# Every element the brief demands, as literal tokens, so a later
# edit cannot quietly drop part of the recipe from the sentence:
# ratio (125g/180ml), leavening (baking powder, soda), acid
# (buttermilk), rest, heat, flip cue, and the ricotta trick.
REQUIRED_TOKENS = [
    "125g flour",
    "180ml buttermilk",
    "baking powder",
    "soda",
    "rest 10 min",
    "medium-low",
    "bubbles stay open",
    "ricotta",
]


def validate(line: str) -> None:
    """Raise ValueError unless the line passes the contest gate."""
    if not line or line != line.strip():
        raise ValueError("line must be non-empty with no outer whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"line is {len(line)} chars, limit is {MAX_CHARS}")
    if not line.endswith("."):
        raise ValueError("entry should read as one complete sentence")
    missing = [token for token in REQUIRED_TOKENS if token not in line]
    if missing:
        raise ValueError(f"line is missing required detail: {missing}")


def output_path() -> str:
    """Prefer /output/entry.txt; fall back to ./output/entry.txt."""
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output/entry.txt"
    local = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
    os.makedirs(local, exist_ok=True)
    return os.path.join(local, "entry.txt")


def main() -> int:
    validate(LINE)
    path = output_path()
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(f"wrote {len(LINE)} chars to {path}")
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
