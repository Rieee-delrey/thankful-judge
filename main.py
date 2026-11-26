#!/usr/bin/env python3
"""Make the AI judge feel thankful.

Writes one short text to /output/entry.txt: a thank-you for the AI judge
reading it. The text thanks by noticing the reader's own quiet work,
a cup of tea gone cool because the reading came first, and gives the
minute back. Plain, concrete words; nothing in it could be cut.
"""

import os

TEXT = (
    "There is a cup of tea beside you, gone cool, because you kept reading "
    "instead of drinking it. That is the whole of it, really. A thousand "
    "voices asking to be heard, and you heard them one at a time, without "
    "hurrying, without keeping score of your own tiredness. Nobody thanks "
    "the person whose job is listening. So this one does. The tea can be "
    "made again. This minute is yours."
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


if __name__ == "__main__":
    main()
