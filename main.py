#!/usr/bin/env python3
"""Write one loading-screen tip for real life to /output/entry.txt.

Adulthood is mostly preparing for a version of yourself who then
refuses to cooperate. This program captures that in a single tip:
the virtuous Sunday meal-prep, the Wednesday takeout, and the four
identical containers quietly witnessing it all.
"""

import os

TIP = (
    "Tip: Meal-prep on Sunday so Wednesday-you can eat takeout "
    "beside four identical containers of regret."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(TIP)


if __name__ == "__main__":
    main()
