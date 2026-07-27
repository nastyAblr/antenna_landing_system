"""Структурная схема гибридной системы посадки."""
from pathlib import Path

from diagrams import Diagram, Edge, Cluster
from diagrams.generic.network import Router
from diagrams.generic.compute import Rack
from diagrams.onprem.client import User
from diagrams.programming.flowchart import Action
from diagrams.generic.blank import Blank

OUTPUT = Path(__file__).with_name("hybrid_system")

with Diagram("Гибридная система посадки (структурная)",
             filename=str(OUTPUT),
             show=False,
             direction="TB"):
    gnss_space = Blank("Сигналы спутников GNSS")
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
    gnss_space >> Edge(label="L1/L2/L5") >> gnss_ant
    gnss_ant >> Edge(label="GNSS RF") >> bsk
    bsk >> Edge(label="GNSS RF") >> gnss_rx
    gnss_rx >> Edge(label="данные, статус") >> bku
    bku >> Edge(label="управление") >> bsk

    bsk >> Edge(label="излучение ILS") >> ant_ils
    gnss_space >> Edge(label="L1/L2/L5") >> ant_gnss

    bku >> adu
    adu >> pi
    dispatcher >> adu

    ant_ils >> rx_ils
    ant_gnss >> rx_gnss
    rx_ils >> onboard_comb
    rx_gnss >> onboard_comb
    onboard_comb >> cockpit

print(f"Схема сохранена как {OUTPUT.name}.png")
