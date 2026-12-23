# Sesión 2 · Git y GitHub

**Objetivo:** guardar el historial de tu trabajo y publicarlo. **Carpeta:** `etapa0`

## El modelo en una figura

Flujo: Carpeta de trabajo -> Área preparada (git add) -> Repositorio local (git commit) -> GitHub (git push)

Un **commit** es una foto del proyecto con un mensaje. El **área preparada** te deja elegir qué entra en la foto. **GitHub** guarda una copia remota que un reclutador puede ver.

## Configuración (una sola vez)

Instala Git desde git-scm.com y reinicia VS Code.

```powershell
git config --global user.name "Tu Nombre"
git config --global user.email "tu_correo@ejemplo.com"
git config --global init.defaultBranch main
```

El correo queda visible en los commits públicos; GitHub ofrece una dirección `noreply` en *Settings → Emails* si prefieres no mostrar el tuyo.

## Primer repositorio

```powershell
git init
git status
git add .
git status
git commit -m "Sesion 1: entorno y depurador"
git log --oneline
```

Ejecuta `git status` antes y después de `add`: los archivos pasan de rojo (sin preparar) a verde (preparados).

`.gitignore` (ya viene en el kit) lista lo que **no** se sube: `.venv/`, `__pycache__/`, `.pytest_cache/`. Pesan mucho y se regeneran con `requirements.txt`.

## Publicar

En github.com crea un repositorio **vacío** `robotics-etapa0` (sin README). Luego:

```powershell
git remote add origin https://github.com/TU_USUARIO/robotics-etapa0.git
git push -u origin main
```

La primera vez se abre el navegador para que inicies sesión. `-u` recuerda el destino: después basta `git push`.

## Ciclo diario

| Comando | Pregunta que responde |
|---|---|
| `git status` | ¿qué cambió? |
| `git diff` | ¿qué líneas exactamente? (lo no preparado) |
| `git add archivo` | ¿qué entra en el commit? |
| `git commit -m "..."` | ¿qué aprendí o arreglé? |
| `git push` | ¿está respaldado? |
| `git restore archivo` | descarta cambios no preparados (**se pierden**) |

Buen mensaje: `Agrega clasificar() con limites 20/30`. Mal mensaje: `cambios`.

## Errores comunes

- **Subiste `.venv`:** `git rm -r --cached .venv`, confirma que está en `.gitignore` y haz commit.
- **`remote origin already exists`:** usa `git remote set-url origin URL`.
- **Claves o contraseñas en un archivo:** no las subas; borrar el archivo después no las quita del historial.

## Programa

1. Crea el repositorio, haz **2 commits** como mínimo y súbelo.
2. Cambia una línea de `main.py`, revisa `git diff`, haz commit y push.
3. Desde hoy: un commit por sesión.

**Verifica:** `python progreso.py 2`

Foco: las cuatro zonas de git y qué hace cada comando del ciclo diario

