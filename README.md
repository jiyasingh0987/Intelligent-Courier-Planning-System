
# Intelligent Courier Planning System

## 1. Project Overview
The Intelligent Courier Planning System is a Python-based application designed to optimize parcel selection and delivery route planning.

The system uses sorting algorithms, dynamic programming, graph algorithms and approximation techniques to improve courier delivery efficiency.

## 2. Objectives
- Prioritize parcels based on delivery priority.
- Select the most valuable parcels within vehicle capacity.
- Calculate shortest paths between delivery locations.
- Generate an optimized delivery route.
- Analyze algorithm performance using different dataset sizes.

## 3. Technologies Used
- Python 3
- CSV Dataset
- Matplotlib
- Visual Studio Code

## 4. Algorithms Implemented

### Merge Sort
Used to sort parcels in descending order of priority.

Time Complexity: O(n log n)

### 0/1 Knapsack using Dynamic Programming
Used to select parcels with maximum total value within the vehicle's weight capacity.

Time Complexity: O(nW)

### Dijkstra's Algorithm
Used to calculate shortest distances from the central depot to other delivery locations.

Time Complexity: O((V + E) log V) using a priority queue.

### Nearest Neighbour
Used to generate an approximate delivery route by repeatedly selecting the nearest unvisited destination.

## 5. Dataset Description

The project uses two CSV files:

### parcels.csv
Contains:
- Parcel ID
- Destination
- Weight
- Priority
- Deadline
- Value

### roads.csv
Contains:
- Source location
- Destination location
- Distance

## 6. Vehicle Configuration
- Maximum Capacity: 20 kg
- Starting Location: Central Depot
- Delivery Locations: A, B, C, E and F

## 7. Project Structure

Courier_Planning_System/
- data/
  - parcels.csv
  - roads.csv
  - performance_results.csv
- screenshots/
- main.py
- sorting.py
- knapsack.py
- graph.py
- route.py
- testing.py
- README.md
- requirements.txt

## 8. How to Run the Project

Install the required library:

pip install matplotlib

Run the complete system:

python main.py

Run performance testing:

python testing.py

## 9. Performance Testing

The system was tested using:
- 50 parcels
- 100 parcels
- 200 parcels

Execution times were recorded for all four algorithms and saved in performance_results.csv.

Four performance comparison charts were also generated using Matplotlib.

## 10. Conclusion

The Intelligent Courier Planning System demonstrates how different algorithms can work together to solve a courier delivery optimization problem.

Merge Sort prioritizes parcels, Knapsack DP selects parcels within capacity, Dijkstra calculates shortest paths, and Nearest Neighbour generates an approximate delivery route.

The project also evaluates algorithm performance using different input sizes.

## 11. Future Scope
- Real-time GPS integration.
- Multiple delivery vehicles.
- Traffic-aware route optimization.
- Live parcel tracking.
- Graphical user interface.
