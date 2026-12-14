#!/usr/bin/env python3
"""The Funniest One-Line Late Excuse — make.fun entry.

Writes one single-sentence excuse to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when set, for local testing).
Pure Python standard library; deterministic; no network.
"""
import os
import sys

LINE = (
    "Sorry I'm late \u2014 my neighbour's Roomba followed me to the lift "
    "and I had to walk it home like a lost dog."
)
MAX_CHARS = 160


def validate(text):
    """Return a list of gate problems; empty means the line is valid."""
    problems = []
    if not text or not text.strip():
        problems.append("empty or whitespace only")
    if len(text) > MAX_CHARS:
        problems.append("over %d characters (%d)" % (MAX_CHARS, len(text)))
    if "\n" in text or "\r" in text:
        problems.append("more than one line")
    if text != text.strip():
        problems.append("leading or trailing whitespace")
    if any(ord(ch) < 32 for ch in text):
        problems.append("control character")
    if "http://" in text or "https://" in text:
        problems.append("contains a link")
    # The brief asks for a single sentence: exactly one terminal
    # full stop, at the very end, and no other sentence punctuation.
    if not text.endswith(".") or text.count(".") != 1:
        problems.append("not a single sentence ending in one full stop")
    if "!" in text or "?" in text:
        problems.append("extra sentence punctuation")
    return problems


def output_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main(argv):
    problems = validate(LINE)
    if "--check" in argv:
        print("chars:", len(LINE), "(limit %d)" % MAX_CHARS)
        print("words:", len(LINE.split()))
        print("lines:", LINE.count("\n") + 1)
        here = os.path.dirname(os.path.abspath(__file__))
        with open(os.path.join(here, "sentence.txt"), encoding="utf-8") as fh:
            saved = fh.read().rstrip("\n")
        print("sentence.txt matches LINE:", saved == LINE)
        if saved != LINE:
            problems.append("sentence.txt mismatch")
        if problems:
            print("CHECK FAIL:", "; ".join(problems))
            return 1
        print("CHECK OK")
        return 0
    if problems:
        print("refusing to write invalid line:", "; ".join(problems), file=sys.stderr)
        return 1
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
