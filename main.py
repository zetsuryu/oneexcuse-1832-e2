"""One Line, One Excuse — entry #2.

Writes a single funny excuse sentence (at most 200 characters) for a game
studio that delayed its biggest game again, to /output/entry.txt.
"""

import os

LINE = (
    "We're delaying the game again because our lead actor recorded all "
    "40,000 lines of dialogue whispering, and the director only noticed "
    "at the wrap party."
)


def main():
    assert 1 <= len(LINE) <= 200, "entry must be 1-200 characters"
    assert LINE.strip(), "entry must not be only whitespace"
    assert "\n" not in LINE, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"wrote {len(LINE)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
