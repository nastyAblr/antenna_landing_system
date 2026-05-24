import numpy as np
import matplotlib.pyplot as plt

# ------------------------------
# 1. Функции для расчёта ДН
# ------------------------------
def pattern_clean(theta_deg, beam_width, center_angle=0.0):
    """Исходная диаграмма направленности без влияния GNSS-антенны."""
    # center_angle задаёт направление максимума диаграммы:
    # для курсового маяка это 0°, для глиссадного - около 3°.
    shifted_theta = theta_deg - center_angle

    # Внутри рабочей ширины луча используем cos^2, вне луча уровень равен нулю.
    mask = np.abs(shifted_theta) <= beam_width
    E = np.zeros_like(theta_deg, dtype=float)
    E[mask] = np.cos(np.pi/2 * shifted_theta[mask] / beam_width)**2
    return E

def pattern_modified(theta_deg, clean_E, shift_angle, notch_angle, notch_depth,
                     notch_width, side_angle, side_level):
    """Диаграмма направленности с учётом влияния GNSS-антенны."""
    # Сдвигаем исходную ДН, чтобы показать уход равносигнальной зоны от номинала.
    modified = np.interp(theta_deg - shift_angle, theta_deg, clean_E, left=0.0, right=0.0)

    # Плавный провал описывает затенение от GNSS-антенны в ограниченном угловом секторе.
    notch = 1 - (1 - notch_depth) * np.exp(-((theta_deg - notch_angle) / notch_width)**2)
    modified *= notch

    # Боковой лепесток моделирует паразитное излучение или переотражение.
    side = side_level * np.exp(-((theta_deg - side_angle)/1.5)**2)
    modified += side

    # Лёгкая асимметрия показывает, что конструкция может влиять на стороны ДН по-разному.
    modified[theta_deg > 2] *= 1.05

    # Нормировка сохраняет максимум на уровне 1 для удобного сравнения графиков.
    max_value = np.max(modified)
    if max_value > 0:
        modified /= max_value
    return modified

# ------------------------------
# 2. Расчёт линейного смещения по углу
# ------------------------------
def linear_offset(angle_deg, distance_km):
    """Возвращает линейное смещение в километрах на заданной дальности"""
    # Используем простую геометрию: смещение = дальность * tan(угол).
    # Угол переводится в радианы, потому что np.tan работает с радианами.
    angle_rad = np.deg2rad(angle_deg)
    return distance_km * np.tan(angle_rad)

# ------------------------------
# 3. Параметры
# ------------------------------
theta_course = np.linspace(-12, 12, 500)
theta_glide = np.linspace(-3, 8, 500)

course_params = {
    # Параметры курсового маяка: максимум вдоль оси ВПП и смещение влево на 1.2°.
    "beam_width": 10.0,
    "center_angle": 0.0,
    "shift_angle": -1.2,
    "notch_angle": -1.2,
    "notch_depth": 0.65,
    "notch_width": 0.6,
    "side_angle": 4.5,
    "side_level": 0.12,
}
glide_params = {
    # Параметры глиссадного маяка: максимум около 3° и дополнительное смещение на 0.3°.
    "beam_width": 3.0,
    "center_angle": 3.0,
    "shift_angle": 0.3,
    "notch_angle": 3.3,
    "notch_depth": 0.70,
    "notch_width": 0.45,
    "side_angle": 4.5,
    "side_level": 0.10,
}

clean_course = pattern_clean(theta_course, course_params["beam_width"], course_params["center_angle"])
clean_glide = pattern_clean(theta_glide, glide_params["beam_width"], glide_params["center_angle"])

# Формируем изменённые ДН по тем же параметрам, которые ниже используются для расчёта смещения.
mod_course = pattern_modified(theta_course, clean_course,
                              shift_angle=course_params["shift_angle"],
                              notch_angle=course_params["notch_angle"],
                              notch_depth=course_params["notch_depth"],
                              notch_width=course_params["notch_width"],
                              side_angle=course_params["side_angle"],
                              side_level=course_params["side_level"])
mod_glide = pattern_modified(theta_glide, clean_glide,
                             shift_angle=glide_params["shift_angle"],
                             notch_angle=glide_params["notch_angle"],
                             notch_depth=glide_params["notch_depth"],
                             notch_width=glide_params["notch_width"],
                             side_angle=glide_params["side_angle"],
                             side_level=glide_params["side_level"])

# Дальности для расчёта смещений (км)
distances = np.array([5, 10, 20, 30, 40, 50])  # от порога ВПП

# Смещение равносигнальной зоны берём из параметров модели, чтобы графики и расчёт совпадали
course_offset_deg = course_params["shift_angle"]
glide_offset_deg = glide_params["shift_angle"]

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
ax1.text(-9.5, -20, 'Смещение нуля ≈ -1.2°', fontsize=9, color='red')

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
ax2.text(-1.5, -20, 'Смещение нуля ≈ +0.3°', fontsize=9, color='red')

# 4.3 Линейное смещение (курс) в километрах
ax3 = plt.subplot(2, 2, 3)
# Отрицательное значение означает смещение в сторону отрицательных углов азимута.
linear_course = linear_offset(course_offset_deg, distances)
ax3.plot(distances, linear_course, 'ro-', lw=2, markersize=8)
ax3.set_xlabel('Дальность от порога ВПП (км)')
ax3.set_ylabel('Линейное смещение от оси ВПП (км)')
ax3.set_title('Смещение равносигнальной зоны (курс)')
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
ax4.set_title('Смещение равносигнальной зоны (глиссада)')
ax4.grid(ls='--', alpha=0.6)
for d, off in zip(distances, linear_glide):
    ax4.text(d, off+0.01, f'{off:.3f} км', ha='center', fontsize=8)
ax4.axhline(0, color='k', ls='-', lw=0.5)

plt.suptitle('Влияние GNSS-антенны на диаграммы направленности\nи линейные смещения на различных дальностях', fontsize=14)
plt.tight_layout(rect=[0, 0, 1, 0.96])
plt.savefig('antenna_patterns_linear.png', dpi=300)
plt.show()

print("Графики сохранены как antenna_patterns_linear.png")