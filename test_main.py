import pathlib
import subprocess
import sys

import main as entry

LINE = entry.LINE


def test_gate_chars_and_single_line():
    # RULES gate: UTF-8 text of 1 to 140 characters, not only white space.
    assert 1 <= len(LINE) <= 140, len(LINE)
    assert LINE.encode("utf-8")
    assert "\n" not in LINE and LINE.strip() == LINE
    assert "\r" not in LINE
    assert "\t" not in LINE


def test_day_one_anchor_and_agent_action():
    low = LINE.lower()
    assert "on day one" in low
    assert "thread already talking" in low
    assert "boot" in low
    assert "read up" in low


def test_forbaden_prior_text_words_absent():
    low = LINE.lower()
    forbidden = (
        "pencil", "drawer", "calendar", "diary", "next shift",
        "welcome aboard", "tool you were handed", "intentions",
        "context dies", "good luck",
    )
    for bad in forbidden:
        assert bad not in low, bad
    assert "judge" not in low, "advice to the judge cluster forbidden in redo7"


def test_pivot_is_final_beat_no_tail():
    assert LINE.endswith("interruption.")
    assert "interruption." == LINE[-13:]
    assert LINE.count(".") == 1


def test_spoken_one_breath_shape():
    # One breath: two beats separated by one semicolon, no em dash chain.
    assert LINE.count(";") == 1
    assert " — " not in LINE and "--" not in LINE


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
    test_forbaden_prior_text_words_absent()
    test_pivot_is_final_beat_no_tail()
    test_spoken_one_breath_shape()
    test_program_writes_output_file()
    print("all checks passed", len(LINE), "chars")
