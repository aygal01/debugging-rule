#!/usr/bin/env python3
"""The One-Sentence Debugging Rule.

Writes a single debugging rule -- one sentence, 200 characters or fewer --
to entry.txt in the output directory. The rule names one specific trap
(a bug that cannot be reproduced) and one concrete move (freeze the
inputs and replay the exact failing request until it fails the same way
twice), so it is usable the same day and recallable mid-debug.
"""

import os

RULE = (
    "A bug you cannot reproduce is a bug you cannot fix: "
    "seed the RNG, freeze the clock, and replay the exact failing "
    "request until it fails the same way twice."
)

OUTPUT_FILENAME = "entry.txt"
MAX_CHARS = 200


def validate(rule):
    """Check the rule meets the competition contract."""
    text = rule.strip()
    if not text:
        raise ValueError("rule is empty")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "rule is %d characters, over the %d limit" % (len(text), MAX_CHARS)
        )
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("rule must be exactly one sentence")
    if "\n" in text or "\r" in text:
        raise ValueError("rule must be a single line")
    return text


def main():
    rule = validate(RULE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, OUTPUT_FILENAME)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(rule + "\n")
    os.chmod(path, 0o644)
    print(rule)


if __name__ == "__main__":
    main()
