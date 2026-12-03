"""One-Star Earth: An Alien's Verdict.

Writes one original two-sentence one-star review of planet Earth, filed by
a disappointed alien tourist, to /output/entry.txt (or to the directory in
MAKEFUN_OUTPUT_DIR / ENTRY_OUTPUT when set, for local verification).

Pure stdlib, no network, no process.cwd() use: the output path comes only
from the environment or the fixed /output mount.
"""

import os
from pathlib import Path

REVIEW = (
    "After a nine-light-year flight, the shuttle was a metal box that stops "
    "every forty metres, and the locals call this rush hour. One star: the "
    "complimentary breakfast was a lukewarm bean the staff called coffee."
)


def main() -> None:
    text = REVIEW
    assert 1 <= len(text) <= 250, f"review is {len(text)} chars, limit 250"
    assert text.strip(), "review must not be only whitespace"
    sentences = [s for s in text.split(".") if s.strip()]
    assert len(sentences) <= 2, f"review has {len(sentences)} sentences, limit 2"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get(
        "ENTRY_OUTPUT_DIR", "/output"
    )
    out = Path(out_dir) / "entry.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
