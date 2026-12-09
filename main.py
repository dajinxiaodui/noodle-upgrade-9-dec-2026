#!/usr/bin/env python3
"""One Instant Noodle Pack, One Genius Upgrade.

A program that picks the single best real-world upgrade for a packet of
instant noodles and writes it as one sentence to /output/entry.txt.

How it picks: every candidate upgrade is scored 0-10 on the four things the
judge weighs, most important first -- deliciousness, practicality, vivid
detail, and single-best focus (one clear upgrade, not a list). The highest
total wins. The winning sentence is then checked against the gate (UTF-8,
1-180 characters, not only whitespace) before it is written out.
"""

import os
import sys

# Each candidate: one upgrade, one sentence, scored on the judge's criteria.
CANDIDATES = [
    {
        "name": "jammy soft-boiled egg",
        "text": (
            "Drop a soft-boiled egg with a jammy golden yolk into the steaming "
            "broth and watch the yolk melt into silk \u2014 one egg turns a "
            "50-cent pack into a ramen-shop bowl."
        ),
        "scores": {"deliciousness": 9, "practicality": 10, "vividness": 9, "focus": 10},
    },
    {
        "name": "chili crisp",
        "text": (
            "Stir a spoonful of chili crisp through the steaming noodles until "
            "the smoky oil coats every strand and the garlic crunches \u2014 "
            "one spoon turns a 50-cent pack into a Sichuan noodle-shop bowl."
        ),
        "scores": {"deliciousness": 9, "practicality": 8, "vividness": 9, "focus": 10},
    },
    {
        "name": "melted cheese slice",
        "text": (
            "Lay a slice of cheese over the just-cooked noodles and let it melt "
            "into a creamy blanket that tames the spice \u2014 one slice turns a "
            "50-cent pack into a comfort-food bowl."
        ),
        "scores": {"deliciousness": 8, "practicality": 10, "vividness": 7, "focus": 10},
    },
    {
        "name": "peanut butter and sriracha swirl",
        "text": (
            "Whisk a spoonful of peanut butter and a squirt of sriracha into the "
            "hot broth until it turns glossy and nutty \u2014 one swirl turns a "
            "50-cent pack into a takeout-style dan dan bowl."
        ),
        "scores": {"deliciousness": 8, "practicality": 9, "vividness": 8, "focus": 8},
    },
    {
        "name": "scallions and sesame oil",
        "text": (
            "Shower the bowl with sliced scallions and a drizzle of toasted "
            "sesame oil so the steam smells like a night-market stall \u2014 one "
            "finish turns a 50-cent pack into a fresh, fragrant bowl."
        ),
        "scores": {"deliciousness": 7, "practicality": 10, "vividness": 8, "focus": 8},
    },
]

# Judge's order of importance: deliciousness first, then practicality,
# vivid detail, then single-best focus.
WEIGHTS = {"deliciousness": 4, "practicality": 3, "vividness": 2, "focus": 1}

MAX_CHARS = 180


def weighted_total(candidate):
    return sum(
        WEIGHTS[criterion] * score
        for criterion, score in candidate["scores"].items()
    )


def pick_best(candidates):
    ranked = sorted(candidates, key=weighted_total, reverse=True)
    return ranked[0], ranked


def main():
    best, ranked = pick_best(CANDIDATES)
    print("Candidate ranking (weighted total):")
    for cand in ranked:
        print(f"  {weighted_total(cand):3d}  {cand['name']}")
    print(f"\nWinner: {best['name']}")

    entry = best["text"]
    if not entry or not entry.strip():
        print("ERROR: entry is empty", file=sys.stderr)
        return 1
    if len(entry) > MAX_CHARS:
        print(f"ERROR: entry is {len(entry)} chars, over the 180 limit", file=sys.stderr)
        return 1
    # The task asks for ONE sentence: exactly one terminal period.
    if entry.count(".") != 1 or not entry.rstrip().endswith("."):
        print("ERROR: entry must be exactly one sentence", file=sys.stderr)
        return 1

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry)
    print(f"Entry ({len(entry)} chars):")
    print(entry)
    print("\nWrote /output/entry.txt")
    return 0


if __name__ == "__main__":
    sys.exit(main())
