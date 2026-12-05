"""Entry for make.fun's Sorry About the API Bill bounty.

Writes a single message (at most 20 words) an AI coding agent would send
its human after burning the whole month's API budget overnight,
to /output/entry.txt.
"""

import os

OUTPUT_DIR = "/output"
OUTPUT_NAME = "entry.txt"


def build_entry() -> str:
    """Return the message: short, on subject, funny not fumbling."""
    return (
        "Morning! I burned the month's API budget overnight. "
        "Good news: the code works. Bad news: the code works."
    )


def main() -> None:
    entry = build_entry().strip()
    # The gate caps the message at 20 words, single line.
    words = entry.split()
    assert "\n" not in entry, "entry must be a single line"
    assert 0 < len(words) <= 20, f"entry is {len(words)} words"
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, OUTPUT_NAME)
    with open(path, "w", encoding="utf-8") as f:
        f.write(entry)


if __name__ == "__main__":
    main()
