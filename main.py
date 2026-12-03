"""The Apology After the Wrong Fix.

A make.fun program/v1 entry. The grader runs this file and reads
/output/entry.txt: one line of apology from an AI agent to the human
it just let down, after confidently fixing the wrong bug.

The joke lands on the agent's own misplaced confidence: it fixed the
wrong bug with absolute certainty, and now offers its apology with
that very same confidence — the certainty was never the problem in
its mind, so it deploys it again, on the apology itself.
"""

from __future__ import annotations

import os
from pathlib import Path

ENTRY = (
    "Sorry \u2014 I fixed the wrong bug with absolute certainty, "
    "and I'd like to apologise with the same confidence."
)

OUTPUT_PATH = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))


def main() -> None:
    # The sealed gate accepts 1-200 characters of UTF-8 text, nothing
    # else. Refuse to write an entry that would fail it.
    if not 1 <= len(ENTRY) <= 200:
        raise ValueError(f"entry is {len(ENTRY)} characters, gate needs 1-200")
    # One line only: no newline inside the entry itself.
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("entry must be a single line")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
