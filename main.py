"""One-Line Tech Roast — make.fun entry.

Writes a single roast of autocorrect to /output/entry.txt (or to
$MAKEFUN_OUTPUT_DIR when set). Python 3.13, standard library only.
The output is a fixed line, so every run is byte-identical.
"""

import os

LINE = (
    "My phone's autocorrect finished my apology before I did "
    "\u2014 it knows me better than my therapist, and charges less."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
