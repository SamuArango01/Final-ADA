# Authors: Samuel arango echeverri, Emanuel Cortés y Mateo Sanz

from data import load_initial_data


def show_menu():
    print("\n========================================")
    print(" Sistema inteligente de rutas en Colombia")
    print("========================================")
    print("1. Ver ciudades disponibles")
    print("2. Consultar mejor ruta")
    print("3. Comparar rutas por distancia, tiempo y costo")
    print("4. Ver red de carreteras (texto)")
    print("5. Visualizar grafo (gráfico)")
    print("6. Registrar nueva carretera")
    print("7. Salir")


def show_cities(road_graph):
    print("\nCiudades disponibles:")

    for city in road_graph.get_cities():
        print(f"- {city}")


def ask_city(road_graph, message):
    while True:
        city = input(message).strip().title()

        if road_graph.city_exists(city):
            return city

        print("La ciudad ingresada no está registrada. Intenta nuevamente.")


def ask_criterion():
    options = {
        "1": "distance",
        "2": "time",
        "3": "cost"
    }

    while True:
        print("\nSeleccione el criterio de optimización:")
        print("1. Menor distancia")
        print("2. Menor tiempo")
        print("3. Menor costo")

        option = input("Opción: ").strip()

        if option in options:
            return options[option]

        print("Opción inválida. Intenta nuevamente.")


def translate_criterion(criterion):
    translations = {
        "distance": "menor distancia",
        "time": "menor tiempo",
        "cost": "menor costo"
    }

    return translations.get(criterion, criterion)


def show_result(result):
    if result is None:
        print("\nNo se encontró una ruta disponible.")
        return

    print("\nResultado de la ruta óptima")
    print("----------------------------------------")
    print(f"Criterio usado: {translate_criterion(result['criterion'])}")
    print(f"Ruta sugerida: {' -> '.join(result['route'])}")
    print(f"Distancia total: {result['total_distance']} km")
    print(f"Tiempo estimado total: {result['total_time']} minutos")
    print(f"Costo aproximado total: ${result['total_cost']:,}")


def option_best_route(road_graph):
    show_cities(road_graph)

    origin = ask_city(road_graph, "\nCiudad de origen: ")
    destination = ask_city(road_graph, "Ciudad de destino: ")
    criterion = ask_criterion()

    result = road_graph.find_best_route(origin, destination, criterion)

    show_result(result)

    if result is not None:
        print("\nMostrando recorrido resaltado en el grafo...")
        road_graph.visualize_graph(
            highlighted_route=result["route"],
            title=f"Ruta optima por {translate_criterion(result['criterion'])}"
        )


def option_compare_routes(road_graph):
    show_cities(road_graph)

    origin = ask_city(road_graph, "\nCiudad de origen: ")
    destination = ask_city(road_graph, "Ciudad de destino: ")

    results = road_graph.compare_routes(origin, destination)

    if not results:
        print("\nNo se encontraron rutas disponibles.")
        return

    print("\nComparación de rutas")
    print("========================================")

    for result in results:
        show_result(result)


def option_add_road(road_graph):
    print("\nRegistrar nueva carretera")

    origin = input("Ciudad de origen: ").strip().title()
    destination = input("Ciudad de destino: ").strip().title()

    try:
        distance = int(input("Distancia en kilómetros: "))
        time = int(input("Tiempo estimado en minutos: "))
        cost = int(input("Costo aproximado en pesos: "))

        road_graph.add_road(origin, destination, distance, time, cost)

        print("\nCarretera registrada correctamente.")

    except ValueError:
        print("\nError: distancia, tiempo y costo deben ser números enteros.")


def main():
    road_graph = load_initial_data()

    while True:
        show_menu()

        option = input("Seleccione una opción: ").strip()

        if option == "1":
            show_cities(road_graph)

        elif option == "2":
            option_best_route(road_graph)

        elif option == "3":
            option_compare_routes(road_graph)

        elif option == "4":
            road_graph.show_graph()

        elif option == "5":
            print("\nCargando visualización del grafo...")
            road_graph.visualize_graph()

        elif option == "6":
            option_add_road(road_graph)

        elif option == "7":
            print("\nGracias por usar el sistema de rutas.")
            break

        else:
            print("\nOpción inválida. Intenta nuevamente.")


if __name__ == "__main__":
    main()
