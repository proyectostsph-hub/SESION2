# Sesión 3 · Sintaxis: tipos, operadores y decisiones

**Objetivo:** escribir scripts con cálculos, texto formateado y condiciones. **Archivo:** `nivel1/conversor.py`

## Variables y tipos

Una variable es un **nombre** puesto a un valor. El tipo pertenece al valor.

```python
pasos = 200            # int
angulo = 45.5          # float
nombre = "codo"        # str
activo = True          # bool
limite = None          # "todavía no hay valor"
for v in (pasos, angulo, nombre, activo, limite):
    print(repr(v), type(v).__name__)
```

## Operadores

```python
print(7 / 2, 7 // 2, 7 % 2, 2 ** 3)
print(-7 // 2, -7 % 2)
print(450 % 360, -90 % 360)
print(0.1 + 0.2 == 0.3)
```

- `/` siempre da decimal; `//` redondea **hacia abajo** (por eso `-7 // 2` es -4); `%` es el resto.
- `% 360` normaliza ángulos: útil en articulaciones.
- Los decimales no son exactos: compara con `math.isclose(a, b)`.

Lógicos: `and`, `or`, `not`. Comparaciones encadenadas: `0 <= x <= 180`.

## Texto y entrada

```python
import math

grados = 90
rad = math.radians(grados)
print(f"{grados}° = {rad:.4f} rad | sin = {math.sin(rad):.2f}")
texto = "12.5"
print(texto * 2, float(texto) * 2)
```

En `f"{rad:.4f}"`, lo que está entre llaves se evalúa y `.4f` deja 4 decimales. `input()` **siempre** devuelve texto: convierte con `float()` y protege la conversión:

```python
def leer(texto):
    try:
        return float(texto)
    except ValueError:
        return None

print(leer("3.5"), leer("hola"))
```

## Decisiones

```python
def estado(temp):
    if temp < 40:
        return "normal"
    elif temp < 70:
        return "advertencia"
    else:
        return "parada"

for t in (25, 40, 85):
    print(t, estado(t))
```

Se ejecuta **solo la primera** rama verdadera. El orden importa: 40 no cumple `< 40`, así que cae en la segunda.

## Errores comunes

- `if x = 5` (asignar) en lugar de `if x == 5` (comparar).
- Poner `if n % 3` antes que `if n % 15` en FizzBuzz: el 15 nunca llega a FizzBuzz.
- Sumar texto y número: `"5" + 3` lanza `TypeError`.

## Programa

En `conversor.py`:

1. `deg_a_rad` y `mm_a_pulg` (1 pulg = 25.4 mm).
2. `clasificar(valor, bajo=20, alto=30)`: `"baja"` si es menor que `bajo`, `"alta"` si es mayor que `alto`, y `"normal"` en otro caso (los límites son normales).
3. `fizzbuzz(n)` devuelve el texto de **un** número; en `main()` recorre 1 a 30.
4. Menú con `input`, validación y salida con 2 decimales.

Pega tu código en pythontutor.com y avanza paso a paso.

**Verifica:** `python progreso.py 3`

Foco: diferencia entre /, // y %, por qué input devuelve texto y cómo se eligen las ramas de if

