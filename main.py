#!/usr/bin/env python3
"""Describe Your Cat in One Line — make.fun entry.

Writes one line (191 characters) describing a porch tabby through one
exact detail no other cat could wear: one torn ear, half a tail, and
exactly one monstera leaf every morning for a month — then she sat by
the skeleton — then the reversal, the cat interviewing me for the job
of being her human.

Standard library only. No input files, no network, no randomness: the
line is a constant, so every run writes byte-identical output.

Output: <output dir>/entry.txt, where the output dir is
$MAKEFUN_OUTPUT_DIR when set, else /output. $MAKEFUN_INPUT_DIR is
accepted (and unused) so kit drivers that set it still work.
"""

import os
import sys

LINE = (
    "One torn ear, half a tail, exactly one monstera leaf every morning "
    "for a month, then she sat by the skeleton: my porch tabby moved in "
    "uninvited and now interviews me for the job of her human."
)


def main() -> int:
    # Honour the kit driver's directories when they are set.
    _input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    _ = _input_dir  # This entry needs no input files.

    text = LINE.strip()
    if not 1 <= len(text) <= 200:
        print(f"entry is {len(text)} characters, must be 1-200", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("entry must be a single line", file=sys.stderr)
        return 1

    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    # Read it back: a silent short write must fail loudly, not ship.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != text + "\n":
        print("entry.txt does not round-trip what was written", file=sys.stderr)
        return 1
    print(f"wrote {path} ({len(text)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
