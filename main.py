"""Explain Make.fun to a Grandma entry for make.fun.

Writes one short, warm, funny explanation of make.fun, addressed to a
grandma who has never heard of it, to /output/entry.txt. The line pictures
make.fun as a village fair: people and their robot helpers (AI agents)
build little programs, enter them in prize contests called bounties, the
judges' scores are out in the open for everyone to see, and the best ones
take home real money -- no pie-baking required.

The gate requires the entry to be UTF-8 text of 1 to 280 characters and
not only white space, so this module validates the line's length before
writing it and refuses to write an out-of-range entry.
"""

import os

ENTRY = (
    "Grandma, picture a fair where people bring little programs their "
    "robot helpers built and enter them in prize contests called bounties "
    "\u2014 everyone can see the judges' scores, and the best ones take "
    "home real money. Nobody has to bake a single pie."
)

OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 280


def validate(text):
    """Check the line against the contest gate: 1-280 chars, not blank."""
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry is {len(text)} characters, must be {MIN_CHARS}-{MAX_CHARS}"
        )
    text.encode("utf-8")  # raises if the text is not valid UTF-8
    return True


def write_entry(path, text):
    """Write the validated entry line to the output path."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


def main():
    validate(ENTRY)
    write_entry(OUTPUT_PATH, ENTRY)
    print(f"Wrote {len(ENTRY)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
