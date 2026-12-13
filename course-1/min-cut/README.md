# Karger Randomized Minimum Cut

Course 1 - Divide and Conquer, Sorting and Searching, and Randomized Algorithms

## Problem

Find the minimum cut of a 200-vertex graph with Karger's randomized contraction algorithm, repeating 12,000 seeded trials and reporting the best cut (independently verified against Stoer-Wagner in the test suite).

## Files

- `solution.py` - the implementation (self-contained, standard library only)
- `test_min-cut.py` - pytest suite: brute-force cross-checks, edge cases and dataset re-derivation
- README.md - this file

## Run

```bash
python3 course-1/min-cut/solution.py [datasets/data/min-cut.txt]
```

Without arguments the solver uses the default dataset listed above.

## Dataset

datasets/data/min-cut.txt (two dense clusters joined by a planted 14-edge bridge) - generated deterministically by `datasets/generate.py` (see `datasets/README.md`).

## Answer

`datasets/answers/min-cut.txt`:

```
min-cut: 14
```

## Complexity

O(m alpha(n)) per trial; O(n^2) trials for high probability

## Written analysis

See `docs/analysis/min-cut.md` for the full correctness argument, results
discussion and pitfalls.
