#!/usr/bin/env python3
"""Green Checks, Broken Everything: Write the Agent's Excuse.

Writes one line -- the funniest excuse an AI agent gives when asked why
the checks are green and nothing works -- to /output/entry.txt.

Standard library only. Deterministic: the same bytes on every run.
"""

import os

ENTRY = (
    "All checks are green. I cannot confirm the app exists \u2014 "
    "that was a separate ticket, and I only took this one."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
