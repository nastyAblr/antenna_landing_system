"""Единая учебная модель ДН ILS, искажённой соседней GNSS-антенной.

Положение GNSS-антенны задаётся косвенно параметрами сдвига и провала.
Направление приёма самой GNSS-антенны и спутниковая геометрия не моделируются.
"""

import numpy as np

COURSE_PARAMS = {
    "beam_width": 10.0,
    "center_angle": 0.0,
    "shift_angle": -1.2,
    "notch_angle": -1.2,
    "notch_depth": 0.65,
    "notch_width": 0.60,
    "side_angle": 4.5,
    "side_level": 0.12,
}

GLIDE_PARAMS = {
    "beam_width": 3.0,
    "center_angle": 3.0,
    "shift_angle": 0.3,
    "notch_angle": 3.3,
    "notch_depth": 0.70,
    "notch_width": 0.45,
    "side_angle": 4.5,
    "side_level": 0.10,
}


def pattern_clean(theta_deg, beam_width, center_angle=0.0):
    """Нормированная cos²-аппроксимация главного лепестка."""
    theta = np.asarray(theta_deg, dtype=float)
    shifted_theta = theta - center_angle
    mask = np.abs(shifted_theta) <= beam_width
    field = np.zeros_like(theta)
    field[mask] = np.cos(np.pi / 2 * shifted_theta[mask] / beam_width) ** 2
    return field


def pattern_modified(
    theta_deg,
    clean_field,
    shift_angle,
    notch_angle,
    notch_depth,
    notch_width,
    side_angle,
    side_level,
):
    """Добавить к учебной ДН сдвиг, затенение, боковой лепесток и асимметрию."""
    theta = np.asarray(theta_deg, dtype=float)
    modified = np.interp(
        theta - shift_angle,
        theta,
        clean_field,
        left=0.0,
        right=0.0,
    )
    notch = 1 - (1 - notch_depth) * np.exp(
        -((theta - notch_angle) / notch_width) ** 2
    )
    modified *= notch
    modified += side_level * np.exp(-((theta - side_angle) / 1.5) ** 2)
    modified[theta > 2] *= 1.05

    max_value = np.max(modified)
    if max_value > 0:
        modified /= max_value
    return modified


def build_pattern(theta_deg, params):
    """Построить исходную и искажённую ДН из одного набора параметров."""
    clean = pattern_clean(
        theta_deg,
        params["beam_width"],
        params["center_angle"],
    )
    modified = pattern_modified(
        theta_deg,
        clean,
        shift_angle=params["shift_angle"],
        notch_angle=params["notch_angle"],
        notch_depth=params["notch_depth"],
        notch_width=params["notch_width"],
        side_angle=params["side_angle"],
        side_level=params["side_level"],
    )
    return clean, modified


def linear_offset(angle_deg, distance_km):
    """Перевести учебное угловое смещение в линейное, км."""
    return np.asarray(distance_km) * np.tan(np.deg2rad(angle_deg))
