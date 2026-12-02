#!/usr/bin/env python3
"""One-Star Reviews of Planet Earth — one-line 1-star review of the planet.

Writes the chosen review line to entry.txt in the grader's output
directory. Standard library only; no network, no clock, no randomness,
so the output is byte-identical on every run.
"""

import os

# Chosen line (148 characters, 1 line, no trailing newline).
# Duel winner over D1/D2/D3: two concrete anchors (heating stuck on,
# ice caps melting) + three beats + taboo punch in the final clause
# (customer service went extinct with the dinosaurs).
ENTRY = (
    "One star. Great views, terrible management: the heating is stuck on, "
    "the ice caps are melting, and customer service went extinct with "
    "the dinosaurs."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUT_DIR")
    if not out_dir:
        raise SystemExit("MAKEFUN_OUTPUT_DIR or OUT_DIR must be set")
    # Bounty gate: 1-159 chars, single line, pure ASCII; ties break to
    # fewer bytes, so the guard also keeps the entry at its short length.
    if not 1 <= len(ENTRY) <= 159 or "\n" in ENTRY or not ENTRY.isascii():
        raise SystemExit("ENTRY must be 1-159 chars, one line, ASCII only")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
