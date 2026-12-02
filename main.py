import os

# Competition pitch line — first person, specific macros/ingredients, ironic twist on the eater.
LINE = "One kilo, 140 grams of protein: Greek-yogurt dough, double chicken, turkey pepperoni — and a photo angle that hides the fact I finished it before the macros even synced to my app."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", os.path.dirname(os.path.abspath(__file__)))
    entry_path = os.path.join(out_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
