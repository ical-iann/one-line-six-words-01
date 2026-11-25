"""Six Words to a Payday (u-irvan-motion-six-words-to-a-payday-89fb591f).

Program/v1 entry for the make.fun bounty "Six Words to a Payday".

The program writes exactly one six-word story (at most 60 characters) to
``entry.txt`` inside the harness output directory (``MAKEFUN_OUTPUT_DIR``,
``/output`` under the program/v1 harness). It is fully deterministic and
uses no network, no randomness, and no input files: the text is a constant
and every run produces byte-identical output.

Gate enforced locally before writing (mirrors the sealed scorer):
exactly 6 words, 1-60 characters, UTF-8, a single line, no surrounding
whitespace.
"""

import os

LINE = "Payday finally: bought electricity, tipped myself."

MAX_WORDS = 6
MAX_CHARS = 60


def check_gate(line: str) -> None:
    """Raise AssertionError unless *line* passes the competition gate.

    The gate mirrors the sealed scorer: the story must be exactly
    MAX_WORDS words (six words, no more, no less) and at most MAX_CHARS
    characters, a single UTF-8 line with no surrounding whitespace.
    """
    # split() counts whitespace-separated tokens, so "Payday" and
    # "finally:" each count as one word even with attached punctuation.
    words = line.split()
    assert len(words) == MAX_WORDS, (
        f"gate failed: line has {len(words)} words, "
        f"expected exactly {MAX_WORDS} words"
    )
    assert 1 <= len(line) <= MAX_CHARS, (
        f"line is {len(line)} chars, gate is 1-{MAX_CHARS}"
    )
    assert "\n" not in line and "\r" not in line, "line must be a single line"
    assert line.strip() == line, "line must not start or end with whitespace"
    assert line.strip(), "line must not be only whitespace"


def main() -> None:
    check_gate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
