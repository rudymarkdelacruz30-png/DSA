from collections import deque

def calculate_route_distance(graph, path):
    """Computes total distance in meters for a consecutive list of nodes."""
    if not path or len(path) < 2:
        return 0
    total = 0
    for i in range(len(path) - 1):
        u, v = path[i], path[i + 1]
        if v not in graph[u]:
            raise ValueError(f"Invalid edge between '{u}' and '{v}'")
        total += graph[u][v]
    return total

def bfs_fewest_stops(graph, start, goal):
    """
    Breadth-First Search (BFS):
    Finds a valid path with the fewest road segments (edges).
    Returns (path, total_distance, nodes_explored).
    """
    if start not in graph or goal not in graph:
        return None, 0, 0

    if start == goal:
        return [start], 0, 1

    queue = deque([[start]])
    visited = {start}
    nodes_explored = 0

    while queue:
        path = queue.popleft()
        current = path[-1]
        nodes_explored += 1

        for neighbor in graph[current]:
            if neighbor not in visited:
                new_path = path + [neighbor]
                if neighbor == goal:
                    return new_path, calculate_route_distance(graph, new_path), nodes_explored + 1
                visited.add(neighbor)
                queue.append(new_path)

    return None, 0, nodes_explored

def dijkstra_shortest_distance(graph, start, goal):
    """
    Dijkstra's Algorithm:
    Finds the path with the lowest cumulative distance (in meters).
    Returns (path, total_distance, nodes_explored).
    """
    if start not in graph or goal not in graph:
        return None, 0, 0

    if start == goal:
        return [start], 0, 1

    distances = {node: float("inf") for node in graph}
    previous = {node: None for node in graph}
    distances[start] = 0
    unvisited = set(graph.keys())
    nodes_explored = 0

    while unvisited:
        current = min(unvisited, key=lambda node: distances[node])

        if distances[current] == float("inf"):
            break

        unvisited.remove(current)
        nodes_explored += 1

        if current == goal:
            break

        for neighbor, weight in graph[current].items():
            if neighbor in unvisited:
                candidate = distances[current] + weight
                if candidate < distances[neighbor]:
                    distances[neighbor] = candidate
                    previous[neighbor] = current

    if distances[goal] == float("inf"):
        return None, 0, nodes_explored

    path = []
    step = goal
    while step is not None:
        path.append(step)
        step = previous[step]
    path.reverse()

    return path, distances[goal], nodes_explored