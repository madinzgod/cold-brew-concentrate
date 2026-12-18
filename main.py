import os

# The 3-Minute Barista Cold Brew Concentrate Formula.
# One recipe, at most 180 characters: exact grams, grind cue,
# steep time, dilution ratio, and the anti-bitterness secret.
text = (
    "100g coarse coffee (breadcrumb-size) +500g cold water in jar; "
    "stir 10s, cover, steep 16h. Strain via paper; never "
    "squeeze grounds—bitterness lives there. Dilute 1:2 with water."
)

assert 1 <= len(text) <= 180, len(text)
assert "\n" not in text

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(text)
