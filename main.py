#!/usr/bin/env python3
"""Kitchen Perfumery: An Inspired-by La Vie Est Belle Recipe.

Writes one short DIY perfume recipe to /output/entry.txt.
Deterministic, no network, reads nothing outside the repo.

Design: an original inspired-by blend from the public notes only --
blackcurrant and pear on top; iris, jasmine and orange blossom at the
heart; praline, vanilla, patchouli and tonka bean at the base. Every
ingredient is in grams a beginner can weigh on a 0.1 g kitchen scale:
6.0 g of fragrance oils (20%) in 24.0 g of perfumer's alcohol, a round
30.0 g batch. The sweet gourmand base leads, patchouli stays a whisper
so a first-timer cannot overdo it, and the steps run base-to-top with a
14-day maceration, closing on the patch test.
"""

import os

# Reviser note: I kept the patchouli deliberately faint so the praline
# sweetness reads first on skin and the earthiness only shows up late.

ENTRY = """Sweet Life, Kitchen-Made (inspired by La Vie Est Belle, not its formula) — 30.0g
Fragrance oils — Top: blackcurrant 0.6g, pear 0.6g. Heart: iris 0.8g, jasmine 0.8g, orange blossom 0.6g. Base: praline 0.9g, vanilla 0.8g, patchouli 0.4g, tonka bean 0.5g (6.0g oils). Perfumer's alcohol 24.0g. Bright fruit over powdery flowers, drying sweet and warm.
1. Set a clean, dry spray bottle on a 0.1g scale and tare it. Weigh in base, then heart, then top oils, taring after each.
2. Add the alcohol, cap, shake 30 seconds until clear.
3. Label and date it. Macerate 14 days in a cool, dark cupboard, shaking gently daily; rest 2 days before first spray.
Patch test first: spray a little on your inner elbow, wait 24 hours, and do not wear it if skin reddens or itches."""


def main() -> None:
    # Gate: UTF-8 text, 1-800 characters, not only whitespace.
    assert 1 <= len(ENTRY) <= 800, "entry must be 1-800 characters"
    assert ENTRY.strip(), "entry must not be only whitespace"
    # The recipe's arithmetic: oils sum to 6.0 g, batch to 30.0 g.
    oils = [0.6, 0.6, 0.8, 0.8, 0.6, 0.9, 0.8, 0.4, 0.5]
    assert abs(sum(oils) - 6.0) < 1e-9
    assert abs(sum(oils) + 24.0 - 30.0) < 1e-9
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
