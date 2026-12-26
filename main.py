"""Write a guilty toaster's one-line excuse to /output/entry.txt."""

import os

LINE = (
    "Sorry, but after three years of frozen bagels crammed into slot two "
    "and a crumb tray you've never emptied, setting 7 felt like "
    "self-defence."
)


def main() -> None:
    # Gate: one line of 1-160 characters, not only white space.
    assert 1 <= len(LINE) <= 160
    assert "\n" not in LINE and LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
