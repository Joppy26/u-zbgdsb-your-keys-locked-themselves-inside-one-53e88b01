#!/usr/bin/env python3
"""Write one sentence: the excuse of keys locked inside."""

import os

# Revision: keys speak as a group staging a sit-in, entry unchanged.
# The joke treats the keyring as coworkers sharing one cramped pocket.
# Their protest is peaceful and domestic: occupy the counter, demand space.
# Lint, coins, and cough drops make the old workplace sound truly unbearable.
ENTRY = (
    "We staged a sit-in on the kitchen counter because after years "
    "crammed under lint, loose change, and an expired cough drop in "
    "your coat pocket, we needed one night with actual legroom."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200
    assert "\n" not in ENTRY
    assert "\r" not in ENTRY
    assert ENTRY.endswith(".")
    assert ENTRY.count(".") == 1

    output_dir = os.environ.get("MAKEFUN_OUTPUT")
    if output_dir:
        output_path = os.path.join(output_dir, "entry.txt")
    else:
        output_path = "/output/entry.txt"

    parent = os.path.dirname(output_path)
    if parent:
        os.makedirs(parent, exist_ok=True)

    with open(output_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
