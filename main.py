"""Indonesia in One Line — entry for make.fun.

Writes a single vivid line promoting Indonesia to /output/entry.txt.
"""

import os

LINE = (
    "Sunrise over Borobudur, sate smoke in a Bali night market, "
    "reef-blue water at your feet — one trip to Indonesia, a lifetime "
    "of stories."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
