"""
Problem: Widest Binary Tree Level

Return the width of the widest level of a binary tree. The width of a level is
the distance between its leftmost and rightmost non-null nodes. Empty slots
(nulls) between those two nodes count toward the width.

Example:
              1
           /     \\
          2       3
         / \\       \\
        4   5       7
       / \\   \\     /
      8   9  11   14

    Output: 7   (level 3 runs from node 8 to node 14, with 4 nulls between)

Pattern: Tree Traversal (BFS, level order) + heap-style indexing

========================================
APPROACH:
========================================
Give every node the index it would have if the tree were stored in an array:

    root           -> 0
    left child     -> 2 * i + 1
    right child    -> 2 * i + 2

Nulls then take up index slots too, so on any level:

    width = last index - first index + 1

Walk the tree level by level with a queue that holds (node, index) pairs.
At the start of a level, the first pair in the queue has the leftmost index.
The last node popped on that level has the rightmost index. Keep the largest
width seen.

========================================
COMPLEXITY:
========================================
Time:  O(n)  - every node is pushed and popped once.
Space: O(n)  - the queue holds one level at a time.
"""

from collections import deque


class TreeNode:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None


def widest_binary_tree_level(root: TreeNode) -> int:
    if not root:
        return 0
    max_width = 0
    queue = deque([(root, 0)])  # (node, index) pairs
    while queue:
        level_size = len(queue)
        # The first pair in the queue is the leftmost node of this level.
        # rightmost_index starts there and moves forward as nodes are popped,
        # so it ends on the last node of the level.
        leftmost_index = queue[0][1]
        rightmost_index = leftmost_index
        # Pop every node of the current level.
        for _ in range(level_size):
            node, i = queue.popleft()
            if node.left:
                queue.append((node.left, 2*i + 1))
            if node.right:
                queue.append((node.right, 2*i + 2))
            rightmost_index = i
        max_width = max(max_width, rightmost_index - leftmost_index + 1)
    return max_width


# ---------------------------------------------------------------------------
# Helper + tests (run: python widest_binary_tree_level.py)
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
        ([], 0),                                              # empty tree
        ([1], 1),                                             # single node
        ([1, 2, 3], 2),                                       # full tree
        ([1, 2, 3, 4, 5, None, 7, 8, 9, None, 11, 14], 7),    # example
        ([1, 2, 3, 4, None, None, 5], 4),                     # nulls between nodes
        ([1, 2, None, 3, None, 4], 1),                        # left skewed
        ([1, None, 2, None, 3], 1),                           # right skewed
        ([1, 2, 3, 4, 5, 6, 7, 8], 4),                        # widest level is not the last
        ([1, 3, 2, 5, None, None, 9, 6, None, 7], 7),         # wide level far from the root
    ]
    for values, expected in tests:
        result = widest_binary_tree_level(build(values))
        assert result == expected, f"{values}: got {result}, expected {expected}"
    print("All tests passed")
