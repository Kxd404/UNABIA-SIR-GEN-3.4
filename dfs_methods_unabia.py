class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


def preorder(node, result=None):
    """Preorder DFS: Root - Left - Right."""
    if result is None:
        result = []
    if node is None:
        return result
    result.append(node.data)
    preorder(node.left, result)
    preorder(node.right, result)
    return result


def inorder(node, result=None):
    """Inorder DFS: Left - Root - Right."""
    if result is None:
        result = []
    if node is None:
        return result
    inorder(node.left, result)
    result.append(node.data)
    inorder(node.right, result)
    return result


def postorder(node, result=None):
    """Postorder DFS: Left - Right - Root."""
    if result is None:
        result = []
    if node is None:
        return result
    postorder(node.left, result)
    postorder(node.right, result)
    result.append(node.data)
    return result


if __name__ == "__main__":
    # Binary tree for the first name JOHN (filled level by level)
    root = Node("J")
    root.left = Node("O")
    root.right = Node("H")
    root.left.left = Node("N")

    print("Preorder :", " - ".join(preorder(root)))
    print("Inorder  :", " - ".join(inorder(root)))
    print("Postorder:", " - ".join(postorder(root)))
