# -*- coding: utf-8 -*-
import matplotlib.pyplot as plt
import matplotlib.patches as patches

fig, ax = plt.subplots(figsize=(13, 9))
ax.set_xlim(0, 22)
ax.set_ylim(0, 13)
ax.axis('off')

# --- функции рисования ---
def rect(x, y, w, h, text='', fs=9):
    ax.add_patch(patches.Rectangle((x, y), w, h, ec='black', fc='white', lw=1.5))
    if text:
        ax.text(x+w/2, y+h/2, text, ha='center', va='center', fontsize=fs)

def line(x1, y1, x2, y2):
    ax.plot([x1, x2], [y1, y2], 'k', lw=1.5)

def capacitor(x, y, label=''):
    w, h = 0.8, 0.6
    ax.plot([x, x+w], [y, y], 'k', lw=1.5)
    ax.plot([x, x+w], [y+h, y+h], 'k', lw=1.5)
    ax.plot([x+w/2, x+w/2], [y, y+h], 'k', lw=1.5)
    if label:
        ax.text(x+w/2, y-0.2, label, ha='center', fontsize=8)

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

rect(3.5, 7.7, 1.2, 1.2, 'SAW\n108M')
rect(3.5, 5.9, 1.2, 1.2, 'SAW\n112M')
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

# Нижний тракт (GNSS)
rect(1.5, 1.8, 1.2, 0.8, 'X2')
ax.text(2.1, 2.2, 'GNSS ант.', fontsize=8, ha='center')
line(2.7, 2.2, 3.2, 2.2)

rect(3.5, 1.5, 1.6, 1.2, 'BGM781N11\nDA1 (LNA)')
line(5.1, 2.1, 5.6, 2.1)

rect(6.0, 1.7, 1.2, 1.0, 'GNSS\nфильтр')
line(7.2, 2.2, 7.7, 2.2)

rect(8.0, 1.9, 1.0, 0.8, 'X4')
line(7.7, 2.3, 8.0, 2.3)
ax.text(8.6, 2.3, 'к ант. GNSS', fontsize=8, ha='left')

# Рамка блока БСК
frame = patches.Rectangle((0.8, 0.6), 12.8, 8.5, ec='blue', fc='none', linestyle='--', lw=1.5)
ax.add_patch(frame)
ax.text(1.0, 9.1, 'БСК (блок сопряжения и коммутации)', fontsize=11, weight='bold', color='blue')

# Заголовок
ax.text(7, 12.0, 'Принципиальная схема антенного устройства', ha='center', fontsize=14, weight='bold')

plt.tight_layout()
plt.savefig('antenna_schematic.png', dpi=300, bbox_inches='tight')
print("Готово! Файл antenna_schematic.png создан.")
plt.show()