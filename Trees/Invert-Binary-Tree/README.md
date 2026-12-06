# Invert Binary Tree

> **Pattern:** Tree Traversal (DFS, preorder) · **Difficulty:** Easy · **Source:** ByteByteGo Coding Patterns

## Problem Statement

Invert a binary tree and return its root.

Inverting a binary tree means swapping the **left** and **right** children of **every** node in the tree.

### Example

```
Input:                    Output:

        1                         1
       / \                       / \
      2   3                     3   2
     / \   \                   /   / \
    4   5   6                 6   5   4
```

Same tree as a diagram:

```mermaid
graph TD
    subgraph Before
        A1((1)) --> A2((2))
        A1 --> A3((3))
        A2 --> A4((4))
        A2 --> A5((5))
        A3 --> A6((6))
    end
    subgraph After
        B1((1)) --> B3((3))
        B1 --> B2((2))
        B3 --> B6((6))
        B2 --> B5((5))
        B2 --> B4((4))
    end
```

> In the output, the whole tree looks like a **mirror image** of the input.

---

## Key Insight

Inverting the tree = **swapping the children at every node**.

If we visit each node once and swap its two children, the whole tree gets inverted. The visiting order does not matter, as long as **no node is skipped**.

```
Swap at one node:

    node               node
    /  \      ->       /  \
   L    R             R    L
```

So the problem reduces to: **traverse the tree + swap at each node.**

---

## Approach 1: Iterative DFS (Stack)

1. If the tree is empty, return `None`.
2. Push `root` onto a stack.
3. While the stack is not empty:
   - Pop a node.
   - Swap its `left` and `right`.
   - Push its children (if they exist) so they get processed later.
4. Return `root`.

### Flowchart

```mermaid
flowchart TD
    S([Start]) --> E{root is None?}
    E -- Yes --> R0([Return None])
    E -- No --> P[stack = root]
    P --> W{stack empty?}
    W -- Yes --> R1([Return root])
    W -- No --> POP[Pop a node from stack]
    POP --> SW[Swap node.left and node.right]
    SW --> PL{node.left exists?}
    PL -- Yes --> PUSHL[Push node.left]
    PL -- No --> PR
    PUSHL --> PR{node.right exists?}
    PR -- Yes --> PUSHR[Push node.right]
    PR -- No --> W
    PUSHR --> W
```

### Code

```python
def invert_binary_tree(root: TreeNode) -> TreeNode:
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
```

---

## Approach 2: Recursive DFS

1. **Base case:** if the node is `None`, there is nothing to invert, so return `None`.
2. **Recursive case:** swap `left` and `right`, then invert both subtrees.

### Flowchart

```mermaid
flowchart TD
    S([invert node]) --> B{node is None?}
    B -- Yes --> R0([Return None])
    B -- No --> SW[Swap node.left and node.right]
    SW --> L[invert node.left]
    L --> RR[invert node.right]
    RR --> R1([Return node])
```

### Code

```python
def invert_binary_tree_recursive(root: TreeNode) -> TreeNode:
    # Base case: nothing to invert.
    if not root:
        return None
    # Swap the left and right subtrees of the current node.
    root.left, root.right = root.right, root.left
    # Recursively invert both subtrees.
    invert_binary_tree_recursive(root.left)
    invert_binary_tree_recursive(root.right)
    return root
```

---

## Dry Run (Iterative)

Input tree: `1 → (2 → (4, 5), 3 → (None, 6))`

```
Start: stack = [1]
```

| Step | Pop | Swap result at this node | Push | Stack after |
| ---- | --- | ------------------------ | ---- | ----------- |
| 1 | `1` | left=`3`, right=`2` | `3`, `2` | `[3, 2]` |
| 2 | `2` | left=`5`, right=`4` | `5`, `4` | `[3, 5, 4]` |
| 3 | `4` | leaf, nothing to swap | none | `[3, 5]` |
| 4 | `5` | leaf, nothing to swap | none | `[3]` |
| 5 | `3` | left=`6`, right=`None` | `6` | `[6]` |
| 6 | `6` | leaf, nothing to swap | none | `[]` |

Stack is empty, so we are done.

```
Final tree:

        1
       / \
      3   2
     /   / \
    6   5   4
```

---

## Complexity

| | Complexity | Why |
| --- | --- | --- |
| **Time** | **O(n)** | Every node is visited exactly once, and a swap is O(1). |
| **Space** | **O(h)** → O(n) worst case | `h` = tree height. Stack (iterative) or call stack (recursive) holds at most one root-to-leaf path's worth of work. Balanced tree: O(log n). Skewed tree: O(n). |

---

## Edge Cases

| Case | Input | Output |
| --- | --- | --- |
| Empty tree | `None` | `None` |
| Single node | `1` | `1` |
| Only left children (skewed) | `1 → 2 → 3` going left | `1 → 2 → 3` going right |
| Only one child at a node | `3 → (None, 6)` | `3 → (6, None)` |
| Perfect tree | `1 → (2, 3)` | `1 → (3, 2)` |

---

## Key Takeaways

1. **Swap at every node** is the whole solution. Do not forget any node.
2. Both approaches are **DFS (preorder)**: handle the node first (swap), then go to its children.
3. **Iterative vs recursive:** same time and space order. Iterative avoids recursion-depth limits on very deep (skewed) trees, recursive is shorter and easier to read.
4. BFS with a queue also works. The order of visiting does not matter here.
5. Common pitfall: writing `node.left = node.right` then `node.right = node.left` loses the original left child. Use a tuple swap (`node.left, node.right = node.right, node.left`) or a temp variable.

---

## Files

- [`invert_binary_tree.py`](./invert_binary_tree.py): iterative + recursive solution, with tests (`python invert_binary_tree.py`)

## References

- **Pattern:** Tree Traversal, DFS (preorder)
- **Difficulty:** Easy
- **Source:** ByteByteGo Coding Patterns
- **Related Problems:** Same Tree, Symmetric Tree, Maximum Depth of Binary Tree
