"""Your Fridge Writes Your Dating Profile.

Writes exactly one funny line -- the dating profile the fridge would
write about its owner, based on what is inside it -- to /output/entry.txt.
"""

import os

LINE = (
    "Looking for love: I come with three jars of mustard, wilted kale I'm "
    "'saving for later,' and a mystery container at the back that even I, "
    "the fridge, refuse to claim."
)


def main() -> None:
    # The gate requires 1-200 UTF-8 characters, not only whitespace.
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} characters"
    assert LINE.strip(), "line must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
