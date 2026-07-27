# -*- coding: utf-8 -*-
"""Принципиальная схема входного тракта ILS (делитель, SAW, коммутатор)."""

from pathlib import Path

from plot_common import arrow, block, frame, new_figure, save_figure, title, wire

OUTPUT = Path(__file__).with_name("ils_input_schematic.png")


def draw():
    fig, ax = new_figure(15, 9, xlim=(0, 22), ylim=(0, 10))
    title(
        ax,
        "Входной тракт ILS 108–112 МГц (БСК)",
        "Делитель мощности, полосовые фильтры, коммутация — см. rf_components_selection.md",
        y=9.35,
    )
    frame(ax, 0.6, 0.7, 20.6, 7.5, "БСК — передающий/согласующий тракт ILS")

    # Источники
    block(ax, 1.0, 6.8, 1.6, 0.9, "РМК\nCSB/SBO", fs=8)
    block(ax, 1.0, 5.3, 1.6, 0.9, "РМГ\nCSB/SBO", fs=8)
    arrow(ax, 2.6, 7.25, 3.2, 7.0)
    arrow(ax, 2.6, 5.75, 3.2, 5.8)

    # Входная развязка + делитель на отвод
    block(ax, 3.2, 5.5, 2.2, 2.2, "Входное\nустройство\n(развязка)", fs=8)
    wire(ax, 4.3, 5.5, 4.3, 4.2)
    block(ax, 3.4, 3.35, 1.8, 0.85, "PD2\nADP-2-1+\nотвод 1→2", fs=7, face="#f5f9ff")
    wire(ax, 4.3, 3.35, 4.3, 2.5)
    block(ax, 3.5, 1.85, 1.6, 0.55, "контроль\nВЧ", fs=7, edge="gray")

    wire(ax, 5.4, 6.6, 6.0, 7.2)
    wire(ax, 5.4, 6.0, 6.0, 5.6)

    # Два SAW (учебные частоты)
    block(ax, 6.0, 6.85, 1.5, 1.0, "ZQ3\nSAW\n108 МГц\n(ITF/custom)", fs=7)
    block(ax, 6.0, 4.95, 1.5, 1.0, "ZQ4\nSAW\n112 МГц\n(custom)", fs=7)
    wire(ax, 7.5, 7.35, 8.2, 7.35)
    wire(ax, 7.5, 5.45, 8.2, 5.45)

    block(ax, 8.2, 5.8, 1.4, 1.8, "C1\nразвязка", fs=8)
    wire(ax, 9.6, 6.7, 10.2, 6.7)

    block(ax, 10.2, 5.9, 1.8, 1.6, "VD1–VD4\nPIN\nкоммутатор", fs=8)
    wire(ax, 12.0, 6.7, 12.6, 6.7)
    arrow(ax, 11.1, 5.9, 11.1, 4.8, label="+27 В\nуправл.")

    block(ax, 12.6, 6.35, 2.0, 1.5, "DA2\nУМ-2-40\nУМ", fs=8, face="#fff8f0")
    wire(ax, 14.6, 7.1, 15.2, 7.1)

    block(ax, 15.2, 6.55, 1.6, 1.1, "ZQ5\nILS BPF\n108–112 МГц", fs=7)
    wire(ax, 16.8, 7.1, 17.4, 7.1)

    block(ax, 17.4, 6.75, 1.2, 0.9, "X3\nант. ILS", fs=8)

    ax.text(
        11,
        4.2,
        "РМК и РМГ не суммируются постоянным Wilkinson 2→1;\n"
        "основной путь — развязка и PIN-коммутатор. PD2 — только мониторинг.",
        ha="center",
        fontsize=8,
        style="italic",
    )
    ax.text(
        11,
        0.45,
        "Частоты SAW на схеме — учебное упрощение; в изделии — несущая канала (108,10–111,95 МГц).",
        ha="center",
        fontsize=8,
        color="darkred",
    )

    save_figure(fig, OUTPUT)
    return OUTPUT


if __name__ == "__main__":
    path = draw()
    print(f"Готово: {path.name}")
