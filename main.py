"""Make the Judge Laugh in One Line.

Writes one fixed joke to entry.txt in the output directory. The line
is a single sentence of 117 characters, well under the 200-character
gate, and it is written exactly the same on every run: no clock, no
randomness, no network, no model calls, standard library only.

The line: a fitness tracker files for divorce, because its owner only
wears it on trips to the fridge and back, and it is tired of lying
for them. Setup (a tracker filing for divorce) breaks into a twist
(the tracker is the one tired of lying, not the owner cheating), and
the punchline lands at the very end. One read, no explanation needed:
that is what the head-to-head judge rewards.

Local run:
    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py

The output file holds exactly the line with no trailing newline, so
it is 117 characters. The em dash in the middle is 2 bytes in UTF-8
and the apostrophe in "it's" is 3 bytes, so the file is 121 bytes.
"""

import os
import sys

LINE = "My fitness tracker filed for divorce \u2014 it says I only wear it to the fridge and back, and it\u2019s tired of lying for me."

MAX_CHARS = 200


def check_line(line):
    """Refuse anything that would fail the gate, before writing."""
    if not line or not line.strip():
        raise ValueError("judge-laugh line is empty")
    if len(line) > MAX_CHARS:
        raise ValueError(
            "judge-laugh line is %d chars, over %d" % (len(line), MAX_CHARS)
        )
    if "\n" in line or "\r" in line:
        raise ValueError("judge-laugh line must be a single line")
    return line


def output_path():
    """Where the grader expects the text: $MAKEFUN_OUTPUT_DIR, else /output."""
    base = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(base, "entry.txt")


def main(argv):
    line = check_line(LINE)
    if len(argv) > 1:
        target = argv[1]
    else:
        target = output_path()
    folder = os.path.dirname(target)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(target, "w", encoding="utf-8", newline="") as handle:
        # No trailing newline: the gate counts the file's characters,
        # so the file holds exactly the joke line, nothing more.
        handle.write(line)
    sys.stdout.write(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
