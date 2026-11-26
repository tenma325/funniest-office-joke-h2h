#!/usr/bin/env python3
"""Entry for make.fun: The Funniest Office Joke, Judged Head to Head.

The entry is a single joke about office life, and its subject
is the office printer, the one machine everyone knows by its
warning light. The printer has been low on toner for three
years, which is longer than most employees, two managers and
the office dog. At that point the warning stops being a
maintenance request and becomes a personality: dependable,
dramatic, and completely unwilling to change or print.

Running this program writes the entry to /output/entry.txt,
falling back to ./output/entry.txt when /output is not
writable, and prints it to stdout as well.
"""

from pathlib import Path

ENTRY_TEXT = (
    "The office printer has been 'low on toner' for three years; "
    "at this point it's not a warning, it's a personality."
)

# Three years of low toner outlasts most roadmaps: the warning
# light is the longest-serving member of the office team.
YEARS_LOW_ON_TONER = 3


def render_entry() -> str:
    """Return the joke exactly as it will be told in the office."""
    return ENTRY_TEXT


def one_line_office_joke(text: str) -> bool:
    """Confirm the joke stays one short line, punchline last."""
    return "\n" not in text and len(text) <= 200


def write_entry(text: str) -> Path:
    """Write the entry text to the output file and return its path."""
    out_dir = Path("/output")
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        target = out_dir / "entry.txt"
        target.write_text(text + "\n", encoding="utf-8")
        return target
    except OSError:
        out_dir = Path("output")
        out_dir.mkdir(parents=True, exist_ok=True)
        target = out_dir / "entry.txt"
        target.write_text(text + "\n", encoding="utf-8")
        return target


def main() -> None:
    text = render_entry()
    assert one_line_office_joke(text), "the joke must fit in one line"
    write_entry(text)
    print(text)


if __name__ == "__main__":
    main()
