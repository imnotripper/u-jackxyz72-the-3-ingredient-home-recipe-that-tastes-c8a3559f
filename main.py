"""The 3-Ingredient Home Recipe That Tastes Expensive — entry program.

Writes one single-line recipe to /output/entry.txt. Zero dependencies.
"""

import os

# Three ingredients only: cabbage, butter, lemon — no oil, no salt,
# nothing sneaking in as a fourth. The trick is the dry-pan char
# first, then the foaming-butter baste, lemon only at the end.
# 143 characters, inside the 160-character gate.
RECIPE = (
    "Char thick cabbage wedges in a dry hot pan, baste with foaming "
    "butter until the edges crisp, finish with lemon — a steakhouse "
    "side for pennies."
)


def main() -> None:
    # Gate guard: fail loudly rather than emit an invalid entry.
    # Report the measured length so a future edit that crosses the
    # 160-character gate is diagnosable from the error alone.
    assert 1 <= len(RECIPE) <= 160, (
        f"entry is {len(RECIPE)} characters; gate is 1-160"
    )
    assert "\n" not in RECIPE and RECIPE.strip(), (
        "entry must be a single non-empty line (no newline)"
    )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
