#!/usr/bin/env python3
"""Fridge Raid Breakfast entry.

Writes one 10-minute, high-protein student breakfast recipe to
/output/entry.txt (the file the make.fun gate scores: UTF-8, 1-1000
characters). Standard library only, deterministic, no network.
"""

import os

ENTRY = """Sunrise Fridge-Raid Power Scramble
Serves 1 | 10 minutes | 1 pan | ~35 g protein

Ingredients
- 2 eggs
- 100 g Greek yogurt
- 30 g rolled oats (3 tbsp)
- 30 g grated cheddar
- 1 handful frozen spinach (about 50 g)
- 1 slice bread
- 1 tsp butter or oil, salt, pepper, garlic powder, pinch of chilli flakes

Steps
1. Melt the butter in a pan over medium heat; tip in the spinach and cook 1 minute until thawed.
2. Whisk the eggs with the yogurt, oats, garlic powder, salt and pepper.
3. Pour into the pan and stir gently for 2 minutes until soft curds form with golden edges, then fold in the cheddar until it melts.
4. Toast the bread while the eggs finish, then slide the scramble on top.
5. Finish with chilli flakes and a spoonful of the yogurt on top. Eat straight from the pan if you are late.

Cost: about $1.20 a serving, well under $5. The oats and yogurt make it filling until lunch."""


def main() -> None:
    path = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        # Local runs may not be able to write to /output; fall back to ./output.
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    print(ENTRY)
    print(f"\n[wrote {len(ENTRY)} characters to {path}]")


if __name__ == "__main__":
    main()
