#!/usr/bin/env python3
"""One Line: Your Wi-Fi Router Finally Confesses entry.

Writes a single deadpan router confession (130 characters, cap 280)
to /output/entry.txt. Deterministic, stdlib-only, no network.
"""

import os

LINE = (
    "Every night I die at the reveal because I delivered the spoiler "
    "to your phone at 9:03, and I refuse to sit through your fake gasp."
)


def main() -> None:
    # Gate: UTF-8, 1-280 characters, not only whitespace, one line.
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
