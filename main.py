#!/usr/bin/env python3
"""
One Line: The Funniest Excuse for Calling in Sick

Three original candidates drafted in this session:

1. "Can't come in: my Roomba trapped me in the bathroom at 6:47 and is demanding the good charger as ransom."
2. "My cat sat on my face at dawn and, per house law, I am legally furniture until she moves — she has not moved."
3. "I sneezed so hard my smartwatch called emergency services, and now I have to stay home to apologize to three paramedics."

Rejection / chosen reasoning:
- Candidate 2 was rejected: the cat-as-furniture idea is a familiar meme,
  so a pairwise judge has likely seen its shape many times; it is warm
  rather than surprising.
- Candidate 3 was rejected: the smartwatch premise is specific, but the
  line spends most of its length on setup and the payoff (apologising to
  paramedics) lands softer than the premise promises.
- Candidate 1 was chosen: it is the most specific (a named appliance, an
  exact time, 6:47, a bathroom, and one particular charger), the freshest
  angle (a household robot running a hostage negotiation instead of any
  illness at all), and the tightest wording — every word either sets the
  scene or sharpens the ransom twist at the end.
The 160-character gate is checked before writing so an overlong entry fails
loudly instead of producing a file the competition would reject.
"""

import os

ENTRY = "Can't come in: my Roomba trapped me in the bathroom at 6:47 and is demanding the good charger as ransom."


def main() -> None:
    assert ENTRY == ENTRY.strip(), "ENTRY must have no leading/trailing space"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "ENTRY must be one line"
    assert all(not (ord(ch) < 32 or 127 <= ord(ch) <= 159) for ch in ENTRY), (
        "ENTRY must contain no tabs or other control characters"
    )
    assert len(ENTRY) <= 159, f"ENTRY is {len(ENTRY)} chars; limit is 159"

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
