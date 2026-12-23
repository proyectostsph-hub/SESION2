# Sesión 6 · Archivos, formatos y errores

**Objetivo:** leer y guardar datos sin que el programa se caiga feo. **Archivo:** `nivel1/summarize.py`

## Rutas y archivos

```python
from pathlib import Path

ruta = Path("datos") / "nota.txt"
ruta.parent.mkdir(exist_ok=True)
with open(ruta, "w", encoding="utf-8") as f:
    f.write("línea 1\nlínea 2\n")
with open(ruta, encoding="utf-8") as f:
    for linea in f:
        print(linea.strip())
print(ruta.exists(), ruta.suffix)
```

`with` cierra el archivo aunque haya un error. Modos: `"r"` leer, `"w"` sobrescribir, `"a"` añadir.

## CSV y JSON

**CSV** es una tabla en texto (lecturas); **JSON** guarda estructuras (configuración, resultados).

```python
import csv
import json

with open("lecturas.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["t", "valor"])
    w.writerows([[0, 24.8], [1, 25.3]])

with open("lecturas.csv", newline="", encoding="utf-8") as f:
    filas = list(csv.DictReader(f))
print(filas)

valores = [float(fila["valor"]) for fila in filas]
print(json.dumps({"n": len(valores), "max": max(valores)}, indent=2))
```

Todo lo leído de un CSV es **texto**: convierte con `float`. `newline=""` evita líneas en blanco extra en Windows.

## Excepciones

```python
def cargar(ruta):
    try:
        with open(ruta, encoding="utf-8") as f:
            n = float(f.read())
    except FileNotFoundError:
        print("no existe", ruta)
    except ValueError:
        print("contenido no numérico")
    else:
        return n
    finally:
        print("intento terminado")

print(cargar("no_hay.txt"))
```

| Bloque | Se ejecuta |
|---|---|
| `try` | siempre, hasta que algo falle |
| `except Tipo` | si falló con ese tipo |
| `else` | si no falló |
| `finally` | siempre |

Flujo: try falla -> except -> finally
Flujo: try sin error -> else -> finally

Captura errores **concretos**. Un `except:` vacío esconde tus propios bugs. Regla útil: las funciones de cálculo **lanzan**; `main()` **captura** y muestra un mensaje.

## Programa

En `summarize.py` (hay un `lecturas.csv` de ejemplo):

1. `resumir(entrada, salida)` lee columnas `t,valor`, escribe un JSON con `n, min, max, media, desv` y devuelve ese diccionario. Importa `mean` y `std` de `robot_utils`.
2. Si el archivo no existe, deja que `FileNotFoundError` salga de `resumir`.
3. Añade `main()` que la capture y muestre un mensaje claro.

Prueba con un nombre mal escrito y con una celda `hola`.

**Verifica:** `python progreso.py 6`

Foco: para qué sirve with, diferencia entre CSV y JSON y qué hace cada bloque de try

