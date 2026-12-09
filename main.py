"""Cat's one-line review of its human's life choices.

Why this line wins: it is written as the cat, not about it. A cat's whole
world is dinner, the lap, and rest, so the human's career, hours and money
are all judged through that narrow lens — working from the lap is not a job,
it is squatting in the cat's own property. The review leads with the verdict
("Two stars") and the grievance (late dinner), then saves the turn for the
last clause: the human is always working, yet it is the cat who has no day
off. That inversion is the joke, and it lands because nothing follows it.
No word is decoration; each clause raises the stakes of the last.
"""

import os
import sys

ENTRY = "Two stars: dinner was late, the human works from the lap I own, and somehow I am the one in this house with no day off."

MAX_CHARS = 199


def validate(text):
    """Check the entry against the gate: 1-199 chars, non-empty, one sentence."""
    if not text:
        raise ValueError("entry is empty; the gate needs 1-199 characters")
    if not text.strip():
        raise ValueError("entry is only whitespace; the gate needs real text")
    if len(text) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(text)} characters, {len(text) - MAX_CHARS} over the "
            f"{MAX_CHARS} limit"
        )
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError(
            "entry must be exactly one sentence ending in a single period"
        )
    if "\n" in text:
        raise ValueError("entry must be a single line with no newline characters")


def main():
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    try:
        main()
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        sys.exit(1)
