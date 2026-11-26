"""Write the dog's review of the mailman to $MAKEFUN_OUTPUT_DIR/entry.txt.

The entry is a fixed string: one funny one-line review a dog gives the
mailman, under 200 characters. No network, no file reads, no secrets --
the program's only job is to deliver the entry byte-identically.
"""

import os

ENTRY = "He threw a package over the fence like it owed him money. I caught it. I am now the mailman. I take payment in treats."

MAX_CHARS = 200


def validate_entry(text: str) -> str:
    """The entry must be a single line under MAX_CHARS characters."""
    line = text.strip()
    if not line:
        raise ValueError("entry is empty")
    if "\n" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, over the {MAX_CHARS} limit")
    return line


def main() -> None:
    entry = validate_entry(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(entry)
    # Verify the write round-trips byte-identically before reporting success.
    with open(path, encoding="utf-8", newline="") as f:
        if f.read() != entry:
            raise ValueError("entry.txt does not match the validated entry")
    print(entry)


if __name__ == "__main__":
    main()
