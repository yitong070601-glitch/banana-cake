"""One Pound, One Perfect Banana Cake.

The entry program for make.fun's "One Pound, One Perfect Banana Cake"
bounty (u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5).

It writes one complete classic banana cake recipe -- one pound each of
flour, butter, sugar, eggs and very ripe bananas, amounts in pounds and
grams, mixing and baking steps with times and temperatures, two variation
ideas and three fail-proof tips -- to /output/entry.txt. The recipe is
fixed text: the program is deterministic, takes no input, reads nothing
from the network, and writes 782 characters.
"""

import os

SECTIONS = [
    "ONE POUND, ONE PERFECT BANANA CAKE",
    "1 lb (454 g) each: plain flour, soft butter, caster sugar, eggs "
    "(about 8), very ripe bananas (about 4, mashed).",
    "1. Heat oven to 180C/350F. Butter and line a 9-inch loaf tin.",
    "2. Cream butter and sugar until pale, 4 min. Beat in eggs one at a time.",
    "3. Fold in mashed bananas and 1 tsp vanilla, then flour with 2 tsp "
    "baking powder and a pinch of salt. Do not overmix.",
    "4. Pour in, bake 55-60 min until a skewer comes out clean. "
    "Cool 10 min in the tin. Serve warm, thickly sliced, with salted butter.",
    "Variations: swap half the sugar for brown sugar and add a handful "
    "of walnuts; or swirl in 2 tbsp cocoa for a marble loaf.",
    "Tips: use bananas black-spotted, not just yellow; weigh everything "
    "- a pound is a pound; if the top browns early, tent with foil.",
]

RECIPE = "\n".join(SECTIONS)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    # No trailing newline: the gate counts every character, so the file
    # holds exactly the recipe, 782 characters, nothing else.
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(RECIPE)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
