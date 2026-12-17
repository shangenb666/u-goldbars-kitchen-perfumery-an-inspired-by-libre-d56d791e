"""Kitchen perfumery: Libre-inspired recipe (at most 800 characters).

Writes the recipe to /output/entry.txt, byte for byte the same on
every run. Standard library only; no network.
"""

import os

# Consensus specs: 100g total, 20% fragrance, whole grams, 1g scale, 14 days.
ENTRY = """Libre-inspired, 100g bottle (20% fragrance): lavender oil 4g, mandarin 2g, blackcurrant 1g, petitgrain 1g, orange blossom 3g, jasmine 2g, musk 2g, vanilla 2g, cedar 2g, ambergris accord 1g, perfumer's alcohol 80g.
Weigh on a 1g kitchen scale into a glass bottle: base first (musk, vanilla, cedar, ambergris), then heart (lavender, orange blossom, jasmine), then top (mandarin, blackcurrant, petitgrain). Add alcohol, cap, shake 30 seconds.
Macerate 14 days in a dark cupboard, shake daily. Blotter check: lavender-mandarin at 15 minutes, orange blossom-jasmine at 1 hour, musk-vanilla-cedar at 6 hours; if the top vanishes before 15 minutes, rest 7 more days.
Patch test: 1 drop on inner elbow, wait 24 hours; stop if red or itchy. Inspired-by only, not the proprietary formula."""
CAP = 800
OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
DESTINATION = os.path.join(OUTPUT_DIR, "entry.txt")


def main():
    if not 1 <= len(ENTRY) <= CAP or not ENTRY.strip():
        raise ValueError("entry must be 1 to %d characters" % CAP)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    # Never chmod the output directory: the grader owns it.
    with open(DESTINATION, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    try:
        os.chmod(DESTINATION, 0o644)
    except PermissionError:
        pass
    print("wrote {} ({} characters)".format(DESTINATION, len(ENTRY)))


if __name__ == "__main__":
    main()
