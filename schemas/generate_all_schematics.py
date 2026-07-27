# -*- coding: utf-8 -*-
"""Генерация всех matplotlib-схем проекта."""

import runpy
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def run_script(relative_path: str) -> None:
    path = ROOT / relative_path
    print(f"--- {relative_path}")
    runpy.run_path(str(path), run_name="__main__")


def main() -> int:
    scripts = [
        "schemas/rf_components/lna_schematic.py",
        "schemas/rf_components/bpf_schematic.py",
        "schemas/rf_components/power_divider_schematic.py",
        "schemas/gnss_frontend_schematic.py",
        "schemas/ils_input_schematic.py",
        "result/antenna_schematic.py",
        "structure/bsk_schema.py",
        "structure/bku_schema.py",
        "reliability_structure.py",
    ]
    sys.path.insert(0, str(ROOT / "schemas"))
    for script in scripts:
        run_script(script)
    print("Все схемы сгенерированы.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
