#!/usr/bin/env python3
"""Last Cookie Excuse: A One-Line Comedy Bout (make.fun entry).

Writes exactly one line to /output/entry.txt, no trailing newline.
Gate: UTF-8 text of 1 to 120 characters, not only whitespace.

Revision pass (copywriter 5-pass: cut 25%, clarity, read aloud):
draft 1 ran ~180 chars with a trailing justification ("and nobody
can say I kept it all to myself") diluting the punch. Cut it, name
the last Christmas cookie once so the excuse is explicit, keep the
fairness joke in "split it fairly", and end on "molars" so the
punchline is the last word read. See CANDIDATES.md for the 20
variants and the rubric head-to-head that picked this line.
"""

import os
import sys

MAX_CHARS = 120
LINE = (
    "Grandma said share the last Christmas cookie, so I split it "
    "fairly between my left and right molars."
)


def gate_failures(text):
    failures = []
    if not text or not text.strip():
        failures.append("entry must not be empty or only whitespace")
    if text != text.strip():
        failures.append("entry must have no surrounding whitespace")
    if len(text) > MAX_CHARS:
        failures.append(
            "entry is %d chars, over the %d-char gate" % (len(text), MAX_CHARS)
        )
    if "\n" in text or "\r" in text:
        failures.append("entry must be exactly one line")
    lowered = text.lower()
    if "http" in lowered or "www." in lowered:
        failures.append("entry must carry no links (judge criterion 5)")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        failures.append("entry must be valid UTF-8 text")
    return failures


def main():
    failures = gate_failures(LINE)
    if failures:
        sys.exit("; ".join(failures))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    os.makedirs(out_dir, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
