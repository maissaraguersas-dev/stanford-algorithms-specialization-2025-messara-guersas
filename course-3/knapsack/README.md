# 0/1 Knapsack (Small and Large Instances)

Course 3 - Greedy Algorithms, Minimum Spanning Trees, and Dynamic Programming

## Problem

Solve 0/1 knapsack exactly with the rolling one-dimensional DP: pure Python for the 100-item / capacity-10,000 instance, and the same recurrence vectorized with numpy for the 2,000-item / capacity-2,000,000 instance.

## Files

- `solution.py` - the implementation (self-contained, standard library only, with numpy vectorizing the large instance)
- `test_knapsack.py` - pytest suite: brute-force cross-checks, edge cases and dataset re-derivation
- README.md - this file

## Run

```bash
python3 course-3/knapsack/solution.py [datasets/data/knapsack-small.txt]
```

Without arguments the solver uses the default dataset listed above.

## Dataset

datasets/data/knapsack-small.txt, knapsack-big.txt - generated deterministically by `datasets/generate.py` (see `datasets/README.md`).

## Answer

`datasets/answers/knapsack-small.txt, knapsack-big.txt`:

```
optimal-value: 194949
optimal-value: 67823
```

## Complexity

O(n W) time, O(W) space (W = capacity)

## Written analysis

See `docs/analysis/knapsack.md` for the full correctness argument, results
discussion and pitfalls.
