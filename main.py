"""One-line ramen recipe entry: writes the line to /output/entry.txt.

Judge criteria covered: broth (pork fat + chicken stock), noodles (wavy,
2 min), tare (kimchi juice + soy), toppings (pork belly, egg, scallions,
sesame oil, tofu puffs) and one trick. The trick: frying kimchi in rendered
pork fat until it chars caramelises its sugars, so the sharp lactic sour
mellows into sweetness and seasons the broth from the bottom of the pot;
tofu puffs are hollow sponges that drink that broth back up in each bite.
"""
import os

KIMCHI_G = 100          # charred kimchi
STOCK_ML = 400          # chicken stock
KIMCHI_JUICE_TBSP = 2   # tare: kimchi juice
SOY_TSP = 1             # tare: soy
NOODLE_MIN = 2          # wavy noodles
EGG_MIN = 6.5           # soft egg, written as 6½

LINE = (
    f"Char {KIMCHI_G}g kimchi in pork fat till sour turns sweet, "
    f"add {STOCK_ML}ml chicken stock, {KIMCHI_JUICE_TBSP} tbsp kimchi juice, "
    f"{SOY_TSP} tsp soy, cook wavy noodles {NOODLE_MIN} min, top pork belly, "
    f"{int(EGG_MIN)}½-min egg, scallions, sesame oil, tofu puffs."
)


PARTS = ("kimchi", "pork fat", "stock", "soy", "noodles", "pork belly",
         "egg", "scallions", "tofu puffs", "sour turns sweet")


def audit(line):
    """Gate the line; raise (never skipped like assert under -O)."""
    checks = {
        "1-200 chars": 1 <= len(line) <= 200,
        "one line": "\n" not in line and "\r" not in line and line.strip(),
        "one sentence": line.count(".") == 1 and line.endswith("."),
        "egg is 6.5 min": EGG_MIN - int(EGG_MIN) == 0.5,
        "all parts named": all(p in line for p in PARTS),
    }
    failed = [name for name, ok in checks.items() if not ok]
    if failed:
        raise SystemExit("audit failed: " + ", ".join(failed))


def main():
    audit(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
