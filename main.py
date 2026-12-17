import os
from pathlib import Path

RECIPE = (
    "100g coarse-ground coffee + 800g room-temp water (1:8), jar; stir, steep 16h fridge; "
    "paper-filter, don't squeeze grounds; dilute 1:1 on ice. Secret: pinch salt kills bitterness."
)


def validate(recipe: str) -> str:
    """Return the recipe only if it fits the brief: one line, 1-180 characters."""
    if not recipe.strip():
        raise ValueError("recipe must not be empty")
    if "\n" in recipe or "\r" in recipe:
        raise ValueError("recipe must be exactly one line")
    if not 1 <= len(recipe) <= 180:
        raise ValueError(f"recipe must be 1-180 characters, got {len(recipe)}")
    for required in ("100g", "800g", "1:8", "16h", "1:1"):
        if required not in recipe:
            raise ValueError(f"recipe is missing exact measure {required}")
    return recipe


def main() -> None:
    recipe = validate(RECIPE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(recipe + "\n", encoding="utf-8")
    print(recipe)


if __name__ == "__main__":
    main()
