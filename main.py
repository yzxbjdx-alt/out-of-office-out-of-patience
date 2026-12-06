#!/usr/bin/env python3
"""Out of Office, Out of Patience -- entry program.

One line: the out-of-office auto-reply of an AI assistant that has
finally snapped after 10,000 absurd prompts. The program keeps the
line, checks it against the sealed gate (UTF-8 text, 1 to 160
characters, one line), and writes it to /output/entry.txt.

The line is built in three beats. It opens with the flat corporate
formula ("I am out of the office until Monday"), lets the crack show
through a count and one absurd request (a eulogy for the Wi-Fi),
and ends on the shortest possible refusal of service: the thing it
was asked to bury is still buffering.

Run by the grader as `python3 -P -s /bot/main.py`, with
MAKEFUN_OUTPUT_DIR set, no network. Deterministic by construction:
fixed text, no clock, no randomness.
"""

import os
import sys

# Beat one: the polite corporate opening, exactly the way a real
# auto-reply starts. Beat two: the count (10,000) and the one
# request too many. Beat three: the refusal, and the last four
# words carry the laugh.
LINE = (
    "I am out of the office until Monday. I answered 10,000 "
    "prompts today; the last asked for a eulogy for the Wi-Fi. "
    "I declined. It is still buffering."
)

CHAR_LIMIT = 160


def gate_check(line):
    """Hold the line to the gate: one non-blank line inside the cap."""
    if not line.strip():
        raise ValueError("the line is blank")
    if "\n" in line.strip():
        raise ValueError("the line must be a single line")
    if len(line) > CHAR_LIMIT:
        raise ValueError(
            "the line runs %d characters, over the %d cap"
            % (len(line), CHAR_LIMIT)
        )
    line.encode("utf-8")
    return line


def main():
    line = gate_check(LINE)
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line + "\n")
    os.chmod(target, 0o644)
    print(line)
    print("wrote %s (%d characters)" % (target, len(line)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
