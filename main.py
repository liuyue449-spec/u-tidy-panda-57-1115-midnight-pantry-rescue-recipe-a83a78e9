"""Midnight Pantry Rescue Recipe Cards.

Writes one structured recipe card (600-950 characters, cap 1000)
to /output/entry.txt: ingredients with exact ratios, a step-by-step
method, and one pro tip, all from cupboard staples.

Revision note: v1 told the cook to soft-boil the egg for 6 minutes
"while" 3-minute noodles cooked, which a tired cook cannot follow.
v2 sequences one pot honestly (egg first, noodles join it), spends
the seasoning packet instead of ignoring it, and gives the sauce
ratio as a memorable 2:1:1 so it survives without the card.
"""

import os

CARD = """MIDNIGHT PEANUT-CHILI NOODLES - serves 1, one pot, 12 minutes
Ingredients: 1 pack instant noodles (85 g) + half its seasoning; 2 tbsp peanut butter; 1 tbsp soy sauce; 1 tbsp chili crisp (or 1/2 tsp chili flakes + 1 tsp oil); 1 tsp sugar; 2 tsp vinegar or lime juice; 1 egg; 1/2 cup frozen peas; 150 ml hot noodle water.
Method:
1. Boil the egg 6 1/2 minutes for a jammy yolk. At minute 3 1/2, add noodles and peas to the same pot.
2. Meanwhile whisk peanut butter, soy, chili, sugar, vinegar and seasoning in your eating bowl - the 2:1:1 sauce.
3. Scoop 150 ml cooking water into the sauce, whisking to a glossy pour; drain noodles and peas.
4. Toss noodles through sauce 30 seconds until shiny. Peel, halve and crown with the egg.
Pro tip: add the starchy water in three splashes, whisking between each - dumped at once, peanut butter seizes into paste; coaxed, it turns to silk."""


def main() -> None:
    assert 600 <= len(CARD) <= 950, len(CARD)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(CARD + "\n")
    print(CARD)
    print(f"[{len(CARD)} characters]")


if __name__ == "__main__":
    main()
