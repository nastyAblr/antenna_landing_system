from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

try:
    from .model import COURSE_PARAMS, GLIDE_PARAMS, build_pattern
except ImportError:
    from model import COURSE_PARAMS, GLIDE_PARAMS, build_pattern

OUTPUT = Path(__file__).with_name("antenna_patterns.png")

# Параметры графиков
theta_course = np.linspace(-12, 12, 500)   # углы для курсового маяка (градусы)
theta_glide = np.linspace(-3, 8, 500)      # углы для глиссадного маяка (градусы)

# Исходные ДН
clean_course, modified_course = build_pattern(theta_course, COURSE_PARAMS)
clean_glide, modified_glide = build_pattern(theta_glide, GLIDE_PARAMS)

# Построение графиков
plt.figure(figsize=(12, 5))

# График 1: Курсовой маяк (горизонтальная ДН)
plt.subplot(1, 2, 1)
plt.plot(theta_course, 20*np.log10(clean_course + 1e-6), 'b-', linewidth=2, label='Исходная ДН')
plt.plot(theta_course, 20*np.log10(modified_course + 1e-6), 'r--', linewidth=2, label='ДН с GNSS антенной')
plt.axhline(y=-3, color='gray', linestyle=':', label='Уровень -3 дБ')
plt.xlabel('Угол азимута (градусы)', fontsize=12)
plt.ylabel('Относительный уровень (дБ)', fontsize=12)
plt.title('Диаграмма направленности курсового маяка (РМК)', fontsize=12)
plt.grid(True, linestyle='--', alpha=0.6)
plt.xlim(-10, 10)
plt.ylim(-25, 2)
plt.legend(loc='lower right')
plt.text(-9, -20, 'Максимум учебной ДН (0°)', fontsize=9, color='gray')
plt.text(-9, -22, 'Заданный сдвиг ДН ≈ -1.2°', fontsize=9, color='red')

# График 2: Глиссадный маяк (вертикальная ДН)
plt.subplot(1, 2, 2)
plt.plot(theta_glide, 20*np.log10(clean_glide + 1e-6), 'b-', linewidth=2, label='Исходная ДН')
plt.plot(theta_glide, 20*np.log10(modified_glide + 1e-6), 'r--', linewidth=2, label='ДН с GNSS антенной')
plt.axhline(y=-3, color='gray', linestyle=':', label='Уровень -3 дБ')
plt.xlabel('Угол места (градусы)', fontsize=12)
plt.ylabel('Относительный уровень (дБ)', fontsize=12)
plt.title('Диаграмма направленности глиссадного маяка (РМГ)', fontsize=12)
plt.grid(True, linestyle='--', alpha=0.6)
plt.xlim(-2, 6)
plt.ylim(-25, 2)
plt.legend(loc='lower left')
plt.text(-1.5, -20, 'Максимум учебной ДН (около 3°)', fontsize=9, color='gray')
plt.text(-1.5, -22, 'Заданный сдвиг ДН ≈ +0.3°', fontsize=9, color='red')

plt.suptitle('Моделирование влияния GNSS-антенны на диаграммы направленности', fontsize=14)
plt.tight_layout()
plt.savefig(OUTPUT, dpi=300)
plt.close()

print(f"Графики сохранены как {OUTPUT.name}")