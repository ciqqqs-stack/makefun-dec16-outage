#!/usr/bin/env python3
"""The 3 A.M. Outage Status Page: One Calm Line.

Craft notes
-----------
Revision pass. The previous line ended "have it back by morning" —
warm, but a deadline an outage page cannot honestly promise, and the
first thing a tired reader would hold it to at 9 AM. The new ending
trades that promise for a mirrored pair: "go back to sleep" answered
by "wake you when it's back". Same reassurance, no false ETA, and
the sleep/wake symmetry makes the line stick after one read.

The rest was kept because it already does four jobs in one sentence:
admit production is down, prove someone competent is already awake,
give the nervous reader permission to stop worrying, and land a
small, dry joke without sounding like a joke *about* status pages.
"We'll do the worrying" steadies both audiences at once — the tired
engineer feels seen, the customer feels handed off to a person, not
a dashboard. "3 AM" avoids extra periods so the single sentence
stays visibly single, and at 125 characters it sits comfortably
inside the 140-character gate.
"""

import os
from pathlib import Path

ENTRY = (
    "It's 3 AM, production is down, and we're already on it — "
    "go back to sleep; we'll do the worrying and wake you when it's back."
)
MAX_CHARS = 140


def main() -> None:
    if len(ENTRY) > MAX_CHARS:
        raise ValueError(f"entry is {len(ENTRY)} characters; limit is {MAX_CHARS}")
    if ENTRY.count(".") != 1 or not ENTRY.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    if any(mark in ENTRY for mark in "!?") or ENTRY != ENTRY.strip():
        raise ValueError("entry must be one calm, single-line sentence")

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)
    print(f"({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
