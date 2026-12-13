# Traveling Salesman (Nearest Neighbor + 2-opt)

Course 4 - NP-Complete Problems

## Problem

Construct a TSP tour through 2,000 cities of the unit square with a nearest-neighbor pass and a candidate-list 2-opt local search, reporting both tour lengths.

## Files

- `solution.py` - the implementation (self-contained, standard library only)
- `test_tsp.py` - pytest suite: brute-force cross-checks, edge cases and dataset re-derivation
- README.md - this file

## Run

```bash
python3 course-4/tsp/solution.py [datasets/data/tsp.txt]
```

Without arguments the solver uses the default dataset listed above.

## Dataset

datasets/data/tsp.txt (2,000 uniform points in [0,1]^2) - generated deterministically by `datasets/generate.py` (see `datasets/README.md`).

## Answer

`datasets/answers/tsp.txt`:

```
nearest-neighbor: 41.0899
2-opt: 35.7990
```

## Complexity

NN O(n^2); 2-opt O(n^2) per full pass, restricted to 10 nearest candidates

## Written analysis

See `docs/analysis/tsp.md` for the full correctness argument, results
discussion and pitfalls.
