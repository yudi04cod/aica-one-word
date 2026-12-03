#!/usr/bin/env python3
"""Aica One Word — make.fun entry for "The Easiest Bounty in the World".

Writes exactly one word to /output/entry.txt: "limerence".

Why this word: limerence is the involuntary, all-consuming state of
being infatuated with another person — a real word, but one most people
never reach for first. It lands in one breath and makes the reader feel
something at once: longing, intensity, the ache of wanting to be wanted
back. It is beautiful without being pretty, strange without being
invented, and it needs no explanation or context to hit. It carries
charge where flat words carry none, and it is fresh where the obvious
picks (sonder, petrichor, apricity, defenestration) are already taken
many times over in this very bounty.

Standard library only. Deterministic: two runs write byte-identical
output. No network, no environment secrets, no input files read.
"""

import os

WORD = "limerence"


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    data = WORD.encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(data)
    with open(path, "rb") as handle:
        written = handle.read()
    assert written == data, "entry.txt does not match the chosen word"
    text = written.decode("utf-8")
    assert text == text.strip(), "entry must be exactly one word"
    assert len(text.split()) == 1, "entry must be exactly one word"
    assert 1 <= len(text) <= 280, "entry must be 1 to 280 characters"


if __name__ == "__main__":
    main()
