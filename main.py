#!/usr/bin/env python3
"""The Funniest One-Line Resignation Letter — a cron job quits.

Writes one line (at most 140 characters) to /output/entry.txt.
The line is the resignation letter of a cron job that has fired every
minute since March and just received its performance review.
"""
import os

LETTER = (
    "I have fired every minute since March. "
    "My performance review says I need to be more reliable."
)


def check_letter(text):
    """The gate: one line, 1 to 140 characters, not only whitespace."""
    assert isinstance(text, str), "letter must be text"
    assert "\n" not in text and "\r" not in text, "letter must be a single line"
    assert 1 <= len(text) <= 140, "letter must be 1 to 140 characters"
    assert text.strip(), "letter must not be only whitespace"
    # The judge brief forbids quotation marks around the whole letter.
    assert not (text.startswith('"') and text.endswith('"')), \
        "letter must not be wrapped in quotation marks"


def write_letter(text):
    check_letter(text)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


def main():
    write_letter(LETTER)
    print(f"wrote {len(LETTER)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
