#!/usr/bin/env python3
"""Midnight Toast Recipe Contest -- entry program.

Writes one short toast recipe (one slice of bread, four pantry
ingredients, fast steps) to /output/entry.txt. The sealed gate wants
UTF-8 text of 1 to 600 characters; the program checks its own text
against that gate before writing.

Run by the grader as `python3 -P -s /bot/main.py` with no network and
MAKEFUN_OUTPUT_DIR set. Deterministic: the same recipe every run.
"""

import os
import sys

# The recipe: hot honey peanut butter toast. Salty-sweet peanut butter
# melted into a thick sourdough slice, honey for shine, chilli crisp
# for a slow warmth, flaky salt as the finishing pop. Four pantry
# ingredients, about four minutes, no special equipment.
TEXT = (
    "Hot Honey Peanut Butter Toast\n"
    "Bread: one thick slice of sourdough, 2 cm thick.\n"
    "Four pantry ingredients: peanut butter 2 tbsp; honey 2 tsp; "
    "chilli crisp 1 tsp with its oil; flaky sea salt 1 big pinch.\n"
    "1. Toast till deep gold, edges crackling, 2-3 minutes.\n"
    "2. Spread peanut butter edge to edge while hot, so it melts "
    "glossy into every hole.\n"
    "3. Zigzag the honey over, spoon on chilli crisp and its red oil, "
    "finish with the salt.\n"
    "Crunch, then cream, sweetness, a slow chilli warmth - and the "
    "salt pops last. Four minutes, standing at the counter."
)

MAX_CHARS = 600


def check_text(text):
    """Apply the gate locally: UTF-8 text, 1..600 chars, not blank."""
    if not text or not text.strip():
        raise ValueError("entry text is empty")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "entry text is %d characters, over the %d cap"
            % (len(text), MAX_CHARS)
        )
    text.encode("utf-8")
    return text


def main():
    text = check_text(TEXT)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    os.chmod(path, 0o644)
    print(text)
    print("wrote %s (%d characters)" % (path, len(text)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
