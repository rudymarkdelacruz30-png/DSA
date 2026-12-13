from graph_data import GRAPH
from pathfinding import bfs_fewest_stops, dijkstra_shortest_distance


def assert_valid_edges(graph, path):
    assert path is not None and len(path) >= 1
    for i in range(len(path) - 1):
        assert path[i + 1] in graph[path[i]], f"Missing edge: {path[i]} -> {path[i+1]}"


def run_tests():
    assert len(GRAPH) >= 15, f"Expected >= 15 locations, found {len(GRAPH)}"

    start, goal = "Allen Municipal Hall (Kinabranan I)", "Lo-oc Ferry Terminal"
    bfs_path, bfs_dist, _ = bfs_fewest_stops(GRAPH, start, goal)
    dij_path, dij_dist, _ = dijkstra_shortest_distance(GRAPH, start, goal)

    assert_valid_edges(GRAPH, bfs_path)
    assert_valid_edges(GRAPH, dij_path)
    assert len(bfs_path) <= len(dij_path), "BFS must use <= edges than Dijkstra"
    assert dij_dist <= bfs_dist, "Dijkstra distance must be <= BFS distance"

    no_path, dist, _ = dijkstra_shortest_distance(
        GRAPH, "Allen Municipal Hall (Kinabranan I)", "Capul Island Ferry Terminal"
    )
    assert no_path is None and dist == 0

    unknown_path, _, _ = bfs_fewest_stops(GRAPH, "Nonexistent Barangay", "Allen Town Plaza")
    assert unknown_path is None

    print("All automated tests passed successfully!")


if __name__ == "__main__":
    run_tests()