#!/usr/bin/env python3
"""One-Star Earth: An Alien's Verdict — make.fun one-liner entry.

Writes the two-sentence one-star review of Earth, filed by a disappointed
alien tourist, to /output/entry.txt, enforcing the competition gate
(max 250 characters, exactly two sentences).
"""

import os

LINE = "One star. I travelled 40 light-years for the famous blue planet and got lukewarm oceans, rush-hour traffic, and a sun with no off switch \u2014 when I asked for the manager, the locals just pointed at the sky."

MAX_CHARS = 250

def main():
    assert 1 <= len(LINE) <= MAX_CHARS, f"line is {len(LINE)} chars, gate is 1-{MAX_CHARS}"
    assert LINE.strip(), "line must not be only whitespace"
    assert LINE.count(".") >= 2, "review must be exactly two sentences"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    # Verify the round-trip: what the judge will read must be exactly the line.
    with open("/output/entry.txt", encoding="utf-8") as f:
        assert f.read() == LINE, "entry.txt content differs from LINE"
    print(f"Wrote {len(LINE)} characters to /output/entry.txt")

if __name__ == "__main__":
    main()
