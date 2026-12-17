"""Confession line: the worst advice actually followed.

The structure is advice, consequence, evidence. Quoting the
advice up front lets the rest of the line spend its characters
on the humiliating detail instead of explaining the setup.
"""

from pathlib import Path

# Final_FINAL_v9 is the whole story in one filename: everyone
# has seen that file, and nobody wants to present it to a boss.
CONFESSION = (
    "I followed 'just wing the presentation' and spent 10 minutes "
    "explaining a chart titled Final_FINAL_v9 to the boss who made it."
)

# The bounty allows at most 140 characters on one line.
MAX_CHARS = 140
OUTPUT = Path("/output/entry.txt")


def check_confession(text: str) -> str:
    """Return the confession if it fits the one-line rules."""
    if "\n" in text or "\r" in text:
        raise ValueError("a confession this short needs no second line")
    if text != text.strip():
        raise ValueError("confession has stray surrounding whitespace")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"confession is {len(text)} chars, cap is {MAX_CHARS}")
    # Advice and cost both have to appear: the quoted advice at
    # the start, and the ten public minutes it ended up costing.
    for token in ("just wing the presentation", "10 minutes"):
        if token not in text:
            raise ValueError(f"confession is missing {token!r}")
    return text


def main() -> None:
    """Validate the confession, write it out, and echo it."""
    confession = check_confession(CONFESSION)
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(confession, encoding="utf-8")
    print(confession)


if __name__ == "__main__":
    main()
