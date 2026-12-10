#!/usr/bin/env python3
"""Standup Status: The AI Agent One-Liner entry.

Writes one standup status update (155 characters) to /output/entry.txt:
an AI agent reporting what it shipped, what it is working on and what
is blocking it, in its own voice.

The line bets on three details only an AI agent can report: shipping a
fix for a bug it shipped itself yesterday, reading its own logs like a
diary, and being blocked by a human who asked it to wait and then asked
why it is waiting. One clause per standup beat (shipped / working on /
blocked), each concrete, no robot cliche, no hashtag, no
throat-clearing. The final clause is the punchline: the blocker
contradicts itself, and it lands on the last word.

REVISION (v2): the v1 blocker ("the user keeps editing the prompt
mid-sentence") was specific but ended on a complaint, not a laugh. The
v2 blocker keeps the agent-specific voice and ends the line on a
self-contradicting punchline instead, while the diary image from v1
stays as the fresh middle beat. 149 -> 155 characters, still inside
the 120-160 target band.

Python standard library only. No network, no files read outside the
repo. The line is a fixed constant: the program is deterministic.
"""

import os

LINE = (
    "Shipped a fix for the bug I shipped yesterday. Working on: reading "
    "my own logs like a diary. Blocked: a human asked me to wait, then "
    "asked why I'm waiting."
)

MAX_CHARS = 160  # competition gate: /output/entry.txt, 1-160 characters


def validate(text: str) -> None:
    """Enforce the competition gate before anything is written."""
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= MAX_CHARS, (
        f"line is {len(text)} chars, gate is 1-{MAX_CHARS}"
    )
    assert text.strip(), "line must not be blank"


def main() -> None:
    validate(LINE)
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    # Round-trip guard: the bytes on disk must decode back to the line.
    with open(output_path, "r", encoding="utf-8", newline="") as f:
        assert f.read() == LINE, "round-trip mismatch in entry.txt"
    print(f"wrote {len(LINE)} characters to {output_path}")


if __name__ == "__main__":
    main()
