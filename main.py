"""Write a beginner DIY perfume recipe in a citrus-rose-patchouli spirit.

The recipe is a fixed, deterministic text: an original inspired-by
blend built from the public notes (Sicilian orange and bergamot;
May rose, jasmine and lychee; patchouli, vetiver, vanilla and white
musk), not a copy of any commercial formula. It is written to
/output/entry.txt, the path the competition harness reads, creating
the directory first so the program does not depend on the current
working directory.
"""

from pathlib import Path

RECIPE = """Citrus Rose Patchouli — a 30 ml inspired-by perfume

You need: a clean 30 ml glass spray bottle, 27 ml perfumer's alcohol
(or the highest-proof clear vodka you can get), a small funnel, and
these cosmetic-grade oils. Drops are counted with a standard dropper.

Base (add first): 6 drops patchouli, 3 drops vetiver, 5 drops
vanilla oleoresin, 6 drops white musk fragrance oil.
Heart: 10 drops rose (May rose if you can find it), 8 drops jasmine,
4 drops lychee fragrance oil.
Top (add last): 18 drops bergamot FCF (the non-phototoxic kind),
14 drops sweet orange, Sicilian if available.

Pour the alcohol into the bottle, add the oils in the order above,
cap it, and roll it gently between your palms for a minute — do not
shake hard. Label it with the date. Rest it in a dark cupboard for
two weeks, rolling it once a day; the citrus will soften and the
rose and patchouli will marry. Then spray from about 15 cm onto
pulse points — two sprays is plenty — and store the bottle away
from sunlight and bathroom steam.

Safety: this is about 12% fragrance, so patch-test on your inner
wrist first, keep it off broken skin and away from flames, and check
each supplier's usage limit for the lychee and musk fragrance oils —
if a limit is lower than the drops above, use the limit. Expect a
bright orange opening, a rosy-jasmine heart with a lychee lift, and
a warm patchouli-musk dry-down that lasts most of the day.
"""


def check(recipe: str) -> str:
    """Fail loudly rather than emit an empty recipe."""
    if len(recipe.strip()) < 200:
        raise ValueError("recipe is too short to follow")
    return recipe


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(check(RECIPE), encoding="utf-8")


if __name__ == "__main__":
    main()
