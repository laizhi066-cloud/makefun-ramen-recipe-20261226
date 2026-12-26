# One-line ramen: garlic-chili oil first, lime at the end.
import os

LINE = "Sizzle sliced garlic in chili oil 45 seconds, pour in 1 litre chicken stock, dissolve 25g miso, cook 120g noodles 180 seconds, add spinach, jammy egg, sesame seeds and a lime squeeze."
LIMIT = 200


def main() -> None:
    if LINE != LINE.strip():
        raise ValueError("entry must not carry leading or trailing space")
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("entry must stay on a single line")
    if not 1 <= len(LINE) <= LIMIT:
        raise ValueError(f"entry length {len(LINE)} outside 1..{LIMIT}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(f"wrote {len(LINE)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
