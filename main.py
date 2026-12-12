"""A dying laptop's last words, in one line.

The screen is flickering and the battery reads 1%. Instead of begging
for a charger, this laptop spends its final breath on an act of mercy:
taking the owner's 3 a.m. search history to the grave with it.
"""

import os

ENTRY = (
    "Flickering at 1%, I'm taking your 3 a.m. search history "
    "to the grave. Not blackmail\u2014mercy."
)


def main() -> None:
    # One line, inside the 120-character gate, no trailing newline.
    assert 1 <= len(ENTRY) <= 120, len(ENTRY)
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
