# Inversion Counting with Merge Sort

Course 1 - Divide and Conquer, Sorting and Searching, and Randomized Algorithms

## Problem

Count the inversions of a 100,000-integer permutation in O(n log n) by instrumenting merge sort: split inversions are detected during the merge step.

## Files

- `solution.py` - the implementation (self-contained, standard library only)
- inversions.cpp - C++17 port (12 ms, 33x faster; -Wall -Wextra -Werror clean)
- benchmark.md - Python vs C++ timings
- `test_inversions.py` - pytest suite: brute-force cross-checks, edge cases and dataset re-derivation
- README.md - this file

## Run

```bash
python3 course-1/inversions/solution.py [datasets/data/inversions.txt]
```

Without arguments the solver uses the default dataset listed above.

## Dataset

datasets/data/inversions.txt (permutation of 1..100000) - generated deterministically by `datasets/generate.py` (see `datasets/README.md`).

## Answer

`datasets/answers/inversions.txt`:

```
inversions: 2503240914
```

## Complexity

O(n log n) time, O(n) extra space

## Written analysis

See `docs/analysis/inversions.md` for the full correctness argument, results
discussion and pitfalls.
