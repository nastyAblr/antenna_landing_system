# -*- coding: utf-8 -*-
"""Рисунок 2.22 – делитель ADP-2-1+ (детальная разводка)."""

from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from schematic_draw import Schematic, COLOR_GND, COLOR_RF

OUTPUT = Path(__file__).with_name("power_divider_schematic.png")

Y_IN = 9.0
Y_OUT1 = 9.0
Y_OUT2 = 6.0


def draw():
    s = Schematic(figsize=(17, 9), xlim=(0, 31), ylim=(0, 12))

    s.zone_band(5.2, 10.2, "ВЧ: вход Σ и выход 1 (одна линия)", COLOR_RF)
    s.zone_band(4.5, 7.0, "ВЧ: выход 2 — отвод", COLOR_RF)

    x = s.connector_rf(1.0, Y_IN, "X1", "источник")
    s.junction(x, Y_IN, "A", COLOR_RF)
    x = s.series_cap(x, Y_IN, "C1", "10 пФ")
    s.junction(x, Y_IN, "B", COLOR_RF)
    s.hline(x, 5.5, Y_IN, COLOR_RF, 2.5)

    dd_x, dd_y, dd_w, dd_h = 6.2, 4.2, 6.0, 5.0
    dd = s.divider_block(dd_x, dd_y, dd_w, dd_h, "DD1", "ADP-2-1+")

    s.junction(5.5, Y_IN, "B", COLOR_RF)
    s.elbow(5.5, Y_IN, dd[1][0], dd[1][1], COLOR_RF, 2.5)
    s.link_label(5.8, 9.65, "B → DD1.1 Σ", COLOR_RF)
    s.junction(dd[1][0], dd[1][1], "C", COLOR_RF)

    # Выход 1
    s.hline(dd[3][0], 12.8, dd[3][1], COLOR_RF, 2.5)
    s.elbow(dd[3][0], dd[3][1], 12.8, Y_OUT1, COLOR_RF, 2.5)
    s.junction(12.8, Y_OUT1, "D", COLOR_RF)
    s.link_label(10.5, Y_OUT1 + 0.65, "DD1.3 → D", COLOR_RF)
    x = s.series_cap(12.8, Y_OUT1, "C2", "10 пФ")
    s.junction(x, Y_OUT1, "E", COLOR_RF)
    s.connector_rf(x + 0.15, Y_OUT1, "X2", "основной тракт")

    # Выход 2
    s.hline(dd[4][0], 12.8, dd[4][1], COLOR_RF, 2.5)
    s.elbow(dd[4][0], dd[4][1], 12.8, Y_OUT2, COLOR_RF, 2.5)
    s.junction(12.8, Y_OUT2, "F", COLOR_RF)
    s.link_label(10.2, 7.2, "DD1.4 → F", COLOR_RF)
    x = s.series_cap(12.8, Y_OUT2, "C3", "10 пФ")
    s.connector_rf(x + 0.15, Y_OUT2, "X3", "контроль / −3 дБ")

    s.arrow_on_line(1.55, 5.0, Y_IN, COLOR_RF, "①")
    s.arrow_on_line(dd[3][0], 12.5, Y_OUT1, COLOR_RF, "②")
    s.arrow_on_line(dd[4][0], 12.5, Y_OUT2, COLOR_RF, "③")

    s.conn_table(
        17.0, 10.5,
        "Соединения:",
        [
            ("A", "X1 → C1"),
            ("B", "C1 → DD1.1 Σ"),
            ("C", "Σ разветвляет сигнал"),
            ("C–D", "DD1.3 → C2 → X2"),
            ("C–F", "DD1.4 → C3 → X3"),
            ("", "потери ≈ 3 дБ на каждый выход"),
            ("DD1.6", "GND"),
            ("DD1.2–5", "соединить и изолировать"),
        ],
        col_width=13,
    )

    s.note(11, 1.0, "X2 и X3 не соединены между собой — только через DD1.")

    s.caption("2.22", "Делитель мощности (ADP-2-1+)", x_center=11)
    s.save(OUTPUT)
    return OUTPUT


if __name__ == "__main__":
    print(f"Готово: {draw().name}")
