"""Write the dog's review of the mailman to $MAKEFUN_OUTPUT_DIR/entry.txt.

The entry is a fixed string: one funny one-line review a dog gives the
mailman, under 200 characters. No network, no file reads, no secrets --
the program's only job is to deliver the entry byte-identically.
"""

import os

ENTRY = "He threw a package over the fence like it owed him money. I caught it. I am now the mailman. I take payment in treats."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
