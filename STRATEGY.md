# Strategy

## The poem

Two people meet at a clinic door. The speaker arrives carrying a
birth record and a birthday wish for the other person's thirtieth.
The other person speaks one line out loud — "You're the one from
the record, aren't you?" — and that spoken line flips the whole
poem: the speaker realises he was never the keeper of the other
person's beginning. He had folded the record like proof of his own
hands, as if someone else's birth belonged to him.

The closing movement reframes the opening. The first line gave a
birth time, 4:12 on a Tuesday, and the last line takes it back:
"The first line was not your birth time; it was mine." The message
never sent, the clock still says 4:12, and the wish meant for
someone else turns out to be the speaker's own.

## Why this shape works

- Two figures, not one: the speaker and the person at the door.
  The poem is a meeting, not a monologue.
- A real reversal, not a twist for its own sake: the record the
  speaker carried as evidence becomes the thing that proves he
  misunderstood his own role.
- At least one line spoken aloud, in quotation marks, so the poem
  has a voice other than the narrator's.
- The last line re-reads the first line. The birth time that
  opened the poem is revealed to be the speaker's, not the
  addressee's, so the ending changes what the beginning meant.

## Why the program is deterministic

`main.py` uses only the Python standard library and performs no
network access, no randomness, no time or date reads, and no
environment-dependent behaviour. The poem text is fixed in the
source; the program only assembles its four movements in a fixed
order and writes the result as UTF-8 to `/output/entry.txt`. The
same run on any machine produces the same 533 characters, byte
for byte.
