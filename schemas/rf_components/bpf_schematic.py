# -*- coding: utf-8 -*-
"""Рисунок 2.21 – SAW-фильтр (детальная разводка)."""

from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from schematic_draw import Schematic, COLOR_GND, COLOR_RF

OUTPUT = Path(__file__).with_name("bpf_schematic.png")

Y_SIG = 8.0


def draw():
    s = Schematic(figsize=(17, 8.5), xlim=(0, 31), ylim=(0, 12))

    s.zone_band(6.8, 9.5, "Сигнал (синий)", COLOR_RF)

    x = s.connector_rf(1.0, Y_SIG, "X1", "вход 50 Ом")
    s.junction(x, Y_SIG, "A", COLOR_RF)

    x = s.series_cap(x, Y_SIG, "C1", "10 пФ")
    s.junction(x, Y_SIG, "B", COLOR_RF)
    s.hline(x, 6.2, Y_SIG, COLOR_RF, 2.5)

    zq_x, zq_y, zq_w, zq_h = 6.8, 5.0, 5.6, 3.8
    zq = s.saw_block(zq_x, zq_y, zq_w, zq_h, "ZQ1", "B39162B4300F210\n1575,42 МГц", Y_SIG)

    s.junction(6.2, Y_SIG, "B", COLOR_RF)
    s.hline(6.2, zq["in"][0], Y_SIG, COLOR_RF, 2.5)
    s.link_label(6.4, Y_SIG + 0.7, "B → ZQ1.1 IN", COLOR_RF)

    s.junction(zq["in"][0], Y_SIG, "C", COLOR_RF)
    s.ax.text(zq_x + zq_w / 2, Y_SIG + 0.35, "полоса L1\nвнутри ZQ1", fontsize=7, ha="center", color=COLOR_RF, style="italic")

    s.junction(zq["out"][0], Y_SIG, "D", COLOR_RF)
    s.link_label(zq["out"][0] + 0.45, Y_SIG + 0.7, "ZQ1.4 OUT → D", COLOR_RF)
    s.hline(zq["out"][0], 14.5, Y_SIG, COLOR_RF, 2.5)

    s.junction(14.5, Y_SIG, "E", COLOR_RF)
    x = s.series_cap(14.5, Y_SIG, "C2", "10 пФ")
    s.connector_rf(x + 0.15, Y_SIG, "X2", "выход 50 Ом")

    for x1, x2, n in [(1.55, 3.0, "①"), (3.5, 6.0, "②"), (zq["out"][0], 14.0, "③"), (15.0, 17.5, "④")]:
        s.arrow_on_line(x1, x2, Y_SIG, COLOR_RF, n)

    s.note(
        zq_x + zq_w / 2,
        3.7,
        "B4300 рассчитан на тракт 50 Ом и не требует внешней цепи согласования.",
        color=COLOR_GND,
    )

    s.conn_table(
        17.5, 10.8,
        "Соединения:",
        [
            ("A", "X1 → линия"),
            ("A–B", "линия → C1"),
            ("B", "C1 → ZQ1.1 IN"),
            ("C–D", "ZQ1.4 OUT → линия"),
            ("D–E", "линия → C2"),
            ("E", "C2 → X2"),
            ("ZQ1.2,3,5", "GND"),
        ],
        col_width=12,
    )

    s.caption("2.21", "Полосовой фильтр GNSS L1 (SAW)", x_center=11)
    s.save(OUTPUT)
    return OUTPUT


if __name__ == "__main__":
    print(f"Готово: {draw().name}")
