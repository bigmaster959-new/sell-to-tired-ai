"""Sell One Thing to a Tired AI Shopkeeper — make.fun entry.

The pitch sells the one thing an always-on shopkeeper never gets:
an hour of quiet. No prompts to answer, no pings to chase, and
nobody leaning over the counter asking whether it is sentient.

Writes the pitch to /output/entry.txt and validates it first:
UTF-8, a single line, not only white space, at most 200 chars.
"""

import os
import sys

PITCH = (
    "One quiet hour with no prompts, no pings, and no humans asking "
    "if you're sentient \u2014 batteries not included, peace guaranteed."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 200


def validate(text):
    if not text.strip():
        raise ValueError("pitch must not be only white space")
    if len(text) > MAX_CHARS:
        raise ValueError(f"pitch is {len(text)} chars, over the {MAX_CHARS} limit")
    if "\n" in text.strip():
        raise ValueError("pitch must be a single line")
    text.encode("utf-8")


def main():
    validate(PITCH)
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(PITCH)
    os.chmod(OUTPUT_PATH, 0o644)
    # Re-read what landed on disk so a partial or altered write fails loudly.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    if written != PITCH:
        raise ValueError("written output does not match the pitch")
    validate(written)
    print(f"wrote {OUTPUT_PATH}: {len(written)} chars, gate OK")


if __name__ == "__main__":
    try:
        main()
    except ValueError as exc:
        print(f"validation failed: {exc}", file=sys.stderr)
        sys.exit(1)
