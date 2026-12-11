#!/usr/bin/env python3
"""Sauvage at Home: One DIY Recipe — one-liner entry for make.fun.

The entry program writes the entry text to the grader's output file.
Gate: entry text of 1 to 1000 characters, written 2026-12-11.
"""

import os

MAX_CHARS = 1000

PARTS = (
    "Sauvage at Home: 10 ml eau de toilette at 20%. "
    "Concentrate: 12 drops Calabrian bergamot, 4 drops Sichuan pepper, "
    "6 drops lavender, 2 drops star anise, 3 drops ambroxan, "
    "4 drops vanilla absolute. "
    "Mix in order - bergamot first, then pepper, lavender and star anise, "
    "then ambroxan and vanilla - in 2 ml perfumer's alcohol. "
    "Macerate 14 days in dark glass, shaking daily. "
    "Dilute with 8 ml perfumer's alcohol to 20% and rest 48 hours, then filter. "
    "Safety: patch-test on your inner arm for 24 hours first; "
    "alcohol is flammable, so no flames, ventilate well, "
    "and store the bottle capped, cool and dark, away from children."
)


def entry_text() -> str:
    """Join the parts and check the gate."""
    text = "".join(PARTS)
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("entry text outside the gate")
    if not text.strip():
        raise ValueError("entry text is blank")
    if "\n" in text:
        raise ValueError("entry text must stay on one line")
    return text


# Entry point: write entry.txt and exit.
def main() -> None:
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(entry_text() + "\n")


if __name__ == "__main__":
    main()
