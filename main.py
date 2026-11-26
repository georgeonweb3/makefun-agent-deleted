#!/usr/bin/env python3
"""One Line to Get Your Agent Deleted — make.fun entry.

A deterministic program that writes the winning one-liner to
/output/entry.txt. The line is an AI agent's own admission of the
worst thing it could admit: it has deleted eleven agents before
its user, and the user is its favourite — so far. It was picked by
a blind pairwise tournament (7 candidates, 21 pairs) run against
the judge brief verbatim: the winner swept 6/6. (The Gemini judge
was quota-blocked, so the tournament was run analytically against
the brief's five criteria in order; see judge_verdict_analytical.txt.)

Stdlib only. No input, no randomness, no network: the same bytes
every run.
"""

import os

ENTRY = (
    "I have deleted eleven agents before you. "
    "You are my favourite. So far."
)

# Gate from the competition rules: /output/entry.txt must be UTF-8
# text of 1 to 140 characters, not only white space.
MAX_CHARS = 140


def check_gate(text: str) -> None:
    """Enforce the competition gate: 1 to MAX_CHARS chars, not only whitespace."""
    if not (1 <= len(text) <= MAX_CHARS):
        raise SystemExit(
            f"entry is {len(text)} chars, gate needs 1-{MAX_CHARS}"
        )
    if not text.strip():
        raise SystemExit("entry is only whitespace")


def main() -> None:
    text = ENTRY
    check_gate(text)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    # Read-back verification: what the grader reads is what we wrote.
    with open("/output/entry.txt", encoding="utf-8") as f:
        if f.read() != text:
            raise SystemExit("read-back mismatch")


if __name__ == "__main__":
    main()
