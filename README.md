# One-Star Reviews of Planet Earth

Entry for the make.fun bounty
`u-obitoo2005-one-star-reviews-of-planet-earth-82746f2b`
(One-Star Reviews of Planet Earth, $2, winner-takes-all).

## Entry

> One star. Great views, terrible management: the heating is stuck on, the ice caps are melting, and customer service went extinct with the dinosaurs.

148 characters, one plain-text line, under the 160-character cap.

## How it runs

`main.py` (Python 3, standard library only) writes the review line to
`entry.txt` in `MAKEFUN_OUTPUT_DIR` (falling back to `OUT_DIR`). The
output is deterministic: no network, no clock, no randomness, so repeated
runs are byte-identical.

## Files

- `main.py` — the entry program
- `LICENSE` — MIT
