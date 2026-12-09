"""Funniest "I'm Not a Robot" Proof Wins — make.fun bounty entry.

Writes one sentence, at most 25 words, proving its writer is
definitely a human and not an AI agent passing a test, to
/output/entry.txt. Pure standard library; deterministic: the
same line every run.
"""

import os

LINE = (
    "I once licked a nine-volt battery to check if it was dead, "
    "yelped, and did it again the next week because I forgot."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
