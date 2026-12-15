"""
The Fridge Texts at 3AM -- a one-line entry.

This module holds a single short joke written as a late-night
text message sent by a refrigerator. The humour comes from a
very specific leftover, a precise time, and the small betrayal
of a promise made to a future version of the same hungry person.

The program itself is deliberately tiny: when it runs, it writes
the entry, and nothing else, to /output/entry.txt so that any
checker can read the exact submitted line without decoration.
"""

import os


# The entry is kept as one plain string so its length can be
# counted directly and so no formatting sneaks into the output.
# It names the hour, the leftover, and the quantity up front,
# then saves the reversal for the final few words.
ENTRY = "3:07 a.m.: you saved the last 4 dumplings for tomorrow-you; he's here early, and he brought chopsticks."


def main():
    """Write ENTRY exactly, as UTF-8, to /output/entry.txt.

    The output directory is created first because a fresh
    environment may not have /output yet. No newline, label,
    or explanation is added: the file contains the entry only,
    which keeps automated character counting honest.
    """
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


# Running this file directly performs the single write above.
# Importing it only defines ENTRY and main(), with no side effects,
# which makes the line easy to inspect from a test or a REPL.
if __name__ == "__main__":
    main()
