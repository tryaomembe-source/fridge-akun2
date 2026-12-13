"""The fridge light files its 3 a.m. incident report.

One line, spoken by the bulb that has watched this kitchen all
night: half a cheesecake disappears standing up, the excuse is
pure geometry ('just fixing the slice line'), and by breakfast
the dog — who cannot reach the shelf, let alone lie this well —
will somehow be the one in trouble.
"""

import os

ENTRY = (
    "3 a.m. I saw half a cheesecake vanish, no plate, to 'fixing the "
    "slice line' — at breakfast you'll blame the dog, who can't reach "
    "the shelf, or lie this well."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(ENTRY)
    print(f"({len(ENTRY)} characters, {len(ENTRY.split())} words)")


if __name__ == "__main__":
    main()
