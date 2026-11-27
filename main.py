
from sorting import load_parcels, merge_sort
from knapsack import knapsack
from graph import create_graph, dijkstra
from route import nearest_neighbour

def main():

    print("=" * 50)
    print(" INTELLIGENT COURIER PLANNING SYSTEM")
    print("=" * 50)

    # Step 1: Load parcels
    parcels = load_parcels("data/parcels.csv")

    print("\n1. TOTAL PARCELS:", len(parcels))

    # Step 2: Merge Sort
    sorted_parcels = merge_sort(parcels)

    print("\n2. PARCEL PRIORITIZATION")
    for p in sorted_parcels:
        print(p["Parcel_ID"], "Priority:", p["Priority"])

    # Step 3: Knapsack DP
    capacity = 20
    dp, selected = knapsack(sorted_parcels, capacity)

    print("\n3. OPTIMAL PACKAGE SELECTION")

    total_weight = 0
    total_value = 0

    for p in selected:
        print(p["Parcel_ID"], "Weight:", p["Weight"],
              "Value:", p["Value"])
        total_weight += int(p["Weight"])
        total_value += int(p["Value"])

    print("Total Weight:", total_weight, "kg")
    print("Maximum Value:", total_value)

    # Step 4: Create graph
    graph = create_graph("data/roads.csv")

    print("\n4. DIJKSTRA SHORTEST PATHS")
    distances = dijkstra(graph, "D")

    for location, distance in distances.items():
        print("D ->", location, ":", distance, "km")

    # Step 5: Optimized delivery route
    destinations = list(set(p["Destination"] for p in selected))

    route, distance = nearest_neighbour(
        graph, "D", destinations
    )

    print("\n5. OPTIMIZED DELIVERY ROUTE")
    print(" -> ".join(route))
    print("Total Distance:", distance, "km")

    print("\n" + "=" * 50)
    print(" COURIER PLANNING COMPLETED SUCCESSFULLY")
    print("=" * 50)


if __name__ == "__main__":
    main()
