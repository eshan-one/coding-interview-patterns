# Coding Interview Patterns

My solutions to coding interview problems, grouped by pattern. Most problems come from ByteByteGo's *Coding Interview Patterns*.

Each problem has a README that explains the idea, shows a flowchart and a dry run, and lists time and space complexity. The solution is in Python next to it.

## Structure

```
Pattern/
└── Problem-Name/
    ├── README.md
    └── problem_name.py
```

Some older problems are a single file instead of a folder.

## Problems

| Pattern | Problems |
| --- | --- |
| Two Pointers | Pair Sum (Sorted) |
| Hash Maps and Sets | Verify Sudoku Board |
| Binary Search | Cutting Wood, Find Target in Rotated Array, First and Last Occurrences |
| Trees | [Invert Binary Tree](./Trees/Invert-Binary-Tree) |

## Running a solution

```bash
cd Trees/Invert-Binary-Tree
python invert_binary_tree.py
```

The file runs its own tests and prints `All tests passed`.

## Notes

I add one problem at a time and will keep adding patterns (linked lists, stacks, heaps, graphs, backtracking, dynamic programming). If you spot a mistake or a clearer way to explain something, open an issue or a PR.
