"""Единая headless-генерация расчётов, графиков и схем проекта."""

import os
import runpy
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
os.environ.setdefault("MPLBACKEND", "Agg")


def run(relative_path):
    path = ROOT / relative_path
    print(f"--- {relative_path}")
    try:
        runpy.run_path(str(path), run_name="__main__")
    except SystemExit as exc:
        if exc.code not in (None, 0):
            raise


def main():
    sys.path.insert(0, str(ROOT / "directional_patterns"))
    sys.path.insert(0, str(ROOT / "schemas"))
    for script in (
        "directional_patterns/antenna_patterns.py",
        "directional_patterns/antenna_patterns_linear.py",
        "schemas/generate_all_schematics.py",
        "structure/hybrid_system_plot.py",
        "structure/my_schema.py",
        "structure/option_diagrams.py",
        "functional/functional_schema.py",
        "reliability_calculation.py",
    ):
        run(script)
    print("Все расчёты и графические артефакты обновлены.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
