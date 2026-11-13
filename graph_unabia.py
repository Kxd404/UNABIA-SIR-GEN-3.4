from collections import deque

# Vertices of UNABIA. The last A is a separate vertex (index 5).
labels = ["U", "N", "A", "B", "I", "A"]
adj = {i: [] for i in range(len(labels))}


def add_edge(a, b):
    adj[a].append(b)
    adj[b].append(a)


def bfs(start):
    """Breadth-First Search: visit all neighbors first."""
    visited = {start}
    queue = deque([start])
    result = []
    while queue:
        current = queue.popleft()
        result.append(labels[current])
        for neighbor in adj[current]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)
    return result


def dfs(vertex, visited=None, result=None):
    """Depth-First Search: go as deep as possible, then backtrack."""
    if visited is None:
        visited = set()
    if result is None:
        result = []
    visited.add(vertex)
    result.append(labels[vertex])
    for neighbor in adj[vertex]:
        if neighbor not in visited:
            dfs(neighbor, visited, result)
    return result


def print_levels(start):
    """Print the vertices on each level, counted from the start vertex."""
    level_of = {start: 0}
    queue = deque([start])
    levels = {}
    while queue:
        current = queue.popleft()
        levels.setdefault(level_of[current], []).append(labels[current])
        for neighbor in adj[current]:
            if neighbor not in level_of:
                level_of[neighbor] = level_of[current] + 1
                queue.append(neighbor)
    for level, vertices in levels.items():
        print(f"Level {level}: {', '.join(vertices)}")


if __name__ == "__main__":
    # Edges: U-N, U-A, N-B, A-I, B-I, I-A(last)
    add_edge(0, 1)
    add_edge(0, 2)
    add_edge(1, 3)
    add_edge(2, 4)
    add_edge(3, 4)
    add_edge(4, 5)

    print_levels(0)
    print()
    print("BFS:", " - ".join(bfs(0)))
    print("DFS:", " - ".join(dfs(0)))
