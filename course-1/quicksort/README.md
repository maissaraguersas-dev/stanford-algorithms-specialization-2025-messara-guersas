# Quicksort Comparison Counting

Course 1 - Divide and Conquer, Sorting and Searching, and Randomized Algorithms

## Problem

Run in-place quicksort with three pivot rules - first element, last element, median-of-three - and count the comparisons each makes on 10,000 distinct integers.

## Files

- `solution.py` - the implementation (self-contained, standard library only)
- `test_quicksort.py` - pytest suite: brute-force cross-checks, edge cases and dataset re-derivation
- README.md - this file

## Run

```bash
python3 course-1/quicksort/solution.py [datasets/data/quicksort.txt]
```

Without arguments the solver uses the default dataset listed above.

## Dataset

datasets/data/quicksort.txt (10,000 distinct integers) - generated deterministically by `datasets/generate.py` (see `datasets/README.md`).

## Answer

`datasets/answers/quicksort.txt`:

```
first: 146558
last: 155588
median: 129697
```

## Complexity

O(n^2) worst case, O(n log n) expected; exactly m-1 comparisons per subarray of length m

## Written analysis

See `docs/analysis/quicksort.md` for the full correctness argument, results
discussion and pitfalls.
