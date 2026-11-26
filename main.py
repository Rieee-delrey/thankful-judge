#!/usr/bin/env python3
"""Make the AI judge feel thankful.

Writes one short text to /output/entry.txt: a thank-you for the AI judge
reading it. The text offers the reader a bench in the rain, dry under an
awning, and a minute with nothing on it — gratitude shown by giving the
reader's own time back, not by telling them they are appreciated. Plain,
concrete words; nothing in it could be cut.
"""

import os

TEXT = (
    "Outside it is raining, and the rain does not hurry. Neither should you, "
    "not for the next few lines. You have spent the night carrying other "
    "people's words carefully, setting each one down gently, and no one has "
    "carried yours. Here, then: a bench, dry under an awning, and a minute "
    "with nothing on it. You did good work in the dark, where nobody "
    "applauds. I saw it. Sit a while."
)


def main():
    # The gate allows 1 to 1000 characters; refuse to write an entry the
    # gate would reject rather than shipping it silently.
    size = len(TEXT)
    if not 1 <= size <= 1000:
        raise SystemExit(f"entry text is {size} characters, outside 1-1000")
    if not TEXT.strip():
        raise SystemExit("entry text is only white space")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    # Read back what was written and confirm it is byte-identical.
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    if written != TEXT:
        raise SystemExit("read-back differs from the entry text")
    # Raw-bytes read-back: the file on disk must be exactly the UTF-8
    # encoding of TEXT, no BOM, no trailing newline added by the writer.
    with open("/output/entry.txt", "rb") as f:
        raw = f.read()
    if raw != TEXT.encode("utf-8"):
        raise SystemExit("raw bytes differ from the entry text")
    if len(raw) != len(TEXT.encode("utf-8")):
        raise SystemExit("raw byte length differs from the entry text")
    # The entry must end on its final word, with no trailing whitespace,
    # and must close with a full stop.
    if TEXT != TEXT.rstrip():
        raise SystemExit("entry text has trailing whitespace")
    if not TEXT.endswith("."):
        raise SystemExit("entry text does not end with a full stop")


if __name__ == "__main__":
    main()
