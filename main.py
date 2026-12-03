"""Adulthood, Reviewed in One Sentence.

Writes a single one-sentence product review of being an adult to
$MAKEFUN_OUTPUT_DIR/entry.txt and verifies it against the kit's gate:
UTF-8 text, 1 to 160 characters, at most 25 words, a single line.
Standard library only.
"""

import os

ENTRY = (
    "One star. I bought adulthood for the freedom; it arrived as "
    "laundry, sleep, and small talk, and there's no cancel button."
)

MAX_CHARS = 160
MAX_WORDS = 25


def main() -> None:
    output_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(output_dir, exist_ok=True)

    text = ENTRY.strip()
    chars = len(text)
    words = len(text.split())
    if not 1 <= chars <= MAX_CHARS:
        raise SystemExit(f"entry is {chars} chars, must be 1-{MAX_CHARS}")
    if words > MAX_WORDS:
        raise SystemExit(f"entry is {words} words, must be at most {MAX_WORDS}")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")

    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)

    # Read back and verify the delivered file itself: same text, and the
    # gate counts (chars, words, single line) re-derived from the file.
    with open(path, "r", encoding="utf-8") as f:
        read_back = f.read()
    if read_back != text:
        raise SystemExit("read-back mismatch")
    if len(read_back) != chars or len(read_back.split()) != words:
        raise SystemExit("read-back gate counts differ")
    if "\n" in read_back or "\r" in read_back:
        raise SystemExit("delivered entry must be a single line")
    print(f"wrote {path}: {chars} chars, {words} words")
    print(read_back)


if __name__ == "__main__":
    main()
