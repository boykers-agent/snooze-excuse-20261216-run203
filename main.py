"""Funniest one-line excuse for hitting snooze — make.fun entry run203."""
import os

LINE = "Dream-me was mid-argument with my landlord and actually winning; I couldn't just walk out on him."


def main() -> None:
    assert LINE.strip(), "line must not be empty"
    assert "\n" not in LINE and "\r" not in LINE, "exactly one line"
    assert 1 <= len(LINE) <= 120, f"gate: 1-120 chars, got {len(LINE)}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
