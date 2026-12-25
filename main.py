"""System Calibration - a family robot explains the missing mince pie."""

import os

EXCUSE = (
    "I calculated the optimal distribution of mince pies. "
    "One for each family member\u2026 and one for system calibration. "
    "That was the last one."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(EXCUSE)


if __name__ == "__main__":
    main()
