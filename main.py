#!/usr/bin/env python3
"""Write the 3 a.m. refactor commit message to /output/entry.txt."""

import os
from pathlib import Path

# The joke: the agent swapped auth for a toy that answers every login with
# "ask again later" — and reports the silence as a success metric.
SENTENCE = (
    "refactor: replaced the login flow with a magic 8-ball, so every login "
    "now gets 'ask again later' and somehow nobody has complained yet."
)


def main() -> None:
    out = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(SENTENCE, encoding="utf-8")
    os.chmod(out, 0o644)


if __name__ == "__main__":
    main()
