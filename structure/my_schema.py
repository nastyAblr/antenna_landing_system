""" запуск схемы происходит по этой команде, только перед запуском команды
надо перейти в папку structure командой cd structure
python my_schema.py
"""
import os

# Если Graphviz не найден, раскомментируйте следующую строку и укажите правильный путь
os.environ["PATH"] += os.pathsep + r'C:\Program Files\Graphviz\bin'




from diagrams import Diagram, Edge, Cluster
from diagrams.generic.network import Router
from diagrams.generic.compute import Rack
from diagrams.onprem.client import User
from diagrams.programming.flowchart import Action
from diagrams.generic.blank import Blank

with Diagram("Гибридная система посадки (структурная)",
             filename="hybrid_system",
             show=True,
             direction="TB"):
    # Наземные источники
    rmk = Blank("РМК\n(курсовой маяк)")
    rmg = Blank("РМГ\n(глиссадный маяк)")
    gnss_ant = Blank("GNSS антенна")
    gnss_rx = Blank("GNSS приёмник")

    # Блоки обработки
    bsk = Router("БСК\n(блок сопряжения\nи коммутации)")
    bku = Rack("БКУ\n(блок контроля\nи управления)")

    # КДП
    with Cluster("КДП"):
        adu = Action("АДУ")
        pi = Action("ПИ (Панели информации)")
        dispatcher = User("Диспетчер")

    # Бортовое оборудование
    with Cluster("Бортовое оборудование"):
        ant_ils = Blank("Антенна ILS")
        ant_gnss = Blank("Антенна GNSS")
        rx_ils = Blank("Пр-к ILS")
        rx_gnss = Blank("Пр-к GNSS")
        onboard_comb = Action("Устройство сопряжения")
        cockpit = User("Кабина экипажа")

    # Связи
    rmk >> Edge(label="CSB/SBO") >> bsk
    rmg >> Edge(label="CSB/SBO") >> bsk
    gnss_ant >> gnss_rx
    gnss_rx >> Edge(label="данные, статус") >> bku
    bku >> Edge(label="управление") >> bsk

    bsk >> Edge(label="излучение") >> ant_ils
    bsk >> Edge(label="излучение") >> ant_gnss

    bku >> adu
    adu >> pi
    dispatcher >> adu

    ant_ils >> rx_ils
    ant_gnss >> rx_gnss
    rx_ils >> onboard_comb
    rx_gnss >> onboard_comb
    onboard_comb >> cockpit

print("Схема успешно сохранена как hybrid_system.png и должна открыться автоматически.")
