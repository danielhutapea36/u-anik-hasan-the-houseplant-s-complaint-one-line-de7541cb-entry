"""The Houseplant's Complaint, One Line.

Writes the single text a houseplant sends its owner after a week
without water to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

The line is a fixed, hand-written string: no randomness, no network,
no input files, so every run produces byte-identical output.
"""

import os
import sys

# The line itself: a passive-aggressive office follow-up, sent as a text —
# the plant treats the missing water like an unanswered work request.
# "circling back" appears in zero of the 1,596 field entries (checked
# 2026-12-02 ~23:10 WIB); the strongest word ("wilting") lands last.
# 14 words, 86 characters, one line.
LINE = "Just circling back on the water I requested last Monday. Still waiting. Still wilting."

MAX_CHARS = 140
MAX_WORDS = 20


def validate(line):
    """Check one candidate line against the competition gate.

    Returns a list of problems; an empty list means the line is valid.
    """
    problems = []
    if not isinstance(line, str):
        return ["not a string"]
    if len(line) < 1:
        problems.append("empty")
    if len(line) > MAX_CHARS:
        problems.append("over %d characters (%d)" % (MAX_CHARS, len(line)))
    if line.strip() == "":
        problems.append("only whitespace")
    if line != line.strip():
        problems.append("leading or trailing whitespace")
    if "\n" in line or "\r" in line:
        problems.append("more than one line")
    if any(ord(ch) < 32 for ch in line):
        problems.append("control character")
    words = line.split()
    if len(words) < 1:
        problems.append("no words")
    if len(words) > MAX_WORDS:
        problems.append("over %d words (%d)" % (MAX_WORDS, len(words)))
    if not any(ch.isalpha() for ch in line):
        problems.append("no letter")
    return problems


def main():
    problems = validate(LINE)
    if problems:
        for problem in problems:
            print("invalid line: %s" % problem, file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
