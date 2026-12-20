# All-Pairs Shortest Paths (Johnson)

Course 4 - NP-Complete Problems

## Problem

Report the minimum over all pairs of shortest-path distances for three 1,000-vertex graphs with negative edges, or NULL when a negative cycle exists - computed with Johnson's algorithm (Bellman-Ford reweighting plus n Dijkstras), with Floyd-Warshall implemented as the test-suite oracle.

## Files

- `solution.py` - the implementation (self-contained, standard library only)
- `test_apsp.py` - pytest suite: brute-force cross-checks, edge cases and dataset re-derivation
- README.md - this file

## Run

```bash
python3 course-4/apsp/solution.py [datasets/data/apsp-1.txt ...]
```

Without arguments the solver uses the default dataset listed above.

## Dataset

datasets/data/apsp-1.txt (all positive), apsp-2.txt (negative edges, no cycle), apsp-3.txt (planted negative cycle) - generated deterministically by `datasets/generate.py` (see `datasets/README.md`).

## Answer

`datasets/answers/apsp.txt`:

```
apsp-1: 1
apsp-2: -74954
apsp-3: NULL
```

## Complexity

O(n m + n m log n); Floyd-Warshall reference O(n^3)

## Written analysis

See `docs/analysis/apsp.md` for the full correctness argument, results
discussion and pitfalls.
