"""Donut Duel: Recipes Go Head to Head.

Writes a complete brown-butter vanilla-glazed donut recipe (851
characters, well inside the 1-1000 character gate) to /output/entry.txt.

The program self-checks the gate before writing: the text must be
1-1000 characters, not only whitespace, and must contain the three
parts the judge weighs first — exact-amount ingredients, a timed
method with temperatures, and a glaze.
"""

import os

ENTRY = """Brown Butter Vanilla-Glazed Donuts (makes 12)

Dough: 500g bread flour, 60g sugar, 7g instant yeast, 8g salt, 240ml warm whole milk (40°C), 2 eggs, 60g butter, 1 tsp vanilla extract.
Glaze: 150g icing sugar, 3 tbsp milk, 1 tsp vanilla extract, pinch of salt.
1. Melt the butter over medium heat for 3-4 min until golden brown and nutty, then cool 10 min.
2. Whisk flour, sugar, yeast and salt. Add milk, eggs, vanilla and the cooled butter; knead 8 min until smooth and elastic.
3. Cover and rise 1 hour until doubled. Roll to 1.5cm thick, cut 12 rings with a floured 8cm cutter and a 3cm hole, then rest 30 min until puffy.
4. Heat 3cm of oil in a deep pan to 175°C. Fry 3 at a time, 60-75 seconds per side, until deep golden. Drain 2 min on paper towels.
5. Whisk the glaze until smooth. Dip each warm donut, let set 10 min, then serve the same day."""


def main() -> None:
    assert 1 <= len(ENTRY) <= 1000, "entry must be 1-1000 characters"
    assert ENTRY.strip(), "entry must not be only whitespace"
    for marker in ("Dough:", "Glaze:", "175°C", "60-75 seconds"):
        assert marker in ENTRY, f"entry missing required part: {marker}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
