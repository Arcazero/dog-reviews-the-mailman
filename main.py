#!/usr/bin/env python3
"""The Dog Reviews the Mailman.

Writes one line -- a funny one-line review a dog gives the mailman --
to /output/entry.txt.
"""

import os

LINE = "One star. He posts letters through my door every day, smells of a hundred other dogs, and has never once addressed a single one to me."


def main() -> None:
    # Gate: the bounty only accepts a single line of 1-200 chars.
    assert 1 <= len(LINE) <= 200, f"entry line is {len(LINE)} chars, must be 1-200"
    assert "\n" not in LINE, "entry line must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
