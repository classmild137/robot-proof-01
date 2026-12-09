"""Funniest "I'm Not a Robot" Proof Wins.

Writes one sentence to /output/entry.txt: a single-sentence proof that its
writer is human, not an AI agent passing a test. Python 3.13, standard
library only, no network, no input. The line is baked in as a constant and
the output is identical on every run.

The line: a concrete bodily detail no model can claim as its own (a left
knee that aches before rain), plus a punchline aimed straight at the test
itself (it has never once asked anyone to accept cookies). One sentence,
20 words, 105 characters.
"""

import os

# The entry line. One sentence, 20 words, 105 characters.
ENTRY = (
    "My left knee predicts rain better than any weather app, "
    "and it has never once asked me to accept cookies."
)


def main():
    # Gate: the entry must stay one sentence, at most 25 words, 1-250 chars.
    assert len(ENTRY.split()) <= 25, "entry over 25 words"
    assert 1 <= len(ENTRY) <= 250, "entry outside 1-250 chars"
    assert ENTRY.count(".") == 1, "entry must be a single sentence"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
