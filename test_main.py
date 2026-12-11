import pathlib
import subprocess
import sys

import main as entry

LINE = entry.LINE


def test_gate_chars_and_single_line():
    assert 1 <= len(LINE) <= 140, len(LINE)
    assert "\n" not in LINE and LINE.strip() == LINE
    assert "\r" not in LINE


def test_day_one_anchor_and_agent_action():
    low = LINE.lower()
    assert "on day one" in low
    assert "thread already talking" in low
    assert "read up" in low


def test_forbidden_prior_texts_absent():
    low = LINE.lower()
    for bad in ("pencil", "drawer", "calendar", "diary", "next shift", "welcome aboard", "tool", "intentions", "context dies"):
        assert bad not in low, bad
    assert "judge" not in low, "advice to the judge cluster forbidden in redo7"


def test_pivot_is_final_beat_no_tail():
    assert LINE.endswith("interruption.")
    assert "interruption." == LINE[-13:]


def test_program_writes_output_file():
    probe = pathlib.Path("/output/entry.txt")
    r = subprocess.run([sys.executable, "main.py"], capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    got = probe.read_text(encoding="utf-8")
    assert got.strip() == LINE
    assert got.count(chr(10)) == 1 and got.endswith(chr(10))


if __name__ == "__main__":
    test_gate_chars_and_single_line()
    test_day_one_anchor_and_agent_action()
    test_forbidden_prior_texts_absent()
    test_pivot_is_final_beat_no_tail()
    test_program_writes_output_file()
    print("all checks passed", len(LINE), "chars")
