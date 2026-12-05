#!/usr/bin/env python3
"""A Poem for the Last Message You Never Sent.

Writes a short poem to /output/entry.txt. The poem lives in a
MOVEMENTS registry: four named movements, each a list of lines, joined
in order by build_poem, so the shape of the piece stays visible in
the code. Pure standard library, no network access, fully
deterministic: the same input always yields the same file, byte
for byte.
"""

import os

OUTPUT_DIR = "/output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")


MOVEMENTS = [
    ("opening", [
        'I typed: "You were born in Dunmore at 4:12 on a Tuesday."',
        "I meant to wish you thirty, then ask if your mother kept the blanket.",
    ]),
    ("meeting", [
        'At the clinic you held the door and said, "You\'re the one from the record, aren\'t you?"',
        "I watched your hands steady a clipboard,",
    ]),
    ("reversal", [
        "and the reversal arrived without a sound:",
        "I was not the keeper of your beginning.",
        "I had folded that birth record like proof of my own hands.",
    ]),
    ("closing", [
        "The message never sent. The clock still says 4:12.",
        "I came to bless your thirtieth.",
        "The first line was not your birth time; it was mine.",
    ]),
]


def build_poem():
    """Join the four movements, in order, into the full poem text.

    No trailing newline: the file holds exactly the poem's 533
    characters, nothing more.
    """
    lines = [line for _name, movement in MOVEMENTS for line in movement]
    return "\n".join(lines)


def write_entry(text):
    """Create the output directory if needed and write UTF-8 text."""
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_FILE, "w", encoding="utf-8") as handle:
        handle.write(text)
    return OUTPUT_FILE


def main():
    poem = build_poem()
    path = write_entry(poem)
    print("wrote {} ({} characters)".format(path, len(poem)))


if __name__ == "__main__":
    main()
