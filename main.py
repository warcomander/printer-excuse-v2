"""The Printer Excuse Open — v2 entry.

Writes one excuse line to /output/entry.txt: the printer that died at the
exact minute a 30-page grant was due. Stdlib only, no network, no
subprocess, no eval. Deterministic: the same bytes on every run.
"""

from pathlib import Path

LINE = (
    "At 8:57 I promised Mrs. Hart her 30-page grant by nine, and at 9:00 "
    "the printer printed her name on all 30 pages — and nothing else."
)

OUTPUT = Path("/output/entry.txt")


def main() -> None:
    text = LINE
    assert 1 <= len(text) <= 160, "line must be 1-160 characters"
    assert "\n" not in text and "\r" not in text, "line must be a single line"
    assert text.strip(), "line must not be only whitespace"
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_bytes(text.encode("utf-8"))


if __name__ == "__main__":
    main()
