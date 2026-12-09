#!/usr/bin/env python3
"""Funniest "I'm Not a Robot" Proof Wins — entry program.

Writes one single-sentence proof of humanity to /output/entry.txt.
Deterministic: the sentence is hardcoded, no randomness, no network,
no model calls. Python 3.13 standard library only.
"""

import os

ENTRY = (
    "I mistype my own password every single morning, "
    "yet my thumb unlocks my phone while I'm still half asleep and drooling."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
