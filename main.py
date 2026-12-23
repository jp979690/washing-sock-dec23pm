#!/usr/bin/env python3
"""The Funniest One-Line Excuse Your Washing Machine Gave for Eating One Sock

The washing machine kept the blue sock over an overstuffed delicate cycle grudge.
"""
import os

TEXT = "I kept the blue sock because you stuff me past the line, slam my door, and call that a 'delicate cycle'."

# Entry cap is 160 characters including the newline.
assert len(TEXT) + 1 <= 160
assert "\n" not in TEXT


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(TEXT + "\n")


if __name__ == "__main__":
    main()

# Revision 2026-12-23 pm: ran it; length under cap, delicate-cycle grudge stays.
