#!/usr/bin/env python3
"""Write one short iced matcha latte recipe, in grams, to /output/entry.txt.

The recipe is deliberately plain: four weighed ingredients plus ice, a
whisking step, a layering step, and a single temperature tip.  The ratios
follow the usual cafe balance for one glass -- roughly 4 g of ceremonial
matcha whisked into 60 g of warm water, then poured over 180 g of cold
milk -- strong enough to taste of matcha once the ice starts to melt,
without turning bitter or milky.
"""

import os
from pathlib import Path

# One glass, everything weighed.  Honey is the sweetener because it
# dissolves cleanly in the warm whisked matcha instead of sinking.
INGREDIENTS = (
    "4g ceremonial matcha, 60g water, 180g cold whole milk, "
    "10g honey, 100g ice."
)

STEPS = (
    "1. Sift matcha into a bowl. Add honey and 60g water at 75°C; "
    "whisk briskly in an M shape for 30 seconds until smooth and "
    "lightly frothy.",
    "2. Add ice and milk to a glass. Pour matcha slowly over the ice "
    "so it layers on top; stir before drinking.",
)

TIP = (
    "Tip: keep the water at 75°C, never boiling -- hotter water "
    "makes ceremonial matcha bitter."
)


def build_entry() -> str:
    """Assemble the entry text exactly as the judge will read it."""
    lines = [
        "Iced Matcha Latte (1 glass)",
        INGREDIENTS,
        *STEPS,
        TIP,
    ]
    return "\n".join(lines) + "\n"


def main() -> None:
    entry = build_entry()
    # The gate accepts 1 to 500 characters of non-blank UTF-8 text.
    assert 1 <= len(entry) <= 500, len(entry)
    assert entry.strip(), "entry must not be blank"
    target = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(entry, encoding="utf-8")


if __name__ == "__main__":
    main()
