from pathlib import Path

import matplotlib.pyplot as plt
import matplotlib.patches as patches


fig, ax = plt.subplots(figsize=(14, 8))
ax.set_xlim(0, 18)
ax.set_ylim(0, 10)
ax.axis("off")


def block(x, y, w, h, text, edge="black", face="white", fs=9):
    rect = patches.Rectangle((x, y), w, h, edgecolor=edge, facecolor=face, lw=1.5)
    ax.add_patch(rect)
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=fs)


def dashed_group(x, y, w, h, text, color="black"):
    rect = patches.Rectangle((x, y), w, h, edgecolor=color, facecolor="none", lw=1.5, linestyle="--")
    ax.add_patch(rect)
    ax.text(x + 0.2, y + h - 0.25, text, ha="left", va="top", fontsize=10, color=color, weight="bold")


def arrow(x1, y1, x2, y2, text=""):
    ax.annotate(
        "",
        xy=(x2, y2),
        xytext=(x1, y1),
        arrowprops=dict(arrowstyle="->", lw=1.5, color="black"),
    )
    if text:
        ax.text((x1 + x2) / 2, (y1 + y2) / 2 + 0.25, text, ha="center", fontsize=8)


def critical_note(x, y, text):
    block(x, y, 2.7, 0.8, text, edge="darkred", face="#fff5f5", fs=8)


ax.text(
    9,
    9.5,
    "Структурная схема проверки надёжности модернизированной системы посадки",
    ha="center",
    fontsize=14,
    weight="bold",
)
ax.text(
    9,
    9.05,
    "Наземный GNSS-контроль отделён от независимого бортового GNSS-приёма",
    ha="center",
    fontsize=9,
)

dashed_group(0.5, 5.2, 14.2, 2.6, "Независимая ветвь ILS", color="blue")
dashed_group(0.5, 1.6, 14.2, 2.8, "Независимая бортовая ветвь GNSS", color="green")

# Общая точка отказа
block(
    15.2,
    4.3,
    2.2,
    1.5,
    "Бортовое сопряжение\n+ вычислитель\n+ локальное питание\nλ = 8e-6 1/ч",
    edge="darkred",
    face="#fff5f5",
    fs=8,
)

# ILS channel
block(1.2, 6.0, 2.2, 0.9, "РМК + РМГ")
block(4.6, 6.0, 2.2, 0.9, "БСК")
block(8.0, 6.0, 2.2, 0.9, "Антенна ILS")
block(11.4, 6.0, 2.2, 0.9, "Бортовой\nприёмник ILS")

arrow(3.4, 6.45, 4.6, 6.45)
arrow(6.8, 6.45, 8.0, 6.45)
arrow(10.2, 6.45, 11.4, 6.45)
arrow(13.6, 6.45, 15.2, 4.9)

# GNSS channel
block(1.2, 2.45, 2.2, 0.9, "Сигналы\nспутников GNSS")
block(5.2, 2.45, 2.2, 0.9, "Бортовая\nGNSS-антенна")
block(9.2, 2.45, 2.2, 0.9, "Бортовой\nGNSS-приёмник")

arrow(3.4, 2.9, 5.2, 2.9)
arrow(7.4, 2.9, 9.2, 2.9)
arrow(11.4, 2.9, 15.2, 4.9)

critical_note(1.0, 0.45, "ILS:\nБСК и питание")
critical_note(4.0, 0.45, "GNSS:\nспутниковый сервис")
critical_note(7.0, 0.45, "GNSS:\nбортовая антенна")
critical_note(10.0, 0.45, "GNSS:\nбортовой приёмник")
critical_note(13.0, 0.45, "Общее:\nсопряжение")

ax.text(
    9,
    8.35,
    "Расчёт: Rсист = Rсопряжения × [1 − (1 − RILS) × (1 − RGNSS)].",
    ha="center",
    fontsize=9,
)

plt.tight_layout()
output_path = Path(__file__).with_name("reliability_structure.png")
plt.savefig(output_path, dpi=300, bbox_inches="tight")
plt.close(fig)
print(f"Схема надёжности сохранена как {output_path.name}")
