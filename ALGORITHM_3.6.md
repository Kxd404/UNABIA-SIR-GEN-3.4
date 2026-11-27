# Assessment 3.6: DFS Methods in Tree - JOHN

John Angelo S. Unabia | BSIT 2F

**Binary Tree (first name: JOHN)**
Level 0: J | Level 1: O, H | Level 2: N

## DFS Algorithm (Preorder: Root - Left - Right)
1. Start at the root node J.
2. If the node is empty, return.
3. Visit (print) the node.
4. Do Preorder on the left child.
5. Do Preorder on the right child.
6. Stop.

Output: J - O - N - H

## DFS Algorithm (Inorder: Left - Root - Right)
1. Start at the root node J.
2. If the node is empty, return.
3. Do Inorder on the left child.
4. Visit (print) the node.
5. Do Inorder on the right child.
6. Stop.

Output: N - O - J - H

## DFS Algorithm (Postorder: Left - Right - Root)
1. Start at the root node J.
2. If the node is empty, return.
3. Do Postorder on the left child.
4. Do Postorder on the right child.
5. Visit (print) the node.
6. Stop.

Output: N - O - H - J

Program file: `dfs_methods_unabia.py`
