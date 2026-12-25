"""Write a beginner-friendly 100 g Santal-inspired perfume recipe."""

from pathlib import Path

ENTRY = """Kitchen-table Santal-style perfume (100 g)
Set out a 0.1 g scale, clean glass bottle, small funnel and perfumer's ethanol. Stocks are pre-diluted by weight in perfumer's ethanol; weigh each stock as listed, never the neat potent material.
Weigh: sandalwood accord 7.2 g; iris/orris, 10% stock 4 g; leather accord, 10% stock 2 g; cedar accord 1.5 g; papyrus accord 1 g; ambrox, 10% stock 1 g; cardamom, 10% stock 0.8 g; violet leaf, 1% stock 0.5 g; perfumer's ethanol 82 g. Total: 100.0 g.
First weigh the sandalwood, cedar and papyrus accords into the bottle. Add the iris, leather, ambrox, cardamom and violet stocks, then add ethanol. Cap and gently roll until uniform. Leave sealed in a cool, dark cupboard to macerate for 2 weeks, gently rolling daily during week one, then cure undisturbed for 1 more week (3 weeks total). Patch-test a small spot on your inner forearm; wait 24 hours and stop if irritation occurs. External use only; keep away from flame and eyes."""

AMOUNTS = (7.2, 4, 2, 1.5, 1, 1, 0.8, 0.5, 82)
# Keep ingredient weights in the same order as the recipe list.
assert abs(sum(AMOUNTS) - 100.0) < 1e-9  # the listed grams make exactly a 100 g batch


def main() -> None:
    """Write and report the recipe."""
    if len(AMOUNTS) != 9:
        raise ValueError("Expected nine ingredient amounts")
    if not 1 <= len(ENTRY) <= 1000:
        raise ValueError(f"Entry must be 1–1000 characters; got {len(ENTRY)}")

    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")

    print(ENTRY)
    print(f"\nCharacters: {len(ENTRY)}")
    print(f"Gram sum: {sum(AMOUNTS):.1f} g")


if __name__ == "__main__":
    main()
