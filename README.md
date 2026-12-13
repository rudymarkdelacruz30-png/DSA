# Municipality Route Finder: Allen, Northern Samar

## 1. Municipality & Area Modeled
This console application models the road network of **Allen, Northern Samar** ("Gateway to Eastern Visayas") as a weighted, undirected graph.

### Modeling Assumptions
- **Nodes (19 total):** Poblacion landmarks (Kinabranan Zones I & II, Sabang Zones I & II), RoRo ferry ports (Dapdap, Lo-oc, Jubasan), public facilities, and highway junctions along the Pan-Philippine (Maharlika) Highway.
- **Edges:** Two-way municipal roads and coastal connectors, weighted by approximate road distance in meters.
- **Disconnected Node:** `Capul Island Ferry Terminal` is included as an isolated vertex across the San Bernardino Strait with no direct road edge to test unreachable route handling.

---

## 2. How to Run the Application
Requires **Python 3.8+** (standard library only).

```bash
# Start the interactive console app
python3 main.py

# Run automated verification tests
python3 test_routes.py
```

---

## 3. Graph Representation & Algorithms
- **Graph Representation:** Adjacency list implemented as a Python dictionary of dictionaries (`graph_data.py`), mapping each location to its connected neighbors and edge weights in $O(1)$ average lookup time.
- **Breadth-First Search (BFS):** Traverses the graph level-by-level using a FIFO queue (`collections.deque`). Guarantees the route with the **fewest road segments (stops)** regardless of distance. Time complexity: $O(V + E)$.
- **Dijkstra's Algorithm:** Repeatedly selects the unvisited node with the smallest cumulative distance from the starting node. Guarantees the **shortest total physical distance (in meters)**. Time complexity: $O(V^2)$.

---

## 4. Example Program Outputs

### Example 1: BFS (Fewest Stops)
```text
Starting point (name or number, or 'q' to quit): Allen Municipal Hall (Kinabranan I)
Destination (name or number): Lo-oc Ferry Terminal

Choose an algorithm:
  1. BFS (Fewest stops / road segments)
  2. Dijkstra's Algorithm (Shortest distance in meters)
> 1

----------------------------------------------------------------
Algorithm : Breadth-First Search (BFS)
From      : Allen Municipal Hall (Kinabranan I)
To        : Lo-oc Ferry Terminal

Route found:
  Allen Municipal Hall (Kinabranan I) -> Sabang Boulevard -> Sabang Zone II Coastal Road -> Barangay Lo-oc Junction -> Lo-oc Ferry Terminal

Total Stops (Edges) : 4
Total Distance      : 2600 meters (2.60 km)
Nodes Explored      : 14
----------------------------------------------------------------
```

### Example 2: Dijkstra's Algorithm (Shortest Physical Distance)
```text
Starting point (name or number, or 'q' to quit): 1
Destination (name or number): 14

Choose an algorithm:
  1. BFS (Fewest stops / road segments)
  2. Dijkstra's Algorithm (Shortest total distance in meters)
> 2

----------------------------------------------------------------
Algorithm : Dijkstra's Algorithm
From      : Allen Municipal Hall (Kinabranan I)
To        : Lo-oc Ferry Terminal

Route found:
  Allen Municipal Hall (Kinabranan I) -> St. James the Greater Parish Church -> Kinabranan II Junction -> Barangay Lipata Junction -> Barangay Lo-oc Junction -> Lo-oc Ferry Terminal

Total Stops (Edges) : 5
Total Distance      : 2940 meters (2.94 km)
Nodes Explored      : 16
----------------------------------------------------------------
```
*(Note: Try `St. James the Greater Parish Church` to `Barangay Lo-oc Junction` to see Dijkstra choose the 2,260 m inland highway route over the 2,400 m coastal route!)*

### Example 3: Unreachable Destination (No Route Exists)
```text
Starting point (name or number, or 'q' to quit): Dapdap RoRo Port
Destination (name or number): Capul Island Ferry Terminal

Choose an algorithm:
  1. BFS (Fewest stops / road segments)
  2. Dijkstra's Algorithm (Shortest total distance in meters)
> 2

----------------------------------------------------------------
Algorithm : Dijkstra's Algorithm
From      : Dapdap RoRo Port
To        : Capul Island Ferry Terminal

Result    : No route exists between the selected locations.
Reason    : Destination is separated by sea / not connected by road.
----------------------------------------------------------------
```

---

## 5. Team Member Contributions
| Team Member | Role | Contributions & Git Commits |
| :--- | :--- | :--- |
| **Chard Kevin H. Estinopo** | Algorithm Lead | Implemented custom BFS and Dijkstra pathfinding in `pathfinding.py` and verification suite in `test_routes.py` |
| **Rudy Mark D. Dela Crus** | Map & Graph Designer | Modeled Allen, Northern Samar landmarks, barangay junctions, and road distances in `graph_data.py` |
| **Keith Ablow Mabanag** | Console Interface Developer | Built interactive CLI menu, dual number/text lookup, and input validation in `main.py` |
| **Miguel Angelo R. Mercado** | QA & Documentation Lead | Authored `README.md`, documented assumptions, and verified test cases |
