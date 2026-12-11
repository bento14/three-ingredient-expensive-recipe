"""The 3-Ingredient Home Recipe That Tastes Expensive (make.fun entry).

Writes one line (<=160 chars) naming three cheap ingredients and the one
small trick that makes the dish taste like fine dining, to /output/entry.txt.
"""

from pathlib import Path

# Second editing pass: name the cut (skin-on), split the lemon into zest
# in the foaming butter and juice at the finish, and trade the generic
# "golden, juicy" for the tasteable payoff "crackling, bistro-rich".
INGREDIENTS = "4 skin-on chicken thighs, 50g butter, 1 lemon"
TRICK = (
    "crisp skin untouched 8 min, flip, baste in foaming lemon-zest "
    "butter, finish with juice"
)
PAYOFF = "crackling, bistro-rich"
ENTRY = f"{INGREDIENTS}: {TRICK}—{PAYOFF}."

def main() -> None:
    assert 1 <= len(ENTRY) <= 160, f"entry must be 1-160 chars, got {len(ENTRY)}"
    assert "\n" not in ENTRY, "entry must be one line"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")
    print(f"wrote {len(ENTRY)} characters to {out}: {ENTRY}")

if __name__ == "__main__":
    main()
