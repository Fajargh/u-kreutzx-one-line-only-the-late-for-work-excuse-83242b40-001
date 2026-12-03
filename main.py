"""One Line Only: The Late-for-Work Excuse Contest.

Writes a single funny late-for-work excuse to /output/entry.txt.
The line is kept short (1-120 characters) so it passes the sealed scorer.
"""

import os

# The entry: one concrete twist, said straight-faced at the office door.
LINE = "Sorry I'm late \u2014 my neighbour's parrot learned my alarm sound and has been cancelling it since Tuesday."

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 120


def main():
    line = LINE.strip()
    if not line:
        raise ValueError("entry line must not be empty")
    if len(line) > MAX_CHARS:
        raise ValueError("entry line is %d chars, over the %d cap" % (len(line), MAX_CHARS))
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
