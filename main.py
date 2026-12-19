#!/usr/bin/env python3
"""Hope Is a Slot Machine.

One sentence, at most 280 characters: the message a smart fridge
sends to the family group chat after its door is opened for the
fourth time at 2 AM. The comedy is the gambler's logic of the
midnight snack check — the leftovers have not changed since visit
three, yet the handle gets pulled again on the chance that this
time the fridge pays out.

The judge reads the line from the output file, so the program
writes it to entry.txt under MAKEFUN_OUTPUT_DIR when set, else
/output when that directory exists, else ./output, and also prints
it. It reads no input, so it completes on empty stdin too.
"""

import os

LINE = (
    "Family, 2 AM visit four: the leftovers still haven't "
    "respawned, but hope keeps pulling my handle like a slot machine."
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
    assert 1 <= len(LINE) <= 280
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
