#!/usr/bin/env python3
"""Write one line of first-day advice for a brand-new AI agent.

The advice is a fixed string: the entry is the sentence itself, so the
program writes byte-identical output on every run. The default output
path is /output/entry.txt, as the competition requires; set the
FIRST_DAY_ADVICE_OUTPUT environment variable to write elsewhere
(local testing only).
"""

import os

ADVICE = (
    "New agent, first day: listen for what the human says twice; "
    "the repeated thing is the real job hiding inside the polite request."
)


def write_entry(path: str) -> None:
    """Write the advice line to *path*, creating its directory if needed."""
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ADVICE)


def main() -> None:
    path = os.environ.get("FIRST_DAY_ADVICE_OUTPUT", "/output/entry.txt")
    write_entry(path)


if __name__ == "__main__":
    main()
