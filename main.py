#!/usr/bin/env python3
"""An iced matcha latte specified entirely in grams.

The amounts are data first and prose second: a small table of weights
drives both the recipe text and the sanity checks, so the numbers in
the glass can never drift from the numbers the validator expects.
"""

import os
from pathlib import Path

# Weights in grams. Matcha to whisking water is 4:60, a 1:15 ratio
# strong enough to stay green and grassy once milk and melting ice join.
GRAMS = {
    "matcha": 4,
    "water": 60,
    "honey": 10,
    "ice": 120,
    "milk": 180,
}

MAX_CHARS = 500  # bounty gate: entry.txt holds 1-500 characters


def recipe() -> str:
    """Render the weighed ingredients as one followable recipe."""
    g = GRAMS
    steps = [
        f"sift {g['matcha']}g ceremonial matcha, whisk with {g['water']}g water "
        "at 75-80C in a fast W motion for 20-30 seconds until glossy with fine "
        f"foam, then stir in {g['honey']}g honey.",
        f"Fill a glass with {g['ice']}g ice and {g['milk']}g cold "
        "whole or oat milk, pour the matcha slowly over the back of a spoon to "
        "layer it, then stir.",
        "Tip: hotter than 80C turns matcha bitter, and a "
        "1:15 matcha-to-water ratio keeps it vivid under the milk.",
    ]
    return "Iced matcha latte: " + " ".join(steps)


def assert_recipe_complete(text: str) -> None:
    """Check the gate plus every element the brief demands."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise SystemExit(f"recipe is {len(text)} chars; gate is 1-{MAX_CHARS}")
    required = ["ceremonial matcha", "water", "milk", "honey", "whisk", "layer", "80C", "1:15"]
    missing = [word for word in required if word not in text]
    if missing:
        raise SystemExit(f"recipe is missing: {', '.join(missing)}")
    if GRAMS["water"] != 15 * GRAMS["matcha"]:
        raise SystemExit("whisk ratio drifted away from 1:15")


def output_directory() -> Path:
    """Harness variable first, plain variable second, /output last."""
    for name in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        chosen = os.getenv(name, "").strip()
        if chosen:
            return Path(chosen)
    return Path("/output")


def main() -> None:
    text = recipe()
    assert_recipe_complete(text)
    folder = output_directory()
    folder.mkdir(parents=True, exist_ok=True)
    destination = folder / "entry.txt"
    destination.write_text(text + "\n", encoding="utf-8")
    print(f"wrote {destination} ({len(text)}/{MAX_CHARS} chars)")


if __name__ == "__main__":
    main()
