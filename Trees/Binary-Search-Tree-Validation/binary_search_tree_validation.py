"""
Problem: Binary Search Tree Validation

Check whether a binary tree is a valid binary search tree (BST).

In a valid BST, every node is larger than all values in its left subtree and
smaller than all values in its right subtree. Equal values are not allowed.

Example (not a valid BST):
            5
          /   \\
         2     7
        / \\   / \\
       1   6 7   9

    Output: False
    - 6 is in the left subtree of 5, but 6 is bigger than 5.
    - The lower 7 is in the left subtree of 7, but it is not smaller.

Pattern: Trees, DFS (recursion) with bounds passed down

========================================
APPROACH:
========================================
Comparing a node with its parent is not enough, because a violation can come
from any ancestor. So each call carries the range its node must fall inside:

    - the root has no limits: (-inf, +inf)
    - going left, the parent's value becomes the new upper limit
    - going right, the parent's value becomes the new lower limit

A node outside its range means the tree is invalid. An empty (null) node is
always fine. A node is valid only if both of its sides are valid.

========================================
COMPLEXITY:
========================================
Time:  O(n)  - each node is visited at most once.
Space: O(h)  - recursion depth equals the tree height: O(log n) when balanced,
               O(n) when the tree is a straight line.
"""


class TreeNode:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None


def binary_search_tree_validation(root: TreeNode) -> bool:
    # The root can hold any value, so it starts with no limits.
    return is_within_bounds(root, float('-inf'), float('inf'))


def is_within_bounds(node: TreeNode, lower_bound: float, upper_bound: float) -> bool:
    # An empty subtree is always valid.
    if not node:
        return True

    # The value must be strictly between the bounds.
    if not lower_bound < node.val < upper_bound:
        return False

    # Left side: everything must stay below this node's value.
    if not is_within_bounds(node.left, lower_bound, node.val):
        return False

    # Right side: everything must stay above this node's value.
    return is_within_bounds(node.right, node.val, upper_bound)


# ---------------------------------------------------------------------------
# Another way: in-order traversal of a BST visits values in strictly
# increasing order, so any value that is not larger than the previous one
# means the tree is invalid.
# ---------------------------------------------------------------------------
def binary_search_tree_validation_inorder(root: TreeNode) -> bool:
    stack = []
    node = root
    prev = float('-inf')
    while stack or node:
        while node:
            stack.append(node)
            node = node.left
        node = stack.pop()
        if node.val <= prev:
            return False
        prev = node.val
        node = node.right
    return True


# ---------------------------------------------------------------------------
# Helper + tests (run: python binary_search_tree_validation.py)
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
        ([], True),                                   # empty tree
        ([1], True),                                  # single node
        ([2, 1, 3], True),                            # smallest real BST
        ([5, 2, 7, 1, 6, 7, 9], False),               # example
        ([5, 3, 8, 1, 4, 7, 9], True),                # full valid BST
        ([10, 5, 15, None, None, 6, 20], False),      # 6 is under 15 but below 10
        ([5, 1, 4, None, None, 3, 6], False),         # right child smaller than root
        ([2, 2, 2], False),                           # duplicates are not allowed
        ([5, None, 5], False),                        # equal value on the right
        ([3, 2, None, 1], True),                      # left skewed, valid
        ([3, 2, None, 4], False),                     # left skewed, 4 is not below 2
        ([-5, -10, 0], True),                         # negative values
    ]
    for values, expected in tests:
        for fn in (binary_search_tree_validation, binary_search_tree_validation_inorder):
            result = fn(build(values))
            assert result == expected, f"{fn.__name__}({values}): got {result}, expected {expected}"
    print("All tests passed")
