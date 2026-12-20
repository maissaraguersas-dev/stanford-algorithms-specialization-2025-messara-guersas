# Max-Spacing k-Clustering

Course 3 - Greedy Algorithms, Minimum Spanning Trees, and Dynamic Programming

## Problem

Cluster 500 vertices into k = 4 clusters maximizing the spacing (the cheapest edge crossing the partition) via Kruskal stopped at k clusters.

## Files

- `solution.py` - the implementation (self-contained, standard library only)
- `test_clustering.py` - pytest suite: brute-force cross-checks, edge cases and dataset re-derivation
- README.md - this file

## Run

```bash
python3 course-3/clustering/solution.py [datasets/data/clustering.txt]
```

Without arguments the solver uses the default dataset listed above.

## Dataset

datasets/data/clustering.txt (500 vertices in 4 well-separated planar blobs) - generated deterministically by `datasets/generate.py` (see `datasets/README.md`).

## Answer

`datasets/answers/clustering.txt`:

```
max-spacing: 943
```

## Complexity

O(m log m) for the edge sort plus union-find merges

## Written analysis

See `docs/analysis/clustering.md` for the full correctness argument, results
discussion and pitfalls.
