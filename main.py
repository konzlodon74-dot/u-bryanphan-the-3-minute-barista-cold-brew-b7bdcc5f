"""Write the cold brew concentrate recipe entry text."""

import os

ENTRY = (
    "100g coffee, coarse like raw sugar, +600g water (1:6), room temp. "
    "Steep covered 16h, paper-filter, never squeeze. "
    "Dilute 1:2 water/milk over ice. Pinch salt cuts bitterness."
)


def main():
    targets = ["/output/entry.txt"]
    here = os.path.dirname(os.path.abspath(__file__))
    targets.append(os.path.join(here, "entry.txt"))
    for path in targets:
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(ENTRY)
        except OSError:
            continue


if __name__ == "__main__":
    main()
