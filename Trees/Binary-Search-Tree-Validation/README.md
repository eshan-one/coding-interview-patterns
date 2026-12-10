# Binary Search Tree Validation

Pattern: Trees, DFS (recursion) with bounds passed down

## Problem

Given the root of a binary tree, return `True` if it is a valid binary search tree (BST), otherwise `False`.

In a valid BST, every node is larger than all values in its left subtree and smaller than all values in its right subtree. Equal values are not allowed.

![Example tree that is not a valid BST](./images/problem.svg)

Output: `False`

## Quick recall hack

**Trigger:** "is this a BST?" The trap is checking each node only against its parent. That passes here, because 6 is fine next to 2, but 6 sits in the left subtree of 5 and is bigger than 5. So each node has to be checked against a range, not a single neighbour.

![Three step recall card](./images/quick-recall.svg)

1. Give each node a range. The root starts with `(-inf, +inf)`.
2. Pass it down. Going left, the node's value becomes the new upper limit. Going right, it becomes the new lower limit.
3. Null is `True`. A value outside its range is `False`. Otherwise both sides must be `True`.

```
check(node, low, high):
    if node is null:           return True
    if not low < node < high:  return False
    return check(left, low, node) and check(right, node, high)
```

Mistakes to avoid:
- Comparing only with the parent. Violations can come from any ancestor.
- Using `<=` in the range check. Equal values are invalid, so both comparisons are strict.
- Starting the root with real limits. It has none, so use infinities (or `None` checks).
- Treating null as invalid. An empty subtree is always fine.

## Idea

Every node has a range of values it is allowed to hold, and that range is decided by its ancestors. The root can be anything. Once you step left from a node with value `v`, everything below must be smaller than `v`. Once you step right, everything below must be larger than `v`. So the range narrows by one side at each step down, and the check at each node is just "am I inside my range?"

![Allowed range for every node](./images/bounds.svg)

## Approach

1. Call a helper on the root with bounds `-inf` and `+inf`.
2. In the helper, an empty node returns `True`.
3. If the node's value is not strictly between the bounds, return `False`.
4. Recurse left with the same lower bound and the node's value as the upper bound. If that is `False`, return `False` right away.
5. Recurse right with the node's value as the lower bound and the same upper bound. Return its result.

## Recursive demonstration

How can a call stop in the middle of a function, run another call, and then carry on? Each call gets its own frame on the call stack. The frame stores that call's node, its two bounds and the line it is currently on. When a call makes a recursive call, its frame stays on the stack, paused at that line. When the inner call returns, its frame is removed and the paused call continues on the next line with the value it received.

Here is the example tree, one call at a time. The newest call is at the top of the stack.

![Call stack in four steps](./images/recursion-trace.svg)

After step 4 the stack unwinds. The call for 6 returned `False`, so the call for 2 returns `False` at its right-side check, and the call for 5 returns `False` at its left-side check. The right half of the tree is never touched.

![Return values moving up to the root](./images/bubble-up.svg)

Same thing on a valid tree, `[2, 1, 3]`. Each line is one call, indented by depth:

```
check(2, -inf, +inf)     in range, go left
  check(1, -inf, 2)      in range, both children null -> True
  check(3, 2, +inf)      in range, both children null -> True
-> True
```

## Code

```python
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
```

Full file with the `TreeNode` class, the in-order version and tests: [binary_search_tree_validation.py](./binary_search_tree_validation.py)

## Dry run

Example tree `[5, 2, 7, 1, 6, 7, 9]`:

| Call | Node | Lower | Upper | Check | Result |
|------|------|-------|-------|-------|--------|
| 1 | 5 | -inf | +inf | inside, go left | waits |
| 2 | 2 | -inf | 5 | inside, go left | waits |
| 3 | 1 | -inf | 2 | inside, children null | True |
| 4 | 6 | 2 | 5 | 6 is not below 5 | False |
| | 2 | | | right side was False | False |
| | 5 | | | left side was False | False |

Nodes 7, 7 and 9 are never visited.

## Complexity

- Time: `O(n)`. Each node is visited at most once, and it stops early at the first violation.
- Space: `O(h)` for the call stack, where `h` is the height. That is `O(log n)` for a balanced tree and `O(n)` for a tree that is a straight line.

## Edge cases

| Input | Result | Why |
|-------|--------|-----|
| `[]` | True | an empty tree has nothing to break |
| `[1]` | True | a single node is always valid |
| `[2,2,2]` | False | equal values are not allowed |
| `[5,None,5]` | False | the right child must be strictly larger |
| `[10,5,15,None,None,6,20]` | False | 6 is a fine left child of 15, but it is in the right subtree of 10 and is smaller than 10 |
| `[5,1,4,None,None,3,6]` | False | the right child 4 is smaller than 5 |
| `[3,2,None,4]` | False | 4 is on the left of 3 but not below 2 |
| `[-5,-10,0]` | True | negative values work the same |

Python's default recursion limit is about 1000 calls. A straight-line tree deeper than that raises `RecursionError`, so for very deep trees use the in-order version below, which uses an explicit stack.

## Another way: in-order traversal

Visiting a BST in-order (left, node, right) gives values in strictly increasing order. So walk the tree in-order, remember the previous value, and return `False` as soon as a value is not bigger than the one before it.

```python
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
```

Same `O(n)` time and `O(h)` space. The bounds version is the one to learn first because the same idea of passing a range down comes up in other tree problems. The in-order version is easy to remember and avoids recursion.

## Run it

```
python binary_search_tree_validation.py
```
