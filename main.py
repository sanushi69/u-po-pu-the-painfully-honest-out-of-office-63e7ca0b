#!/usr/bin/env python3
"""The Painfully Honest Out-of-Office -- make.fun entry.

Writes a single out-of-office auto-reply (one sentence, at most
200 characters) to /output/entry.txt.
"""

import os

REPLY = (
    "This is the most honest email I will send all year: I am away, "
    "I will not pretend to miss my inbox, and I will reply with fresh "
    "eyes when I return."
)


def validate(text):
    """Gate: UTF-8 text of 1 to 200 characters, a single sentence."""
    if not 1 <= len(text) <= 200:
        raise ValueError("reply is %d chars, must be 1-200" % len(text))
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("reply must be exactly one sentence")
    if text != text.strip():
        raise ValueError("reply must not start or end with whitespace")


def write_entry(text, path="/output/entry.txt"):
    validate(text)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print("wrote %d chars to %s" % (len(text), path))


def main():
    write_entry(REPLY)


if __name__ == "__main__":
    main()
