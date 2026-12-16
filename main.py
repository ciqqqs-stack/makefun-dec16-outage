#!/usr/bin/env python3
"""The 3 A.M. Outage Status Page: One Calm Line.

Craft notes
-----------
Sixteen candidates were drafted and read aloud for breath and tone.
The winner had to do four jobs in one sentence: admit production is
down, prove someone competent is already awake, give the nervous
reader permission to stop worrying, and land a small, dry joke without
sounding like a joke *about* status pages. Coffee gags were cut for
the final line because "go back to sleep; we'll do the worrying"
steadies both audiences at once — the tired engineer feels seen, the
customer feels handed off to a person, not a dashboard. "3 AM" avoids
extra periods so the single sentence stays visibly single, and at
125 characters it sits comfortably inside the 140-character gate.
"""

import os
from pathlib import Path

ENTRY = (
    "It's 3 AM, production is down, and we're already on it — "
    "go back to sleep; we'll do the worrying and have it back by morning."
)
MAX_CHARS = 140


def main() -> None:
    if len(ENTRY) > MAX_CHARS:
        raise ValueError(f"entry is {len(ENTRY)} characters; limit is {MAX_CHARS}")
    if ENTRY.count(".") != 1 or not ENTRY.endswith("."):
        raise ValueError("entry must be exactly one sentence")

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)
    print(f"({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
