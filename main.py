"""One-line excuse from a coffee machine that is slow on Monday."""

import os

LINE = (
    "It's Monday and I haven't had my coffee yet either — this first "
    "cup is me making my own, in slow motion."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
