"""Write one funny, realistic, wholesome prediction about the world in 2030."""

import os

LINE = (
    "In 2030, your fridge will meal-plan, your car will self-park, "
    "your grandma will livestream both — and you'll still lose the TV remote."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, f"line must be 1-160 chars, got {len(LINE)}"
    assert "\n" not in LINE, "prediction must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
