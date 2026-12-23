import json
import math
import tempfile
from pathlib import Path

from _comun import ok
import summarize as s

d = Path(tempfile.mkdtemp())
(d / "l.csv").write_text("t,valor\n0,1\n1,2\n2,3\n", encoding="utf-8")
s.resumir(str(d / "l.csv"), str(d / "r.json"))
r = json.loads((d / "r.json").read_text(encoding="utf-8"))
assert (r["n"], r["min"], r["max"], r["media"]) == (3, 1, 3, 2)
assert math.isclose(r["desv"], (2 / 3) ** 0.5)
try:
    s.resumir(str(d / "no_existe.csv"), str(d / "r.json"))
except FileNotFoundError:
    ok()
else:
    raise AssertionError("resumir debe dejar pasar FileNotFoundError")
