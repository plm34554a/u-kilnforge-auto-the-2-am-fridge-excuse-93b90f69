"""Write the one-line entry for The 2 AM Fridge Excuse."""

import os

LINE = (
    "Sorry, I stress-ate everything at 2 AM; "
    "my therapist calls it emotional defrosting."
)


def main() -> None:
    # Gate: one line, under 15 words, 1-100 characters.
    assert "\n" not in LINE and len(LINE.split()) < 15
    assert 1 <= len(LINE) <= 100
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
