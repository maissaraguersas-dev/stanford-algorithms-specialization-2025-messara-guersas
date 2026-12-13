# Minimum Vertex Cover (Reductions + Branch and Bound)

Course 4 - NP-Complete Problems

## Problem

Compute exact minimum vertex covers for three graphs using safe reductions (isolated vertices, degree-1 neighbourhoods) plus branch-and-bound with a greedy maximal-matching lower bound; bipartite instances are cross-checked against Konig's theorem.

## Files

- `solution.py` - the implementation (self-contained, standard library only)
- `test_vertex-cover.py` - pytest suite: brute-force cross-checks, edge cases and dataset re-derivation
- README.md - this file

## Run

```bash
python3 course-4/vertex-cover/solution.py [datasets/data/vc-1.txt ...]
```

Without arguments the solver uses the default dataset listed above.

## Dataset

datasets/data/vc-1.txt (general), vc-2.txt (bipartite), vc-3.txt (two 25-cliques + sparse remainder) - generated deterministically by `datasets/generate.py` (see `datasets/README.md`).

## Answer

`datasets/answers/vertex-cover.txt`:

```
vc-1: 88
vc-2: 99
vc-3: 125
```

## Complexity

exponential worst case; matching lower bound prunes the search tree hard

## Written analysis

See `docs/analysis/vertex-cover.md` for the full correctness argument, results
discussion and pitfalls.
