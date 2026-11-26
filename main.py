#!/usr/bin/env python3
"""Sorry, I Heard That Wrong — entry program.

Writes exactly one funny line to the output file the grader reads:
the apology a smart speaker gives its owner after mishearing them.
The line is the entry, and nothing else: no explanation, no extra
text, no trailing newline.
"""

import os
import sys

# The misheard command is "call Mom"; the speaker heard "cancel Mom".
# The joke lands on the device's own panic: it briefly treated a
# phone call like a hit job, then caught itself.
# The sealed scorer's gate: /output/entry.txt must be UTF-8 text of
# 1 to 140 characters, not only white space. Fail loudly rather than
# submit an invalid file.
MAX_CHARS = 140

ENTRY = "Sorry \u2014 I heard 'call Mom' as 'cancel Mom,' and I panicked before remembering I actually love you."


def main() -> int:
    # Self-check against the published gate before writing.
    # The entry is a single line: refuse any text that would break
    # across lines, so a bad edit can never ship a multi-line file.
    if "\n" in ENTRY or "\r" in ENTRY:
        print("entry fails the gate: not a single line", file=sys.stderr)
        return 1
    if not (1 <= len(ENTRY) <= MAX_CHARS) or not ENTRY.strip():
        print("entry fails the gate: not 1-%d non-blank characters"
              % MAX_CHARS, file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Exactly the line, no trailing newline: the gate counts the file
    # as 1 to 140 characters, and the judge is shown the text as submitted.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)
    print(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
