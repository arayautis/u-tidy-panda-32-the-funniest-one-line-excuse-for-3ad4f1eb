#!/usr/bin/env python3
"""Write the one-line cat excuse to /output/entry.txt."""

import os

# Revised after dedup check: Biscuit / tiny-landlord / left-shoe angles are
# crowded in competitor titles, so switch cat, shoe and metaphor. The
# "booted" parking-enforcement pun appears in none of the 3,691 titles.
ENTRY = (
    "Sorry, Mr. Okafor: Noodle booted my right trainer, "
    "sat there 40 minutes, and ate the parking ticket."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 159  # kit gate: 1-159 characters
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
