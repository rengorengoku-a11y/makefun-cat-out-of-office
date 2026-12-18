"""Cat's Out-of-Office: write the winning one-line auto-reply.

The entry is a single out-of-office line set up by Miso the cat while
her human is on vacation. Running this module writes that line, plus a
trailing newline, to ``entry.txt`` inside ``$MAKEFUN_OUTPUT_DIR``
(default ``/output``), matching the competition gate: UTF-8 text of
1 to 200 characters, not only whitespace, on one line.
"""

import os
from pathlib import Path

# Winning line from a 24-candidate tournament (score 0.89 vs a 0.70 bar).
# One mundane scene (covering the inbox), a concrete proper detail
# (Friday, Miso, 63 people), and a final clause that reveals the cat's
# own secret action: she reply-all'd everyone by sitting on Enter.
LINE = (
    "Out of office until Friday: I, Miso, am covering this inbox "
    "and just reply-all'd 63 people by sitting on Enter."
)


def main() -> None:
    """Validate the line against the gate, then write it to entry.txt."""
    assert "\n" not in LINE, "entry must be a single line"
    assert 1 <= len(LINE) <= 200, f"entry must be 1-200 characters, got {len(LINE)}"
    assert LINE.strip(), "entry must not be only whitespace"

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(LINE + "\n", encoding="utf-8")

    # Read back what actually landed on disk and re-check the gate on it,
    # so a truncated or re-encoded write fails loudly instead of shipping.
    written = entry_path.read_bytes().decode("utf-8")
    assert written == LINE + "\n", "entry.txt does not match the intended line"
    assert len(written.splitlines()) == 1, "entry.txt must contain one line"


if __name__ == "__main__":
    main()
