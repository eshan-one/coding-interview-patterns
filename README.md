# Coding Interview Patterns

My solutions to coding interview problems, grouped by pattern. Most problems come from ByteByteGo's *Coding Interview Patterns*.

## Problem

There are hundreds of interview problems, and memorizing solutions one at a time doesn't carry over to the next problem. When I solve something I've "seen", I can usually write it. When the problem is new, I get stuck, because I remembered the answer and not the reason it works. The approach primarily is important.

## Why it matters

Interviews keep reusing a small set of ideas: two pointers, binary search, hash maps, tree traversal, and a few more. If you can recognize which one a problem is asking for, a new problem becomes a variation of one you have already solved.

Writing each solution up forces me to explain why it works, not just that it passes. That explanation is what I need on the day.

## How it works

Problems are grouped by pattern. Each problem has a folder with two files:

```
Pattern/
└── Problem-Name/
    ├── README.md        problem, idea, flowchart, dry run, complexity, edge cases
    └── problem_name.py  the solution, with tests
```

The README follows the same order every time, so a problem is quick to re-read before an interview.

| Pattern | Problems |
| --- | --- |
| Two Pointers | Pair Sum (Sorted) |
| Hash Maps and Sets | Verify Sudoku Board |
| Binary Search | [Cutting Wood](./Binary%20Search/Cutting-Wood), [Find Target in Rotated Array](./Binary%20Search/Find-Target-in-Rotated-Array), [First and Last Occurrences](./Binary%20Search/First-and-Last-Occurrences) |
| Trees | [Invert Binary Tree](./Trees/Invert-Binary-Tree), [Rightmost Nodes of a Binary Tree](./Trees/Rightmost-Nodes-of-a-Binary-Tree), [Widest Binary Tree Level](./Trees/Widest-Binary-Tree-Level), [Binary Search Tree Validation](./Trees/Binary-Search-Tree-Validation) |

Some older problems are a single file instead of a folder. I add one problem at a time.

## Live link

There is no separate site. GitHub renders each problem's README, flowcharts included, so the folder page is the live version. A good one to start with:

[Trees / Invert Binary Tree](https://github.com/eshan-one/coding-interview-patterns/tree/main/Trees/Invert-Binary-Tree)

## How to run it

You need Python 3.

```bash
git clone https://github.com/eshan-one/coding-interview-patterns.git
cd coding-interview-patterns/Trees/Invert-Binary-Tree
python invert_binary_tree.py
```

The file runs its own tests and prints `All tests passed`. Other solutions run the same way, with `python <file>.py` from inside their folder.

If you spot a mistake or a clearer way to explain something, open an issue or a PR.
