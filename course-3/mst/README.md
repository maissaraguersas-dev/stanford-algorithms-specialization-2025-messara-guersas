# Minimum Spanning Tree (Prim and Kruskal)

Course 3 - Greedy Algorithms, Minimum Spanning Trees, and Dynamic Programming

## Problem

Compute the total weight of a minimum spanning tree of a 500-vertex graph twice - binary-heap Prim and union-find Kruskal - and assert both agree.

## Files

- `solution.py` - the implementation (self-contained, standard library only)
- `test_mst.py` - pytest suite: brute-force cross-checks, edge cases and dataset re-derivation
- README.md - this file

## Run

```bash
python3 course-3/mst/solution.py [datasets/data/mst.txt]
```

Without arguments the solver uses the default dataset listed above.

## Dataset

datasets/data/mst.txt (500 vertices, 2499 edges) - generated deterministically by `datasets/generate.py` (see `datasets/README.md`).

## Answer

`datasets/answers/mst.txt`:

```
weight: 59490511
```

## Complexity

Prim O(m log n); Kruskal O(m log m + m alpha(n))

## Written analysis

See `docs/analysis/mst.md` for the full correctness argument, results
discussion and pitfalls.
