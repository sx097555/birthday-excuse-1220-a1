#!/usr/bin/env python3
"""The Funniest One-Line Excuse for Forgetting a Birthday — make.fun entry.

Writes exactly one line (max 200 characters) to /output/entry.txt.

Three candidates compared pairwise on the judge's criteria
(on-subject, funniest, human/natural, original/fresh, overall):

A. "I remembered it so hard yesterday that I used up all my
   remembering, and today my brain was coasting on fumes and cake
   I hadn't bought yet." Relatable, but the joke is mostly
   "I tried too hard" and the landing is soft. Rejected.
B. "I bought you a card in March, put it somewhere safe, and that
   safe place has been holding it hostage ever since." Concrete
   and human, but "somewhere safe" is a familiar gag. Runner-up;
   this was the first draft.
C. A phone reminder hit with snooze, by someone who believed
   birthdays snooze too, while the birthday rudely went ahead
   without them. Freshest mechanism, most natural voice, and the
   twist lives in the excuse itself. Picked.

A vs B: B wins, a real card in a real safe place beats abstract
effort. B vs C: C wins, snoozing a birthday is a new idea where
the safe place is an old one, and "rudely went ahead without me"
blames the birthday, which is the funniest move of the three.
A vs C: C wins on originality and on sounding like something a
person would actually text the morning after.
Revision: replaced the first draft's safe-place card (B) with C,
tightened to one breath so the snooze lands before the excuse
can explain itself.
"""

import os

ENTRY = (
    "I didn't forget — my phone reminded me, I hit snooze like a man "
    "who believed birthdays snooze too, and yours rudely went ahead "
    "without me."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)
    print(f"[{len(ENTRY)} characters]")


if __name__ == "__main__":
    main()
