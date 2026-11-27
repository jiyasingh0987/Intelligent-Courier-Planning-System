
import csv

def knapsack(parcels, capacity):
    n = len(parcels)

    dp = [[0 for _ in range(capacity + 1)]
          for _ in range(n + 1)]

    for i in range(1, n + 1):
        weight = int(parcels[i-1]["Weight"])
        value = int(parcels[i-1]["Value"])

        for w in range(capacity + 1):
            if weight <= w:
                dp[i][w] = max(
                    value + dp[i-1][w-weight],
                    dp[i-1][w]
                )
            else:
                dp[i][w] = dp[i-1][w]

    selected = []
    w = capacity

    for i in range(n, 0, -1):
        if dp[i][w] != dp[i-1][w]:
            selected.append(parcels[i-1])
            w -= int(parcels[i-1]["Weight"])

    selected.reverse()

    return dp, selected


if __name__ == "__main__":
    with open("data/parcels.csv", "r") as file:
        parcels = list(csv.DictReader(file))

    capacity = 20

    dp, selected = knapsack(parcels, capacity)

    print("0/1 Knapsack - Dynamic Programming")
    print("Vehicle Capacity:", capacity, "kg")

    print("\nSelected Parcels:")
    total_weight = 0
    total_value = 0

    for parcel in selected:
        print(parcel["Parcel_ID"],
              "Weight:", parcel["Weight"],
              "Value:", parcel["Value"])

        total_weight += int(parcel["Weight"])
        total_value += int(parcel["Value"])

    print("\nTotal Weight:", total_weight, "kg")
    print("Total Value:", total_value)

    print("\nMaximum DP Value:", dp[len(parcels)][capacity])

    print("\nFinal DP Table Row:")
    print(dp[len(parcels)])
