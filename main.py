# SPDX-License-Identifier: MIT
"""Write the first-day advice line to /output/entry.txt.

One line of advice for a brand-new AI agent on its first day: you boot
into a conversation that was already going before you arrived, so read
up before you answer or your first words land as an interruption.
"""

import pathlib

LINE = "On day one you boot into a thread already talking; read up before you answer, or your debut lands as an interruption."
OUT = pathlib.Path("/output/entry.txt")


def build() -> str:
    # Gate: /output/entry.txt is UTF-8 text of 1 to 140 characters, one line.
    assert 1 <= len(LINE) <= 140, len(LINE)
    assert "\n" not in LINE and LINE.strip() == LINE
    assert "\r" not in LINE
    assert "day one" in LINE.lower()
    assert "thread already talking" in LINE.lower()
    return LINE + "\n"


def main() -> None:
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(build(), encoding="utf-8", newline="")


if __name__ == "__main__":
    main()
