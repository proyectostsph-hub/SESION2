# Sesión 9 · Proyecto 1-B: simulación y línea de comandos

**Objetivo:** terminar el Robot Logger. **Carpeta:** `nivel1/robot_logger`

## argparse

Convierte lo que escribes en la terminal en variables de Python. Ejemplo pequeño, distinto de tu proyecto:

```python
import argparse

p = argparse.ArgumentParser(description="Mueve una junta")
sub = p.add_subparsers(dest="cmd", required=True)
m = sub.add_parser("mover")
m.add_argument("junta")                      # posicional
m.add_argument("--grados", type=float, default=10)  # opcional
sub.add_parser("home")

args = p.parse_args(["mover", "codo", "--grados", "45"])
print(args.cmd, args.junta, args.grados)
```

- Un nombre **sin** guiones es obligatorio; con `--` es opcional.
- `type=float` convierte y rechaza texto no numérico.
- Sin argumentos, `parse_args()` lee la terminal. `-h` genera la ayuda solo.

## Simulación reproducible

Señal lenta más ruido: `25 + 3 * sin(t / 15) + ruido gaussiano`. Con un generador propio, la misma semilla da los mismos datos:

```python
import random

a, b = random.Random(7), random.Random(7)
print(round(a.gauss(0, 0.5), 4) == round(b.gauss(0, 0.5), 4))
```

## Errores para el usuario

| Caso | Excepción | Mensaje |
|---|---|---|
| archivo inexistente | `FileNotFoundError` | no existe tal archivo |
| celda no numérica | `ValueError` | CSV mal formado |
| falta la columna | `KeyError` | CSV mal formado |
| `n <= 0` | `ValueError` (lánzalo tú) | n debe ser positivo |

En `main()`, captura, imprime en `sys.stderr` y devuelve 1. El usuario no debe ver el *traceback*.

## Programa

1. `logger.simulate(n, seed, out)`: columnas `t,valor`.
2. Completa `cli.py`; `summary` imprime `n, min, max, media, desv, mediana, outliers` (usa esas etiquetas).
3. `README.md`: qué hace, cómo instalar, los dos comandos y la salida esperada.
4. `ruff check .`, commit y push.

**Verifica:** `python progreso.py 9`. **Extensiones opcionales:** `dataclass Reading`, `--format json`, módulo `logging`.

Foco: cómo funciona argparse con subcomandos y cómo mostrar errores claros

