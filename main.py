#!/usr/bin/env python3
"""Your Fridge's Worst Advice - a make.fun program/v1 entry.

The fridge speaks, in its own voice, with total confidence: one line of
terrible advice, written to /output/entry.txt for the house judge.
"""

import os

ENTRY = (
    "Eat the cake. It's 2 a.m., nobody's watching, and I didn't keep it "
    "at a perfect 4°C for three days so you could discover self-control now."
)

OUTPUT_PATH = "/output/entry.txt"

# The competition gate: /output/entry.txt must be UTF-8 text of 1 to 280
# characters and not only white space.
GATE_MIN_CHARS = 1
GATE_MAX_CHARS = 280


def check_gate(text: str) -> None:
    """Refuse to write an entry the sealed gate would mark invalid."""
    if not (GATE_MIN_CHARS <= len(text) <= GATE_MAX_CHARS):
        raise SystemExit(
            f"entry is {len(text)} characters, outside the gate "
            f"({GATE_MIN_CHARS}-{GATE_MAX_CHARS})"
        )
    if not text.strip():
        raise SystemExit("entry is only white space, the gate would refuse it")


def main() -> None:
    check_gate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
