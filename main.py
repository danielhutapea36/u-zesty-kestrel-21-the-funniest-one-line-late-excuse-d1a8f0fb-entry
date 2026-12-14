#!/usr/bin/env python3
"""Entry for make.fun bounty: The Funniest One-Line Late Excuse.

Writes one short text -- the funniest single-sentence excuse for being
late -- to /output/entry.txt.
"""

from pathlib import Path

EXCUSE = "Sorry I'm late \u2014 my bed made a counter-offer this morning and it negotiates better than I do."


def main() -> None:
    # Gate check, mirroring the sealed scorer in RULES.txt: the text must be
    # UTF-8, 1 to 160 characters, not only whitespace, a single line and a
    # single sentence. Fail loudly instead of writing an invalid entry.
    assert EXCUSE.strip(), "excuse must not be only whitespace"
    assert 1 <= len(EXCUSE) <= 160, f"excuse is {len(EXCUSE)} chars, gate is 1-160"
    assert "\n" not in EXCUSE and "\r" not in EXCUSE, "excuse must be one line"
    assert EXCUSE.count(".") == 1 and EXCUSE.endswith("."), (
        "excuse must be exactly one sentence"
    )
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(EXCUSE, encoding="utf-8")


if __name__ == "__main__":
    main()
