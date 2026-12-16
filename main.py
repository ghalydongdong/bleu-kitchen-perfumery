import os

TEXT = """A blue-hour citrus-wood scent, built on a kitchen scale.

For 10 g finished perfume oil blend:
- Lemon 1.8 g
- Grapefruit 1.6 g
- Mint 0.5 g
- Ginger 0.7 g
- Cedarwood 2.2 g
- Sandalwood 2.4 g
- Incense 0.8 g

Mixing: weigh woods first, stir in incense and ginger, add grapefruit, lemon, and mint last. Cap, roll 1 minute, label with the date.

Maceration: rest 7 days dark, rolling daily. Citrus softens, woods round out, incense stops shouting.

Patch test: one drop on the inner elbow, wait 24 hours; skip it if red or itchy."""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
