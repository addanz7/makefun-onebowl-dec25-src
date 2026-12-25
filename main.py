"""Entry for make.fun: One Bowl, Five Minutes — Best High-Protein Snack."""

import os

ENTRY = (
    "Whisk 200g Greek yogurt, 1 scoop whey and 1 tbsp peanut butter; "
    "crown with banana and granola — creamy, crunchy, ~45g protein, no cooking."
)


def main() -> None:
    assert "\n" not in ENTRY and len(ENTRY) <= 180, "recipe must be one line, ≤180 chars"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
