"""One Pound, One Perfect Banana Cake.

Writes the recipe text to <output_dir>/entry.txt, where output_dir is
$MAKEFUN_OUTPUT_DIR or /output by default. Standard library only.
The output is a fixed string: byte-identical on every run.
"""

import os

RECIPE = (
    "1 lb (454 g) each: self-raising flour, soft butter, caster sugar, "
    "shelled eggs, peeled very ripe bananas (about 4, blackened). "
    "Heat oven to 170\u00b0C (325\u00b0F); butter and line a 23 cm (9 in) round tin.\n"
    "Cream butter and sugar 4 min until pale. Mash bananas almost smooth. "
    "Beat in eggs one at a time, stir in bananas, fold in flour until just combined.\n"
    "Bake 55-65 min until golden and a skewer comes out clean. "
    "Cool 10 min in the tin, then turn out.\n"
    "Tender, damp, close crumb; smells of caramelised banana and brown butter; "
    "tastes intensely banana-sweet with a buttery finish.\n"
    "VARIATIONS: 1) Spiced walnut: add 100 g walnuts and 2 tsp cinnamon; "
    "serve warm. 2) Chocolate swirl: swirl in 100 g melted dark chocolate "
    "for a marbled cake.\n"
    "TIPS: 1) Moist crumb: stop mixing at flour streaks, or the crumb turns "
    "tough and dry. 2) Even rise: middle shelf, do not open the door before "
    "45 min, or the centre sinks. 3) Banana flavour: use bananas that smell "
    "sweet at arm's length; pale yellow ones taste of nothing."
)


def main() -> None:
    if not 1 <= len(RECIPE) <= 1000 or not RECIPE.strip():
        raise ValueError("recipe must be 1-1000 non-blank characters")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
