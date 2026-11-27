
import csv
import time

def merge_sort(parcels):
    if len(parcels) <= 1:
        return parcels

    mid = len(parcels) // 2

    left = merge_sort(parcels[:mid])
    right = merge_sort(parcels[mid:])

    return merge(left, right)


def merge(left, right):
    result = []
    i = j = 0

    while i < len(left) and j < len(right):
        if int(left[i]["Priority"]) >= int(right[j]["Priority"]):
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])

    return result


def load_parcels(filename):
    with open(filename, "r") as file:
        return list(csv.DictReader(file))


if __name__ == "__main__":
    parcels = load_parcels("data/parcels.csv")

    start = time.perf_counter()
    sorted_parcels = merge_sort(parcels)
    end = time.perf_counter()

    print("Parcels Sorted by Priority:")
    for parcel in sorted_parcels:
        print(
            parcel["Parcel_ID"],
            "Priority:", parcel["Priority"],
            "Destination:", parcel["Destination"]
        )

    print("\nMerge Sort Runtime:", round((end-start)*1000, 4), "ms")
