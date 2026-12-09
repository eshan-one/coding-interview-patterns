# Widest Binary Tree Level

Pattern: Trees, level-order traversal (BFS)

## Problem

Given the root of a binary tree, return the width of its widest level.

The width of a level is the distance from its leftmost non-null node to its rightmost non-null node, counting the empty slots in between. It is not the number of nodes.

![Example tree with the width of each level](./images/problem.svg)

Output: `7`

Level 3 has only 4 nodes, but it runs from node 8 to node 14 with 3 empty slots in between, so its width is 7.

## Quick recall hack

**Trigger:** the question asks for width or distance and the empty spots count. That means you need to know where each node sits, so number the tree like an array.

![Three step recall card](./images/quick-recall.svg)

1. Index every node like a heap. Root is `0`, left child is `2i + 1`, right child is `2i + 2`.
2. Run a normal BFS, but put `(node, index)` in the queue.
3. For each level: first in the queue is leftmost, last popped is rightmost. Width is `rightmost - leftmost + 1`. Keep the max.

```
queue = [(root, 0)]
while queue:
    left = queue[0].index
    for each node in this level:
        push children with 2i+1 and 2i+2
        right = node.index
    best = max(best, right - left + 1)
```

Mistakes to avoid:
- Using `len(queue)` as the width. That counts nodes and ignores gaps.
- Subtracting before the loop ends. `rightmost` is only known after the whole level is popped.
- Returning the width of the last level. The widest level can be anywhere.

## Idea

If the tree were stored in an array, a node at position `i` would have its children at `2i + 1` and `2i + 2`. Missing nodes would still own a slot. So the number of slots between the leftmost and rightmost node of a level is just the difference of their indexes plus one. We never need to store the nulls, we only need the indexes.

![Child index rule](./images/index-rule.svg)

## Approach

1. If the tree is empty, return `0`.
2. Put `(root, 0)` in a queue.
3. For each level, read the index of the first node in the queue. That is `leftmost_index`.
4. Pop every node of the level. Push each child with its computed index. Remember the index of the last node popped as `rightmost_index`.
5. Update the answer with `rightmost_index - leftmost_index + 1`.
6. When the queue is empty, return the answer.

![The tree with array indexes](./images/indexing.svg)

## Code

```python
from collections import deque


def widest_binary_tree_level(root: TreeNode) -> int:
    if not root:
        return 0
    max_width = 0
    queue = deque([(root, 0)])  # (node, index) pairs
    while queue:
        level_size = len(queue)
        leftmost_index = queue[0][1]
        rightmost_index = leftmost_index
        for _ in range(level_size):
            node, i = queue.popleft()
            if node.left:
                queue.append((node.left, 2*i + 1))
            if node.right:
                queue.append((node.right, 2*i + 2))
            rightmost_index = i
        max_width = max(max_width, rightmost_index - leftmost_index + 1)
    return max_width
```

Full file with the `TreeNode` class and tests: [widest_binary_tree_level.py](./widest_binary_tree_level.py)

## Dry run

![Level by level walk](./images/bfs-walkthrough.svg)

| Level | Queue (value, index) | leftmost | rightmost | width | max_width |
|-------|----------------------|----------|-----------|-------|-----------|
| 0 | (1,0) | 0 | 0 | 1 | 1 |
| 1 | (2,1) (3,2) | 1 | 2 | 2 | 2 |
| 2 | (4,3) (5,4) (7,6) | 3 | 6 | 4 | 4 |
| 3 | (8,7) (9,8) (11,10) (14,13) | 7 | 13 | 7 | 7 |

## Complexity

- Time: `O(n)`. Each node is added to the queue and removed once.
- Space: `O(n)`. The queue holds one level at a time, and the last level of a balanced tree has about `n / 2` nodes.

## Edge cases

| Input | Result | Why |
|-------|--------|-----|
| `[]` | 0 | no nodes |
| `[1]` | 1 | one level, one node |
| `[1,2,3]` | 2 | full tree, widest level is the last |
| `[1,2,3,4,None,None,5]` | 4 | the two nodes on the last level sit at indexes 3 and 6 |
| `[1,2,None,3,None,4]` | 1 | left skewed, one node per level |
| `[1,None,2,None,3]` | 1 | right skewed, one node per level |
| `[1,2,3,4,5,6,7,8]` | 4 | the widest level is level 2, not the last |

## Another way: keep the indexes small

In Python the indexes can grow as large as needed, so the code above is fine. In Java, C++ or Go, a skewed tree about 64 levels deep pushes the index past what a 64 bit integer can hold, and the subtraction gives a wrong answer.

The fix is to rebase each level. Subtract the level's leftmost index from every index before computing the children:

```python
child_left = 2 * (i - leftmost_index) + 1
child_right = 2 * (i - leftmost_index) + 2
```

Indexes then stay within twice the width of a level, and the width formula still works. If an interviewer asks about overflow, this is the answer.

## Run it

```
python widest_binary_tree_level.py
```
