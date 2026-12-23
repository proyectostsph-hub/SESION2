"""Uso:  python progreso.py        -> verifica todo y escribe progreso.md
          python progreso.py 3      -> verifica solo la sesión 3
Anota tu dominio y tus 3 líneas en bitacora.csv."""

import csv
import subprocess
import sys
from datetime import date, timedelta
from pathlib import Path

RAIZ = Path(__file__).resolve().parent
SESIONES = {
    1: ("2026-12-21", "Entorno y depurador"),
    2: ("2026-12-22", "Git y GitHub"),
    3: ("2026-12-23", "Sintaxis y decisiones"),
    4: ("2026-12-24", "Colecciones y bucles"),
    5: ("2026-12-28", "Funciones y módulos"),
    6: ("2026-12-29", "Archivos y errores"),
    7: ("2026-12-30", "Pruebas con pytest"),
    8: ("2026-12-31", "Proyecto 1-A: stats"),
    9: ("2027-01-04", "Proyecto 1-B: CLI"),
    10: ("2027-01-05", "Demostración 1"),
}


def verificar(n: int) -> tuple[bool, str]:
    r = subprocess.run(
        [sys.executable, "-B", str(RAIZ / "checks" / f"c{n:02}.py")],
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
    )
    if r.returncode == 0:
        return True, "OK"
    lineas = (r.stderr or r.stdout).strip().splitlines()
    return False, lineas[-1] if lineas else "falló"


def bitacora() -> dict[int, dict]:
    ruta = RAIZ / "bitacora.csv"
    if not ruta.exists():
        return {}
    with open(ruta, newline="", encoding="utf-8-sig") as f:
        muestra = f.readline()
        f.seek(0)
        sep = ";" if muestra.count(";") > muestra.count(",") else ","
        return {
            int(x["sesion"]): x
            for x in csv.DictReader(f, delimiter=sep)
            if (x.get("sesion") or "").isdigit()
        }


def main() -> None:
    elegidas = [int(sys.argv[1])] if len(sys.argv) > 1 else list(SESIONES)
    if len(elegidas) == 1:
        print(verificar(elegidas[0])[1])
        return
    notas, hoy = bitacora(), date.today()
    filas, repasos, aprobadas = [], [], 0
    for n, (plan, tema) in SESIONES.items():
        paso, detalle = verificar(n)
        aprobadas += paso
        nota = notas.get(n, {})
        hecha = (nota.get("fecha_hecha") or "").strip()
        dominio = (nota.get("dominio_1a4") or "").strip() or "-"
        if hecha:
            try:
                d = date.fromisoformat(hecha)
            except ValueError:
                print(f"Sesión {n}: escribe la fecha como AAAA-MM-DD")
            else:
                for dias, col in ((2, "repaso2"), (7, "repaso7")):
                    if d + timedelta(dias) <= hoy and not (nota.get(col) or "").strip():
                        repasos.append(f"Sesión {n} ({tema}): repaso de {dias} días")
        estado = "OK" if paso else detalle.replace("|", "/")[:60]
        filas.append(
            f"| {n} | {tema} | {plan} | {hecha or '-'} | {estado} | {dominio} |"
        )
    texto = [
        f"# Progreso Nivel 1 ({hoy})",
        "",
        f"Verificaciones aprobadas: **{aprobadas}/{len(SESIONES)}**",
        "",
        "| Sesión | Tema | Plan | Hecha | Verificación | Dominio |",
        "|---|---|---|---|---|---|",
        *filas,
        "",
        "## Repasos pendientes",
        *([f"- {r}" for r in repasos] or ["- Ninguno"]),
    ]
    (RAIZ / "progreso.md").write_text("\n".join(texto) + "\n", encoding="utf-8")
    print("\n".join(texto))


if __name__ == "__main__":
    main()
