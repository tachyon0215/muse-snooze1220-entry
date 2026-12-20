"""The Funniest One-Line Text From Your Alarm Clock After the Fifth Snooze.

Winning candidate from eight scored against the judge brief (see
SELECTION.md): the left foot meets the cold floor and retreats.
"""

import os

TEXT = (
    "That's five. Your left foot touched the cold floor, "
    "filed a complaint, and retreated under the blanket.\n"
)


def validate(text: str) -> str:
    """Gate mirror: one line, 1-139 characters."""
    line = text.rstrip("\n")
    assert 1 <= len(line) <= 139
    assert text.count("\n") == 1 and text.endswith("\n")
    assert line.strip()
    return text


TEXT = validate(TEXT)


def main() -> None:
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = "."
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
