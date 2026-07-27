from pathlib import Path

import matplotlib.pyplot as plt
import matplotlib.patches as patches

OUTPUT = Path(__file__).with_name("bsk_structure.png")

fig, ax = plt.subplots(figsize=(12, 10))
ax.set_xlim(0, 20)
ax.set_ylim(0, 14)
ax.axis('off')

# Функция для рисования прямоугольника с текстом
def rect(x, y, w, h, text='', fs=9, ha='center', va='center'):
    r = patches.Rectangle((x, y), w, h, ec='black', fc='white', lw=1.5)
    ax.add_patch(r)
    if text:
        ax.text(x + w/2, y + h/2, text, ha=ha, va=va, fontsize=fs)

# Функция для стрелки (линия со стрелкой)
def arrow(x1, y1, x2, y2, label='', label_pos='mid'):
    ax.annotate('', xy=(x2, y2), xytext=(x1, y1),
                arrowprops=dict(arrowstyle='->', lw=1.5, color='black'))
    if label:
        if label_pos == 'mid':
            mx, my = (x1 + x2)/2, (y1 + y2)/2
        elif label_pos == 'top':
            mx, my = x2 + 0.2, y2 + 0.2
        else:
            mx, my = (x1 + x2)/2, (y1 + y2)/2
        ax.text(mx, my, label, fontsize=8, ha='center', va='bottom')

# === Рисуем внешнюю рамку БСК ===
bsc_box = patches.Rectangle((0.8, 0.8), 18, 12, ec='blue', fc='none', lw=2, linestyle='--')
ax.add_patch(bsc_box)
ax.text(1.0, 12.5, 'БСК (А5) – блок сопряжения и коммутации', fontsize=12, weight='bold', color='blue')

# === Входные сигналы (слева) ===
rect(1, 10.5, 1.8, 0.8, 'от РМК\n(CSB/SBO)', fs=8)
rect(1, 9.0, 1.8, 0.8, 'от РМГ\n(CSB/SBO)', fs=8)
rect(1, 3.5, 1.8, 0.8, 'от GNSS\nантенны (А3)', fs=8)
rect(1, 6.0, 1.8, 0.8, 'от БКУ (А6)\n(управление)', fs=8)

# === Внутренние блоки БСК ===
# Входное устройство (развязка) и делитель отвода
rect(3.5, 8.5, 2.0, 1.5, 'Входное\nустройство\n(развязка)', fs=7)
rect(3.6, 7.0, 1.8, 0.9, 'PD2\nADP-2-1+\n(отвод)', fs=7)
# Усилитель мощности (только для ILS)
rect(7.5, 9.0, 2.2, 1.5, 'DA2\nУМ-2-40\n(ILS УМ)', fs=7)
# Коммутатор (PIN-диоды)
rect(7.5, 6.5, 2.0, 1.5, 'Коммутатор\n(PIN-диоды)', fs=7)
# Фильтр ILS
rect(11.5, 9.0, 1.8, 1.2, 'Фильтр\nILS', fs=8)
# Приёмный тракт GNSS
rect(4.0, 3.3, 2.0, 1.2, 'GNSS BPF\n+ BGM781N11\n(LNA)', fs=7)
# Выход на антенну ILS
rect(14.5, 9.0, 1.8, 1.0, 'Выход на\nантенну ILS (А9)', fs=7)
# Выход на наземный GNSS-приёмник
rect(7.5, 3.3, 2.0, 1.2, 'Выход на GNSS\nприёмник (А4)', fs=7)

# === Линии связи (входы) ===
# РМК -> входное устройство
arrow(2.8, 10.9, 3.5, 9.5, label='CSB/SBO', label_pos='mid')
# РМГ -> входное устройство
arrow(2.8, 9.4, 3.5, 9.2, label='CSB/SBO', label_pos='mid')
# GNSS-антенна -> приёмный ВЧ-тракт -> наземный GNSS-приёмник
arrow(2.8, 3.9, 4.0, 3.9, label='L1 1575,42 МГц', label_pos='mid')
arrow(6.0, 3.9, 7.5, 3.9, label='GNSS RF', label_pos='mid')
# Управление от БКУ -> коммутатор
arrow(2.8, 6.4, 7.5, 7.25, label='управление ILS', label_pos='mid')

# === Внутренние соединения ===
# Входное устройство -> коммутатор
arrow(5.5, 9.0, 7.5, 7.25, label='')
# Входное устройство -> усилитель (на самом деле сигнал идёт через коммутатор, но по ASCII: от развязки к усилителю? В вашей ASCII: входное устройство -> усилитель, но также коммутатор. Уточню по ASCII:
# В ASCII: от развязки идёт к усилителю, а также к коммутатору. Покажем оба пути:
arrow(5.5, 9.5, 7.5, 9.75, label='')  # к усилителю
arrow(5.5, 8.5, 7.5, 7.25, label='')  # к коммутатору
# Усилитель -> фильтр ILS
arrow(9.5, 9.75, 11.5, 9.6, label='')
# Фильтр ILS -> выход ILS
arrow(13.3, 9.6, 14.5, 9.5, label='')

# === Дополнительные подписи ===
ax.text(
    9.5,
    2.2,
    'GNSS-тракт является только приёмным: антенна → BPF/LNA → приёмник.',
    fontsize=7,
    ha='center',
    style='italic',
)

plt.tight_layout()
plt.savefig(OUTPUT, dpi=300, bbox_inches="tight")
plt.close(fig)
print(f"Схема БСК сохранена как {OUTPUT.name}")
