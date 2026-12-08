"""Write the one-line data2 entry to /output/entry.txt.

Pure standard library. Deterministic: the same bytes on every run.
"""

import os

LINE = "I renamed every variable to data2 because if everything shares one name, nothing can ever be called by the wrong one — and grep finally returns the whole program."

OUTPUT_PATH = "/output/entry.txt"


def main():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
