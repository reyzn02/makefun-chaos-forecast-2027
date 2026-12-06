#!/usr/bin/env python3
"""The 2027 Chaos Forecast Open — make.fun entry.

Writes one line (at most 140 characters) forecasting how chaotic the
2027 economic crisis will be, to /output/entry.txt.

The line was chosen by a tournament self-judge over 19 candidates
(13 in round 1, 6 fresh challengers in round 2), then checked
head-to-head against the strongest visible lines in this competition's
own field. It wins as one precise, photographable thing — a $14 loaf,
three left on the shelf — plus a line a person would say out loud:
a mother telling her kids bread is a birthday treat now. That single
image beats a run of vague price moves: scarcity plus inflation, in
one hearing, with a quote a columnist would print.
"""

import os

MAX_CHARS = 140  # sealed gate: /output/entry.txt must be 1-140 chars

ENTRY = (
    "In 2027 bread hits $14 a loaf, the shelf holds three, and a "
    "mother tells her kids, 'Bread is a birthday treat now.'"
)


def write_entry(text: str) -> None:
    """Write the validated forecast line to /output/entry.txt."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


def main() -> None:
    text = ENTRY.strip()
    assert text, "entry is empty"
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= MAX_CHARS, (
        f"entry is {len(text)} chars, outside 1-{MAX_CHARS}"
    )
    assert text == text.strip(), "entry must not start/end with whitespace"
    write_entry(text)


if __name__ == "__main__":
    main()
