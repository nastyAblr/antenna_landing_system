# -*- coding: utf-8 -*-
"""Рисунок 2.20 – МНУ BGM781N11 (детальная разводка с узлами и таблицей)."""

from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from schematic_draw import Schematic, COLOR_GND, COLOR_PWR, COLOR_RF

OUTPUT = Path(__file__).with_name("lna_schematic.png")

Y_RF = 9.0
Y_BUS = 2.65


def draw():
    s = Schematic(figsize=(18, 9.5), xlim=(0, 33), ylim=(0, 13))

    s.zone_band(7.7, 10.2, "ВЧ-сигнал (синий)", COLOR_RF)
    s.zone_band(0.6, 5.8, "Питание +3,3 В (красный) и GND (серый)", COLOR_PWR)

    # ─── ВЧ-тракт с узлами A–E ───
    x = s.connector_rf(1.0, Y_RF, "X2", "вход 50 Ом")
    s.junction(x, Y_RF, "A", COLOR_RF)

    x = s.series_cap(x, Y_RF, "C1", "10 пФ")
    s.junction(x, Y_RF, "B", COLOR_RF)
    s.hline(x, 8.3, Y_RF, COLOR_RF, 2.5)

    ic_x, ic_y, ic_w, ic_h = 9.5, 5.8, 5.8, 4.2
    pins = s.ic_block(
        ic_x, ic_y, ic_w, ic_h, "DA1", "BGM781N11",
        left_pins=[(2, "PON"), (3, "VCC")],
        right_pins=[],
        rf_pins=(5, "RFIN", 10, "RFOUT", Y_RF),
    )

    s.hline(8.3, pins[5][0], Y_RF, COLOR_RF, 2.5)
    s.link_label(8.55, Y_RF + 0.72, "B → DA1 выв.5 RFIN", COLOR_RF)

    s.junction(pins[5][0], Y_RF, "C", COLOR_RF)
    s.ax.text(ic_x + ic_w / 2, Y_RF + 0.35, "усиление\nвнутри DA1", fontsize=7, ha="center", color=COLOR_RF, style="italic")

    xo = pins[10][0]
    s.junction(xo, Y_RF, "D", COLOR_RF)
    s.link_label(xo + 0.5, Y_RF + 0.72, "DA1 выв.10 RFOUT → D", COLOR_RF)
    s.hline(xo, 15.8, Y_RF, COLOR_RF, 2.5)

    s.junction(15.8, Y_RF, "E", COLOR_RF)
    x = s.series_cap(15.8, Y_RF, "C2", "10 пФ")
    s.connector_rf(x + 0.15, Y_RF, "X3", "выход 50 Ом")

    # Стрелки потока
    for x1, x2, lbl in [
        (1.55, 3.2, "①"),
        (3.5, 8.0, "②"),
        (pins[5][0], xo, "③"),
        (xo, 15.5, "④"),
        (16.5, 18.5, "⑤"),
    ]:
        if x1 < x2:
            s.arrow_on_line(x1, x2, Y_RF, COLOR_RF, lbl)

    # ─── Питание: шина + ответвления к выводам ───
    pwr = s.connector_power(1.0, 0.85, "X1")
    vcc, gnd = pwr["vcc"], pwr["gnd"]

    s.hline(gnd[0], gnd[0] + 0.85, gnd[1], COLOR_GND, 1.8)
    s.ground(gnd[0] + 0.85, gnd[1])
    s.link_label(gnd[0] + 0.4, gnd[1] - 0.5, "X1.2 → GND", COLOR_GND)

    x_bus = s.resistor_h(vcc[0], vcc[1], "R1", "10 Ом")
    s.junction(x_bus, vcc[1], "P", COLOR_PWR)
    s.hline(x_bus, 18.5, vcc[1], COLOR_PWR, 2.2)
    s.link_label(7.5, vcc[1] + 0.5, "шина +3,3 В (узел P)", COLOR_PWR)

    s.bus_drop(11.2, vcc[1], pins[3][0], pins[3][1], COLOR_PWR, "→ DA1.3 VCC")
    s.bus_drop(12.4, vcc[1], pins[2][0], pins[2][1], COLOR_PWR, "→ DA1.2 PON")

    s.shunt_cap(8.0, vcc[1], "C3", "0,1 мк")
    s.shunt_cap(10.0, vcc[1], "C4", "0,1 мк")
    s.vline(ic_x + ic_w / 2, ic_y, ic_y - 0.45, COLOR_GND, 1.8)
    s.ground(ic_x + ic_w / 2, ic_y - 0.45)
    s.link_label(ic_x + ic_w / 2 + 0.55, ic_y - 0.38, "DA1.11 → GND", COLOR_GND)

    # Подпитка RFOUT (отдельная колонка справа)
    bx = pins[10][0]
    s.vline(bx, Y_RF, 6.8, COLOR_PWR, 2)
    s.link_label(bx + 0.35, 8.2, "DA1.10\n(питание)", COLOR_PWR, ha="left")
    x = s.inductor_h(bx, 6.8, "L1", "47 нГн", COLOR_PWR)
    s.hline(x, 18.5, 6.8, COLOR_PWR, 2)
    s.vline(18.5, 6.8, vcc[1], COLOR_PWR, 2)
    s.shunt_cap(18.0, 6.8, "C5", "100 пФ")

    # Таблица соединений
    s.conn_table(
        20.0, 11.0,
        "Таблица соединений (ВЧ):",
        [
            ("A", "X2 → линия"),
            ("A–B", "линия → C1"),
            ("B", "C1 → DA1 выв.5 RFIN"),
            ("C–D", "DA1 выв.10 RFOUT → линия"),
            ("D–E", "линия → C2"),
            ("E", "C2 → X3"),
        ],
    )
    s.conn_table(
        20.0, 7.2,
        "Таблица соединений (питание):",
        [
            ("X1.1", "R1 → узел P"),
            ("P", "DA1 выв.3 VCC"),
            ("P", "DA1 выв.2 PON"),
            ("P", "L1 → DA1.10 (подпитка)"),
            ("X1.2", "GND"),
            ("DA1.11", "GND"),
            ("C3,C4,C5", "GND"),
        ],
        col_width=12,
    )

    s.legend_box(20.0, 4.8, [
        (COLOR_RF, "синий — сигнал"),
        (COLOR_PWR, "красный — +3,3 В"),
        (COLOR_GND, "серый — GND"),
    ])

    s.caption("2.20", "Малошумящий усилитель GNSS L1 (BGM781N11)", x_center=12)
    s.save(OUTPUT)
    return OUTPUT


if __name__ == "__main__":
    print(f"Готово: {draw().name}")
