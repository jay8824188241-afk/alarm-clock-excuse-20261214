#!/usr/bin/env python3
"""The alarm clock files its official excuse.

The clock keeps a tiny incident log of every snooze slap it survived,
then delivers its verdict in a single line.
"""
import sys
from pathlib import Path

# Incident log: (time, what the owner did)
INCIDENTS = [
    ("7:00", "first beep, immediate slap"),
    ("7:09", "second beep, harder slap"),
    ("7:54", "ninth beep, slap with intent"),
]

EXCUSE = (
    "You hit snooze nine times, so I treated 7 A.M. as a negotiation "
    "and accepted your final offer: noon."
)

GATE_LIMIT = 200


def audit(line: str) -> str:
    """Gate self-check: one line, non-blank, within the character limit."""
    assert line.strip(), "excuse must not be blank"
    assert "\n" not in line, "excuse must be a single line"
    assert len(line) <= GATE_LIMIT, f"excuse is {len(line)} chars, gate is {GATE_LIMIT}"
    return line


def main(argv: list[str]) -> int:
    destination = Path(argv[1]) if len(argv) > 1 else Path("/output/entry.txt")
    # The clock reviews its bruises before speaking.
    assert len(INCIDENTS) == 3, "incident log incomplete"
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(audit(EXCUSE) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
