"""Write the dog's one-line text to /output/entry.txt.

The line is a fixed string, so every run is byte-identical: a deadpan
status update from a dog whose cat has taken the bed: the dog is on
the floor like a tenant who missed rent, and the only acceptable
forms of rescue are help or ham, in that order of urgency.
"""

import os

LINE = (
    "Update: the cat is asleep on my bed. I'm on the floor like a "
    "tenant who missed rent. Send help or ham."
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
