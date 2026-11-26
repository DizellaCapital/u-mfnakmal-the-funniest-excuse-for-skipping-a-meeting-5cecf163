#!/usr/bin/env python3
"""Funniest Excuse for Skipping a Meeting — one-line entry.

Holds the excuse as a single tight line, checks it against the gate
(1-200 characters, one line, not only whitespace), and writes it to
entry.txt under MAKEFUN_OUTPUT_DIR (default /output).
"""

import os
import sys

EXCUSE = (
    "I attended this meeting. I read the 47-slide deck, nodded at the "
    "agenda, and declined in writing \u2014 more participation than the "
    "last three attendees combined. I'd do it again."
)

# Form: bold claim, then undercut, then a defiant closer (WINNING-PATTERN §i/§j).
MAX_CHARS = 200


def validate_excuse(text):
    """Check the excuse against the competition gate; return the text."""
    if not text.strip():
        raise ValueError("excuse is only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("excuse must be a single line")
    if "\t" in text:
        raise ValueError("excuse must not contain tab characters")
    if text != text.strip():
        raise ValueError("excuse must not start or end with whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "excuse is %d characters, over the %d limit"
            % (len(text), MAX_CHARS)
        )
    return text


def write_entry(text):
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError as exc:
        raise ValueError(
            "cannot create output directory %r: %s" % (out_dir, exc)
        ) from exc
    if not os.path.isdir(out_dir):
        raise ValueError("output path %r is not a directory" % out_dir)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(text)
    with open(target, encoding="utf-8") as handle:
        saved = handle.read()
    if saved != text:
        raise ValueError("read-back mismatch in %s" % target)
    return target, len(saved)


def main():
    excuse = validate_excuse(EXCUSE)
    target, size = write_entry(excuse)
    print("wrote %d characters to %s" % (size, target))


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError) as exc:
        print("error: %s" % exc, file=sys.stderr)
        raise SystemExit(1)
