# Sesión 8 · Proyecto 1-A: diseño y estadísticas

**Objetivo:** construir la parte pura del Robot Logger. **Carpeta:** `nivel1/robot_logger` (solo Python estándar)

## El producto

Una herramienta de consola que simula un sensor, guarda lecturas y las resume.

Flujo: simulate -> logger.py -> data.csv -> summary -> stats.py -> reporte

```powershell
python cli.py simulate --n 100 --seed 0 --out data.csv
python cli.py summary data.csv
```

Separar en archivos permite probar la matemática sin tocar el disco:

| Archivo | Responsabilidad | Sesión |
|---|---|---|
| `stats.py` | funciones puras (entra lista, sale número) | 8 |
| `logger.py` | generar y escribir CSV | 9 |
| `cli.py` | leer órdenes del usuario y mostrar resultados | 9 |

## Mediana y outliers

La **mediana** es el valor central de los datos ordenados; con cantidad par, el promedio de los dos centrales. Resiste valores extremos mejor que la media.

```python
datos = [24, 25, 26, 25, 90]
print(sorted(datos), sorted(datos)[len(datos) // 2], sum(datos) / len(datos))
```

**Outlier:** `abs(x - media) > 2 * desviación`. Con pocos datos, un extremo infla la propia desviación y puede no detectarse: con 5 datos ninguno puede superar 2 desviaciones poblacionales. Por eso las pruebas usan al menos 8.

## Programa

1. `stats.py`: `mean`, `std` (poblacional), `median`, `outliers(xs, k=2)`. Lista vacía → `ValueError`. Escríbelas sin copiar las de la sesión 5.
2. `tests/test_stats.py`: al menos 6 pruebas (media, desviación, mediana impar y par, outliers, vacío).
3. Desde `robot_logger`: `pytest` en verde y commit.

**Verifica:** `python progreso.py 8`

Foco: mediana frente a media, qué es un outlier y por qué separar funciones puras

