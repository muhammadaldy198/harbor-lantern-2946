import subprocess
import sys
from pathlib import Path

ENTRY = Path("/output/entry.txt")
EXPECTED = "Deleting the unused code. Production, apparently, was the user."


def test_gate():
    subprocess.run([sys.executable, "main.py"], check=True)
    raw = ENTRY.read_bytes()
    text = raw.decode("utf-8")
    assert text == EXPECTED + "\n"
    assert text.count("\n") == 1
    assert 1 <= len(text.strip()) <= 140
    assert text.strip()
    assert len(text.strip()) == 63
    assert len(text.strip().encode("utf-8")) == 63
