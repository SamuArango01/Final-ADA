# Author: Samuel arango echeverri, Emanuel Cortés y Mateo Sanz

from graph import RoadGraph


def load_initial_data():
    road_graph = RoadGraph()

    road_graph.add_road("Medellin", "Bogota", 415, 540, 95000)
    road_graph.add_road("Medellin", "Manizales", 195, 270, 45000)
    road_graph.add_road("Medellin", "Pereira", 215, 300, 52000)
    road_graph.add_road("Medellin", "Monteria", 410, 520, 90000)

    road_graph.add_road("Manizales", "Pereira", 55, 80, 16000)
    road_graph.add_road("Pereira", "Armenia", 45, 60, 14000)
    road_graph.add_road("Armenia", "Ibague", 90, 140, 26000)

    road_graph.add_road("Bogota", "Ibague", 200, 260, 48000)
    road_graph.add_road("Bogota", "Tunja", 140, 180, 35000)
    road_graph.add_road("Bogota", "Villavicencio", 125, 210, 42000)
    road_graph.add_road("Bogota", "Bucaramanga", 400, 520, 87000)

    road_graph.add_road("Ibague", "Cali", 310, 420, 76000)
    road_graph.add_road("Medellin", "Cali", 420, 570, 100000)
    road_graph.add_road("Cali", "Pasto", 385, 540, 92000)

    road_graph.add_road("Bucaramanga", "Santa Marta", 540, 660, 125000)
    road_graph.add_road("Santa Marta", "Barranquilla", 105, 120, 28000)
    road_graph.add_road("Barranquilla", "Cartagena", 125, 150, 32000)

    road_graph.add_road("Monteria", "Cartagena", 260, 330, 65000)
    road_graph.add_road("Monteria", "Barranquilla", 340, 420, 80000)

    return road_graph