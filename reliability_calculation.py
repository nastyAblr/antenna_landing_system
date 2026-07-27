import math


# Ориентировочные интенсивности отказов узлов, 1/ч.
# Для точного расчёта эти значения нужно заменить на паспортные данные оборудования.
FAILURE_RATES = {
    "rmk": 2.0e-5,
    "rmg": 2.0e-5,
    "bsk": 1.5e-5,
    "bku": 1.2e-5,
    "ground_gnss_antenna": 3.0e-6,
    "gnss_lna": 5.0e-6,
    "gnss_filter": 2.0e-6,
    "gnss_receiver": 1.0e-5,
    "ils_antenna": 3.0e-6,
    "ils_receiver": 1.0e-5,
    "board_gnss_antenna": 3.0e-6,
    "board_gnss_receiver": 1.0e-5,
    # Агрегированная оценка общего бортового устройства: аппаратура
    # сопряжения, вычислитель и его локальное питание.
    "coupler": 8.0e-6,
}


def reliability(failure_rate, time_hours):
    """Вероятность безотказной работы при экспоненциальном законе надёжности."""
    return math.exp(-failure_rate * time_hours)


def series_failure_rate(*nodes):
    """Суммарная интенсивность отказов для последовательного соединения узлов."""
    return sum(FAILURE_RATES[node] for node in nodes)


def parallel_reliability(*reliabilities):
    """Вероятность работы хотя бы одной из независимых параллельных ветвей."""
    failure_probability = 1.0
    for value in reliabilities:
        failure_probability *= 1 - value
    return 1 - failure_probability


def calculate_system_reliability(time_hours):
    """Рассчитать навигационный выход с общим бортовым сопряжением."""
    # coupler задан агрегированной интенсивностью, чтобы общие отказы
    # вычислителя и его локального питания не выпали из результата.
    shared_failure_rate = series_failure_rate("coupler")
    ils_branch_failure_rate = series_failure_rate(
        "rmk",
        "rmg",
        "bsk",
        "ils_antenna",
        "ils_receiver",
    )
    gnss_branch_failure_rate = series_failure_rate(
        "board_gnss_antenna",
        "board_gnss_receiver",
    )
    ground_monitor_failure_rate = series_failure_rate(
        "ground_gnss_antenna",
        "gnss_lna",
        "gnss_filter",
        "gnss_receiver",
        "bku",
    )

    shared_reliability = reliability(shared_failure_rate, time_hours)
    ils_branch_reliability = reliability(ils_branch_failure_rate, time_hours)
    gnss_branch_reliability = reliability(gnss_branch_failure_rate, time_hours)
    ground_monitor_reliability = reliability(
        ground_monitor_failure_rate,
        time_hours,
    )
    available_branch_reliability = parallel_reliability(
        ils_branch_reliability,
        gnss_branch_reliability,
    )
    system_reliability = shared_reliability * available_branch_reliability

    return {
        "shared_failure_rate": shared_failure_rate,
        "ils_branch_failure_rate": ils_branch_failure_rate,
        "gnss_branch_failure_rate": gnss_branch_failure_rate,
        "ground_monitor_failure_rate": ground_monitor_failure_rate,
        "shared_reliability": shared_reliability,
        "ils_branch_reliability": ils_branch_reliability,
        "gnss_branch_reliability": gnss_branch_reliability,
        "ground_monitor_reliability": ground_monitor_reliability,
        "available_branch_reliability": available_branch_reliability,
        "system_reliability": system_reliability,
    }


def main():
    time_hours = 1000
    result = calculate_system_reliability(time_hours)

    print(f"Время расчёта: {time_hours} ч")
    print(
        "Интенсивность отказов общего бортового устройства сопряжения: "
        f"{result['shared_failure_rate']:.2e} 1/ч"
    )
    print(f"Интенсивность отказов ветви ILS: {result['ils_branch_failure_rate']:.2e} 1/ч")
    print(f"Интенсивность отказов ветви GNSS: {result['gnss_branch_failure_rate']:.2e} 1/ч")
    print(
        "Интенсивность отказов наземного GNSS-контроля: "
        f"{result['ground_monitor_failure_rate']:.2e} 1/ч"
    )
    print(
        "Вероятность работы хотя бы одной навигационной ветви: "
        f"{result['available_branch_reliability']:.6f}"
    )
    print(
        "Вероятность навигационного выхода с общим сопряжением: "
        f"{result['system_reliability']:.6f}"
    )


if __name__ == "__main__":
    main()
