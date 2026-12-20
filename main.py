"""Write the dog's one-line text to /output/entry.txt.

The line is a fixed string, so every run is byte-identical: a dog
that has spotted the suitcase, packed itself, and worked out exactly
what has to come out of the bag for the plan to work. At 90
characters it sits well inside the 1-160 character gate.
"""

import os

LINE = (
    "I saw the suitcase. I've packed myself. I fit if you remove "
    "the shoes and your conscience."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
