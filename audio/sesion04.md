# Sesión 4 · Colecciones, referencias y bucles

**Objetivo:** organizar datos de sensores y recorrerlos. **Archivo:** `nivel1/lecturas.py`

## Cuál usar

| Tipo | Escritura | Cambia | Úsalo para |
|---|---|---|---|
| lista | `[1, 2, 3]` | sí | lecturas que se acumulan |
| tupla | `(x, y)` | no | una coordenada |
| diccionario | `{"codo": 45}` | sí | buscar por nombre |
| conjunto | `{1, 2}` | sí | valores sin repetir |

## Índices y rebanadas

```python
xs = [10, 20, 30, 40, 50]
print(xs[0], xs[-1])
print(xs[1:4], xs[:2], xs[3:])
print(xs[::-1])
```

`xs[1:4]` incluye el índice 1 y **excluye** el 4.

## Referencias: el punto que más confunde

```python
a = [1, 2, 3]
b = a            # otro nombre para el MISMO objeto
c = a.copy()     # objeto nuevo
b.append(99)
print(a, c)
print(a is b, a is c)
```

Flujo: a y b -> lista [1,2,3,99] ← un solo objeto
Flujo: c -> copia [1,2,3] ← otro objeto

`copy()` es superficial: si la lista contiene listas, las internas se siguen compartiendo (usa `copy.deepcopy`).

## Bucles

```python
juntas = ["base", "hombro", "codo"]
angulos = [0, 30, 90]
for i, (j, a) in enumerate(zip(juntas, angulos), start=1):
    print(i, j, a)

n = 100
while n > 10:
    n //= 3
print(n, list(range(2, 11, 3)))
```

`zip` empareja dos listas; `enumerate` añade un contador. `while` repite mientras la condición sea cierta: asegúrate de que algo la haga falsa.

## Diccionarios y comprensiones

```python
estados = ["ok", "alta", "ok", "baja", "ok"]
cuenta = {}
for e in estados:
    cuenta[e] = cuenta.get(e, 0) + 1
print(cuenta)

xs = [3, 8, 1, 6]
print([x ** 2 for x in xs if x % 2 == 0])
print(sum(xs), min(xs), max(xs), sorted(xs, reverse=True))
```

`cuenta.get(e, 0)` devuelve 0 si la clave aún no existe. Una comprensión se lee: *qué guardo* · *de dónde* · *con qué filtro*.

## Estadística a mano

Media: suma entre cantidad. Desviación **poblacional**: raíz del promedio de las diferencias al cuadrado. Un dato es **atípico** si se aleja de la media más de 2 desviaciones.

## Errores comunes

- Borrar elementos mientras recorres la misma lista: se saltan datos. Crea una lista nueva.
- `dic["clave"]` inexistente lanza `KeyError`: usa `.get`.
- Llamar `sum` o `list` a una variable tapa la función original.

## Programa

En `lecturas.py`:

1. `generar(n=20, seed=0)`: `random.seed(seed)` y `random.gauss(25, 2)`.
2. `estadisticos(xs)` devuelve `{"media", "min", "max", "desv"}`.
3. `atipicos(xs, k=2)` devuelve la lista de atípicos.
4. `contar_categorias(xs)`: `baja` menor que 23, `alta` mayor que 27, el resto `normal`.

**Verifica:** `python progreso.py 4`

Foco: cuándo usar lista, tupla o diccionario, y por qué b = a no copia

