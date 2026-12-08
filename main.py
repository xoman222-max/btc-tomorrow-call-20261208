"""BTC Tomorrow call for 2026-12-09.

Deterministic entry writer: no network, no clock, no randomness.
Writes the fixed call text to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt).
"""

import os

ENTRY = (
    "Tomorrow BTC gives back the relief bounce and falls to $44,000 as traders "
    "de-risk into the Fed's December 9 decision, where a quarter-point hike to "
    "4.00-4.25% is priced at over 90% and a hawkish dot plot would punish risk. "
    "The call is dead if BTC trades above $48,272, the December 8 high."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if not out_dir:
        out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
