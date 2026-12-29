"""One-line recipe for the perfect grilled cheese sandwich.

Draft pick: the Parmesan-mayo crust is the memorable trick, and the line
names bread, cheese blend, crust fat, low heat with timing, and a rest,
all inside the 200-character cap.
Verified locally after a run: 173 characters, one line, cookable as written.
"""

import os

LINE = "Spread mayo mixed with grated Parmesan on sourdough, fill with grated Gruyère and sharp cheddar to the edges, cook low 3 min per side under a lid, rest 1 min before pulling."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as entry:
        entry.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
