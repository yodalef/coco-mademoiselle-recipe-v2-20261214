"""Emit one small homemade perfume recipe for the contest gate."""

import os
from pathlib import Path

# The contest gate allows at most eight hundred characters.
CEILING = 800

RECIPE = (
    "Kitchen-Table Rose Hour (20 ml spray): grab a clean 20 ml spray bottle, "
    "a teaspoon, fragrance or essential oils, plain vodka, distilled water, "
    "and baking glycerin. 1) In the bottle, start with the base that should "
    "linger: 5 drops patchouli, 3 vetiver, 4 vanilla, 3 white musk. "
    "2) Add the heart over it: 7 drops May rose, 5 jasmine, 4 lychee, so the "
    "floral centre stays plump rather than powdery. 3) Finish with the "
    "sparkle: 8 drops Sicilian orange and 7 bergamot. 4) Pour in 15 ml vodka, "
    "3 ml distilled water and 1 drop glycerin; cap and shake for 20 seconds. "
    "Rest overnight in a dark cupboard, shake before spraying, and patch-test "
    "inside your elbow; keep it off broken skin. Citrus flashes first, "
    "rose and jasmine follow, then a soft musky vanilla trail remains."
)


def deliver() -> None:
    if not 1 <= len(RECIPE) <= CEILING:
        raise ValueError(f"recipe length {len(RECIPE)} breaks the gate")
    destination = Path(os.environ.get("OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(RECIPE, encoding="utf-8")


if __name__ == "__main__":
    deliver()
