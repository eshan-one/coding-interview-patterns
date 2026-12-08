"""
Problem: Rightmost Nodes of a Binary Tree

Return an array containing the values of the rightmost nodes at each level
of a binary tree.

Example:
            1
           / \\
          2   3
         / \\  /
        4  5 6
       / \\   \\
      8   9   11

    Output: [1, 3, 6, 11]

Pattern: Tree Traversal (BFS, level order)

========================================
APPROACH:
========================================
Walk the tree one level at a time with a queue.

1. Put the root in the queue.
2. At the start of each level, take level_size = len(queue). That is how
   many nodes belong to this level.
3. Pop exactly level_size nodes. For each one, add its children to the queue
   (they belong to the next level).
4. The last node popped in the level (i == level_size - 1) is the rightmost
   one. Record its value.
5. Repeat until the queue is empty.

Note: the rightmost node of a level is not always a right child. In the
example, 6 is a left child but it is the last node on its level.

========================================
COMPLEXITY:
========================================
Time:  O(n)  - every node is pushed and popped once.
Space: O(n)  - the queue holds one full level at a time. The widest level
               can hold about n / 2 nodes in a complete tree.
"""

from collections import deque
from typing import List


class TreeNode:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None


def rightmost_nodes_of_a_binary_tree(root: TreeNode) -> List[int]:
    if not root:
        return []

    res = []
    queue = deque([root])

    while queue:
        level_size = len(queue)
        # Add all the non-null child nodes of the current level to the queue
        for i in range(level_size):
            node = queue.popleft()
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)

            # Record this level's last node to the result array.
            if i == level_size - 1:
                res.append(node.val)
    return res


# ---------------------------------------------------------------------------
# Helper + tests (run: python rightmost_nodes_of_a_binary_tree.py)
# ---------------------------------------------------------------------------
def build(values):
    """Build a tree from a level-order list, None = missing node."""
    if not values or values[0] is None:
        return None
    nodes = [TreeNode(v) if v is not None else None for v in values]
    kids = nodes[::-1]
    root = kids.pop()
    for node in nodes:
        if node:
            if kids:
                node.left = kids.pop()
            if kids:
                node.right = kids.pop()
    return root


if __name__ == "__main__":
    tests = [
        ([], []),                                             # empty tree
        ([1], [1]),                                           # single node
        ([1, 2, 3], [1, 3]),                                  # full tree
        ([1, 2, 3, 4, 5, 6, None, 8, 9, None, 11], [1, 3, 6, 11]),  # example
        ([1, 2, None, 3, None, 4], [1, 2, 3, 4]),             # left skewed
        ([1, None, 2, None, 3], [1, 2, 3]),                   # right skewed
        ([1, 2, 3, 4], [1, 3, 4]),                            # last node is a left child
        ([1, 2, 3, None, 5, None, 6, 7], [1, 3, 6, 7]),       # deeper on the left side
    ]
    for values, expected in tests:
        result = rightmost_nodes_of_a_binary_tree(build(values))
        assert result == expected, f"{values}: got {result}, expected {expected}"
    print("All tests passed")
