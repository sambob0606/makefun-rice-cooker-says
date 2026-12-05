"""Rice cooker one-liner entry.

Writes a single line, in the voice of a rice cooker that has watched
its person from the counter for years, to /output/entry.txt.
The gate accepts 1 to 140 characters of UTF-8 text.
"""

import os

LINE = (
    "Seven years of your 2 a.m. spoonfuls straight from my pot, "
    "and you still introduce me to guests as 'the thing I never use.'"
)


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 140, len(text)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text + "\n")


if __name__ == "__main__":
    main()
