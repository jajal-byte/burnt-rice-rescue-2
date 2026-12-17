"""Write the three-step burnt-rice rescue to /output/entry.txt."""

import os

TEXT = "1. Off the heat now; don't stir — stirring drags the burn through every grain. 2. Spoon the top into a bowl, leaving a finger's width above the char as your sacrifice; never scrape. 3. Cover with a damp towel 5 minutes, then fluff: it drinks the smoke, grains stay separate."


OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
