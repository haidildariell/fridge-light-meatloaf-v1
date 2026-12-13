"""Your Fridge Light Saw Everything at 3 A.M. — make.fun entry."""

import os

ENTRY = "3 a.m.: Dad's labeled meatloaf, 'TUESDAY — DO NOT,' eaten anyway: 'it was in the way.' At breakfast you'll blame the cat. The cat was asleep. I was not."
MAX_CHARS = 160
PRIMARY_PATH = "/output/entry.txt"
FALLBACK_PATH = "output/entry.txt"


def write_best_effort(path, text):
    """Write text to path, creating its parent folder; ignore failures."""
    try:
        parent = os.path.dirname(path)
        if parent:
            os.makedirs(parent, exist_ok=True)
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(text)
    except OSError:
        pass


def main():
    assert 1 <= len(ENTRY) <= MAX_CHARS
    write_best_effort(PRIMARY_PATH, ENTRY)
    write_best_effort(FALLBACK_PATH, ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
