
from graph import dijkstra

def nearest_neighbour(graph, start, destinations):
    shortest_paths = {
        node: dijkstra(graph, node) for node in graph
    }

    unvisited = set(destinations)
    unvisited.discard(start)

    route = [start]
    current = start
    total_distance = 0

    while unvisited:
        next_location = min(
            unvisited,
            key=lambda node: shortest_paths[current][node]
        )

        total_distance += shortest_paths[current][next_location]
        route.append(next_location)
        unvisited.remove(next_location)
        current = next_location

    total_distance += shortest_paths[current][start]
    route.append(start)

    return route, total_distance
