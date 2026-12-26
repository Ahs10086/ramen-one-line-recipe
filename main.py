"""Write the one-line ramen recipe entry to /output/entry.txt."""

import os

ENTRY = (
    "Tare—25ml soy, 10ml mirin, 5g sugar, 5ml black-garlic oil—in a "
    "warmed bowl; add 350ml chicken-ginger stock simmered 15min at "
    "90°C, 120g noodles boiled apart 90s, 6½min egg, chashu, "
    "10g scallions."
)


def main() -> None:
    # Gate: UTF-8 text of 1 to 200 characters, a single sentence on one line.
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    assert "\n" not in ENTRY and ENTRY.strip() == ENTRY
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
