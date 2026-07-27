from pathlib import Path

import matplotlib.pyplot as plt
import matplotlib.patches as patches

OUTPUT = Path(__file__).with_name("hybrid_system_matplotlib.png")

fig, ax = plt.subplots(figsize=(14, 10))
ax.set_xlim(0, 22)
ax.set_ylim(0, 14)
ax.axis('off')

# ----------------------------------------------
# Функции для рисования
# ----------------------------------------------
def draw_rect(x, y, w, h, text='', fs=9, color='black', face='white'):
    rect = patches.Rectangle((x, y), w, h, edgecolor=color, facecolor=face, lw=1.5)
    ax.add_patch(rect)
    if text:
        ax.text(x + w/2, y + h/2, text, ha='center', va='center', fontsize=fs)

def draw_arrow(x1, y1, x2, y2, label='', label_pos='mid'):
    ax.annotate('', xy=(x2, y2), xytext=(x1, y1),
                arrowprops=dict(arrowstyle='->', lw=1.5, color='black'))
    if label:
        mx, my = (x1 + x2)/2, (y1 + y2)/2
        ax.text(mx, my, label, fontsize=7, ha='center', va='bottom')

# ----------------------------------------------
# Левая колонка (наземные источники)
# ----------------------------------------------
draw_rect(1, 10.5, 2.2, 1.0, 'РМК\n(курсовой маяк)', fs=8)
draw_rect(1, 8.8, 2.2, 1.0, 'РМГ\n(глиссадный маяк)', fs=8)
draw_rect(1, 7.0, 2.2, 1.0, 'GNSS антенна', fs=8)
draw_rect(1, 5.2, 2.2, 1.0, 'GNSS приёмник', fs=8)
draw_rect(17, 10.5, 2.5, 1.0, 'Сигналы спутников GNSS', fs=8)

# ----------------------------------------------
# Центральная колонка (БСК, БКУ)
# ----------------------------------------------
draw_rect(6, 8.8, 2.5, 1.5, 'БСК\n(блок сопряжения\nи коммутации)', fs=8)
draw_rect(6, 5.8, 2.5, 1.5, 'БКУ\n(блок контроля\nи управления)', fs=8)

# ----------------------------------------------
# Правая колонка (бортовое оборудование)
# ----------------------------------------------
draw_rect(12, 10.5, 2.2, 1.0, 'Антенна ILS', fs=8)
draw_rect(12, 8.8, 2.2, 1.0, 'Антенна GNSS', fs=8)
draw_rect(12, 7.0, 2.2, 1.0, 'Пр-к ILS', fs=8)
draw_rect(12, 5.2, 2.2, 1.0, 'Пр-к GNSS', fs=8)
draw_rect(12, 3.0, 2.5, 1.5, 'Устройство\nсопряжения', fs=8)
draw_rect(12, 1.0, 2.2, 1.0, 'Кабина экипажа', fs=8)

# ----------------------------------------------
# Нижняя часть (КДП)
# ----------------------------------------------
draw_rect(6, 2.5, 2.0, 1.0, 'АДУ', fs=8)
draw_rect(6, 1.0, 2.0, 1.0, 'ПИ\n(панели информации)', fs=8)
draw_rect(1, 1.0, 2.0, 1.0, 'Диспетчер', fs=8)

# ----------------------------------------------
# Стрелки и связи
# ----------------------------------------------
# От РМК/РМГ к БСК
draw_arrow(3.2, 11.0, 6.0, 9.5, label='CSB/SBO')
draw_arrow(3.2, 9.3, 6.0, 9.5, label='CSB/SBO')
# Приёмный GNSS-тракт проходит через BPF/LNA в составе БСК
draw_arrow(3.2, 7.5, 6.0, 9.0, label='GNSS RF')
draw_arrow(6.0, 9.0, 3.2, 6.2, label='GNSS RF')
# От GNSS приёмника к БКУ
draw_arrow(3.2, 5.7, 6.0, 6.5, label='данные, статус')
# От БКУ к БСК (управление)
draw_arrow(7.25, 5.8, 7.25, 8.8, label='управление')
# Наземный ILS передаёт сигнал на борт; GNSS принимается от спутников.
draw_arrow(8.5, 9.5, 12.0, 11.0, label='излучение')
draw_arrow(17.0, 11.0, 3.2, 7.5, label='L1/L2/L5')
draw_arrow(17.0, 11.0, 14.2, 9.3, label='L1/L2/L5')
# От бортовых антенн к приёмникам
draw_arrow(14.2, 11.0, 14.2, 8.0, label='')
draw_arrow(14.2, 9.3, 14.2, 6.2, label='')
# От приёмников к устройству сопряжения
draw_arrow(14.2, 7.5, 14.2, 4.5, label='')
draw_arrow(14.2, 5.7, 14.2, 4.5, label='')
# От устройства сопряжения к кабине
draw_arrow(14.2, 3.0, 14.2, 2.0, label='')
# От БКУ к АДУ и ПИ
draw_arrow(7.0, 5.8, 7.0, 3.5, label='')
draw_arrow(7.0, 2.5, 7.0, 2.0, label='')
# От диспетчера к АДУ
draw_arrow(3.2, 1.5, 6.0, 3.0, label='')
# От АДУ к ПИ
draw_arrow(8.0, 3.0, 8.0, 2.0, label='')

# ----------------------------------------------
# Общие подписи и рамки
# ----------------------------------------------
ax.text(6.7, 12.5, 'Структурная схема гибридной системы посадки',
        fontsize=14, weight='bold', ha='center')
ax.text(6.7, 11.8, '(модернизация СП-200 с интеграцией GNSS)', fontsize=10, ha='center', style='italic')

# Рамка вокруг КДП
kdpc = patches.Rectangle((0.5, 0.5), 7.5, 3.5, ec='blue', fc='none', lw=1.5, linestyle='--')
ax.add_patch(kdpc)
ax.text(0.7, 4.2, 'КДП (контрольно-диспетчерский пункт)', fontsize=8, color='blue')

# Рамка вокруг бортового оборудования
boardc = patches.Rectangle((11.5, 0.5), 3.5, 11.0, ec='green', fc='none', lw=1.5, linestyle='--')
ax.add_patch(boardc)
ax.text(11.8, 11.7, 'Бортовое оборудование', fontsize=8, color='green')

plt.tight_layout()
plt.savefig(OUTPUT, dpi=300, bbox_inches='tight')
plt.close(fig)
print(f"Схема сохранена как {OUTPUT.name}")