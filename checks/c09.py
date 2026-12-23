import tempfile
from pathlib import Path

from _comun import N1, ok, run, sys

P = N1 / "robot_logger"
d = Path(tempfile.mkdtemp())


def cli(*a):
    return run(sys.executable, "cli.py", *a, cwd=P)


for nombre in ("a.csv", "b.csv"):
    r = cli("simulate", "--n", 50, "--seed", 1, "--out", d / nombre)
    assert r.returncode == 0, r.stderr
assert (d / "a.csv").read_text() == (d / "b.csv").read_text(), (
    "misma semilla, mismos datos"
)
r = cli("summary", d / "a.csv")
assert r.returncode == 0 and "50" in r.stdout and "mediana" in r.stdout.lower(), (
    r.stderr
)
(d / "mal.csv").write_text("t,valor\n0,hola\n")
for a in (
    ("summary", d / "nada.csv"),
    ("summary", d / "mal.csv"),
    ("simulate", "--n", 0, "--out", d / "c.csv"),
):
    r = cli(*a)
    assert r.returncode != 0 and "Traceback" not in r.stderr, (
        f"error mal manejado: {a[:2]}"
    )
assert (P / "README.md").exists() and len((P / "README.md").read_text("utf-8")) > 200
ok()
