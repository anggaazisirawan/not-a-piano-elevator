"""Between floors, on purpose.

The elevator's excuse needs one petty, concrete grievance: a
passenger who treats the button panel like an instrument, and a
machine that finally refuses to play along.
"""

import os

EXCUSE_PARTS = [
    "I stopped between floors because someone mashed every",
    "button again, and I refuse to be a piano for a man",
    "carrying soup.",
]


def assemble():
    line = " ".join(EXCUSE_PARTS)
    assert "\n" not in line
    assert len(line) <= 160, len(line)
    assert line.startswith("I stopped")
    return line


def main():
    line = assemble()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    print(f"elevator excuse filed: {len(line)} chars")


if __name__ == "__main__":
    main()
