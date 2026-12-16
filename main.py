# SPDX-License-Identifier: MIT
"""Snooze excuse one-liner: write the entry to /output/entry.txt.

Gate: UTF-8, exactly one line, 1-120 characters.
Screened from 26 variants (see VARIANTS.md): dream-me is winning an
argument he would never win awake, so leaving would be betrayal.
"""

import os

MAX_CHARS = 120
ENTRY = (
    "Dream-me was mid-argument with my landlord and actually winning; "
    "I couldn't just walk out on him."
)


def entry_text() -> str:
    text = " ".join(ENTRY.split())
    assert "\n" not in text and "\r" not in text, "exactly one line"
    assert 1 <= len(text) <= MAX_CHARS, len(text)
    assert "actually winning" in text, "the impossible detail is the joke"
    assert text.endswith("walk out on him."), "loyalty twist lands last"
    return text


def main() -> None:
    text = entry_text()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)
    print(f"{len(text)} chars: {text}")


if __name__ == "__main__":
    main()
