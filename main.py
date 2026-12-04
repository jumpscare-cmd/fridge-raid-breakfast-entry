#!/usr/bin/env python3
"""Fridge Raid Breakfast entry: write the recipe text to /output/entry.txt.

Deterministic: the same fixed recipe text is written on every run.
"""

import os

RECIPE = """Sunrise Smash: Cheesy Egg-Oat Pan Cake

A 10-minute, one-pan breakfast with ~30 g protein.

Ingredients (1 serving):
- 2 eggs
- 40 g rolled oats
- 50 g frozen spinach
- 30 g grated cheese
- 100 g Greek yogurt
- Salt, pepper, 1 tsp oil

Steps:
1. Beat the eggs, stir in the oats and a pinch of salt; rest 1 minute.
2. Heat the oil in a pan over medium heat; wilt the spinach for 1 minute, pressing out excess water so the cake stays crisp.
3. Pour the egg-oat mix over the spinach; cook 2 minutes until the edges set.
4. Flip, scatter the cheese, cook 1 more minute until golden.
5. Slide onto a plate, top with yogurt and black pepper.

Protein: ~30 g per serving. Total time: 10 minutes.
"""

def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE)

if __name__ == "__main__":
    main()
