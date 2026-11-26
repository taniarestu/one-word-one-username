#!/usr/bin/env python3
"""One Word, One Username, One Reward.

Writes our own make.fun username, one word and nothing else,
to /output/entry.txt.
"""

import os

USERNAME = "taniarestu"  # our own make.fun handle, 10 chars, one word


def main() -> None:
    # The gate wants 1-30 characters, UTF-8, not only whitespace.
    assert 1 <= len(USERNAME) <= 30
    assert USERNAME == USERNAME.strip() and " " not in USERNAME
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(USERNAME)


if __name__ == "__main__":
    main()
