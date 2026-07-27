from pathlib import Path

import matplotlib.pyplot as plt
import matplotlib.patches as patches

OUTPUT = Path(__file__).with_name("bku_structure.png")

fig, ax = plt.subplots(figsize=(12, 8))
ax.set_xlim(0, 20)
ax.set_ylim(0, 12)
ax.axis('off')

# Функции для рисования
def rect(x, y, w, h, text='', fs=9, ha='center', va='center'):
    r = patches.Rectangle((x, y), w, h, ec='black', fc='white', lw=1.5)
    ax.add_patch(r)
    if text:
        ax.text(x + w/2, y + h/2, text, ha=ha, va=va, fontsize=fs)

def arrow(x1, y1, x2, y2, label='', label_pos='mid'):
    ax.annotate('', xy=(x2, y2), xytext=(x1, y1),
                arrowprops=dict(arrowstyle='->', lw=1.5, color='black'))
    if label:
        if label_pos == 'mid':
            mx, my = (x1 + x2)/2, (y1 + y2)/2
        else:
            mx, my = (x1 + x2)/2, (y1 + y2)/2
        ax.text(mx, my, label, fontsize=8, ha='center', va='bottom')

# Внешняя рамка БКУ
bku_box = patches.Rectangle((0.8, 0.8), 18, 10, ec='blue', fc='none', lw=2, linestyle='--')
ax.add_patch(bku_box)
ax.text(1.0, 10.5, 'БКУ (А6) – блок контроля и управления', fontsize=12, weight='bold', color='blue')

# === Входы слева ===
rect(1, 8.5, 1.8, 1.0, 'от GNSS\nприёмника (А4)', fs=8)
rect(1, 6.5, 1.8, 1.0, 'от БСК (А5)\n(опционально)', fs=8)
rect(1, 4.5, 1.8, 1.0, 'от АДУ (А7)\n(команды КДП)', fs=8)

# === Внутренние блоки БКУ ===
# Приём данных от GNSS
rect(4, 8.2, 2.0, 1.2, 'Приём данных\nот GNSS', fs=8)
# Блок сравнения с эталоном ВПП
rect(4, 6.0, 2.2, 1.4, 'Сравнение с\nэталоном ВПП', fs=8)
# Логический контроллер (микроконтроллер)
rect(8, 7.0, 2.2, 1.6, 'Логический\nконтроллер', fs=8)
# Интерфейс с АДУ/ПИ
rect(12, 7.0, 2.0, 1.4, 'Интерфейс с\nАДУ/ПИ', fs=8)

# === Выходы справа ===
rect(16, 7.0, 1.8, 1.0, 'на БСК (А5)\n(управление)', fs=8)
rect(16, 4.0, 1.8, 1.0, 'на АДУ/ПИ\n(статус, тревоги)', fs=8)

# === Соединения внутри БКУ ===
# GNSS данные -> блок сравнения
arrow(6.0, 8.8, 6.2, 6.8, label='цифровые данные', label_pos='mid')
# Блок сравнения -> логический контроллер
arrow(6.2, 6.7, 8.0, 7.5, label='отклонение/порог', label_pos='mid')
# Логический контроллер -> интерфейс с АДУ/ПИ
arrow(10.2, 7.8, 12.0, 7.8, label='статус системы', label_pos='mid')
# Логический контроллер -> выход на БСК
arrow(10.2, 7.0, 16.0, 7.5, label='разрешение/блокировка\nтракта ILS', label_pos='mid')
# Интерфейс -> выход на АДУ/ПИ
arrow(14.0, 7.5, 16.0, 4.5, label='данные для\nдисплея', label_pos='mid')

# === Входные линии ===
# от GNSS приёмника
arrow(2.8, 9.0, 4.0, 8.8, label='координаты, время, статус', label_pos='mid')
# от АДУ (команды КДП)
arrow(2.8, 5.0, 4.0, 6.3, label='принудительный\nвыбор режима', label_pos='mid')
# от БСК (опционально) – не обязательно, но покажем
arrow(2.8, 7.0, 4.0, 7.0, label='информация о\nкоммутации', label_pos='mid')

# === Дополнительные пояснения ===
ax.text(9, 3.5, 'Если расхождение > 5 м → тревога оператору и фиксация статуса', fontsize=8, ha='center', style='italic')
ax.text(9, 2.8, 'GNSS используется для контроля; БСК не излучает GNSS-сигнал', fontsize=8, ha='center', style='italic')

plt.tight_layout()
plt.savefig(OUTPUT, dpi=300, bbox_inches="tight")
plt.close(fig)
print(f"Схема БКУ сохранена как {OUTPUT.name}")
