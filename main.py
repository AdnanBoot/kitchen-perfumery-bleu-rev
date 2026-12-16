#!/usr/bin/env python3
"""Kitchen Perfumery: Bleu de Chanel-inspired DIY perfume recipe.

Writes one short recipe to /output/entry.txt. Stdlib only, deterministic.
The blend is a 10.0 g essential-oil concentrate diluted in 40.0 g of
perfumer's alcohol: a balanced pyramid with citrus and mint on top,
ginger and grapefruit in the heart, and cedarwood, sandalwood and
incense anchoring the base.
"""

import os

RECIPE = """BLEU KITCHEN - woody-citrus parfum inspired by Bleu de Chanel

Oils (10.0 g total):
Top: lemon 2.0 g, mint 0.5 g
Heart: grapefruit 1.5 g, ginger 1.5 g
Base: cedarwood 2.0 g, sandalwood 1.5 g, incense 1.0 g
Perfumer's alcohol 40.0 g

1. Weigh oils into a clean dark-glass bottle: base, then heart, then top.
2. Add the alcohol, cap, and shake gently for 30 seconds.
3. Macerate 4 weeks in a cool, dark cupboard; shake once a week.
4. Strain through a coffee filter into a spray bottle; rest 2 days, then wear.

Patch test: dab one drop on your inner arm and wait 24 hours. If skin reddens or itches, dilute more or stop. Citrus oils make skin sun-sensitive - stay out of the sun for 12 hours after spraying.
"""


def main():
    text = RECIPE.strip() + "\n"
    assert 1 <= len(text) <= 800, "entry must be 1-800 characters"
    # The oil weights in the recipe must add up to the stated 10.0 g total.
    oils = [2.0, 0.5, 1.5, 1.5, 2.0, 1.5, 1.0]
    assert abs(sum(oils) - 10.0) < 1e-9, "oil weights must total 10.0 g"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
