#!/usr/bin/env python3
"""Check each input line for properly nested (), [] and {} pairs.

Only those six ASCII bytes matter.  Every other byte -- letters,
digits, spaces, quotes, backslashes, comment markers, angle
brackets, a byte-order mark, NUL bytes, and the bytes of any
multi-byte character such as an emoji -- is ignored.
"""

import os
from pathlib import Path

OPEN_TO_CLOSE = {0x28: 0x29, 0x5B: 0x5D, 0x7B: 0x7D}  # ( [ {
CLOSERS = frozenset(OPEN_TO_CLOSE.values())


def is_balanced(line: bytes) -> bool:
    """Return True when the brackets in *line* nest correctly."""
    stack: list[int] = []
    for byte in line:
        expected_close = OPEN_TO_CLOSE.get(byte)
        if expected_close is not None:
            stack.append(expected_close)
        elif byte in CLOSERS:
            if not stack or stack.pop() != byte:
                return False
    return not stack


def solve() -> None:
    input_dir = Path(os.environ.get("INPUT_DIR", "/input"))
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))

    inputs = sorted(p for p in input_dir.iterdir() if p.is_file())
    if len(inputs) != 1:
        raise SystemExit(f"expected exactly one input file, found {len(inputs)}")
    source = inputs[0]

    data = source.read_bytes()
    # Split only on LF.  The file ends with one LF, so the piece
    # after that final LF is an artefact of splitting and is
    # dropped; an empty last line shows up as an empty piece
    # before it (two LFs in a row at the end) and is kept.
    parts = data.split(b"\n")
    if parts and parts[-1] == b"":
        parts.pop()

    rendered = b"".join(
        b"true\n" if is_balanced(line) else b"false\n" for line in parts
    )

    output_dir.mkdir(parents=True, exist_ok=True)
    # Keep the identifier exactly as given, swapping only the
    # trailing ".in" suffix (identifiers may contain dots).
    identifier = source.name.removesuffix(".in")
    target = output_dir / (identifier + ".out")
    target.write_bytes(rendered)


if __name__ == "__main__":
    solve()
