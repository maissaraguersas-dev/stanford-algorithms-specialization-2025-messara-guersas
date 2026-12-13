#!/usr/bin/env python3
"""Inversion counting via merge sort (Course 1, Divide & Conquer).

Counts the number of inversions in an array: pairs (i, j) with i < j and
a[i] > a[j]. A modified merge sort computes the count in O(n log n): during
each merge, when an element of the right half is taken while elements remain
in the left half, exactly (remaining left elements) inversions are created,
and every inversion is counted by exactly one of the log n merge levels.

Recursion depth is ceil(log2 n) (~17 for n = 100,000), far below Python's
default recursion limit. The default input is datasets/data/inversions.txt
(100,000 integers forming a permutation of 1..100000).

A C++17 port of this algorithm lives in inversions.cpp; see benchmark.md.
"""

from __future__ import annotations

import argparse
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_INPUT = REPO_ROOT / "datasets" / "data" / "inversions.txt"


def _merge_count(left: list, right: list) -> tuple[list, int]:
    out = []
    inv = 0
    i = j = 0
    len_left = len(left)
    while i < len_left and j < len(right):
        if left[i] <= right[j]:
            out.append(left[i])
            i += 1
        else:
            out.append(right[j])
            inv += len_left - i
            j += 1
    out.extend(left[i:])
    out.extend(right[j:])
    return out, inv


def count_inversions(a: list) -> tuple[list, int]:
    """Return (sorted array, number of inversions)."""
    if len(a) <= 1:
        return list(a), 0
    mid = len(a) // 2
    left, x = count_inversions(a[:mid])
    right, y = count_inversions(a[mid:])
    merged, z = _merge_count(left, right)
    return merged, x + y + z


def read_values(path: str) -> list:
    return [int(tok) for tok in Path(path).read_text().split()]


def main(argv=None) -> None:
    parser = argparse.ArgumentParser(description="Count inversions with merge sort")
    parser.add_argument("input", nargs="?", default=str(DEFAULT_INPUT),
                        help="file with one integer per line")
    args = parser.parse_args(argv)
    values = read_values(args.input)
    merged, inversions = count_inversions(values)
    assert merged == sorted(values), "self-check: merge sort failed to sort"
    print(f"inversions: {inversions}")


if __name__ == "__main__":
    main()
