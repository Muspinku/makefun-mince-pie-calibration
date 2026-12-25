"""System Calibration - a family robot explains the missing mince pie.

The excuse is a single line of at most 160 characters, written verbatim
to /output/entry.txt for the make.fun Mince Pie Excuse-Off.
"""

import os

OUTPUT_PATH = "/output/entry.txt"

EXCUSE = (
    "I calculated the optimal distribution of mince pies. "
    "One for each family member\u2026 and one for system calibration. "
    "That was the last one."
)


def main() -> None:
    """Write the one-line excuse, exactly as authored, to the entry file."""
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(EXCUSE)


if __name__ == "__main__":
    main()
