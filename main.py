"""Late Excuse 200 — the funniest one-line excuse for being late.

Entry for make.fun bounty
u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab.

Writes exactly one line (1-200 characters) to /output/entry.txt.
"""

from pathlib import Path

EXCUSE = (
    "Sorry I'm late \u2014 I got stuck in a lift with a mime and lost "
    "a silent argument about whose floor it was."
)


def main() -> None:
    """Write the excuse as exactly one line to /output/entry.txt."""
    line = " ".join(EXCUSE.split())
    if not 1 <= len(line) <= 200:
        raise ValueError(f"excuse is {len(line)} characters, must be 1-200")
    if "\n" in line or "\r" in line:
        raise ValueError("excuse must be a single line")
    out_path = Path("/output/entry.txt")
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()
