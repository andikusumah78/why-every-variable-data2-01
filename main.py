"""Write the one-line data2 entry to /output/entry.txt.

Pure standard library. Deterministic: the same bytes on every run.
"""

import os
import sys

LINE = "I renamed every variable to data2 because if everything shares one name, nothing can ever be called by the wrong one — and grep finally returns the whole program."

OUTPUT_PATH = "/output/entry.txt"


def main():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    # Verify the write: the file must hold exactly the line, byte for byte.
    with open(OUTPUT_PATH, encoding="utf-8", newline="") as f:
        written = f.read()
    if written != LINE:
        print("entry mismatch: /output/entry.txt does not hold the line", file=sys.stderr)
        raise SystemExit(1)


if __name__ == "__main__":
    main()
