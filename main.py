import os

RECIPE = """Stiletto at Midnight: 50g Good Girl-inspired eau de parfum, 18% oils, about 6-8 hours of wear. Weigh perfume oils, only these notes, on a kitchen scale.
Heart (bright florals, loudest): tuberose 2g, jasmine sambac 2g.
Middle (dark roast): coffee 1g, cacao 1g.
Base (sweet warmth): almond 1g, tonka bean 1g, vanilla 1g.
Carrier: perfumer's alcohol 41g. Total 50g; 9g oils = 18%.
Mix in order: 1) Base oils into a clean dark-glass bottle. 2) Coffee and cacao in; swirl 30 seconds. 3) Tuberose and jasmine in; swirl. 4) Half the alcohol, cap, shake gently 1 minute; rest in, shake 1 minute. No flames: alcohol burns.
Macerate sealed, cool and dark, 28 days; shake every 3 days. Paper-strip test days 7, 14, 28: coffee shouting, rest 7 more days; florals fading, next batch move 1g vanilla to tuberose. Label name, date.
Safety: never undiluted, never past the supplier's skin limit. Patch-test one drop inside the elbow, wait 24 hours, stop and wash if red or itchy. Keep from eyes, children, pets.
"""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
