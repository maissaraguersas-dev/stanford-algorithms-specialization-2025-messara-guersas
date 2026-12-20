# Strongly Connected Components (Kosaraju)

Course 2 - Graph Search, Shortest Paths, and Data Structures

## Problem

Compute the five largest strongly connected components of three 8,000-vertex directed graphs using the two-pass Kosaraju algorithm with iterative DFS.

## Files

- `solution.py` - the implementation (self-contained, standard library only)
- scc.cpp - C++17 port (11 ms for all three graphs; -Wall -Wextra -Werror clean)
- benchmark.md - Python vs C++ timings
- `test_scc.py` - pytest suite: brute-force cross-checks, edge cases and dataset re-derivation
- README.md - this file

## Run

```bash
python3 course-2/scc/solution.py [datasets/data/scc-1.txt ...]
```

Without arguments the solver uses the default dataset listed above.

## Dataset

datasets/data/scc-1.txt, scc-2.txt, scc-3.txt (planted component sizes) - generated deterministically by `datasets/generate.py` (see `datasets/README.md`).

## Answer

`datasets/answers/scc.txt`:

```
scc-1: 4000,2000,1000,500,300
scc-2: 3000,2500,1500,700,200
scc-3: 5000,1500,800,400,200
```

## Complexity

O(n + m) time, O(n + m) space

## Written analysis

See `docs/analysis/scc.md` for the full correctness argument, results
discussion and pitfalls.
