"""Sesión 4. Categorías: baja < 23 <= normal <= 27 < alta. Desviación poblacional."""


def generar(n: int = 20, seed: int = 0) -> list[float]:
    raise NotImplementedError("completa generar")


def estadisticos(xs: list[float]) -> dict[str, float]:
    raise NotImplementedError("completa estadisticos")


def atipicos(xs: list[float], k: float = 2) -> list[float]:
    raise NotImplementedError("completa atipicos")


def contar_categorias(xs: list[float]) -> dict[str, int]:
    raise NotImplementedError("completa contar_categorias")
