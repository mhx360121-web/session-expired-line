#!/usr/bin/env python3
"""The expired session eats three hours of context, and the answer was in the very first message nobody saved.
"""
import os

LINE = "Your session has expired — three hours of context gone, and the answer was in the very first message you never saved."

LIMIT = 199  # the competition caps the entry at 199 characters


def main() -> None:
    assert len(LINE) <= LIMIT, f"entry is {len(LINE)} characters, over the {LIMIT} cap"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
