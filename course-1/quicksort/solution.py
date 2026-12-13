#!/usr/bin/env python3
"""Quicksort comparison counting (Course 1, Divide & Conquer).

Runs in-place quicksort exactly as specified in the programming assignment
and counts the number of comparisons between the pivot and other elements
under three pivot rules:

  first  - always use the first element of the subarray,
  last   - always use the last element,
  median - use the median of the first, middle and last elements, where the
           middle element sits at position floor((len-1)/2) of the subarray
           (0-based). Ties are resolved to the earliest of the three
           positions that carries the median value.

Every recursive call on a subarray of length m performs exactly m - 1
comparisons, so the total count depends only on which pivots are chosen.
The default input is datasets/data/quicksort.txt (10,000 distinct integers).
"""

from __future__ import annotations

import argparse
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_INPUT = REPO_ROOT / "datasets" / "data" / "quicksort.txt"
RULES = ("first", "last", "median")


def choose_pivot(a: list, lo: int, hi: int, rule: str) -> int:
    """Index of the pivot to use for a[lo..hi] under the given rule."""
    if rule == "first":
        return lo
    if rule == "last":
        return hi
    if rule == "median":
        mid = (lo + hi) // 2
        target = sorted((a[lo], a[mid], a[hi]))[1]
        for idx in (lo, mid, hi):
            if a[idx] == target:
                return idx
    raise ValueError(f"unknown pivot rule: {rule}")


def quicksort(a: list, rule: str) -> tuple[list, int]:
    """Sort a copy of a and return (sorted list, comparison count)."""
    a = list(a)
    count = _sort(a, 0, len(a) - 1, rule)
    return a, count


def _sort(a: list, lo: int, hi: int, rule: str) -> int:
    if lo >= hi:
        return 0
    p = choose_pivot(a, lo, hi, rule)
    a[lo], a[p] = a[p], a[lo]
    pivot = a[lo]
    i = lo + 1
    for j in range(lo + 1, hi + 1):
        if a[j] < pivot:
            a[i], a[j] = a[j], a[i]
            i += 1
    a[lo], a[i - 1] = a[i - 1], a[lo]
    return (hi - lo) + _sort(a, lo, i - 2, rule) + _sort(a, i, hi, rule)


def read_values(path: str) -> list:
    return [int(tok) for tok in Path(path).read_text().split()]


def main(argv=None) -> None:
    parser = argparse.ArgumentParser(description="Quicksort comparison counting")
    parser.add_argument("input", nargs="?", default=str(DEFAULT_INPUT),
                        help="file with one integer per line")
    args = parser.parse_args(argv)
    values = read_values(args.input)
    reference = sorted(values)
    for rule in RULES:
        ordered, count = quicksort(values, rule)
        assert ordered == reference, f"self-check: {rule} rule failed to sort"
        print(f"{rule}: {count}")


if __name__ == "__main__":
    main()
