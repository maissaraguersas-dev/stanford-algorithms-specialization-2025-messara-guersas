# Huffman Codes

Course 3 - Greedy Algorithms, Minimum Spanning Trees, and Dynamic Programming

## Problem

Build the optimal prefix-free binary code for 1,000 symbols with Huffman's greedy and report the minimum and maximum codeword lengths.

## Files

- `solution.py` - the implementation (self-contained, standard library only)
- `test_huffman.py` - pytest suite: brute-force cross-checks, edge cases and dataset re-derivation
- README.md - this file

## Run

```bash
python3 course-3/huffman/solution.py [datasets/data/huffman.txt]
```

Without arguments the solver uses the default dataset listed above.

## Dataset

datasets/data/huffman.txt (1,000 weights floor(10^9/i)) - generated deterministically by `datasets/generate.py` (see `datasets/README.md`).

## Answer

`datasets/answers/huffman.txt`:

```
min-length: 3
max-length: 13
```

## Complexity

O(n log n) heap merges

## Written analysis

See `docs/analysis/huffman.md` for the full correctness argument, results
discussion and pitfalls.
