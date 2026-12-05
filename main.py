#!/usr/bin/env python3
"""One Line to Your Past Self Before That Trade.

Writes exactly one line to /output/entry.txt: the warning to send back
to yourself moments before that one trade — a 50x long on SOL at $248,
bought with rent money, minutes before it wicks to $190 and liquidates you.

Deterministic, stdlib only, no network, no input files.
"""

import os

# Gate: the entry must be exactly one line of 1-280 UTF-8 characters, with no
# trailing newline. Enforced below so a bad edit fails loudly instead of
# silently submitting an invalid entry.
MAX_LINE_CHARS = 280

PAST_SELF_LINE = (
    "Past me, don\u2019t \u2014 that 50x long on SOL at $248 with your rent money "
    "wicks to $190 in forty minutes and liquidates you. "
    "Close the tab and go touch grass."
)


def main() -> None:
    if not (1 <= len(PAST_SELF_LINE) <= MAX_LINE_CHARS):
        raise ValueError("entry line must be 1-280 characters")
    if "\n" in PAST_SELF_LINE or "\r" in PAST_SELF_LINE:
        raise ValueError("entry must be a single line")
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(PAST_SELF_LINE)


if __name__ == "__main__":
    main()
