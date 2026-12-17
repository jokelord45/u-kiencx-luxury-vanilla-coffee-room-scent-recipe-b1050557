"""Luxury Vanilla Coffee Room Scent Recipe — make.fun entry.

Writes one short English recipe (gate: UTF-8, 1-800 characters) to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt), mode 0644.
Stdlib only, deterministic, no network.
"""
import os

ENTRY = """Velvet Nightcap — vanilla-coffee room scent (one simmer pot)
Mix: 500 ml water, 2 Tbsp whole coffee beans, lightly cracked, 1 vanilla pod, split (or 2 tsp vanilla extract), 1 Tbsp brown sugar, 1 cinnamon stick, 2 strips orange peel, pinch of salt.
1) Add all but extract to a small pan; bring just to a simmer, never a boil.
2) Cover 5 minutes, then uncover on lowest heat 20-30 minutes, topping up water; stir in extract off the heat.
3) Pour into a heatproof bowl; refresh with 100 ml hot water as it cools.
Scent: warm espresso folded into vanilla custard, caramel and orange — plush, balanced, not sugary. Room scent only: do not apply to skin, and never leave simmering unattended.
"""


def main() -> None:
    assert 1 <= len(ENTRY) <= 800, len(ENTRY)
    assert ENTRY.strip()
    for needed in ("500 ml", "vanilla", "coffee", "Scent:", "never a boil",
                   "do not apply to skin"):
        assert needed in ENTRY, needed
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)
    os.chmod(path, 0o644)
    print(f"wrote {path} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
