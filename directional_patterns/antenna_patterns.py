import numpy as np
import matplotlib.pyplot as plt

# Функция строит исходную диаграмму направленности без влияния GNSS-антенны.
# Модель cos^2 используется как простая нормированная аппроксимация главного лепестка.
# center_angle задаёт направление максимума: 0° для курса и около 3° для глиссады.
def pattern_clean(theta_deg, beam_width=10.0, center_angle=0.0):
    # Сдвигаем угловую шкалу так, чтобы максимум диаграммы находился в center_angle.
    shifted_theta = theta_deg - center_angle

    # Вне заданной ширины луча считаем уровень излучения нулевым.
    mask = np.abs(shifted_theta) <= beam_width
    E = np.zeros_like(theta_deg, dtype=float)
    E[mask] = np.cos(np.pi/2 * shifted_theta[mask] / beam_width)**2
    return E

# Функция имитирует влияние GNSS-антенны на исходную ДН:
# смещает основной лепесток, добавляет плавный провал и боковой лепесток.
def pattern_modified(theta_deg, clean_E, shift_angle=0.0, notch_angle=-1.5, notch_depth=0.7,
                     notch_width=0.6, side_angle=5.0, side_level=0.15):
    # shift_angle - угловое смещение основной равносигнальной зоны.
    # notch_angle/notch_width/notch_depth - положение, ширина и глубина "тени" от GNSS-антенны.
    # side_angle/side_level - положение и относительный уровень бокового лепестка.

    # Интерполяция позволяет сдвинуть готовую ДН на дробное число градусов.
    modified = np.interp(theta_deg - shift_angle, theta_deg, clean_E, left=0.0, right=0.0)

    # Плавный гауссов провал лучше отражает затенение, чем изменение одной точки массива.
    notch = 1 - (1 - notch_depth) * np.exp(-((theta_deg - notch_angle) / notch_width)**2)
    modified *= notch

    # Боковой лепесток моделирует переотражения и паразитное излучение.
    side = side_level * np.exp(-((theta_deg - side_angle)/1.5)**2)
    modified += side

    # Небольшая асимметрия показывает, что влияние конструкции может быть несимметричным.
    modified[theta_deg > 2] *= 1.05

    # Нормируем результат, чтобы сравнение исходной и изменённой ДН было на одной шкале.
    max_value = np.max(modified)
    if max_value > 0:
        modified = modified / max_value
    return modified

# Параметры графиков
theta_course = np.linspace(-12, 12, 500)   # углы для курсового маяка (градусы)
theta_glide = np.linspace(-3, 8, 500)      # углы для глиссадного маяка (градусы)

# Исходные ДН
clean_course = pattern_clean(theta_course, beam_width=10.0)
clean_glide = pattern_clean(theta_glide, beam_width=3.0, center_angle=3.0)

# Изменённые ДН с учётом GNSS-антенны
modified_course = pattern_modified(theta_course, clean_course, shift_angle=-1.2,
                                   notch_angle=-1.2, notch_depth=0.65, side_angle=4.5, side_level=0.12)
modified_glide = pattern_modified(theta_glide, clean_glide, shift_angle=0.3,
                                  notch_angle=3.3, notch_depth=0.7, side_angle=4.5, side_level=0.1)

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
plt.text(-9, -20, 'Равносигнальная зона (0°)', fontsize=9, color='gray')
plt.text(-9, -22, 'Небольшое смещение зоны ≈ -1.2°', fontsize=9, color='red')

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
plt.text(-1.5, -20, 'Равносигнальная зона (2.5°-3°)', fontsize=9, color='gray')
plt.text(-1.5, -22, 'Смещение зоны ≈ +0.3°', fontsize=9, color='red')

plt.suptitle('Моделирование влияния GNSS-антенны на диаграммы направленности', fontsize=14)
plt.tight_layout()
plt.savefig('antenna_patterns.png', dpi=300)
plt.show()

print("Графики сохранены как antenna_patterns.png")