# Karatsuba Multiplication

Course 1 - Divide and Conquer, Sorting and Searching, and Randomized Algorithms

## Problem

Multiply two 64-digit integers using Karatsuba's three-product recursion (O(n^1.585)), operating on digit strings without Python big-integer multiplication.

## Files

- `solution.py` - the implementation (self-contained, standard library only)
- `test_karatsuba.py` - pytest suite: brute-force cross-checks, edge cases and dataset re-derivation
- README.md - this file

## Run

```bash
python3 course-1/karatsuba/solution.py [datasets/data/karatsuba.txt]
```

Without arguments the solver uses the default dataset listed above.

## Dataset

datasets/data/karatsuba.txt (the two problem operands: first 64 digits of pi and e) - generated deterministically by `datasets/generate.py` (see `datasets/README.md`).

## Answer

`datasets/answers/karatsuba.txt`:

```
product: 8539734222673567065463550869546574495034888535765114961879601127067743044893204848617875072216249073013374895871952806582723184
```

## Complexity

O(n^log2 3) ~ O(n^1.585) digit operations

## Written analysis

See `docs/analysis/karatsuba.md` for the full correctness argument, results
discussion and pitfalls.
