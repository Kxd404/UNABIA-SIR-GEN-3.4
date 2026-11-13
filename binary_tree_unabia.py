from collections import deque


class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


def bfs(root):
    """Breadth-First Search: visit level by level, left to right."""
    result = []
    if root is None:
        return result
    queue = deque([root])
    while queue:
        current = queue.popleft()
        result.append(current.data)
        if current.left:
            queue.append(current.left)
        if current.right:
            queue.append(current.right)
    return result


def dfs(node, result=None):
    """Depth-First Search (preorder): Root - Left - Right."""
    if result is None:
        result = []
    if node is None:
        return result
    result.append(node.data)
    dfs(node.left, result)
    dfs(node.right, result)
    return result


def print_levels(root):
    """Print the nodes found on each level of the tree."""
    queue = deque([(root, 0)])
    levels = {}
    while queue:
        node, level = queue.popleft()
        levels.setdefault(level, []).append(node.data)
        if node.left:
            queue.append((node.left, level + 1))
        if node.right:
            queue.append((node.right, level + 1))
    for level, nodes in levels.items():
        print(f"Level {level}: {', '.join(nodes)}")


if __name__ == "__main__":
    # Binary tree for the last name UNABIA
    root = Node("U")
    root.left = Node("N")
    root.right = Node("A")
    root.left.left = Node("B")
    root.left.right = Node("I")
    root.right.left = Node("A")

    print_levels(root)
    print()
    print("BFS:", " - ".join(bfs(root)))
    print("DFS:", " - ".join(dfs(root)))
