"""Sesión 9. Subcomandos simulate y summary (imprime n, min, max, media, desv, mediana, outliers)."""

import argparse


def main() -> int:
    p = argparse.ArgumentParser(description="Robot Logger")
    sub = p.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("simulate", help="genera lecturas")
    s.add_argument("--n", type=int, default=100)
    s.add_argument("--seed", type=int, default=0)
    s.add_argument("--out", default="data.csv")
    r = sub.add_parser("summary", help="resume un CSV")
    r.add_argument("path")
    args = p.parse_args()
    raise NotImplementedError(f"completa el subcomando {args.cmd}")


if __name__ == "__main__":
    raise SystemExit(main())
