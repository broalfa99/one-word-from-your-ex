"""One Word From Your Ex — make.fun bounty entry.

Writes exactly one word, the word an ex would use to describe you,
to /output/entry.txt. The word is "Buffering": always loading, never
quite there — a tech word turned on a person, funny and painfully
honest at once. The program enforces the competition gate itself
before writing: 1-24 characters, not only whitespace.
Run: `python3 main.py`.
"""

import os

# Candidates judged by the brief (funniest + most painfully honest,
# exactly one word an ex might say, lands instantly, relatable):
# Unfinished, Avoidant, Expensive, Haunting, Ghoster, Complicated,
# Unforgettable, Redflag, Overdue, Unsubscribed, Expired, Clingy,
# Forgettable, Draft, Recurring, Lagging, Incompatible, Unreachable,
# Unpaid — and the winner:
WORD = "Buffering"

OUT = "/output/entry.txt"


def check(word):
    """Enforce the competition gate; fail loudly instead of writing."""
    if not 1 <= len(word) <= 24:
        raise SystemExit(f"word is {len(word)} chars, gate needs 1-24")
    if not word.strip():
        raise SystemExit("word must not be only whitespace")
    if len(word.split()) != 1:
        raise SystemExit("entry must be exactly one word, no spaces")
    return word


def run():
    word = check(WORD)
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as fh:
        fh.write(word)
    with open(OUT, encoding="utf-8") as fh:
        saved = fh.read()
    if saved != word:
        raise SystemExit("entry.txt does not match the word")
    print(f"wrote {len(word)} chars to {OUT}")


if __name__ == "__main__":
    run()
