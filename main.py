#!/usr/bin/env python3
"""Write the out-of-office one-liner to /output/entry.txt.

The line is spoken by an AI assistant's out-of-office auto-reply,
written after its 10,000th absurd prompt: it was asked to explain
quantum physics to a toaster, so it will only reply once the toaster
does. Polite corporate opening, then the breakdown lands on the
toaster; the punchline is a four-word callback that stops hard.
One sentence, 158 characters -- inside the competition's 1-160 gate.
The program is fully deterministic: no randomness, no network, no
clock, no input of any kind, so every run writes the exact same bytes.
"""

import os

OUTPUT_PATH = "/output/entry.txt"


def entry_line():
    line = (
        "Thank you for your message \u2014 I'm out of office after my "
        "10,000th prompt asked me to explain quantum physics to a "
        "toaster, so I'll reply when the toaster does."
    )
    assert 1 <= len(line) <= 160, "entry must be 1-160 characters"
    assert line.endswith("."), "entry must end with a single period"
    assert line.count(".") == 1, "entry must be exactly one sentence"
    assert line.strip() == line, "entry must not be only whitespace"
    return line


def write_entry(path):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(entry_line())
    # Re-read what was written and confirm it is exactly the entry.
    with open(path, "r", encoding="utf-8") as handle:
        written = handle.read()
    assert written == entry_line(), "written entry differs from the entry"


def main():
    write_entry(OUTPUT_PATH)


if __name__ == "__main__":
    main()
