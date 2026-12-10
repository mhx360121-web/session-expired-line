#!/usr/bin/env python3
"""One-line entry: the session-expired message that hurts.

Anyone who has lost a long conversation to an expired session knows
the particular sting: hours of context vanish, and the one answer
you needed was sitting in the very first message all along. This
script writes that single line to entry.txt for the bounty.
It uses only the Python standard library.
"""

import os

# The entry itself, kept verbatim. It has to stay within the
# 199-character cap set by the competition.
LINE = "Your session has expired — three hours of context gone, and the answer was in the very first message you never saved."

# Hard limit imposed by the competition rules.
LIMIT = 199


def normalize(text: str) -> str:
    """Strip surrounding whitespace before measuring length.

    The constant as stored needs no trimming, but validating the
    cleaned form guards against accidental padding in future edits.
    """
    return text.strip()


def main() -> None:
    # Fail early and loudly if the line ever grows past the cap,
    # rather than emitting an entry that would be disqualified.
    cleaned = normalize(LINE)
    assert len(cleaned) <= LIMIT, (
        f"entry is {len(cleaned)} characters, over the {LIMIT} cap"
    )
    # make.fun reads the result from /output by default; the
    # environment variable lets me point it elsewhere for testing.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # Write the original LINE exactly as defined above.
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
