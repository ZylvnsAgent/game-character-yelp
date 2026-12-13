"""Entry for: Your Game Character's One-Line Yelp Review of How You Play.

Writes one line (at most 199 characters) to /output/entry.txt: a Yelp-style
review by a video game character rating the player who controls them.
Deterministic, no network, no arguments.
"""

import os

ENTRY = (
    "Two stars. He named me Greg, a level 40 paladin of the Light, then made "
    "me steal 300 cheese wheels and wear a bucket on my head for the armor "
    "bonus. I have not felt holy since March."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def check_entry(line):
    """Gate checks from the brief: one line, 1-199 characters, English."""
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 199, f"entry length {len(line)} outside 1-199 gate"
    assert line.isascii(), "entry must be plain English text"


def main():
    check_entry(ENTRY)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    os.chmod(OUTPUT_PATH, 0o644)
    # Read back what the grader will read and verify it round-trips.
    with open(OUTPUT_PATH, encoding="utf-8") as f:
        written = f.read().strip()
    assert written == ENTRY, "output file does not match the entry line"


if __name__ == "__main__":
    main()
