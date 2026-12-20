import os

SENTENCE = (
    "Whisk the seasoning packet into sizzling garlic-chili oil, then toss the "
    "noodles with a jammy egg, scallions, and a squeeze of lime for a glossy, "
    "fiery, restaurant-worthy bowl."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(SENTENCE)
