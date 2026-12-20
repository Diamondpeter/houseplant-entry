"""Houseplant entry: one line from a plant that has quietly given up.

Writes a single deadpan line (1-160 characters) to /output/entry.txt.
The grievance is specific: watered only when guests are coming, so the
plant has stopped performing being loved for company.
"""

import os

LINE = (
    "You only water me when guests are coming, so I've stopped "
    "perking up for company — let them see how we live."
)


def main() -> None:
    # Gate: UTF-8, one line, 1-160 characters, not only whitespace.
    assert "\n" not in LINE and LINE.strip()
    assert 1 <= len(LINE) <= 160, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
