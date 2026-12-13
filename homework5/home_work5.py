def dijkstra(graph, start):
    distances = {vertex: float('inf') for vertex in graph}
    distances[start] = 0
    visited = set()

    while len(visited) < len(graph):
        current_vertex = None
        min_distance = float('inf')

        for vertex in graph:
            if vertex not in visited and distances[vertex] < min_distance:
                min_distance = distances[vertex]
                current_vertex = vertex

        if current_vertex is None:
            break

        visited.add(current_vertex)

        for neighbor, weight in graph[current_vertex].items():
            if neighbor not in visited:
                new_distance = distances[current_vertex] + weight
                if new_distance < distances[neighbor]:
                    distances[neighbor] = new_distance

    return distances


if __name__ == '__main__':
    graph_weighted = {
        'A': {'B': 3, 'C': 6, 'D': 1},
        'B': {'A': 3, 'E': 8},
        'C': {'A': 6, 'D': 4, 'E': 4},
        'D': {'A': 1, 'C': 4, 'E': 12},
        'E': {'B': 8, 'C': 4, 'D': 12}
    }
    start = 'A'
    shortest_paths = dijkstra(graph_weighted, start)
    print(f"Найкоротші відстані: {shortest_paths}")
