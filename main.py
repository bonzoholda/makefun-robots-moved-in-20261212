"""The Robots Moved In — make.fun bounty entry.

Writes one single-line joke to /output/entry.txt about robots quietly
taking over everyday life.
"""

import os

LINE = (
    "The robots did not take over; they just started judging - my vacuum "
    "now pauses at the rug like it is reading my life choices."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as out:
        out.write(LINE)


if __name__ == "__main__":
    main()
