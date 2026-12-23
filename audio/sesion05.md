# Sesión 5 · Funciones, módulos y estilo

**Objetivo:** escribir código reutilizable y claro. **Archivo:** `nivel1/robot_utils.py`

## Anatomía de una función

```python
def clamp(x: float, lo: float = -90, hi: float = 90) -> float:
    """Limita x al intervalo [lo, hi]."""
    if lo > hi:
        raise ValueError("lo no puede ser mayor que hi")
    return max(lo, min(x, hi))

print(clamp(120), clamp(-200), clamp(7, hi=5, lo=0))
print(clamp.__doc__)
```

| Parte | Función |
|---|---|
| `x: float` | anotación: documenta el tipo, **no** lo comprueba |
| `lo: float = -90` | valor por omisión |
| `"""..."""` | docstring: qué hace |
| `raise ValueError` | avisa de un uso incorrecto |
| `return` | entrega el resultado y termina |

`print` muestra; `return` entrega. Sin `return`, la función devuelve `None`.

## Argumentos variables y retorno múltiple

```python
def resumen(*valores, **opciones):
    decimales = opciones.get("decimales", 2)
    return round(min(valores), decimales), round(max(valores), decimales)

bajo, alto = resumen(3.14159, 2.71828, 1.41421, decimales=1)
print(bajo, alto)
```

`*valores` junta posicionales en una tupla; `**opciones` junta los nombrados en un diccionario.

## Alcance y la trampa del valor mutable

Una variable creada dentro de una función es **local**. Pasa datos por parámetros y devuélvelos; evita `global`.

```python
def mal(x, hist=[]):
    hist.append(x)
    return hist

def bien(x, hist=None):
    hist = [] if hist is None else hist
    hist.append(x)
    return hist

mal(1); bien(1)
print(mal(2), bien(2))
```

El valor por omisión se crea **una sola vez**, al definir la función.

## Módulos y `__main__`

Un archivo `.py` es un módulo. Desde `main.py`:

```python
from robot_utils import clamp
print(clamp(200, -90, 90))
```

```python
if __name__ == "__main__":
    print(clamp(7, 0, 5))   # solo al ejecutar este archivo, no al importarlo
```

Flujo: main.py -> from robot_utils import clamp -> robot_utils.py define funciones -> main.py las usa

## Promedio móvil

Suaviza ruido promediando ventanas de `k` datos; devuelve `len(xs) - k + 1` valores.

```python
xs = [1, 2, 3, 10, 3]
k = 3
for i in range(len(xs) - k + 1):
    print(xs[i:i + k], "->", round(sum(xs[i:i + k]) / k, 2))
```

## Estilo

PEP 8: sangría de 4 espacios, `nombres_de_funcion`, `NombresDeClase`, `CONSTANTES`. Ruff lo revisa:

```powershell
ruff format .
ruff check .
```

## Programa

En `robot_utils.py`, con docstring y anotaciones: `deg2rad`, `clamp`, `mean`, `std` (poblacional), `moving_average` y `normalize` (escala a [0, 1]: `(x - min) / (max - min)`). Lanza `ValueError` en: lista vacía, `lo > hi`, `k` fuera de rango y lista con todos los valores iguales. Úsalas desde `main.py`.

**Verifica:** `python progreso.py 5` y `ruff check .`

Foco: diferencia entre print y return, qué es el alcance y para qué sirve __main__

