"""
Problem: Invert Binary Tree

Problem Statement:
Invert a binary tree and return its root.
Inverting means swapping the left and right children of EVERY node.

Example:
        1                 1
       / \\               / \\
      2   3     ->      3   2
     / \\ \\             /   / \\
    4  5  6            6   5   4

Pattern: Tree Traversal (DFS, preorder)

========================================
APPROACH:
========================================
Visit every node once. At each node, swap its left and right children.
The order we visit nodes does not matter, as long as every node is swapped
exactly once.

Iterative (below): use an explicit stack.
  1. Push root.
  2. Pop a node, swap its children.
  3. Push its (now swapped) children if they exist.
  4. Repeat until the stack is empty.

Recursive (see invert_binary_tree_recursive):
  1. Base case: node is None -> return None.
  2. Swap left and right.
  3. Recurse into both children.

========================================
COMPLEXITY:
========================================
Time:  O(n)  - every node is visited exactly once.
Space: O(h)  - h = height of the tree (stack / call stack depth).
               O(log n) for a balanced tree, O(n) worst case (skewed tree).
"""


class TreeNode:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None


def invert_binary_tree(root: TreeNode) -> TreeNode:
    """Iterative DFS (preorder) using an explicit stack."""
    if not root:
        return None
    stack = [root]
    while stack:
        node = stack.pop()
        # Swap the left and right subtrees of the current node.
        node.left, node.right = node.right, node.left
        # Push the (swapped) children so they get inverted too.
        if node.left:
            stack.append(node.left)
        if node.right:
            stack.append(node.right)
    return root


def invert_binary_tree_recursive(root: TreeNode) -> TreeNode:
    """Recursive DFS (preorder)."""
    # Base case: nothing to invert.
    if not root:
        return None
    # Swap the left and right subtrees of the current node.
    root.left, root.right = root.right, root.left
    # Recursively invert both subtrees.
    invert_binary_tree_recursive(root.left)
    invert_binary_tree_recursive(root.right)
    return root


# ---------------------------------------------------------------------------
# Helpers + tests (run: python invert_binary_tree.py)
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


def to_list(root):
    """Level-order list with None for gaps, trailing Nones trimmed."""
    if not root:
        return []
    out, queue = [], [root]
    while queue:
        node = queue.pop(0)
        if node:
            out.append(node.val)
            queue.append(node.left)
            queue.append(node.right)
        else:
            out.append(None)
    while out and out[-1] is None:
        out.pop()
    return out


if __name__ == "__main__":
    tests = [
        ([], []),                                   # empty tree
        ([1], [1]),                                 # single node
        ([1, 2, 3], [1, 3, 2]),                     # simple
        ([1, 2, 3, 4, 5, None, 6], [1, 3, 2, 6, None, 5, 4]),  # example
        ([1, 2, None, 3, None, 4], [1, None, 2, None, 3, None, 4]),  # left skewed
    ]
    for fn in (invert_binary_tree, invert_binary_tree_recursive):
        for values, expected in tests:
            result = to_list(fn(build(values)))
            assert result == expected, f"{fn.__name__}({values}) = {result}, expected {expected}"
    print("All tests passed")
