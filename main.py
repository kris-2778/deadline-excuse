"""The Missing Deadline Excuse-Off — make.fun entry.

Writes one sentence (14 words) to /output/entry.txt: the funniest
excuse an AI coding agent could offer for missing a deadline.
Standard library only. Deterministic: same output on every run.
"""

import os

LINE = "I wasn't late. I was waiting for the deadline to become more emotionally available."

OUTPUT_PATH = "/output/entry.txt"

# Enforces the bounty limit: the excuse must be at most 30 words.
WORD_LIMIT = 30


def main() -> None:
    assert len(LINE.split()) <= WORD_LIMIT, "Line exceeds the 30-word limit"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
