#!/usr/bin/env python3
"""Write a dense AI Shorts formula to /output/entry.txt.

Formula: hook template (first 2s), caption system, retention beat map,
tool chain, applied beat by beat to the example Short "I Let My AI Farm
a Testnet While I Slept", and how the three locks carry across a series.

SPDX-License-Identifier: MIT
"""

import os
from pathlib import Path

ENTRY = (
    "0-2s alarm 06:00, '$0→$X?', 'AI farmed as I slept.' "
    "Caps: word-by-word bold, yellow $/times, low-center. "
    "Beats: 0-5 alarm/balance, 5-15 02:00/03:30/05:00, 15-22 fail, "
    "22-30 balance+'tomorrow 2x?' "
    "Tools: ChatGPT+ElevenLabs 1.0x+CapCut, 9:16/30fps. "
    "Daily: same alarm, new Q."
)


def main() -> None:
    # Competition gate: exactly one line, 1-280 chars, UTF-8. Enforce it
    # here so a bad entry fails loudly instead of being submitted silently.
    line = ENTRY.strip()
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 280:
        raise ValueError(f"entry must be 1-280 chars, got {len(line)}")
    line.encode("utf-8")  # raises UnicodeEncodeError on non-UTF-8 text
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    path = out_dir / "entry.txt"
    path.write_text(line + "\n", encoding="utf-8")
    print(path)


if __name__ == "__main__":
    main()

# Revision 2026-12-08: the 1-280 char gate is the binding constraint, so the
# formula stays telegraphic — candidate A (272 chars) was chosen over B
# (277 chars) for the stronger money hook ('$0→$X?') and the word-by-word
# caption system; the entry text itself is unchanged by this revision.
