
import random
import time
import csv
import os
import matplotlib.pyplot as plt

from sorting import merge_sort
from knapsack import knapsack
from graph import create_graph, dijkstra
from route import nearest_neighbour


def generate_parcels(n):
    random.seed(42)

    destinations = ["A", "B", "C", "E", "F"]
    parcels = []

    for i in range(n):
        parcels.append({
            "Parcel_ID": f"P{i+1}",
            "Destination": random.choice(destinations),
            "Weight": str(random.randint(1, 10)),
            "Priority": str(random.randint(1, 10)),
            "Deadline": "12:00",
            "Value": str(random.randint(10, 100))
        })

    return parcels


def measure_time(function, repeats=5):
    times = []

    for _ in range(repeats):
        start = time.perf_counter()
        function()
        end = time.perf_counter()

        times.append((end - start) * 1000)

    return round(sum(times) / len(times), 4)


def main():

    graph = create_graph("data/roads.csv")
    parcel_sizes = [50, 100, 200]
    results = []

    print("\nCOURIER SYSTEM PERFORMANCE ANALYSIS")
    print("-" * 75)

    print(
        f"{'Parcels':<12}{'Merge Sort':<15}"
        f"{'Knapsack DP':<15}{'Dijkstra':<15}"
        f"{'Nearest Neighbour':<18}"
    )

    print("-" * 75)

    for n in parcel_sizes:

        parcels = generate_parcels(n)

        merge_time = measure_time(
            lambda: merge_sort(parcels)
        )

        knapsack_time = measure_time(
            lambda: knapsack(parcels, 20)
        )

        dijkstra_time = measure_time(
            lambda: dijkstra(graph, "D")
        )

        sorted_parcels = merge_sort(parcels)

        _, selected = knapsack(sorted_parcels, 20)

        destinations = list(set(
            p["Destination"] for p in selected
        ))

        route_time = measure_time(
            lambda: nearest_neighbour(
                graph, "D", destinations
            )
        )

        results.append([
            n,
            merge_time,
            knapsack_time,
            dijkstra_time,
            route_time
        ])

        print(
            f"{n:<12}{merge_time:<15}"
            f"{knapsack_time:<15}{dijkstra_time:<15}"
            f"{route_time:<18}"
        )

    # Save performance results in CSV
    os.makedirs("data", exist_ok=True)

    with open(
        "data/performance_results.csv",
        "w",
        newline=""
    ) as file:

        writer = csv.writer(file)

        writer.writerow([
            "Parcels",
            "Merge Sort (ms)",
            "Knapsack DP (ms)",
            "Dijkstra (ms)",
            "Nearest Neighbour (ms)"
        ])

        writer.writerows(results)

    print("-" * 75)
    print("Performance results saved successfully!")

    # Generate performance comparison charts
    os.makedirs("screenshots", exist_ok=True)

    algorithms = [
        ("Merge Sort", 1),
        ("Knapsack DP", 2),
        ("Dijkstra", 3),
        ("Nearest Neighbour", 4)
    ]

    sizes = [row[0] for row in results]

    for name, column in algorithms:

        times = [row[column] for row in results]

        plt.figure(figsize=(8, 5))

        plt.plot(
            sizes,
            times,
            marker="o",
            linewidth=2,
            label=name
        )

        plt.title(name + " Performance Analysis")
        plt.xlabel("Number of Parcels")
        plt.ylabel("Execution Time (ms)")
        plt.xticks(sizes)
        plt.grid(True)
        plt.legend()

        filename = name.lower().replace(" ", "_")

        plt.savefig(
            f"screenshots/{filename}_performance.png",
            dpi=300,
            bbox_inches="tight"
        )

        plt.close()

    print("\nAll 4 Performance Charts Generated Successfully!")


if __name__ == "__main__":
    main()
