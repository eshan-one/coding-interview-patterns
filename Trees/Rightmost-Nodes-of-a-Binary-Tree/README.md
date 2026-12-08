# Rightmost Nodes of a Binary Tree

Pattern: Tree Traversal (BFS, level order) · Difficulty: Medium · Source: ByteByteGo Coding Interview Patterns

## Problem

Return an array containing the values of the rightmost nodes at each level of a binary tree.

![A binary tree with the last node of each level highlighted: 1, 3, 6 and 11](./images/problem.svg)

```
Input:  root = [1, 2, 3, 4, 5, 6, None, 8, 9, None, 11]
Output: [1, 3, 6, 11]
```

Look at level 2. The rightmost node there is 6, and 6 is a left child (3 has no right child). So "rightmost" means the last node on the level, not a right child.

## Idea

Go through the tree one level at a time. The last node you reach on each level is the rightmost one, so record it and move on. A queue gives you the nodes level by level, and the only thing you need to know is where one level ends and the next begins.

## Approach

1. If the tree is empty, return `[]`.
2. Put the root in a queue.
3. At the start of each level, save `level_size = len(queue)`. This is how many nodes are on the current level.
4. Pop exactly `level_size` nodes. For each node, add its left and right children to the queue. They belong to the next level.
5. When `i == level_size - 1`, this is the last node of the level. Append its value to `res`.
6. Repeat until the queue is empty, then return `res`.

### Level by level

Purple is the last node of the level. Its value is what goes into `res`.

![The queue at the start of each level, the level size, and the result so far](./images/bfs-walkthrough.svg)

### Why `level_size` is saved first

While you pop a level, its children are being added to the same queue. So `len(queue)` changes as you go. Saving the size at the start is what marks the end of the current level.

![Popping level 1: nodes 2 and 3 are popped while 4, 5 and 6 are added behind them](./images/level-size.svg)

## Code

```python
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
```

The full file, with a `TreeNode` class and tests, is [`rightmost_nodes_of_a_binary_tree.py`](./rightmost_nodes_of_a_binary_tree.py).

## Dry run

Input: `[1, 2, 3, 4, 5, 6, None, 8, 9, None, 11]`

| Level | Queue at start | `level_size` | Last node (`i = size - 1`) | `res` after |
| --- | --- | --- | --- | --- |
| 0 | `[1]` | 1 | 1 | `[1]` |
| 1 | `[2, 3]` | 2 | 3 | `[1, 3]` |
| 2 | `[4, 5, 6]` | 3 | 6 | `[1, 3, 6]` |
| 3 | `[8, 9, 11]` | 3 | 11 | `[1, 3, 6, 11]` |

After level 3 the queue is empty, so the loop ends and the function returns `[1, 3, 6, 11]`.

## Complexity

- **Time: O(n).** Every node is added to the queue once and popped once.
- **Space: O(n).** The queue holds one level at a time. The widest level of a complete tree is about n / 2 nodes.

## Edge cases

| Case | Input | Output |
| --- | --- | --- |
| Empty tree | `[]` | `[]` |
| Single node | `[1]` | `[1]` |
| Full tree | `[1, 2, 3]` | `[1, 3]` |
| Skewed to the left | `[1, 2, None, 3, None, 4]` | `[1, 2, 3, 4]` |
| Skewed to the right | `[1, None, 2, None, 3]` | `[1, 2, 3]` |
| Last node on a level is a left child | `[1, 2, 3, 4]` | `[1, 3, 4]` |
| Left side goes deeper than the right | `[1, 2, 3, None, 5, None, 6, 7]` | `[1, 3, 6, 7]` |

## Another way

A depth-first version also works: visit the right child before the left, and record a node the first time you reach a new depth. It uses the same O(n) time, and the recursion depth is the height of the tree. The BFS version is easier to explain because the levels are explicit.

## Run it

```bash
python rightmost_nodes_of_a_binary_tree.py
```

It runs its own tests and prints `All tests passed`.
