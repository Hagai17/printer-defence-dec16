"""
The Printer's Defence — a one-line entry.

Joke mechanics, in order:
1. Denial with a reframe: "I didn't jam, I paused" turns a hardware
   failure into a deliberate, almost editorial decision. The printer
   is not broken; it is intervening.
2. The clock: "five minutes to your deadline" puts the stakes the
   prompt demands on the table before the excuse is explained, so the
   pause reads as mercy rather than sabotage.
3. The evidence, saved for the last beat: the printer quotes the
   unfinished placeholder it found on page 12. The document was never
   ready to print, and the printer is the only one who read it.

Dropping the opening apology is deliberate: a defence should start
with the denial, and the shorter line lands the twist sooner.

The program validates the line against the bounty gate (one line,
1-200 characters, no links) and writes it to the output path, which
defaults to /output/entry.txt and can be overridden with the
ENTRY_OUTPUT environment variable for local testing.
"""

import os
import sys

LINE = (
    "I didn't jam, I paused: five minutes to your deadline and "
    "page 12 still says 'insert good argument here.'"
)

DEFAULT_OUTPUT = "/output/entry.txt"
MAX_CHARS = 200
LINK_MARKERS = ("http://", "https://", "www.")


def validate(line):
    """Return a list of gate violations for `line` (empty means clean).

    Each problem is phrased so a failure says exactly which rule broke
    and by how much, instead of a bare assertion message.
    """
    problems = []
    if not line.strip():
        problems.append("line is empty; it must be 1-200 characters")
    if len(line) > MAX_CHARS:
        problems.append(
            f"line is {len(line)} characters; the limit is {MAX_CHARS} "
            f"({len(line) - MAX_CHARS} over)"
        )
    if "\n" in line or "\r" in line:
        problems.append("line contains a newline; it must be a single line")
    lowered = line.lower()
    for marker in LINK_MARKERS:
        if marker in lowered:
            problems.append(f"line contains a link marker ({marker!r}); links are not allowed")
    return problems


def self_check(line):
    """Sanity-check the joke's required beats before writing anything.

    The gate above only checks shape. This checks content: first
    person, an explicit deadline, and the placeholder twist held back
    to the final clause. Returns a list of missing beats.
    """
    missing = []
    if not line.startswith("I "):
        missing.append("does not open in the printer's first person")
    if "deadline" not in line:
        missing.append("deadline is not mentioned explicitly")
    if "insert good argument here" not in line:
        missing.append("placeholder twist is missing")
    elif line.index("insert good argument here") < len(line) // 2:
        missing.append("placeholder twist arrives too early; it belongs in the last beat")
    return missing


def output_path():
    """Where to write: ENTRY_OUTPUT if set (and non-empty), else default."""
    override = os.environ.get("ENTRY_OUTPUT", "").strip()
    return override or DEFAULT_OUTPUT


def main():
    problems = validate(LINE) + self_check(LINE)
    if problems:
        for problem in problems:
            print(f"entry rejected: {problem}", file=sys.stderr)
        return 1

    path = output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")

    print(LINE)
    print(f"({len(LINE)} characters, written to {path})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
