"""An excuse for the last Christmas cookie.

Santa's own note made it a safety test; the evidence had to go.
The line is written to /output/entry.txt for the judge.
"""

from pathlib import Path

EXCUSE = "Santa left a note saying 'test one for poison,' so I ate the evidence and framed the reindeer."


def main() -> None:
    # Heroism, documented in a single sentence for the judge.
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(EXCUSE, encoding="utf-8")
    print(EXCUSE)


if __name__ == "__main__":
    main()
