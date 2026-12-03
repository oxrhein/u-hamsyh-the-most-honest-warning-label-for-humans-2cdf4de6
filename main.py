"""The Most Honest Warning Label for Humans entry.

Writes a single warning label for the box of a human being to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

The label reads like a real product warning, then the side effects
get painfully specific: crying at dog videos, replying "haha" while
sad, and the punch lands on the last word — charging the phone at 2%.
The label stays within the 25-word cap (22 words) and the 180-character gate.
"""

import os

ENTRY = (
    "WARNING: Contains one (1) human. Side effects include crying at dog "
    "videos, replying 'haha' while sad, and charging the phone at 2%."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
