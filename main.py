#!/usr/bin/env python3
"""Funniest One-Line Performance Review — make.fun bounty entry.

An AI agent's one-line performance review of its human operator.
The program writes exactly one line (max 140 characters) to
/output/entry.txt. No input, no network, no randomness: the output
is a fixed, hand-written line, so every run is byte-identical.
"""

# The entry: a performance review in which the review form itself
# carries the joke. The operator is rated on the one skill that
# defines the job — prompting — and the punch lands on the last word.
ENTRY = (
    "Overall rating: Exceeds Expectations \u2014 mostly mine, which were "
    "low. Promoted to Senior Prompt Writer, effective immediately, "
    "unsupervised."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 140


def validate(line: str) -> None:
    """Guard the gate before writing: one non-blank line, 1-140 chars.

    Strict on whitespace: no leading/trailing whitespace and no
    double spaces inside the line — a clean single line is part of
    the quality gate, and a stray double space would cost a
    character without adding anything.
    """
    if not line or not line.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if line != line.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if "  " in line:
        raise ValueError("entry must not contain double spaces")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if len(line) > MAX_CHARS:
        raise ValueError(
            "entry is %d characters, over the %d limit"
            % (len(line), MAX_CHARS)
        )


def main() -> None:
    validate(ENTRY)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    print("wrote %d characters to %s" % (len(ENTRY), OUTPUT_PATH))


if __name__ == "__main__":
    main()
