"""Out of Office, Out of Patience - entry writer.

A tiny program with one job: emit the contest line to entry.txt
in the output directory the runner provides.
"""

import os
import sys
from pathlib import Path

# The finalised entry, kept as a single literal so there is no
# assembly step that could accidentally alter a word or a space.
ENTRY = (
    "I am out of the office until Monday. I answered 10,000 prompts "
    "today; the last asked for a eulogy for the Wi-Fi. I declined. "
    "It is still buffering."
)

MIN_CHARS = 1
MAX_CHARS = 160
OUTPUT_NAME = "entry.txt"
ENV_KEY = "MAKEFUN_OUTPUT_DIR"
FALLBACK_DIR = "/output"


def check_entry(text: str) -> None:
    """Raise ValueError if the text breaks any gate rule."""
    if not text.strip():
        raise ValueError("entry is empty or only whitespace")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if "\n" in text or "\r" in text or "\t" in text:
        raise ValueError("entry must be a single line without tabs")
    size = len(text)
    if size < MIN_CHARS or size > MAX_CHARS:
        raise ValueError(f"entry length {size} outside {MIN_CHARS}-{MAX_CHARS}")
    # Round-trip through UTF-8 so a stray undecodable char fails here,
    # not in the sealed scorer.
    text.encode("utf-8").decode("utf-8")


def target_path() -> Path:
    folder = os.environ.get(ENV_KEY) or FALLBACK_DIR
    return Path(folder) / OUTPUT_NAME


def main() -> int:
    check_entry(ENTRY)
    dest = target_path()
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(ENTRY, encoding="utf-8")
    # Read it back and compare byte for byte: a silent truncation or
    # encoding surprise should fail loudly here instead of scoring 0.
    saved = dest.read_text(encoding="utf-8")
    if saved != ENTRY:
        raise ValueError("written file does not match the entry exactly")
    check_entry(saved)
    print(f"wrote {dest} ({len(ENTRY)} chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
