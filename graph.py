# Author: Samuel arango echeverri, Emanuel Cortés y Mateo Sanz

import heapq

class RoadGraph:
    def __init__(self):
        self.graph = {}

    def add_city(self, city):
        city = city.strip().title()

        if city not in self.graph:
            self.graph[city] = []

    def add_road(self, origin, destination, distance, time, cost):
        origin = origin.strip().title()
        destination = destination.strip().title()

        self.add_city(origin)
        self.add_city(destination)

        road_to_destination = {
            "destination": destination,
            "distance": distance,
            "time": time,
            "cost": cost
        }

        road_to_origin = {
            "destination": origin,
            "distance": distance,
            "time": time,
            "cost": cost
        }

        self.graph[origin].append(road_to_destination)
        self.graph[destination].append(road_to_origin)

    def get_cities(self):
        return sorted(self.graph.keys())

    def city_exists(self, city):
        return city.strip().title() in self.graph

    def find_best_route(self, origin, destination, criterion):
        origin = origin.strip().title()
        destination = destination.strip().title()

        if origin not in self.graph or destination not in self.graph:
            return None

        distances = {}

        previous = {}

        for city in self.graph:
            distances[city] = float("inf")
            previous[city] = None

        distances[origin] = 0

        priority_queue = [(0, origin)]

        while priority_queue:
            current_value, current_city = heapq.heappop(priority_queue)

            if current_city == destination:
                break

            if current_value > distances[current_city]:
                continue

            for road in self.graph[current_city]:
                neighbor = road["destination"]
                new_value = current_value + road[criterion]

                if new_value < distances[neighbor]:
                    distances[neighbor] = new_value
                    previous[neighbor] = current_city
                    heapq.heappush(priority_queue, (new_value, neighbor))

        if distances[destination] == float("inf"):
            return None

        route = self.build_route(previous, destination)

        totals = self.calculate_route_totals(route)

        return {
            "route": route,
            "criterion": criterion,
            "criterion_value": distances[destination],
            "total_distance": totals["distance"],
            "total_time": totals["time"],
            "total_cost": totals["cost"]
        }

    def build_route(self, previous, destination):
        route = []
        current_city = destination

        while current_city is not None:
            route.append(current_city)
            current_city = previous[current_city]

        route.reverse()

        return route

    def calculate_route_totals(self, route):
        total_distance = 0
        total_time = 0
        total_cost = 0

        for i in range(len(route) - 1):
            current_city = route[i]
            next_city = route[i + 1]

            for road in self.graph[current_city]:
                if road["destination"] == next_city:
                    total_distance += road["distance"]
                    total_time += road["time"]
                    total_cost += road["cost"]
                    break

        return {
            "distance": total_distance,
            "time": total_time,
            "cost": total_cost
        }

    def compare_routes(self, origin, destination):
        criteria = ["distance", "time", "cost"]
        results = []

        for criterion in criteria:
            result = self.find_best_route(origin, destination, criterion)

            if result is not None:
                results.append(result)

        return results

    def show_graph(self):
        for city, roads in self.graph.items():
            print(f"\n{city} conecta con:")

            for road in roads:
                print(
                    f"  -> {road['destination']} | "
                    f"Distancia: {road['distance']} km | "
                    f"Tiempo: {road['time']} min | "
                    f"Costo: ${road['cost']:,}"
                )

    def visualize_graph(self, highlighted_route=None, title="Red de Carreteras de Colombia"):
        """Visualiza el grafo de ciudades y puede resaltar una ruta."""
        try:
            import networkx as nx
            import matplotlib.pyplot as plt
        except ModuleNotFoundError:
            print("\nNo se pudo cargar la visualizacion grafica.")
            print("Instala las dependencias con: pip install networkx matplotlib")
            return

        G = nx.Graph()
        highlighted_route = highlighted_route or []
        highlighted_nodes = set(highlighted_route)
        highlighted_edges = set()

        for i in range(len(highlighted_route) - 1):
            highlighted_edges.add(tuple(sorted([highlighted_route[i], highlighted_route[i + 1]])))

        # Agregar nodos
        for city in self.graph:
            G.add_node(city)

        # Agregar aristas
        added_edges = set()
        for city, roads in self.graph.items():
            for road in roads:
                neighbor = road['destination']
                # Evitar agregar la misma arista dos veces
                edge = tuple(sorted([city, neighbor]))
                if edge not in added_edges:
                    G.add_edge(city, neighbor, distance=road['distance'])
                    added_edges.add(edge)

        # Crear la visualización
        plt.figure(figsize=(14, 10))
        pos = nx.spring_layout(G, k=2, iterations=50, seed=42)

        node_colors = [
            'orange' if city in highlighted_nodes else 'lightblue'
            for city in G.nodes()
        ]

        edge_colors = []
        edge_widths = []

        for edge in G.edges():
            normalized_edge = tuple(sorted(edge))

            if normalized_edge in highlighted_edges:
                edge_colors.append('red')
                edge_widths.append(4)
            else:
                edge_colors.append('gray')
                edge_widths.append(1.5)

        # Dibujar nodos
        nx.draw_networkx_nodes(G, pos, node_color=node_colors, node_size=1500)

        # Dibujar aristas
        nx.draw_networkx_edges(G, pos, width=edge_widths, edge_color=edge_colors, alpha=0.8)

        # Dibujar etiquetas
        nx.draw_networkx_labels(G, pos, font_size=8, font_weight='bold')

        # Agregar distancias en las aristas
        edge_labels = {(u, v): f"{d['distance']}km" for u, v, d in G.edges(data=True)}
        nx.draw_networkx_edge_labels(G, pos, edge_labels, font_size=7)

        plt.title(title, fontsize=16, fontweight='bold')
        plt.axis('off')
        plt.tight_layout()
        plt.show()
