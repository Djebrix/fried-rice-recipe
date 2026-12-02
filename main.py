#!/usr/bin/env python3
"""Smoky miso-charred fried rice recipe.

Writes the complete recipe as UTF-8 text to /output/entry.txt
(or $ENTRY_OUTPUT_DIR/entry.txt when set). Python 3 stdlib only,
deterministic: the same bytes on every run.
"""

import os
import sys

RECIPE = """SMOKY MISO-CHARRED FRIED RICE \u2014 miso in the sauce, spring onions charred.

400g cold day-old rice. SAUCE: 1 tbsp light soy, 1 tsp dark soy, 1 tsp miso, 1 tsp oyster sauce, 1 tsp Shaoxing, 1/2 tsp sugar. PROTEIN: 100g lap cheong diced. EGG: 2 eggs, beaten. VEG: 80g peas, 1 carrot diced. AROMATICS: 3 garlic cloves, 1 tsp ginger, 3 spring onions, whites+greens apart.

1. HIGH, 1 tbsp oil: lap cheong 2 min till crisp; remove.
2. HIGH, 1 tbsp oil: garlic, ginger, onion whites 30 sec; scramble eggs 45 sec.
3. Add rice, HIGH: toss 2 min till toasty.
4. Sauce round the wok edge, toss 1 min. Fold in peas, carrot, lap cheong; 1 min.
5. Off heat, fold in onion greens.

VARIATIONS: (1) 120g prawns, seared 1 min a side. (2) Kimchi: 80g chopped kimchi with the rice, skip miso.
TIPS: (1) Cold day-old rice only \u2014 fresh rice clumps. (2) Screaming-hot wok; rest rice 30 sec between tosses. (3) Sauce round the edge, never on top \u2014 caramelises before soaking in; grains stay separate, never soggy.
"""


REQUIRED_SECTIONS = (
    "SAUCE:", "PROTEIN:", "VEG:", "EGG:", "AROMATICS:",
    "VARIATIONS:", "TIPS:",
)


def main() -> int:
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = RECIPE
    if not text.strip():
        print("error: recipe is only whitespace", file=sys.stderr)
        return 1
    if not 1 <= len(text) <= 1000:
        print(f"error: recipe is {len(text)} chars, must be 1-1000",
              file=sys.stderr)
        return 1
    missing = [s for s in REQUIRED_SECTIONS if s not in text]
    if missing:
        print(f"error: recipe missing sections: {missing}", file=sys.stderr)
        return 1
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print(f"wrote {path} ({len(text)} chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
