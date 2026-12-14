"""One warm line to stick on a bathroom mirror."""

import os

LINE = (
    "You survived every worst day so far, your hair is doing its best, "
    "and nobody is zooming in nearly as much as you think."
)


def main() -> None:
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
