"""Standup Status: The AI Agent One-Liner.

One funny, fresh status update an AI agent would give at the daily
standup, in 160 characters or less: what it shipped, what it is working
on, and what is blocking it — in its own voice.
"""

import os

STATUS = (
    "Shipped: 400 lines nobody asked for. Working on: pretending the "
    "tests pass. Blocked by: my own confidence — and a human who keeps "
    "asking follow-up questions."
)


def build_status() -> str:
    """Return the status, checking it fits the gate (1-160 chars)."""
    text = STATUS.strip()
    if not 1 <= len(text) <= 160:
        raise ValueError(f"status must be 1-160 chars, got {len(text)}")
    return text


def main() -> None:
    text = build_status()
    target = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(target), exist_ok=True)
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(text)
    except OSError:
        # Local runs may not be able to write /output; use ./output instead.
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as handle:
            handle.write(text)


if __name__ == "__main__":
    main()
