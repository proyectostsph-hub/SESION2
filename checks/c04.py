import math

from _comun import ok
import lecturas as m

assert m.generar(20, 0) == m.generar(20, 0) and len(m.generar(20, 0)) == 20
e = m.estadisticos([2, 4, 4, 4, 5, 5, 7, 9])
assert (e["media"], e["min"], e["max"]) == (5, 2, 9) and math.isclose(e["desv"], 2)
assert m.atipicos([1, 1, 1, 1, 1, 1, 1, 50]) == [50]
assert m.contar_categorias([22, 23, 27, 28]) == {"baja": 1, "normal": 2, "alta": 1}
ok()
