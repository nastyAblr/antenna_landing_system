from pathlib import Path

from diagrams import Diagram, Edge, Cluster
from diagrams.generic.blank import Blank
from diagrams.onprem.client import User
from diagrams.programming.flowchart import Action
from diagrams.generic.compute import Rack
from diagrams.generic.network import Router

OUTPUT = Path(__file__).with_name("functional_system")

with Diagram("Функциональная схема гибридной системы посадки",
             filename=str(OUTPUT),
             show=False,
             direction="TB"):
    gnss_space = Blank("Сигналы спутников GNSS")

    # ========== НАЗЕМНАЯ ЧАСТЬ ==========
    with Cluster("Наземное оборудование"):
        # Внешние источники
        rmk = Blank("РМК (А1)\nкурсовой маяк\n(CSB/SBO)")
        rmg = Blank("РМГ (А2)\nглиссадный маяк\n(CSB/SBO)")
        gnss_ant = Blank("GNSS антенна (А3)")
        gnss_rx = Blank("GNSS приёмник (А4)\nдифференциальный")

        # Блок сопряжения и коммутации (БСК) с внутренними узлами
        with Cluster("БСК (А5) – блок сопряжения и коммутации"):
            input_dev = Blank("Входная\nразвязка")
            switch = Router("Высокочастотный\nкоммутатор\n(реле / PIN-диоды)")
            amp = Blank("Усилитель\nмощности (ILS)")
            filter_ils = Blank("Фильтр ILS")
            filter_gnss = Blank("Приёмный тракт GNSS\nBPF + LNA")
            out_ils = Blank("Выход на\nантенну ILS")

            # Внутренние связи БСК
            input_dev >> switch
            switch >> amp >> filter_ils >> out_ils

        # Блок контроля и управления (БКУ)
        with Cluster("БКУ (А6) – блок контроля и управления"):
            data_in = Blank("Приём данных\nот GNSS")
            comparator = Action("Сравнение с\nэталоном ВПП")
            logic = Rack("Логический\nконтроллер")
            interface = Blank("Интерфейс с\nАДУ/ПИ")

            data_in >> comparator >> logic >> interface
            logic >> Edge(label="управление\nтрактом ILS") >> switch

        # КДП (АДУ, ПИ)
        with Cluster("КДП – контрольно-диспетчерский пункт"):
            adu = Action("АДУ (А7)\nаппаратура ДУ")
            pi = Action("ПИ (А8)\nпанели информации")
            dispatcher = User("Диспетчер")

            interface >> adu
            adu >> pi
            dispatcher >> adu

    # ========== БОРТОВАЯ ЧАСТЬ ==========
    with Cluster("Бортовое оборудование"):
        ant_ils = Blank("Антенна ILS (А9)")
        ant_gnss = Blank("Антенна GNSS (А10)")
        rx_ils = Blank("Борт. приёмник\nILS (А11)")
        rx_gnss = Blank("Борт. приёмник\nGNSS (А12)")

        with Cluster("Бортовое устройство сопряжения (А13)"):
            adc = Blank("АЦП (для ILS)")
            kalman = Rack("Фильтр Калмана\n/ взвешенное\nсуммирование")
            output_signal = Action("Формирователь\nсигнала отклонения")

            adc >> kalman
            rx_gnss >> kalman
            kalman >> output_signal

        cockpit = User("Кабина экипажа (А14)\nиндикация PFD/NAV")

        # Наземный ILS передаёт сигнал бортовому приёмнику.
        out_ils >> Edge(label="излучение\n(ILS)") >> ant_ils

        # Бортовые цепи
        gnss_space >> Edge(label="L1/L2/L5") >> ant_gnss
        ant_ils >> rx_ils
        ant_gnss >> rx_gnss
        rx_ils >> adc
        output_signal >> cockpit

    # ========== ВНЕШНИЕ СВЯЗИ (дополнительные) ==========
    rmk >> Edge(label="CSB/SBO") >> input_dev
    rmg >> Edge(label="CSB/SBO") >> input_dev
    gnss_space >> Edge(label="L1/L2/L5") >> gnss_ant
    gnss_ant >> filter_gnss >> gnss_rx
    gnss_rx >> Edge(label="цифровые данные\nкоординаты, статус") >> data_in

print(f"Функциональная схема сохранена как {OUTPUT.name}.png")