from graph_data import GRAPH, MUNICIPALITY_NAME
from pathfinding import bfs_fewest_stops, dijkstra_shortest_distance


def display_locations(locations):
    print("\nAvailable locations:")
    for idx, loc in enumerate(locations, start=1):
        print(f"  {idx:2d}. {loc}")


def resolve_location(user_input, locations):
    """Resolves a 1-based index or case-insensitive location name."""
    cleaned = user_input.strip()
    if cleaned.isdigit():
        idx = int(cleaned) - 1
        if 0 <= idx < len(locations):
            return locations[idx]
        return None

    for loc in locations:
        if loc.lower() == cleaned.lower():
            return loc
    return None


def main():
    locations = list(GRAPH.keys())

    print("=" * 64)
    print(f"  MUNICIPALITY ROUTE FINDER — {MUNICIPALITY_NAME.upper()}")
    print("=" * 64)

    while True:
        display_locations(locations)

        start_raw = input("\nStarting point (name or number, or 'q' to quit): ")
        if start_raw.strip().lower() == "q":
            print("Exiting Municipality Route Finder. Goodbye!")
            break

        start = resolve_location(start_raw, locations)
        if not start:
            print(f"[Error] Unknown location: '{start_raw.strip()}'. Please try again.")
            continue

        dest_raw = input("Destination (name or number): ")
        dest = resolve_location(dest_raw, locations)
        if not dest:
            print(f"[Error] Unknown location: '{dest_raw.strip()}'. Please try again.")
            continue

        print("\nChoose an algorithm:")
        print("  1. BFS (Fewest stops / road segments)")
        print("  2. Dijkstra's Algorithm (Shortest distance in meters)")
        choice = input("> ").strip()

        if choice == "1":
            algo_name = "Breadth-First Search (BFS)"
            path, total_dist, explored = bfs_fewest_stops(GRAPH, start, dest)
        elif choice == "2":
            algo_name = "Dijkstra's Algorithm"
            path, total_dist, explored = dijkstra_shortest_distance(GRAPH, start, dest)
        else:
            print("[Error] Invalid choice. Enter 1 or 2.")
            continue

        print("\n" + "-" * 64)
        print(f"Algorithm : {algo_name}")
        print(f"From      : {start}")
        print(f"To        : {dest}")

        if path is None:
            print("\nResult    : No route exists between the selected locations.")
            print("Reason    : Destination is separated by sea / not connected by road.")
        else:
            print("\nRoute found:")
            print("  " + " -> ".join(path))
            print(f"\nTotal Stops (Edges) : {len(path) - 1}")
            print(f"Total Distance      : {total_dist} meters ({total_dist / 1000:.2f} km)")
            print(f"Nodes Explored      : {explored}")
        print("-" * 64)

        if input("\nSearch another route? (y/n): ").strip().lower() != "y":
            print("Exiting Municipality Route Finder. Goodbye!")
            break


if __name__ == "__main__":
    main()