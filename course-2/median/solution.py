#!/usr/bin/env python3
"""Running median with two heaps (Course 2, data structures).

Maintains the median of a stream of integers using two heaps that are
rebalanced after every insertion so their sizes never differ by more than
one:

  low  - a max-heap (simulated by negating values) holding the smaller half,
  high - a min-heap holding the larger half.

After processing the i-th number, the median is defined exactly as in the
programming assignment: the ceil(i/2)-th smallest element, i.e. the top of
the low heap (the smaller of the two middle elements for even counts).
Each insertion costs O(log i), so the whole stream costs O(n log n).

The program reports the sum of the medians seen after each of the 10,000
insertions, both raw and modulo 10000 as the original assignment asks.
Default input: datasets/data/median.txt (10,000 integers in 0..10000).
"""

from __future__ import annotations

import argparse
import heapq
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_INPUT = REPO_ROOT / "datasets" / "data" / "median.txt"


class RunningMedian:
    """Two-heap streaming median with O(log n) insertion."""

    def __init__(self):
        self._low = []   # negated max-heap: smaller half
        self._high = []  # min-heap: larger half
        self._count = 0

    def add(self, value: int) -> int:
        """Insert a value and return the running median."""
        if not self._low or value <= -self._low[0]:
            heapq.heappush(self._low, -value)
        else:
            heapq.heappush(self._high, value)
        # Rebalance so that len(low) is len(high) or len(high) + 1.
        if len(self._low) > len(self._high) + 1:
            heapq.heappush(self._high, -heapq.heappop(self._low))
        elif len(self._high) > len(self._low):
            heapq.heappush(self._low, -heapq.heappop(self._high))
        self._count += 1
        assert abs(len(self._low) - len(self._high)) <= 1
        assert len(self._low) + len(self._high) == self._count
        return -self._low[0]

    @property
    def median(self) -> int:
        if not self._low:
            raise ValueError("no values inserted yet")
        return -self._low[0]


def read_values(path: str) -> list:
    return [int(tok) for tok in Path(path).read_text().split()]


def median_stream(values: list) -> list:
    rm = RunningMedian()
    return [rm.add(v) for v in values]


def main(argv=None) -> None:
    parser = argparse.ArgumentParser(description="Two-heap streaming median")
    parser.add_argument("input", nargs="?", default=str(DEFAULT_INPUT),
                        help="file with one integer per line")
    args = parser.parse_args(argv)
    values = read_values(args.input)
    medians = median_stream(values)
    total = sum(medians)
    # Self-check: the k-th median is the ceil(k/2)-th smallest prefix value.
    for k in (1, 2, 3, len(values)):
        if k <= len(values):
            prefix = sorted(values[:k])
            assert medians[k - 1] == prefix[(k + 1) // 2 - 1]
    print(f"total: {total}")
    print(f"modulo-10000: {total % 10000}")


if __name__ == "__main__":
    main()
