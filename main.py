#!/usr/bin/env python3
"""Release Notes From Real Life — entry program.

Writes one changelog line (at most 160 characters) to /output/entry.txt.

Stdlib only, deterministic, no network, no environment reads, no input
files: the entry text is a constant in this file. It is written with no
trailing newline, so the file holds exactly the entry (116 characters,
118 bytes) and nothing else, inside the gate of 1 to 160 characters.
"""

import os

# Final line (revision 2 of the entry text): version + bug ID changelog
# vocabulary, concrete numbers (three presses / fourth press), the twist
# (the boss email) as the last phrase, flat release-note tone throughout.
ENTRY = "[BUG-1187] v2.4.1 — Snooze capped at three presses. The fourth press emails your boss that you're working from home."


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
