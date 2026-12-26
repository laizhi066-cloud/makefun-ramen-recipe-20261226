# Ramen in one line: chili-garlic oil opens, lime closes the bowl.
# Entry writer for the ramen recipe contest; cap is 200 chars.
import os
from pathlib import Path

RECIPE = "Sizzle sliced garlic in chili oil 45 seconds, pour in 1 litre chicken stock, dissolve 25g miso, cook 120g noodles 180 seconds, add spinach, jammy egg, sesame seeds and a lime squeeze."
CHAR_CAP = 200
DEST = Path("/output/entry.txt")


def check(text: str) -> str:
    if text != text.strip():
        raise SystemExit("recipe carries stray padding")
    if len(text.splitlines()) != 1:
        raise SystemExit("recipe must stay a single line")
    if not 1 <= len(text) <= CHAR_CAP:
        raise SystemExit(f"recipe is {len(text)} chars, cap {CHAR_CAP}")
    return text


def main() -> None:
    line = check(RECIPE)
    DEST.parent.mkdir(parents=True, exist_ok=True)
    DEST.write_text(line + os.linesep, encoding="utf-8")
    print(f"ramen entry: {len(line)} chars -> {DEST}")


if __name__ == "__main__":
    main()
