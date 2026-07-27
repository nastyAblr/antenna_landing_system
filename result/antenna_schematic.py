# -*- coding: utf-8 -*-
from pathlib import Path

import matplotlib.pyplot as plt
import matplotlib.patches as patches

fig, ax = plt.subplots(figsize=(16, 9))
ax.set_xlim(0, 26)
ax.set_ylim(0, 13)
ax.axis('off')

# --- функции рисования ---
def rect(x, y, w, h, text='', fs=9):
    ax.add_patch(patches.Rectangle((x, y), w, h, ec='black', fc='white', lw=1.5))
    if text:
        ax.text(x+w/2, y+h/2, text, ha='center', va='center', fontsize=fs)

def line(x1, y1, x2, y2):
    ax.plot([x1, x2], [y1, y2], 'k', lw=1.5)

def label(x, y, text, fs=8, color='black', ha='center'):
    ax.text(x, y, text, fontsize=fs, color=color, ha=ha, va='center')

def capacitor(x, y, label=''):
    w, h = 0.8, 0.6
    ax.plot([x, x+w], [y, y], 'k', lw=1.5)
    ax.plot([x, x+w], [y+h, y+h], 'k', lw=1.5)
    ax.plot([x+w/2, x+w/2], [y, y+h], 'k', lw=1.5)
    if label:
        ax.text(x+w/2, y-0.2, label, ha='center', fontsize=8)

def series_capacitor(x, y, label_text=''):
    line(x, y, x+0.25, y)
    ax.plot([x+0.25, x+0.25], [y-0.25, y+0.25], 'k', lw=1.5)
    ax.plot([x+0.45, x+0.45], [y-0.25, y+0.25], 'k', lw=1.5)
    line(x+0.45, y, x+0.75, y)
    if label_text:
        label(x+0.38, y+0.45, label_text, fs=7)

def shunt_capacitor(x, y, label_text=''):
    line(x, y, x, y-0.35)
    ax.plot([x-0.25, x+0.25], [y-0.35, y-0.35], 'k', lw=1.5)
    ax.plot([x-0.25, x+0.25], [y-0.55, y-0.55], 'k', lw=1.5)
    line(x, y-0.55, x, y-0.9)
    ground(x, y-0.9)
    if label_text:
        label(x+0.55, y-0.45, label_text, fs=7, ha='left')

def inductor(x, y, label_text=''):
    line(x, y, x+0.2, y)
    for i in range(4):
        arc = patches.Arc((x+0.3+i*0.18, y), 0.18, 0.35, theta1=0, theta2=180, lw=1.5)
        ax.add_patch(arc)
    line(x+0.95, y, x+1.15, y)
    if label_text:
        label(x+0.58, y+0.45, label_text, fs=7)

def resistor(x, y, label_text=''):
    rect(x, y-0.18, 0.75, 0.36, '', fs=7)
    if label_text:
        label(x+0.38, y+0.45, label_text, fs=7)

def ground(x, y):
    ax.plot([x-0.3, x+0.3], [y, y], 'k', lw=1.5)
    ax.plot([x-0.2, x+0.2], [y-0.15, y-0.15], 'k', lw=1.5)
    ax.plot([x-0.1, x+0.1], [y-0.3, y-0.3], 'k', lw=1.5)

def pin_switch(x, y, label=''):
    w, h = 1.5, 1.1
    rect(x, y, w, h, '')
    for i in range(2):
        xx = x + 0.3 + i*0.6
        for yy in [y+0.2, y+0.6]:
            ax.plot([xx, xx+0.2], [yy+0.2, yy+0.2], 'k', lw=1)
            ax.plot([xx+0.2, xx+0.2], [yy, yy+0.4], 'k', lw=1)
            ax.plot([xx, xx+0.2], [yy+0.2, yy+0.4], 'k', lw=1)
    if label:
        ax.text(x+w/2, y+h+0.1, label, ha='center', fontsize=8)

def amplifier(x, y, label=''):
    w, h = 1.2, 0.9
    ax.plot([x, x+w/2], [y, y+h/2], 'k', lw=1.5)
    ax.plot([x, x+w/2], [y+h, y+h/2], 'k', lw=1.5)
    ax.plot([x+w/2, x+w], [y+h/2, y+h/2], 'k', lw=1.5)
    if label:
        ax.text(x+w/2, y-0.2, label, ha='center', fontsize=8)

# ------------------------------------------------------------
# Рисуем схему
# ------------------------------------------------------------
# Верхний тракт (ILS)
rect(1.5, 8.0, 1.2, 0.8, 'X1')
ax.text(2.1, 8.4, 'CSB/SBO', fontsize=8, ha='center')
line(2.7, 8.4, 3.2, 8.4)

rect(3.5, 7.7, 1.5, 1.2, 'ZQ3\nSAW\n108M', fs=7)
rect(3.5, 5.9, 1.5, 1.2, 'ZQ4\nSAW\n112M', fs=7)
line(4.7, 8.3, 5.2, 7.7)
line(4.7, 6.5, 5.2, 6.9)

capacitor(5.5, 6.6, 'C1')
ground(5.9, 6.2)

pin_switch(7.0, 6.2, 'VD1-VD4')
ax.annotate('', xy=(7.75, 6.2), xytext=(7.75, 4.7), arrowprops=dict(arrowstyle='->', lw=1.5))
ax.text(8.0, 5.4, '+27В\nуправл.', fontsize=8, ha='left')

amplifier(9.2, 6.6, 'DA2\nУМ-2-40')
line(8.5, 7.1, 9.2, 7.1)

rect(10.7, 6.8, 1.2, 1.0, 'ILS\nфильтр')
line(10.4, 7.3, 10.7, 7.3)

rect(12.2, 7.0, 1.0, 0.8, 'X3')
line(11.9, 7.4, 12.2, 7.4)
ax.text(12.8, 7.4, 'к ант. ILS', fontsize=8, ha='left')

# Нижний тракт (GNSS L1, предварительные ВЧ-номиналы для учебной схемы)
rect(1.5, 1.8, 1.2, 0.8, 'X2')
label(2.1, 2.2, 'GNSS\nант. 50 Ом', fs=8)
line(2.7, 2.2, 2.95, 2.2)
rect(2.95, 1.55, 1.35, 1.3, 'PD1\nZAPD-2-S+\n(опц.)', fs=6)
line(4.3, 2.2, 4.5, 2.2)

series_capacitor(4.5, 2.2, 'C2\n10 пФ')
line(5.25, 2.2, 5.65, 2.2)
shunt_capacitor(5.65, 2.2, 'C3\n3.0 пФ')
inductor(6.05, 2.2, 'L1\n3.3 нГн')
line(7.2, 2.2, 7.5, 2.2)

rect(7.5, 1.65, 2.0, 1.1, 'ZQ1\nB39162B4300F210\n1575.42 МГц', fs=7)
line(9.5, 2.2, 9.85, 2.2)
series_capacitor(9.85, 2.2, 'C4\n10 пФ')
line(10.6, 2.2, 11.0, 2.2)

rect(11.0, 1.55, 1.9, 1.3, 'DA1\nBGM781N11\nLNA', fs=8)
line(12.9, 2.2, 13.25, 2.2)
series_capacitor(13.25, 2.2, 'C5\n10 пФ')
line(14.0, 2.2, 14.35, 2.2)

rect(14.35, 1.65, 1.9, 1.1, 'ZQ2\nAFS1575.42S4\n(опц.)', fs=7)
line(16.25, 2.2, 16.6, 2.2)
series_capacitor(16.6, 2.2, 'C6\n10 пФ')
line(17.35, 2.2, 17.75, 2.2)

rect(17.75, 1.9, 1.0, 0.8, 'X4')
line(18.75, 2.3, 19.05, 2.3)
label(19.25, 2.3, 'к GNSS\nприёмнику 50 Ом', fs=8, ha='left')

# Питание малошумящего усилителя через ВЧ-дроссель и развязку.
line(11.95, 2.85, 11.95, 4.1)
inductor(11.95, 4.1, 'L2\n47 нГн')
line(13.1, 4.1, 15.2, 4.1)
label(15.5, 4.1, '+3.3 В', fs=8, ha='left')
shunt_capacitor(13.35, 4.1, 'C7\n100 пФ')
shunt_capacitor(14.15, 4.1, 'C8\n1 нФ')
shunt_capacitor(14.95, 4.1, 'C9\n100 нФ')

label(10.0, 0.95, 'Номиналы GNSS-тракта являются предварительными и требуют ВЧ-моделирования платы.', fs=8, color='darkred')

# Рамка блока БСК
frame = patches.Rectangle((0.8, 0.6), 19.2, 8.5, ec='blue', fc='none', linestyle='--', lw=1.5)
ax.add_patch(frame)
ax.text(1.0, 9.1, 'БСК (блок сопряжения и коммутации)', fontsize=11, weight='bold', color='blue')

# Заголовок
ax.text(9, 12.0, 'Принципиальная схема антенного устройства', ha='center', fontsize=14, weight='bold')
ax.text(9, 11.35, 'Модернизация СП-200: добавление GNSS-тракта L1 1575.42 МГц', ha='center', fontsize=10)

plt.tight_layout()
output_path = Path(__file__).with_name('antenna_schematic.png')
plt.savefig(output_path, dpi=300, bbox_inches='tight')
print(f"Готово! Файл {output_path.name} создан.")
plt.close(fig)