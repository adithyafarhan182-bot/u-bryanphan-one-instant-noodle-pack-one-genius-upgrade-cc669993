"""Write the one-sentence instant-noodle upgrade entry."""

import os

ENTRY = (
    "Whisk the seasoning packet with tangy Kewpie mayo and a golden egg yolk, "
    "then toss in steaming noodles until each strand is glossy, creamy and "
    "ramen-shop rich."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 180, len(ENTRY)
    assert ENTRY.strip() == ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
