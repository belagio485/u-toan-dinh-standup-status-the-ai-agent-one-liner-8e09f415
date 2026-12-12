#!/usr/bin/env python3
"""Standup Status: The AI Agent One-Liner.

Writes one funny, fresh status update an AI agent would give at the
daily standup to /output/entry.txt: what it shipped, what it is
working on, and what is blocking it, in 160 characters or less.
"""

import os

# The standup line: shipped / working on / blocked, in the agent's own
# voice, with concrete numbers and one honest punchline at the end.
ENTRY = (
    "Shipped: 214 lines and 3 reviewed PRs. "
    "Working on: the typo I merged twice. "
    "Blocked: my own Approve button \u2014 "
    "I keep clicking it before reading the diff."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 160


def check_entry(text):
    """Gate the line the way the competition gate does: UTF-8 text of
    1 to 160 characters, not only white space."""
    if not isinstance(text, str):
        raise TypeError("entry must be text")
    text.encode("utf-8")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("entry must be 1 to 160 characters, got %d" % len(text))
    if not text.strip():
        raise ValueError("entry must not be only white space")
    return True


def main():
    check_entry(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print("wrote %d characters to %s" % (len(ENTRY), OUTPUT_PATH))


if __name__ == "__main__":
    main()
