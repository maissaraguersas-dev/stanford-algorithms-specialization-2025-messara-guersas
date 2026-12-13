# 2-SAT via Strongly Connected Components

Course 4 - NP-Complete Problems

## Problem

Decide satisfiability of six 2-CNF formulas (up to 20,000 variables) exactly: a formula is satisfiable iff no variable shares an SCC with its negation in the implication graph; satisfying assignments are verified clause by clause.

## Files

- `solution.py` - the implementation (self-contained, standard library only)
- `test_two-sat.py` - pytest suite: brute-force cross-checks, edge cases and dataset re-derivation
- README.md - this file

## Run

```bash
python3 course-4/two-sat/solution.py [datasets/data/two-sat-1.txt ...]
```

Without arguments the solver uses the default dataset listed above.

## Dataset

datasets/data/two-sat-1.txt .. two-sat-6.txt (labels planted 1,0,1,0,1,1) - generated deterministically by `datasets/generate.py` (see `datasets/README.md`).

## Answer

`datasets/answers/two-sat.txt`:

```
two-sat-1: 1
two-sat-2: 0
two-sat-3: 1
two-sat-4: 0
two-sat-5: 1
two-sat-6: 1
```

## Complexity

O(n + m) - linear, unlike Papadimitriou's randomized local search

## Written analysis

See `docs/analysis/two-sat.md` for the full correctness argument, results
discussion and pitfalls.
