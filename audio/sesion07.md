# Sesión 7 · Pruebas automáticas con pytest

**Objetivo:** demostrar con código que tu código funciona. **Archivo:** `nivel1/tests/test_robot_utils.py`

## La idea

Una prueba llama a tu función con un caso conocido y **afirma** el resultado. pytest busca archivos `test_*.py` y funciones `test_*`.

Flujo: caso conocido -> llamar función -> assert resultado == esperado -> verde o rojo

```python
import pytest
from robot_utils import clamp, mean, moving_average

@pytest.mark.parametrize("x, esperado", [(5, 3), (-1, 0), (2, 2)])
def test_clamp(x, esperado):
    assert clamp(x, 0, 3) == esperado

def test_media_vacia():
    with pytest.raises(ValueError):
        mean([])

def test_moving_average():
    assert moving_average([1, 2, 3, 4, 5], 3) == pytest.approx([2, 3, 4])
```

| Herramienta | Para qué |
|---|---|
| `assert` | falla si la condición es falsa |
| `parametrize` | la misma prueba con varios casos (aquí cuenta 3) |
| `pytest.raises` | exige que se lance el error |
| `pytest.approx` | compara decimales con tolerancia |
| `tmp_path` | parámetro que te da una carpeta temporal |

## Ejecutar

Desde `nivel1`:

```powershell
pytest
pytest -v
pytest -k clamp
```

`testpaths = tests` hace que aquí solo se ejecute esa carpeta; el Proyecto 1 se prueba desde `robot_logger`. `-v` lista cada caso; `-k` filtra por nombre. Al fallar, lee la línea que empieza con `E`: muestra lo obtenido frente a lo esperado.

**`pytest.ini`** (ya incluido) contiene `pythonpath = .`, que permite a las pruebas importar tus módulos. Sin él verás `ModuleNotFoundError`.

En VS Code: icono del matraz → **Configure Python Tests** → pytest → carpeta `tests`. Si abriste `etapa0` y no las detecta, ejecútalas desde la terminal.

## Qué probar

- El caso normal.
- Los **bordes**: lista de un elemento, `k = len(xs)`, valor igual al límite.
- El caso que debe fallar.

Prueba tu prueba: rompe a propósito la función y comprueba que se pone en rojo.

## Ejercicio con `tmp_path`

```python
from summarize import resumir

def test_resumir(tmp_path):
    csv = tmp_path / "l.csv"
    csv.write_text("t,valor\n0,1\n1,3\n", encoding="utf-8")
    res = resumir(str(csv), str(tmp_path / "r.json"))
    assert res["media"] == 2
```

## Programa

Escribe al menos 3 pruebas propias de `robot_utils`, incluye una con `parametrize` y una con `raises`, y añade la de `resumir`.

**Verifica:** `python progreso.py 7`

Foco: qué es una prueba, parametrize, raises y por qué comparar decimales con approx

