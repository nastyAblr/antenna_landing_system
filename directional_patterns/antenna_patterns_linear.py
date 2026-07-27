from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

try:
    from .model import COURSE_PARAMS, GLIDE_PARAMS, build_pattern, linear_offset
except ImportError:
    from model import COURSE_PARAMS, GLIDE_PARAMS, build_pattern, linear_offset

OUTPUT = Path(__file__).with_name("antenna_patterns_linear.png")

# ------------------------------
# 3. Параметры
# ------------------------------
theta_course = np.linspace(-12, 12, 500)
theta_glide = np.linspace(-3, 8, 500)

clean_course, mod_course = build_pattern(theta_course, COURSE_PARAMS)
clean_glide, mod_glide = build_pattern(theta_glide, GLIDE_PARAMS)

# Дальности для расчёта смещений (км)
distances = np.array([5, 10, 20, 30, 40, 50])  # от порога ВПП

# Сценарный сдвиг ДН берём из общей модели, чтобы графики и расчёт совпадали.
course_offset_deg = COURSE_PARAMS["shift_angle"]
glide_offset_deg = GLIDE_PARAMS["shift_angle"]

# ------------------------------
# 4. Построение графиков
# ------------------------------
fig = plt.figure(figsize=(14, 10))

# 4.1 ДН курсового маяка (углы)
ax1 = plt.subplot(2, 2, 1)
ax1.plot(theta_course, 20*np.log10(clean_course + 1e-6), 'b-', lw=2, label='Исходная ДН')
ax1.plot(theta_course, 20*np.log10(mod_course + 1e-6), 'r--', lw=2, label='ДН с GNSS антенной')
ax1.axhline(-3, color='gray', ls=':', label='Уровень -3 дБ')
ax1.set_xlim(-10, 10)
ax1.set_ylim(-25, 2)
ax1.set_xlabel('Угол азимута (градусы)')
ax1.set_ylabel('Относительный уровень (дБ)')
ax1.set_title('Курсовой маяк (РМК)')
ax1.grid(ls='--', alpha=0.6)
ax1.legend(loc='lower right')
ax1.text(-9.5, -20, 'Заданный сдвиг ДН ≈ -1.2°', fontsize=9, color='red')

# 4.2 ДН глиссадного маяка (углы)
ax2 = plt.subplot(2, 2, 2)
ax2.plot(theta_glide, 20*np.log10(clean_glide + 1e-6), 'b-', lw=2, label='Исходная ДН')
ax2.plot(theta_glide, 20*np.log10(mod_glide + 1e-6), 'r--', lw=2, label='ДН с GNSS антенной')
ax2.axhline(-3, color='gray', ls=':', label='Уровень -3 дБ')
ax2.set_xlim(-2, 6)
ax2.set_ylim(-25, 2)
ax2.set_xlabel('Угол места (градусы)')
ax2.set_ylabel('Относительный уровень (дБ)')
ax2.set_title('Глиссадный маяк (РМГ)')
ax2.grid(ls='--', alpha=0.6)
ax2.legend(loc='lower left')
ax2.text(-1.5, -20, 'Заданный сдвиг ДН ≈ +0.3°', fontsize=9, color='red')

# 4.3 Линейное смещение (курс) в километрах
ax3 = plt.subplot(2, 2, 3)
# Отрицательное значение означает смещение в сторону отрицательных углов азимута.
linear_course = linear_offset(course_offset_deg, distances)
ax3.plot(distances, linear_course, 'ro-', lw=2, markersize=8)
ax3.set_xlabel('Дальность от порога ВПП (км)')
ax3.set_ylabel('Линейное смещение от оси ВПП (км)')
ax3.set_title('Геометрический эквивалент сдвига ДН (курс)')
ax3.grid(ls='--', alpha=0.6)
for d, off in zip(distances, linear_course):
    ax3.text(d, off+0.02, f'{off:.3f} км', ha='center', fontsize=8)
ax3.axhline(0, color='k', ls='-', lw=0.5)

# 4.4 Линейное смещение (глиссада) в километрах
ax4 = plt.subplot(2, 2, 4)
# Для глиссады тот же угловой сдвиг переводится в вертикальное отклонение по высоте.
linear_glide = linear_offset(glide_offset_deg, distances)
ax4.plot(distances, linear_glide, 'bs-', lw=2, markersize=8)
ax4.set_xlabel('Дальность от порога ВПП (км)')
ax4.set_ylabel('Вертикальное смещение (км)')
ax4.set_title('Геометрический эквивалент сдвига ДН (глиссада)')
ax4.grid(ls='--', alpha=0.6)
for d, off in zip(distances, linear_glide):
    ax4.text(d, off+0.01, f'{off:.3f} км', ha='center', fontsize=8)
ax4.axhline(0, color='k', ls='-', lw=0.5)

plt.suptitle(
    'Учебная модель влияния GNSS-антенны на ДН\n'
    'и геометрический эквивалент заданного углового сдвига',
    fontsize=14,
)
plt.tight_layout(rect=[0, 0, 1, 0.96])
plt.savefig(OUTPUT, dpi=300)
plt.close(fig)

print(f"Графики сохранены как {OUTPUT.name}")