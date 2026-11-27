
import csv

def create_graph(filename):
    graph = {}

    with open(filename, "r") as file:
        reader = csv.DictReader(file)

        for row in reader:
            source = row["From"]
            destination = row["To"]
            distance = int(row["Distance"])

            graph.setdefault(source, {})
            graph.setdefault(destination, {})

            graph[source][destination] = distance
            graph[destination][source] = distance

    return graph


if __name__ == "__main__":
    graph = create_graph("data/roads.csv")

    print("Courier Road Network:")
    for location, connections in graph.items():
        print(location, ":", connections)


import heapq

def dijkstra(graph, start):
    distances = {node: float("inf") for node in graph}
    distances[start] = 0

    priority_queue = [(0, start)]

    while priority_queue:
        current_distance, current_node = heapq.heappop(priority_queue)

        if current_distance > distances[current_node]:
            continue

        for neighbour, weight in graph[current_node].items():
            distance = current_distance + weight

            if distance < distances[neighbour]:
                distances[neighbour] = distance
                heapq.heappush(priority_queue, (distance, neighbour))

    return distances


if __name__ == "__main__":
    graph = create_graph("data/roads.csv")

    print("\nDijkstra Shortest Distances from Depot:")
    result = dijkstra(graph, "D")

    for location, distance in result.items():
        print(f"D -> {location}: {distance} km")
