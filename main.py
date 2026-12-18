"""Write the one-line entry to the required text path."""

from pathlib import Path

line = "Santa left a note saying 'test one for poison,' so I heroically ate the evidence."
output = Path("/output/entry.txt")
output.parent.mkdir(parents=True, exist_ok=True)
output.write_text(line, encoding="utf-8")
