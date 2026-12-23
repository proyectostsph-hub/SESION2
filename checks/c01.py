from _comun import N1, ok, sys

assert sys.version_info >= (3, 11), "usa Python 3.11 o superior"
assert sys.prefix != sys.base_prefix, "activa tu entorno virtual (.venv)"
import numpy  # noqa: F401,E402

assert (N1 / "main.py").exists(), "falta nivel1/main.py"
ok()
