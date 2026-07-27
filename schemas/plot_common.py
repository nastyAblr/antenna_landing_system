# -*- coding: utf-8 -*-
"""Общие функции рисования принципиальных схем (matplotlib)."""

from pathlib import Path

import matplotlib.patches as patches
import matplotlib.pyplot as plt


def new_figure(width=14, height=8, xlim=(0, 20), ylim=(0, 10)):
    fig, ax = plt.subplots(figsize=(width, height))
    ax.set_xlim(*xlim)
    ax.set_ylim(*ylim)
    ax.axis("off")
    return fig, ax


def block(ax, x, y, w, h, text="", fs=9, edge="black", face="white"):
    ax.add_patch(patches.Rectangle((x, y), w, h, ec=edge, fc=face, lw=1.5))
    if text:
        ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=fs)


def frame(ax, x, y, w, h, title, color="blue"):
    ax.add_patch(
        patches.Rectangle((x, y), w, h, ec=color, fc="none", lw=1.5, linestyle="--")
    )
    ax.text(x + 0.15, y + h - 0.25, title, ha="left", va="top", fontsize=11, color=color, weight="bold")


def wire(ax, x1, y1, x2, y2, label="", label_offset=0.25):
    ax.plot([x1, x2], [y1, y2], "k", lw=1.5)
    if label:
        ax.text(
            (x1 + x2) / 2,
            (y1 + y2) / 2 + label_offset,
            label,
            ha="center",
            va="bottom",
            fontsize=8,
        )


def arrow(ax, x1, y1, x2, y2, label="", label_offset=0.25):
    ax.annotate(
        "",
        xy=(x2, y2),
        xytext=(x1, y1),
        arrowprops=dict(arrowstyle="->", lw=1.5, color="black"),
    )
    if label:
        ax.text(
            (x1 + x2) / 2,
            (y1 + y2) / 2 + label_offset,
            label,
            ha="center",
            va="bottom",
            fontsize=8,
        )


def title(ax, text, subtitle="", y=9.5):
    ax.text(10, y, text, ha="center", fontsize=14, weight="bold")
    if subtitle:
        ax.text(10, y - 0.55, subtitle, ha="center", fontsize=10)


def save_figure(fig, path: Path, dpi=300):
    path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(path, dpi=dpi, bbox_inches="tight")
    plt.close(fig)
