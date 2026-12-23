"""Utilidades de los verificadores. No necesitas editar este archivo."""

import subprocess
import sys
from pathlib import Path

N1 = Path(__file__).resolve().parent.parent / "nivel1"
sys.path.insert(0, str(N1))
sys.dont_write_bytecode = True


def run(*args, cwd=N1):
    return subprocess.run(
        [str(a) for a in args],
        cwd=cwd,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
    )


def ok():
    print("OK")
