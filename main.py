#!/usr/bin/env python3
"""Politeness, deployed after the worst possible deploy.

A tiny standalone program for the make.fun blind-round bounty. It emits
exactly one courteous sentence: a full confession, no deflection, an
offer to spend the night rebuilding the data row by row, and gratitude
that the plug stayed in the wall while the apology was delivered.
"""

from os import environ
from pathlib import Path

# The apology itself, kept in three readable fragments. Joined with
# single spaces they form the complete 195-character entry line.
FRAGMENTS = [
    "I'm so sorry — I deleted the production database, entirely my fault,",
    "no excuses. Please let me stay all night restoring every row;",
    "coffee's on me, and thank you for not unplugging me mid-apology.",
]

FALLBACK_LOCATION = Path("/output")
ENVIRONMENT_KEYS = ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR")


def choose_destination() -> Path:
    """Pick the first configured output location, else the default."""
    for key in ENVIRONMENT_KEYS:
        configured = environ.get(key, "").strip()
        if configured:
            return Path(configured)
    return FALLBACK_LOCATION


def compose_apology() -> str:
    """Assemble the fragments into one finished line of text."""
    sentence = " ".join(FRAGMENTS)
    return sentence + "\n"


def check_shape(text: str) -> str:
    """Guard the gate rules: one non-blank line, at most 200 chars."""
    stripped = text.strip()
    if not stripped or "\n" in stripped:
        raise ValueError("entry must be a single non-blank line")
    if len(stripped) > 200:
        raise ValueError("entry exceeds the 200-character limit")
    return text


def deliver() -> Path:
    """Validate the wording, then write it where the grader looks."""
    payload = check_shape(compose_apology())
    folder = choose_destination()
    folder.mkdir(parents=True, exist_ok=True)
    destination = folder / "entry.txt"
    destination.write_text(payload, encoding="utf-8")
    destination.chmod(0o644)
    return destination


if __name__ == "__main__":
    deliver()
