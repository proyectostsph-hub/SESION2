# Sesión 1 · Entorno profesional y depurador

**Objetivo:** ejecutar y depurar Python en un entorno aislado. **Carpeta:** `etapa0`

## Las tres piezas

- **Intérprete:** el programa que ejecuta tu código (Python).
- **Editor:** donde lo escribes (VS Code). No trae Python.
- **Entorno virtual (`.venv`):** una carpeta con su propia copia de paquetes para *este* proyecto. Evita que instalar algo para un robot rompa otro.

Flujo: VS Code -> .venv (python + paquetes) -> tu archivo .py -> salida en terminal

## Instalación en Windows

1. Instala el **Python Install Manager** desde python.org/downloads o desde Microsoft Store.
2. En PowerShell: `py install 3.14`
3. Instala VS Code y las extensiones **Python**, **Pylance** y **Ruff**.
4. Abre la carpeta `etapa0` (File → Open Folder) y una terminal (Terminal → New Terminal).

```powershell
py -3.14 -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

| Parte | Qué hace |
|---|---|
| `py -3.14` | lanza esa versión concreta de Python |
| `-m venv .venv` | ejecuta el módulo `venv` y crea la carpeta `.venv` |
| `Activate.ps1` | hace que `python` y `pip` apunten a `.venv` |
| `-r requirements.txt` | instala la lista de paquetes del archivo |

Si PowerShell bloquea `Activate.ps1`, ejecuta una vez `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` (permite scripts locales para tu usuario), o usa la terminal *Command Prompt* con `.venv\Scripts\activate.bat`.

Después: `Ctrl+Shift+P` → **Python: Select Interpreter** → el de `.venv`. Abre una terminal nueva: debe empezar con `(.venv)`.

## Tu primer programa

Crea `nivel1/main.py`:

```python
import sys

import numpy as np

mayor, menor = sys.version_info[:2]
print("Python", mayor >= 3, "| NumPy cargado:", hasattr(np, "array"))
angulos = [0, 45, 90]
total = 0
for a in angulos:
    total = total + a
print("Suma de ángulos:", total)
```

`import` trae código ya escrito. `sys.version_info[:2]` toma los dos primeros números de la versión. El `for` recorre la lista y `total` acumula.

## Depurar: ver el programa por dentro

Un **breakpoint** detiene la ejecución *antes* de una línea. Clic a la izquierda del número de línea y luego `F5`.

| Tecla | Acción |
|---|---|
| F10 | ejecuta la línea sin entrar en funciones |
| F11 | entra en la función |
| Shift+F11 | sale de la función |
| F5 | continúa hasta el siguiente breakpoint |
| Shift+F5 | detiene |

Pon el breakpoint en `total = total + a` y mira en el panel **Variables** cómo cambian `a` y `total`: 0, 45, 135.

## Errores comunes

| Síntoma | Causa y arreglo |
|---|---|
| `ModuleNotFoundError: numpy` | el intérprete no es el de `.venv`: vuelve a seleccionarlo |
| No aparece `(.venv)` | terminal vieja: ciérrala y abre otra |
| `can't open file` | la terminal está en otra carpeta: usa `cd nivel1` |

## Programa

1. Haz que `main.py` imprima las versiones de Python y NumPy (`sys.version`, `np.__version__`).
2. Depura el bucle y saca una captura detenido en el breakpoint.

**Verifica:** `python progreso.py 1`

Foco: para qué sirve un entorno virtual, la diferencia entre editor e intérprete y cómo usar un breakpoint

