# Maximum Weight Independent Set on a Path Graph

Course 3 - Greedy Algorithms, Minimum Spanning Trees, and Dynamic Programming

## Problem

Find the maximum-weight independent set of a 1,000-node path with linear dynamic programming, reconstruct the chosen set, and report the indicator bits for vertices 1, 2, 3, 4, 17, 117, 517, 997.

## Files

- `solution.py` - the implementation (self-contained, standard library only)
- `test_mwis.py` - pytest suite: brute-force cross-checks, edge cases and dataset re-derivation
- README.md - this file

## Run

```bash
python3 course-3/mwis/solution.py [datasets/data/mwis.txt]
```

Without arguments the solver uses the default dataset listed above.

## Dataset

datasets/data/mwis.txt (1,000 weights) - generated deterministically by `datasets/generate.py` (see `datasets/README.md`).

## Answer

`datasets/answers/mwis.txt`:

```
total: 298212182
indicator: 10100000
```

## Complexity

O(n) time and space

## Written analysis

See `docs/analysis/mwis.md` for the full correctness argument, results
discussion and pitfalls.
