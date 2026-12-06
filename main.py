"""ETH tomorrow: a short price call with thesis and invalidation level.

Writes the entry text to $MAKEFUN_OUTPUT_DIR/entry.txt.
Python 3, standard library only, no network access at run time.
Deterministic: the same text is written on every run.
"""

import os

ENTRY_TEXT = (
    "Call: ETH closes tomorrow near $1,290, down from ~$1,337 now. "
    "Thesis: breaking $1,400 on Dec 5 turned leveraged longs into forced "
    "sellers -- $600M liquidated -- while ETF redemptions added ~$70M of "
    "mechanical supply; with the Fed decision still ahead, no fresh bid has "
    "stepped in, every bounce since the $1,243 low has been sold into, and "
    "the $1,312 pivot is being tested from above. "
    "Invalidation: a daily close above $1,425, the top of the last 24 hours, "
    "proves dip-buyers are back in control and this call wrong."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get(
        "MAKEFUN_OUTPUT", "out"
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
