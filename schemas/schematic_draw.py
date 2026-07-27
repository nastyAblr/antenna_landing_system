# -*- coding: utf-8 -*-
"""Примитивы принципиальных схем с цветными цепями и подписями связей."""

from __future__ import annotations

import matplotlib.patches as patches
import matplotlib.pyplot as plt

# Цвета цепей (понятно, что к чему)
COLOR_RF = "#1565C0"
COLOR_PWR = "#C62828"
COLOR_GND = "#424242"
COLOR_CTRL = "#6A1B9A"
COLOR_LINE = "black"


class Schematic:
    LABEL_ABOVE = 0.5

    def __init__(self, figsize=(13, 8), xlim=(0, 26), ylim=(0, 13)):
        self.fig, self.ax = plt.subplots(figsize=figsize)
        self.ax.set_xlim(*xlim)
        self.ax.set_ylim(*ylim)
        self.ax.axis("off")

    def _plot(self, x1, y1, x2, y2, color, lw=2.0, style="-"):
        self.ax.plot([x1, x2], [y1, y2], color=color, lw=lw, ls=style, solid_capstyle="round", zorder=2)

    def hline(self, x1, x2, y, color=COLOR_LINE, lw=2.0):
        self._plot(x1, y, x2, y, color, lw)

    def vline(self, x, y1, y2, color=COLOR_LINE, lw=2.0):
        self._plot(x, y1, x, y2, color, lw)

    def elbow(self, x1, y1, x2, y2, color=COLOR_LINE, lw=2.0):
        if abs(y1 - y2) < 0.02:
            self.hline(x1, x2, y1, color, lw)
            return
        xm = (x1 + x2) / 2
        self.hline(x1, xm, y1, color, lw)
        self.vline(xm, y1, y2, color, lw)
        self.hline(xm, x2, y2, color, lw)

    def dot(self, x, y, color="black"):
        self.ax.plot(x, y, "o", color=color, ms=5, zorder=6)

    def junction(self, x, y, name, color=COLOR_RF):
        """Узел соединения с буквой A, B, C…"""
        self.ax.plot(x, y, "o", color=color, ms=9, markerfacecolor="white", markeredgewidth=2, zorder=7)
        self.ax.text(x, y + 0.52, name, fontsize=9, ha="center", va="bottom", color=color, weight="bold")

    def bus_drop(self, x_bus, y_bus, x_pin, y_pin, color, label=""):
        """От шины: горизонталь → вниз/вверх → к выводу."""
        self.hline(x_bus, x_pin, y_bus, color, 2)
        self.vline(x_pin, y_bus, y_pin, color, 2)
        if label:
            self.link_label((x_bus + x_pin) / 2, (y_bus + y_pin) / 2, label, color)

    def conn_table(self, x, y, title, rows, col_width=11):
        """Таблица «откуда → куда»."""
        line_h = 0.38
        h = 0.55 + len(rows) * line_h
        self.ax.add_patch(
            patches.FancyBboxPatch(
                (x, y - h), col_width + 0.6, h,
                boxstyle="round,pad=0.35", ec="#666", fc="#fafafa", lw=1, zorder=9,
            )
        )
        self.ax.text(
            x + 0.25,
            y - 0.22,
            title,
            fontsize=8,
            ha="left",
            va="top",
            weight="bold",
            zorder=10,
        )
        for i, (src, dst) in enumerate(rows):
            yy = y - 0.55 - i * line_h
            self.ax.text(
                x + 0.25,
                yy,
                f"{src}  →  {dst}",
                fontsize=7,
                ha="left",
                va="top",
                family="monospace",
                zorder=10,
            )

    def arrow_on_line(self, x1, x2, y, color, label="", step=None):
        """Стрелка по середине горизонтальной линии."""
        xm = (x1 + x2) / 2
        self.ax.annotate(
            "",
            xy=(xm + 0.35, y),
            xytext=(xm - 0.35, y),
            arrowprops=dict(arrowstyle="->", color=color, lw=1.8),
            zorder=5,
        )
        txt = label
        if step:
            txt = f"{step}. {label}" if label else f"{step}"
        if txt:
            self.ax.text(xm, y + 0.38, txt, fontsize=7.5, ha="center", va="bottom", color=color, weight="bold")

    def link_label(self, x, y, text, color=COLOR_LINE, ha="center"):
        self.ax.text(
            x, y, text, fontsize=7, ha=ha, va="center", color=color,
            bbox=dict(boxstyle="round,pad=0.2", fc="white", ec=color, lw=0.8),
        )

    def zone_band(self, y1, y2, title, color, x=0.4, width=25.2):
        h = y2 - y1
        self.ax.add_patch(
            patches.Rectangle((x, y1), width, h, fc=color, ec="none", alpha=0.07, zorder=0)
        )
        self.ax.text(x + 0.25, y2 - 0.25, title, fontsize=9, ha="left", va="top", color=color, weight="bold")

    def legend_box(self, x, y, items):
        lines = []
        for color, text in items:
            lines.append(text)
        self.ax.text(
            x, y, "\n".join(lines), fontsize=8, va="top", ha="left",
            bbox=dict(boxstyle="round,pad=0.45", fc="#fafafa", ec="#999", lw=1),
        )
        for i, (color, text) in enumerate(items):
            self.ax.plot([x + 0.15, x + 0.55], [y - 0.35 - i * 0.42, y - 0.35 - i * 0.42], color=color, lw=3)

    def caption(self, number, title, x_center=13, y=0.45):
        self.ax.text(x_center, y, f"Рисунок {number} – {title}", fontsize=10, ha="center", weight="bold")

    def note(self, x, y, text, color="darkred"):
        self.ax.text(
            x, y, text, fontsize=7.5, ha="center", color=color,
            bbox=dict(boxstyle="round,pad=0.3", fc="white", ec="none", alpha=0.9),
        )

    def label_above(self, x_center, y, designator, value, fs=8):
        self.ax.text(x_center, y + self.LABEL_ABOVE, designator, fontsize=fs, ha="center", va="bottom", weight="bold")
        self.ax.text(x_center, y + 0.15, value, fontsize=fs - 1, ha="center", va="top")

    def ground(self, x, y):
        self.vline(x, y, y - 0.28, COLOR_GND, 1.8)
        for i, w in enumerate((0.48, 0.32, 0.18)):
            self.hline(x - w, x + w, y - 0.28 - i * 0.15, COLOR_GND, 1.8)

    def series_cap(self, x, y, designator, value, width=0.48):
        plate = width / 2
        self.hline(x, x + 0.1, y)
        self.ax.plot([x + 0.1, x + 0.1], [y - 0.2, y + 0.2], "k", lw=1.5)
        self.ax.plot([x + 0.1 + plate, x + 0.1 + plate], [y - 0.2, y + 0.2], "k", lw=1.5)
        x2 = x + 0.1 + plate + 0.1
        self.hline(x + 0.1 + plate, x2, y)
        self.label_above(x + (x2 - x) / 2, y, designator, value)
        return x2

    def shunt_cap(self, x, y_top, designator, value):
        self.vline(x, y_top, y_top - 0.2, COLOR_GND, 1.5)
        self.ax.plot([x - 0.2, x + 0.2], [y_top - 0.2, y_top - 0.2], "k", lw=1.5)
        self.ax.plot([x - 0.2, x + 0.2], [y_top - 0.36, y_top - 0.36], "k", lw=1.5)
        self.ground(x, y_top - 0.36)
        self.link_label(x + 0.55, y_top - 0.28, f"{designator} {value}", COLOR_GND, ha="left")

    def resistor_h(self, x, y, designator, value, length=0.85):
        self.hline(x, x + 0.12, y, COLOR_PWR, 2)
        self.ax.add_patch(patches.Rectangle((x + 0.12, y - 0.16), length, 0.32, ec=COLOR_PWR, fc="w", lw=1.6))
        x2 = x + 0.12 + length + 0.12
        self.hline(x + 0.12 + length, x2, y, COLOR_PWR, 2)
        self.label_above(x + (x2 - x) / 2, y, designator, value)
        return x2

    def inductor_h(self, x, y, designator, value, color=COLOR_PWR):
        self.hline(x, x + 0.12, y, color, 2)
        px = x + 0.12
        for i in range(4):
            self.ax.add_patch(patches.Arc((px + 0.1 + i * 0.17, y), 0.17, 0.32, theta1=0, theta2=180, lw=1.5, ec=color))
        x2 = px + 0.1 + 3 * 0.17 + 0.2
        self.hline(x2, x2 + 0.12, y, color, 2)
        self.label_above(x + (x2 + 0.12 - x) / 2, y, designator, value)
        return x2 + 0.12

    def connector_rf(self, x, y, name, subtitle=""):
        cx = x + 0.25
        self.ax.add_patch(patches.Circle((cx, y), 0.2, ec=COLOR_RF, fc="w", lw=2))
        self.ax.text(cx, y + 0.58, name, fontsize=10, ha="center", weight="bold", color=COLOR_RF)
        if subtitle:
            self.ax.text(cx, y - 0.58, subtitle, fontsize=7, ha="center", color=COLOR_RF)
        self.hline(cx + 0.2, x + 0.55, y, COLOR_RF, 2)
        return x + 0.55

    def connector_power(self, x, y, name="X1"):
        w, h = 1.55, 1.15
        self.ax.add_patch(patches.Rectangle((x, y), w, h, ec=COLOR_PWR, fc="w", lw=1.8))
        self.ax.text(x + w / 2, y + h + 0.35, name, fontsize=10, ha="center", weight="bold", color=COLOR_PWR)
        self.ax.text(x + w / 2, y + h + 0.05, "Вход питания", fontsize=7, ha="center", color=COLOR_PWR)
        y_v = y + h - 0.38
        y_g = y + h - 0.8
        self.ax.text(x + 0.22, y_v, "1  +3,3 В", fontsize=8, ha="left", color=COLOR_PWR)
        self.ax.text(x + 0.22, y_g, "2  GND", fontsize=8, ha="left", color=COLOR_GND)
        return {"vcc": (x + w, y_v), "gnd": (x + w, y_g)}

    def ic_block(self, x, y, w, h, designator, part, left_pins, right_pins, rf_pins=None):
        self.ax.add_patch(patches.Rectangle((x, y), w, h, ec="black", fc="#f8f9fa", lw=2))
        self.ax.text(x + w / 2, y + h - 0.5, designator, fontsize=12, ha="center", weight="bold")
        self.ax.text(x + w / 2, y + h / 2 - 0.1, part, fontsize=8, ha="center")

        pin_coords = {}
        pin_len = 0.7

        def place_pins(pins, side, pcolor=COLOR_CTRL):
            n = len(pins)
            y0, y1 = y + h - 1.0, y + 0.7
            for i, (num, name) in enumerate(pins):
                py = y1 + (y0 - y1) * i / max(n - 1, 1)
                if side == "left":
                    self.ax.text(x - 0.3, py, str(num), fontsize=8, ha="right", color=pcolor)
                    self.hline(x - pin_len, x, py, pcolor, 1.8)
                    self.ax.text(x + 0.14, py, name, fontsize=7, ha="left", color=pcolor)
                    pin_coords[num] = (x - pin_len, py)
                else:
                    self.ax.text(x + w + 0.3, py, str(num), fontsize=8, ha="left", color=pcolor)
                    self.hline(x + w, x + w + pin_len, py, pcolor, 1.8)
                    self.ax.text(x - 0.14 + w, py, name, fontsize=7, ha="right", color=pcolor)
                    pin_coords[num] = (x + w + pin_len, py)

        place_pins(left_pins, "left", COLOR_PWR if left_pins else COLOR_CTRL)
        place_pins(right_pins, "right")

        if rf_pins:
            n_in, nm_in, n_out, nm_out, y_rf = rf_pins
            for num, name, side in ((n_in, nm_in, "left"), (n_out, nm_out, "right")):
                if side == "left":
                    self.ax.text(x - 0.3, y_rf, str(num), fontsize=8, ha="right", color=COLOR_RF)
                    self.hline(x - pin_len, x, y_rf, COLOR_RF, 2.5)
                    self.ax.text(x + 0.14, y_rf, name, fontsize=8, ha="left", color=COLOR_RF, weight="bold")
                    pin_coords[num] = (x - pin_len, y_rf)
                else:
                    self.ax.text(x + w + 0.3, y_rf, str(num), fontsize=8, ha="left", color=COLOR_RF)
                    self.hline(x + w, x + w + pin_len, y_rf, COLOR_RF, 2.5)
                    self.ax.text(x - 0.14 + w, y_rf, name, fontsize=8, ha="right", color=COLOR_RF, weight="bold")
                    pin_coords[num] = (x + w + pin_len, y_rf)

        return pin_coords

    def saw_block(self, x, y, w, h, designator, part, y_io):
        self.ax.add_patch(patches.Rectangle((x, y), w, h, ec="black", fc="#f8f9fa", lw=2))
        self.ax.text(x + w / 2, y + h - 0.45, designator, fontsize=12, ha="center", weight="bold")
        self.ax.text(x + w / 2, y + h / 2, part, fontsize=7.5, ha="center")
        pl = 0.7
        self.ax.text(x - 0.3, y_io, "1", fontsize=8, ha="right", color=COLOR_RF)
        self.hline(x - pl, x, y_io, COLOR_RF, 2.5)
        self.ax.text(x + 0.1, y_io, "IN", fontsize=8, ha="left", color=COLOR_RF, weight="bold")
        self.ax.text(x + w + 0.3, y_io, "4", fontsize=8, ha="left", color=COLOR_RF)
        self.hline(x + w, x + w + pl, y_io, COLOR_RF, 2.5)
        self.ax.text(x + w - 0.1, y_io, "OUT", fontsize=8, ha="right", color=COLOR_RF, weight="bold")
        gx = x + w / 2
        self.vline(gx, y, y - 0.45, COLOR_GND, 1.8)
        self.ground(gx, y - 0.45)
        self.link_label(gx + 0.55, y - 0.32, "2,3,5 → GND", COLOR_GND, ha="left")
        return {"in": (x - pl, y_io), "out": (x + w + pl, y_io), "gnd_x": gx}

    def divider_block(self, x, y, w, h, designator, part):
        self.ax.add_patch(patches.Rectangle((x, y), w, h, ec="black", fc="#f8f9fa", lw=2))
        self.ax.text(x + w / 2, y + h - 0.45, designator, fontsize=12, ha="center", weight="bold")
        self.ax.text(x + w / 2, y + h / 2, part, fontsize=7.5, ha="center")
        cy = y + h / 2
        pl = 0.7
        ports = {1: (cy + 0.85, "Σ"), 3: (cy + 0.3, "1"), 4: (cy - 0.3, "2")}
        coords = {}
        py, name = ports[1]
        self.ax.text(x - 0.3, py, "1", fontsize=8, ha="right", color=COLOR_RF)
        self.hline(x - pl, x, py, COLOR_RF, 2.5)
        self.ax.text(x + 0.08, py, name, fontsize=9, ha="left", color=COLOR_RF, weight="bold")
        coords[1] = (x - pl, py)
        for num in (3, 4):
            py, name = ports[num]
            self.ax.text(x + w + 0.3, py, str(num), fontsize=8, ha="left", color=COLOR_RF)
            self.hline(x + w, x + w + pl, py, COLOR_RF, 2.5)
            self.ax.text(x + w - 0.08, py, name, fontsize=9, ha="right", color=COLOR_RF, weight="bold")
            coords[num] = (x + w + pl, py)
        gx = x + w / 2
        self.vline(gx, y, y - 0.45, COLOR_GND, 1.8)
        self.ground(gx, y - 0.45)
        self.link_label(gx + 0.55, y - 0.32, "6 → GND", COLOR_GND, ha="left")
        self.note(gx, y - 1.15, "Выводы 2 и 5 соединить между собой и изолировать.")
        coords["gnd_x"] = gx
        return coords

    def save(self, path, dpi=300):
        self.fig.tight_layout(pad=0.4)
        self.fig.savefig(path, dpi=dpi, bbox_inches="tight", facecolor="white")
        plt.close(self.fig)
