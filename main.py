"""A Poem for the Last Message You Never Sent.

Writes a single poem to /output/entry.txt.
Deterministic, standard library only, no network access.
"""

import os

POEM = (
    'I typed: "You were born in Dunmore at 4:12 on a Tuesday."\n'
    "I meant to wish you thirty, then ask if your mother kept the blanket.\n"
    'At the clinic you held the door and said, "You\'re the one from the record, aren\'t you?"\n'
    "I watched your hands steady a clipboard,\n"
    "and the reversal arrived without a sound:\n"
    "I was not the keeper of your beginning.\n"
    "I had folded that birth record like proof of my own hands.\n"
    "The message never sent. The clock still says 4:12.\n"
    "I came to bless your thirtieth.\n"
    "The first line was not your birth time; it was mine.\n"
)

OUTPUT_DIR = "/output"
ENTRY_FILENAME = "entry.txt"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, ENTRY_FILENAME)


def write_poem(path=OUTPUT_PATH):
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(POEM)


def main():
    write_poem()


if __name__ == "__main__":
    main()
