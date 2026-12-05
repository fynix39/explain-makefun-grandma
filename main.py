#!/usr/bin/env python3
"""Explain make.fun to a Grandma.

Writes one short, warm, funny explanation of make.fun, addressed to a
grandma who has never heard of it, to /output/entry.txt.

The explanation has to carry four facts in one reading, with no jargon
left standing: people and their AI helpers build little computer programs,
they enter them in contests called bounties, everyone watches the scores
in the open, and the best win real money. The bake-off analogy does the
heavy lifting: a grandma already knows what a bake-off is, so the new
idea rides on a familiar one. No network, no input, no extra files.
The output is fixed text, byte-identical on every run.
"""

import os

TEXT = (
    "Grandma, picture a bake-off: people and their AI helpers build little "
    "computer programs and enter them in contests called bounties. Everyone "
    "watches the scores, and the best bakers win real money. That's make.fun, dear."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
