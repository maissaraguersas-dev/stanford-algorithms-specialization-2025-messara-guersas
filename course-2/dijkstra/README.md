# Shortest Path Distances (Heap Dijkstra)

Course 2 - Graph Search, Shortest Paths, and Data Structures

## Problem

Compute single-source shortest-path distances from vertex 1 with a binary-heap Dijkstra and report distances to the ten assignment targets (unreachable = 1000000).

## Files

- `solution.py` - the implementation (self-contained, standard library only)
- dijkstra.cpp - C++17 port (2.4 ms; -Wall -Wextra -Werror clean)
- benchmark.md - Python vs C++ timings
- `test_dijkstra.py` - pytest suite: brute-force cross-checks, edge cases and dataset re-derivation
- README.md - this file

## Run

```bash
python3 course-2/dijkstra/solution.py [datasets/data/dijkstra.txt]
```

Without arguments the solver uses the default dataset listed above.

## Dataset

datasets/data/dijkstra.txt (200 vertices, ~2500 edges) - generated deterministically by `datasets/generate.py` (see `datasets/README.md`).

## Answer

`datasets/answers/dijkstra.txt`:

```
distances: 2543,11701,2508,6695,2875,5367,3955,2661,4044,2027
```

## Complexity

O(m log n) with lazy deletion

## Written analysis

See `docs/analysis/dijkstra.md` for the full correctness argument, results
discussion and pitfalls.
