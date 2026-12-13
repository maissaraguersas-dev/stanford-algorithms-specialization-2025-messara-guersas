# Two-Sum Target Counting

Course 2 - Graph Search, Shortest Paths, and Data Structures

## Problem

Count how many t in [-10000, 10000] can be written as x + y with x, y distinct values of a 1,000,000-value file, using sorting plus binary-searched windows.

## Files

- `solution.py` - the implementation (self-contained, standard library only)
- `test_two-sum.py` - pytest suite: brute-force cross-checks, edge cases and dataset re-derivation
- README.md - this file

## Run

```bash
python3 course-2/two-sum/solution.py [datasets/data/two-sum.txt]
```

Without arguments the solver uses the default dataset listed above.

## Dataset

datasets/data/two-sum.txt (1,000,000 distinct values in [-10^11, 10^11]) - generated deterministically by `datasets/generate.py` (see `datasets/README.md`).

## Answer

`datasets/answers/two-sum.txt`:

```
count: 18415
```

## Complexity

O(n log n) sort plus O(n log n + pairs) scan

## Written analysis

See `docs/analysis/two-sum.md` for the full correctness argument, results
discussion and pitfalls.
