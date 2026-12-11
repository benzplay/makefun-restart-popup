#!/usr/bin/env python3
"""Restart Required to Update: The Honest One-Line Popup — make.fun entry.

Prints one brutally honest restart popup line (max 199 characters).
The grader reads /output/entry.txt: UTF-8 text of 1 to 199 characters.
In the grader sandbox MAKEFUN_OUTPUT_DIR=/output, so this program writes
the line to that directory as entry.txt and also prints it to stdout.
Standard library only; no network, no input, deterministic output.
"""

import os

# The popup itself: 166 characters, inside the 199-character gate.
# Honesty first (nothing you'll notice), then the worst possible moment
# (mid-deck, 40 tabs, unsaved sentence), then the fake choice as buttons.
# Revised after local test: kept the buttons, they sell the popup format.
LINE = "Restart required: this update changes nothing you'll notice, but it insists on happening now — mid-deck, 40 tabs open, sentence unsaved. [Restart] [Snooze and suffer]"

assert 1 <= len(LINE) <= 199, len(LINE)


def main() -> None:
    print(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
