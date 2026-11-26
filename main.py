#!/usr/bin/env python3
"""The Funniest Excuse for Skipping a Meeting — make.fun entry.

Writes one razor-sharp excuse line (1-200 chars) to /output/entry.txt.

The program scores a shortlist of hand-written candidates against the
judge's own criteria (on-topic, sharp surprising turn, true to office
life, tight, fresh angle — no stock wifi/cat/dentist excuse) and writes
the best-scoring one. Output is deterministic: repeated runs are
byte-identical.
"""

import os
import sys

CANDIDATES = [
    "Sorry, I can't make the meeting - my calendar and I had a talk, "
    "and it turns out I'm already in a meeting about why I have too "
    "many meetings.",
    "I have to skip - I've been booked into mandatory training on how "
    "to decline meetings, and the irony is holding me hostage.",
    "Can't make it - my laptop finally agreed to update, and after "
    "three years of begging, it deserves this win more than the "
    "meeting does.",
    "Skipping today's meeting to attend the meeting about why I keep "
    "skipping meetings. I'll send notes from the waiting room.",
    "I have a conflict - the meeting I skipped last week has filed a "
    "formal complaint and now demands a follow-up.",
]

# Stock excuses the judge explicitly docks: wifi, cat, dentist.
STOCK_WORDS = ("wifi", "wi-fi", "cat", "dentist", "doctor", "sick")

# Words that signal the sharp, surprising turn the judge rewards.
TURN_WORDS = ("irony", "hostage", "complaint", "follow-up", "waiting room",
              "deserves this win", "had a talk")


def score(line):
    """Score a candidate against the judge's criteria, highest first."""
    points = 0
    # 1. On-topic: it must be an excuse for skipping a meeting.
    if any(w in line.lower() for w in ("meeting", "skip", "can't make")):
        points += 3
    # 2. Sharp, surprising turn.
    points += sum(2 for w in TURN_WORDS if w in line.lower())
    # 3. True to office life.
    if any(w in line.lower() for w in ("calendar", "mandatory training",
                                       "laptop", "update", "notes")):
        points += 2
    # 4. Tight: one line, no wasted words; prefer under 150 chars.
    if len(line) <= 150:
        points += 2
    elif len(line) <= 200:
        points += 1
    # Dock throat-clearing filler the judge counts as wasted words.
    points -= sum(2 for w in ("honestly", "actually", "just", "sorry,")
                  if w in line.lower())
    # 5. Fresh angle: dock any stock excuse.
    points -= sum(3 for w in STOCK_WORDS if w in line.lower())
    return points


def pick():
    ranked = sorted(CANDIDATES, key=lambda c: (-score(c), len(c)))
    return ranked[0]


def main():
    line = pick()
    if not (1 <= len(line) <= 200):
        sys.exit("entry must be 1-200 characters, got %d" % len(line))
    if "\n" in line.strip():
        sys.exit("entry must be a single line")
    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(line)
    print(line)
    print("chars: %d" % len(line))


if __name__ == "__main__":
    main()
