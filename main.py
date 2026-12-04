#!/usr/bin/env python3
"""Fridge-Raid Power Scramble — make.fun entry.

Writes the competition recipe to entry.txt: one complete recipe for a
10-minute, high-protein breakfast a student can cook from a basic fridge.
Standard library only, no network, deterministic output.
"""

import os
import sys
from pathlib import Path

# The entry text: a catchy name, ingredients with amounts, numbered steps
# in order, and a rough protein figure per serving. Gate limit is 1000
# characters; this text stays under it.
RECIPE = """Fridge-Raid Power Scramble
Serves 1 · 10 minutes · about 35 g protein

Ingredients
- 2 large eggs
- 1 slice of bread
- 80 g frozen mixed veg (peas, sweetcorn, peppers)
- 30 g grated cheddar
- 100 g Greek yogurt
- 1 tsp butter or oil
- Salt, black pepper, a pinch of chilli flakes

Method
1. Melt the butter in a frying pan over medium heat. Tip in the frozen veg and cook 2 minutes, stirring, until hot and thawed.
2. Beat the eggs with a pinch of salt and pepper, pour into the pan and stir gently for 1-2 minutes until just set in soft curds.
3. Take off the heat and fold in the cheddar until melted. Toast the bread while the eggs rest.
4. Pile the scramble onto the toast, spoon the yogurt alongside, and finish with chilli flakes and more black pepper.

Tip: a dash of hot sauce or a squeeze of lemon wakes the whole plate up.
"""


def output_dir() -> Path:
    """Where entry.txt goes: an argument, then OUTPUT_DIR, then /output
    (the grader's mount), then the current directory."""
    if len(sys.argv) > 1:
        return Path(sys.argv[1])
    for name in ("OUTPUT_DIR", "MAKEFUN_OUTPUT_DIR"):
        value = os.environ.get(name)
        if value:
            return Path(value)
    if Path("/output").is_dir():
        return Path("/output")
    return Path.cwd()


def main() -> int:
    print("fridge-raid-breakfast: writing entry.txt")
    target = output_dir() / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(RECIPE, encoding="utf-8")
    print("fridge-raid-breakfast: entry.txt written")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
