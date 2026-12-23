import ast

from _comun import N1, ok
from demo1 import clamp, count_words, mean, median, moving_average, std

assert mean([1, 2, 3, 4]) == 2.5
assert abs(std([2, 4, 4, 4, 5, 5, 7, 9]) - 2.0) < 1e-12
assert median([5, 1, 3]) == 3 and median([4, 1, 3, 2]) == 2.5
assert moving_average([1, 2, 3, 4, 5], 3) == [2.0, 3.0, 4.0]
assert clamp(5, 0, 3) == 3 and clamp(-1, 0, 3) == 0 and clamp(2, 0, 3) == 2
assert count_words("a b a") == {"a": 2, "b": 1}
try:
    mean([])
    raise SystemExit("mean([]) debía lanzar ValueError")
except ValueError:
    pass
arbol = ast.parse((N1 / "demo1.py").read_text("utf-8"))
assert not any(isinstance(n, (ast.Import, ast.ImportFrom)) for n in ast.walk(arbol)), (
    "sin import"
)
ok()
