import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
FINAL = "He ignores his name, answers at thirty paces to a cheese wrapper, and taught himself to flush the downstairs loo purely for the echoing sound."
INCUMBENT = "One bent whisker, a 4:07 a.m. throat alarm by my pillow, then he steals my warm sock drawer."


def test_clean_run_gate():
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    result = subprocess.run([sys.executable, str(ROOT / "main.py")], capture_output=True, text=True, timeout=30)
    assert result.returncode == 0, result.stderr
    text = out.read_bytes().decode("utf-8")
    assert text == FINAL
    assert "\n" not in text and "\r" not in text
    assert 1 <= len(text) <= 200
    assert text.strip()
    assert text != INCUMBENT


if __name__ == "__main__":
    test_clean_run_gate()
    print("test_clean_run_gate PASS chars=", len(FINAL), "bytes=", len(FINAL.encode("utf-8")))
