# -*- coding: utf-8 -*-
"""Принципиальная схема GNSS-тракта L1 (МНУ, BPF, делитель)."""

from pathlib import Path

from plot_common import arrow, block, frame, new_figure, save_figure, title, wire

OUTPUT = Path(__file__).with_name("gnss_frontend_schematic.png")


def draw():
    fig, ax = new_figure(15, 7, xlim=(0, 22), ylim=(0, 8))
    title(
        ax,
        "GNSS-тракт L1 1575,42 МГц (БСК)",
        "МНУ, полосовой фильтр, делитель входного сигнала — см. rf_components_selection.md",
        y=7.35,
    )
    frame(ax, 0.6, 0.8, 20.6, 5.8, "БСК — приёмный тракт GNSS")

    # Вход
    block(ax, 1.2, 3.0, 1.3, 0.9, "X2\nGNSS\nант.", fs=8)
    wire(ax, 2.5, 3.45, 3.0, 3.45)

    # Опциональный делитель (активная антенна / монитор)
    block(ax, 3.0, 2.65, 2.0, 1.6, "PD1\nZAPD-2-S+\n1→2\n1000–2000 МГц", fs=7, face="#f5f9ff")
    wire(ax, 5.0, 3.45, 5.5, 3.45, "основной")
    wire(ax, 4.0, 2.65, 4.0, 1.6)
    block(ax, 3.35, 0.9, 1.3, 0.55, "монитор\n(опц.)", fs=7, edge="gray")

    # Согласование
    block(ax, 5.5, 2.9, 1.5, 1.1, "Соглас.\nC2 L1 C3", fs=7)
    wire(ax, 7.0, 3.45, 7.5, 3.45)

    # SAW BPF
    block(ax, 7.5, 2.75, 2.2, 1.4, "ZQ1\nSAW BPF\nB39162B4300F210\n(альт. AFS1575.42S4-T)", fs=7)
    wire(ax, 9.7, 3.45, 10.2, 3.45)

    # LNA FEM
    block(ax, 10.2, 2.65, 2.3, 1.6, "DA1\nBGM781N11\nLNA+FEM\nNF≈1,7 дБ", fs=7, face="#f0fff0")
    wire(ax, 12.5, 3.45, 13.0, 3.45)

    # Постфильтр
    block(ax, 13.0, 2.85, 1.9, 1.2, "ZQ2\nGNSS-фильтр\nAFS1575.42S4\n(опц.)", fs=7)
    wire(ax, 14.9, 3.45, 15.4, 3.45)

    block(ax, 15.4, 3.05, 0.9, 0.8, "C6", fs=8)
    wire(ax, 16.3, 3.45, 16.8, 3.45)

    block(ax, 16.8, 3.0, 1.2, 0.9, "X4\nк приём.\n50 Ω", fs=8)

    # Питание LNA
    wire(ax, 11.35, 2.65, 11.35, 1.5)
    block(ax, 10.5, 0.85, 2.4, 0.65, "L2, C7–C9\n+3,3 В (PON/VCC)", fs=7)
    arrow(ax, 12.9, 1.15, 11.35, 2.65, label="+3,3 В", label_offset=-0.1)

    ax.text(
        10,
        0.35,
        "PD1 — только при отводе на контроль или второй приёмник. "
        "При BGM781N11 внешний ZQ1 опционален (см. документацию).",
        ha="center",
        fontsize=8,
        color="darkred",
    )

    save_figure(fig, OUTPUT)
    return OUTPUT


if __name__ == "__main__":
    path = draw()
    print(f"Готово: {path.name}")
