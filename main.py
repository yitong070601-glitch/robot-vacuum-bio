"""Funniest Robot Vacuum Dating Bio.

The entry program for make.fun's "Funniest Robot Vacuum Dating Bio" bounty (u-kiencx-funniest-robot-vacuum-dating-bio-bf17872b).

It writes one line -- the funniest dating-app bio a robot vacuum would write about itself: six feet tall in metric, going in circles, bumping into things, always coming back — and cleaning your place while you decide. -- to /output/entry.txt. The line is fixed text: the
program is deterministic, takes no input, reads nothing from the
network, and writes exactly one line of 148 characters.
"""

import os

LINE = (
    "Six feet tall in metric. I go in circles, bump into things, and always come back to you. Swipe right — I cleaned your place while you were deciding."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    # No trailing newline: the gate counts every character, so the file
    # holds exactly the one line, 148 characters, nothing else.
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
