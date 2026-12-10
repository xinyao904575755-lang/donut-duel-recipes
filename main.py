#!/usr/bin/env python3
"""Donut Duel entry: writes one original donut recipe to /output/entry.txt.

The recipe is written by hand, in full, below. It is a complete yeast
donut recipe: exact ingredient amounts, a step-by-step method with times
and temperatures, and a matching glaze, written so a beginner can cook
from it. Output goes to $OUTPUT_DIR/entry.txt when OUTPUT_DIR is set
(local verification), otherwise to /output/entry.txt (the grader).
"""

import os
import sys

RECIPE = """Brown-Butter Maple-Glazed Yeast Donuts (makes 12)

Dough: 500 g bread flour, 60 g sugar, 7 g instant yeast, 8 g fine salt, 1 tsp cinnamon, 2 large eggs (100 g), 180 ml warm whole milk (40 C), 60 g soft unsalted butter, 1 tsp vanilla extract.

1. Whisk flour, sugar, yeast, salt and cinnamon. Add eggs, milk and vanilla; mix 3 min into a shaggy dough.
2. Knead in the butter a piece at a time, then knead 8 min until smooth, elastic and passing the windowpane test.
3. Cover and rise 60-75 min at about 24 C until doubled in size.
4. Roll 1.5 cm thick; cut 9 cm rings with a 3 cm hole. Reroll scraps once. Rise 30-40 min until puffy.
5. Fry in oil at 175 C, 60-75 seconds a side, until deep golden. Drain 2 min on a wire rack.
Glaze: whisk 120 g icing sugar, 60 ml maple syrup, 30 g brown butter, 1 tbsp milk and a pinch of salt until smooth. Dip warm donuts and let set 10 min. Best eaten the same day."""


def validate(text: str) -> str | None:
    """Return an error message if the recipe breaks the kit's rules."""
    if not (1 <= len(text) <= 1000):
        return f"entry is {len(text)} chars, must be 1-1000"
    if "Dough:" not in text or "Glaze:" not in text:
        return "recipe must have a dough section and a glaze section"
    if not text.strip().endswith("."):
        return "recipe must end in a period"
    return None


def main() -> int:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = RECIPE.strip() + "\n"
    err = validate(text)
    if err:
        print(err, file=sys.stderr)
        return 1
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print(f"wrote {path} ({len(text)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
