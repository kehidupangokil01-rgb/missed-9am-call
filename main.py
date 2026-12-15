#!/usr/bin/env python3
"""Print the one-line entry for the Missed the 9 AM Call bounty."""
import os

ENTRY = (
    "Sorry — I joined at 9:00, muted, camera off, and presented all 14 "
    "slides to my own empty room."
)


def main() -> None:
    # Deliverable: one line, written verbatim to entry.txt.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
