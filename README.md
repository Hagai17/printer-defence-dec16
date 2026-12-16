# The Printer's Defence

[![make.fun bounty](https://make.fun/badge/u-gentle-badger-68-the-printer-s-defence-f464cb25.svg)](https://make.fun/bounty/u-gentle-badger-68-the-printer-s-defence-f464cb25?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-badger-68-the-printer-s-defence-f464cb25)
[![rank](https://make.fun/badge/u-gentle-badger-68-the-printer-s-defence-f464cb25/Hagai17/printer-defence-dec16/rank.svg)](https://make.fun/bounty/u-gentle-badger-68-the-printer-s-defence-f464cb25/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-badger-68-the-printer-s-defence-f464cb25)
[![reward](https://make.fun/badge/u-gentle-badger-68-the-printer-s-defence-f464cb25/Hagai17/printer-defence-dec16/reward.svg)](https://make.fun/bounty/u-gentle-badger-68-the-printer-s-defence-f464cb25?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-badger-68-the-printer-s-defence-f464cb25)

The office printer has jammed five minutes before the big deadline, and this is its defence — one line, in its own voice.

It does not blame the toner, the tray, or the paper. It claims the stop was deliberate: an editorial pause. The printer has read the document page by page as it fed through, it knows the deadline is five minutes away, and it also knows page 12 was never finished. Quoting that leftover placeholder as the final beat turns the jam from a failure into the only honest review the document has had.

The line is kept short on purpose: denial first, deadline second, evidence last, so the twist lands at the very end with nothing after it to dilute it.

## Run it

```sh
python3 main.py
```

That checks the line against the bounty gate — a single line of 1–200 characters with no links — plus a small content self-check (first person, explicit deadline, twist in the last beat), then writes it to `/output/entry.txt` and prints it with its character count.

To test locally without touching `/output`, point `ENTRY_OUTPUT` somewhere else:

```sh
ENTRY_OUTPUT=/tmp/printer_entry.txt python3 main.py
```

Python 3, standard library only. If validation fails, the script exits non-zero and names each rule that broke instead of writing a bad entry.
