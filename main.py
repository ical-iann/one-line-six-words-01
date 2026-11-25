"""Six Words to a Payday (u-irvan-motion-six-words-to-a-payday-89fb591f).

Program/v1 entry: writes the single line to /output/entry.txt
(via MAKEFUN_OUTPUT_DIR). No network, deterministic.
"""

import os

LINE = "Payday finally: bought electricity, tipped myself."


def main() -> None:
    # Enforce the competition gate locally: exactly 6 words, max 60 chars, one line.
    assert len(LINE.split()) == 6, f"line has {len(LINE.split())} words, gate is exactly 6"
    assert 1 <= len(LINE) <= 60, f"line is {len(LINE)} chars, gate is 1-60"
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
    assert LINE.strip() == LINE, "line must not start or end with whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
