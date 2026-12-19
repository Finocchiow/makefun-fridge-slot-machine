#!/usr/bin/env python3
"""Disappointment Doesn't Restock.

One sentence, at most 180 characters: the message a smart fridge
sends to the family group chat after its door is opened for the
fourth time at 2 AM. The comedy is the fridge's verdict on the
midnight snack check — the leftovers have not respawned, so the
fourth visit is not hunger, only checking whether disappointment
restocks. Final wording locked after team peer review.

The judge reads the line from the output file, so the program
writes it to entry.txt under MAKEFUN_OUTPUT_DIR when set, else
/output when that directory exists, else ./output, and also prints
it. It reads no input, so it completes on empty stdin too.
"""

import os

LINE = (
    "2 AM, opening number four: the leftovers still haven't respawned, "
    "and at this point you're not hungry — you're just checking if "
    "disappointment restocks."
)


def output_dir() -> str:
    """Pick where entry.txt belongs, in the judge's order of preference."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return configured
    if os.path.isdir("/output"):
        return "/output"
    return "output"


def main() -> None:
    # Exactly one sentence, inside the character cap, on one line.
    assert 1 <= len(LINE) <= 180
    assert "\n" not in LINE
    assert LINE.count(".") == 1 and LINE.endswith(".")

    directory = output_dir()
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    os.chmod(path, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
