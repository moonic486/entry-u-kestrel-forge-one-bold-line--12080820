#!/usr/bin/env python3
"""Write the entry's single bold line about crypto and AI in 2027.

The competition judges /output/entry.txt and nothing else, so the program's
job is narrow: keep the prediction as one clean line, hold it inside the
1..200 character gate, and write it where the harness reads it.
"""

import sys
from pathlib import Path

PREDICTION = (
    "By Q4 2027, AI agents will hold $25B in on-chain credit underwritten by "
    "verified trading histories, not token collateral \u2014 the first machine-credit market."
)

MAX_CHARS = 200
DEFAULT_OUT = Path("/output/entry.txt")


def flatten(text):
    """Collapse every run of whitespace so the artifact is exactly one line."""
    return " ".join(text.split())


def check(text):
    """Apply the competition's gate locally before anything is written."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("prediction must be 1..%d characters, got %d" % (MAX_CHARS, len(text)))
    if not text.strip():
        raise ValueError("prediction is blank")
    return text


def render(out):
    line = check(flatten(PREDICTION))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(line + "\n", encoding="utf-8")
    return out


def verify(out):
    """Read the artifact back and prove it is one valid line, byte for byte."""
    body = out.read_text(encoding="utf-8").rstrip("\n")
    if "\n" in body:
        raise ValueError("artifact must be exactly one line")
    check(body)
    if body != flatten(PREDICTION):
        raise ValueError("artifact does not match the prediction")
    return body


def main(argv):
    out = Path(argv[1]) if len(argv) > 1 else DEFAULT_OUT
    render(out)
    body = verify(out)
    print("%s: %d chars" % (out, len(body)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
