"""One-line make.fun entry for "One Line, 2027".

Running this script drops the entry line into entry.txt and nothing else:
no trailing newline, so the file holds exactly the line below.
"""

import os
from pathlib import Path

# The entry line runs 151 characters (153 bytes in UTF-8); the brief allows 1-200.
# It is kept in two halves so the source stays easy to scan.
ENTRY_HEAD = "Bitcoin ends 2027 above $100,000 \u2014 not because the crash is over, "
ENTRY_TAIL = "but because everyone who panic-sold at $43,000 spends the year buying it back higher."
ENTRY_LINE = ENTRY_HEAD + ENTRY_TAIL

# Verified by running this script: entry.txt holds exactly 153 bytes, no newline.
# One bold, specific 2027 prediction with the punch in the last few words:
# the panic-sellers spend the year buying back higher.


def main():
    target_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target_dir.mkdir(parents=True, exist_ok=True)
    entry_path = target_dir / "entry.txt"
    entry_path.write_text(ENTRY_LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
