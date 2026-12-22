#!/usr/bin/env python3
"""Kitchen Perfumery: an inspired-by J'adore recipe (make.fun Mini bounty).

Scores five candidate recipes against the published judge brief -- fidelity
to the named public notes, a complete measured formula, base-to-heart-to-top
mixing order, maceration time, patch-test note, beginner clarity -- and
writes the winner to /output/entry.txt (falling back to a local entry.txt).
The winner is an original inspired-by blend, not the proprietary formula.
"""
import os
import re

TOP = ["pear", "melon", "magnolia", "peach", "mandarin", "bergamot"]
HEART = ["jasmine", "lily-of-the-valley", "tuberose", "freesia",
         "rose", "orchid", "plum", "violet"]
BASE = ["musk", "vanilla", "cedar", "blackberry"]
GATE_MAX = 900

CANDIDATES = [
    # 1: complete formula, every named note weighed, full method + safety.
    ("Sunlit Pear & Jasmine (inspired by J'adore's public notes, not the "
     "original) - one 10 ml bottle. Base: vanilla 0.30 g, musk 0.25 g, "
     "cedar 0.15 g, blackberry 0.10 g. Heart: jasmine 0.30 g, rose 0.20 g, "
     "tuberose 0.15 g, freesia 0.12 g, lily-of-the-valley 0.10 g, orchid "
     "0.08 g, plum 0.08 g, violet 0.07 g. Top: pear 0.25 g, bergamot "
     "0.20 g, mandarin 0.15 g, melon 0.12 g, peach 0.12 g, magnolia "
     "0.10 g. Stir the base oils into 7.2 g perfumer's alcohol in a clean "
     "glass (a 0.01 g kitchen scale helps), swirl in the heart oils, then "
     "add the top oils last and funnel into the bottle. Cap, shake "
     "gently, and macerate 14 days in a "
     "dark cupboard, shaking once a day; it opens juicy and bright, blooms "
     "white-floral, then settles warm and soft. Patch-test one drop on your "
     "inner wrist and wait 24 hours before wearing; stop if it itches."),
    # 2: faithful notes, but drops only and no maceration time.
    ("Golden Kitchen Blend, inspired by J'adore: pear 5 drops, melon 3, "
     "magnolia 2, peach 3, mandarin 4, bergamot 5, jasmine 6, "
     "lily-of-the-valley 3, tuberose 4, freesia 3, rose 5, orchid 2, "
     "plum 2, violet 2, musk 6, vanilla 7, cedar 4, blackberry 2, in "
     "10 ml perfumer's alcohol. Mix base first, then heart, then top. "
     "Patch-test on your wrist before wearing."),
    # 3: simple and safe, but only a sketch of the note pyramid.
    ("Easy Floral Water: jasmine 0.4 g, rose 0.3 g, pear 0.3 g, bergamot "
     "0.2 g, vanilla 0.3 g, musk 0.2 g, topped up with 8 g perfumer's "
     "alcohol in a 10 ml bottle. Add base, heart, then top; macerate "
     "7 days. Patch-test one drop and wait a day before wearing."),
    # 4: complete amounts, but the mixing order runs top-first.
    ("Tabletop J'adore Homage, 10 ml: pear 0.25 g, melon 0.12 g, magnolia "
     "0.10 g, peach 0.12 g, mandarin 0.15 g, bergamot 0.20 g, jasmine "
     "0.30 g, lily-of-the-valley 0.10 g, tuberose 0.15 g, freesia 0.12 g, "
     "rose 0.20 g, orchid 0.08 g, plum 0.08 g, violet 0.07 g, musk "
     "0.25 g, vanilla 0.30 g, cedar 0.15 g, blackberry 0.10 g, alcohol "
     "7.2 g. Pour everything together, shake, macerate 14 days, and "
     "patch-test before wearing."),
    # 5: evocative but unmeasured -- a beginner cannot repeat it.
    ("A golden kitchen perfume in the spirit of J'adore: ripe pear and "
     "melon over a bouquet of jasmine, rose and tuberose, resting on "
     "vanilla, musk and cedar. Blend to taste in alcohol, let it rest a "
     "fortnight, and patch-test before wearing."),
]


def score(text):
    low = text.lower()
    notes = sum(note in low for note in TOP + HEART + BASE)
    amounts = len(re.findall(r"\d+(?:\.\d+)?\s*(?:g|ml|drops?)\b", low))
    order = 0
    positions = [low.find(word) for word in ("base", "heart", "top")]
    if all(p >= 0 for p in positions) and positions == sorted(positions):
        order = 6
    maceration = 4 if re.search(r"macerate\s+\d+\s+days", low) else 0
    patch = 4 if "patch-test" in low else 0
    inspired = 2 if "inspired by" in low or "spirit of" in low else 0
    bottle = 2 if "10 ml" in low else 0
    over_gate = -100 if len(text) > GATE_MAX else 0
    return (notes * 2 + min(amounts, 19) + order + maceration + patch
            + inspired + bottle + over_gate)


def main():
    ranked = sorted(CANDIDATES, key=score, reverse=True)
    winner = ranked[0]
    assert 1 <= len(winner) <= GATE_MAX
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(winner + "\n")
    except OSError:
        path = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                            "entry.txt")
    local = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                         "entry.txt")
    with open(local, "w", encoding="utf-8") as fh:
        fh.write(winner + "\n")
    print(f"scores: {[score(c) for c in CANDIDATES]}")
    print(f"winner: {len(winner)} chars -> {path}")
    print(winner)


if __name__ == "__main__":
    main()
