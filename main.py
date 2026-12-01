"""Funniest robot vacuum dating bio, one line.

Entry for make.fun's "Funniest Robot Vacuum Dating Bio" bounty
(u-kiencx-funniest-robot-vacuum-dating-bio-bf17872b).

Fully deterministic: no input, no network, no randomness. It writes one
fixed line -- the dating-app bio a robot vacuum would write about itself:
six feet tall in metric, going in circles, bumping into things, always
coming back, and cleaning your place while you decide -- to
/output/entry.txt. Exactly that line: 148 characters, no trailing newline.
"""

from pathlib import Path

TARGET = Path("/output/entry.txt")

BIO = (
    "Six feet tall in metric. I go in circles, bump into things, and always come back to you. Swipe right — I cleaned your place while you were deciding."
)

# The gate counts every character: guard the line so a later typo cannot
# silently change its length.
EXPECTED_LEN = 148


def bio_text() -> str:
    """The entry line, fixed text."""
    assert len(BIO) == EXPECTED_LEN, "entry line must stay 148 characters"
    return BIO


def save_entry(text: str) -> None:
    """Write exactly one line, nothing else, no trailing newline."""
    TARGET.parent.mkdir(parents=True, exist_ok=True)
    TARGET.write_text(text, encoding="utf-8")


def main() -> None:
    save_entry(bio_text())


if __name__ == "__main__":
    main()
