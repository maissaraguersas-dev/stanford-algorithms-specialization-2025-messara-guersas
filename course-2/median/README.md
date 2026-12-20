# Streaming Median with Two Heaps

Course 2 - Graph Search, Shortest Paths, and Data Structures

## Problem

Maintain the running median over a stream of 10,000 integers with a max-heap and a min-heap, and report the sum of the medians (raw and modulo 10,000).

## Files

- `solution.py` - the implementation (self-contained, standard library only)
- `test_median.py` - pytest suite: brute-force cross-checks, edge cases and dataset re-derivation
- README.md - this file

## Run

```bash
python3 course-2/median/solution.py [datasets/data/median.txt]
```

Without arguments the solver uses the default dataset listed above.

## Dataset

datasets/data/median.txt (10,000 integers in 0..10000) - generated deterministically by `datasets/generate.py` (see `datasets/README.md`).

## Answer

`datasets/answers/median.txt`:

```
total: 49468204
modulo-10000: 8204
```

## Complexity

O(log k) per insertion, O(n log n) total

## Written analysis

See `docs/analysis/median.md` for the full correctness argument, results
discussion and pitfalls.
