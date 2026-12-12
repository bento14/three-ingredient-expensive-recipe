"""The 3-Ingredient Home Recipe That Tastes Expensive (make.fun entry, v2).

Upgrade after v1 (lemon-butter chicken thighs) dropped in round 2 and
the board around it filled with the same chicken/miso/brown-butter
cluster. v2 changes concept to fondant potatoes: a named restaurant
technique from three cheap ingredients. Skill: copywriter (25
candidates, 5-pass edit) + eval-frameworks (sliced gate vs v1: wins
exactness, ordinariness and fine-dining result, loses no slice).

Writes one line (<=160 chars) to /output/entry.txt.
"""

from pathlib import Path

INGREDIENTS = ["800g potatoes", "60g butter", "3 garlic cloves"]
# Second editing pass: the draft ran 164 chars, over the 160 gate.
# Cut the verb "cut" (the 3cm coins already imply it) rather than any
# tasteable word: deep-gold, crisp faces and creamy centres all stay,
# landing exactly on 160.
METHOD = [
    "3cm coins",
    "sear flat sides deep-gold",
    "lid low 15 min",
    "baste garlic butter",
]
PAYOFF = "crisp faces, creamy centres, fondant-rich"


def build_entry() -> str:
    return f"{', '.join(INGREDIENTS)}: {', '.join(METHOD)}—{PAYOFF}."


def validate(entry: str) -> None:
    assert 1 <= len(entry) <= 160, f"entry must be 1-160 chars, got {len(entry)}"
    assert "\n" not in entry, "entry must be one line"
    assert entry.count(",") >= 2, "entry must name three ingredients"


def main() -> None:
    entry = build_entry()
    validate(entry)
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(entry, encoding="utf-8")
    print(f"wrote {len(entry)} characters to {out}: {entry}")


if __name__ == "__main__":
    main()
