#!/usr/bin/env python3
"""Two-sum counting on a large set (Course 2, hash-based reasoning).

Counts how many values t in [-10000, 10000] can be written as x + y with
x and y two distinct values of the input file.

Method: sort the values once; for every value x, only y in the window
[-10000 - x, 10000 - x] can contribute, and that window is located with two
binary searches. Every pair actually found marks t = x + y in a 20001-entry
flag table; the answer is the number of marked targets. Because the marks
are idempotent, work is bounded by (number of near-cancelling pairs) plus
O(n log n) for the sort and window searches - roughly a second for the
1,000,000-value dataset with values spread over [-10^11, 10^11].

Default input: datasets/data/two-sum.txt (1,000,000 distinct integers).
"""

from __future__ import annotations

import argparse
from bisect import bisect_left, bisect_right
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_INPUT = REPO_ROOT / "datasets" / "data" / "two-sum.txt"
LOW, HIGH = -10000, 10000
SPAN = HIGH - LOW + 1


def count_targets(values: list, low: int = LOW, high: int = HIGH) -> int:
    """Number of t in [low, high] expressible as x + y, x and y distinct."""
    arr = sorted(values)
    flags = bytearray(high - low + 1)
    for x in arr:
        y_lo = low - x
        y_hi = high - x
        if y_hi < arr[0] or y_lo > arr[-1]:
            continue
        i = bisect_left(arr, y_lo)
        j = bisect_right(arr, y_hi, i)
        for k in range(i, j):
            y = arr[k]
            if y != x:
                flags[x + y - low] = 1
    return sum(flags)


def read_values(path: str) -> list:
    return [int(tok) for tok in Path(path).read_text().split()]


def main(argv=None) -> None:
    parser = argparse.ArgumentParser(description="Two-sum target counting")
    parser.add_argument("input", nargs="?", default=str(DEFAULT_INPUT),
                        help="file with one integer per line")
    args = parser.parse_args(argv)
    values = read_values(args.input)
    if len(values) != len(set(values)):
        raise ValueError("input values must be distinct")
    print(f"count: {count_targets(values)}")


if __name__ == "__main__":
    main()
