# The Fridge Texts at 3AM

A one-line entry for the make.fun bounty "The Fridge Texts at 3AM".

## The entry

> 3:07 a.m.: you saved the last 4 dumplings for tomorrow-you; he's here early, and he brought chopsticks.

The joke is written as a text message from the fridge in the
small hours. It points at one concrete leftover -- the last four
dumplings that were supposed to survive until tomorrow -- and
lets the fridge report, quite calmly, that tomorrow-you has
turned up early for them. The specific time and the exact
number of dumplings keep the scene grounded, while the punch
lands in the final words rather than being explained afterwards.

## How to run

Run the module with Python 3:

```bash
python3 main.py
```

That creates the `/output` directory if it does not already
exist and writes the entry, exactly as shown above and with no
extra newline or label, to `/output/entry.txt` encoded as UTF-8.

You can also import `ENTRY` from `main.py` to read the line
directly without running the program.

## Character count

The entry is 103 characters long, spaces and punctuation
included, which is within the bounty's 1-160 character limit.
The count was verified directly from the `ENTRY` string in
`main.py`.
