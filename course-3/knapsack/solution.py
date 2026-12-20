#!/usr/bin/env python3
"""0/1 knapsack, small and large instances (Course 3, dynamic programming).

Optimal 0/1 knapsack via the classic W-by-n dynamic program

  dp[c] = max(dp[c], dp[c - w_i] + v_i)   for c from W down to w_i

with a one-dimensional rolling array, so each item is used at most once and
the table has only W + 1 entries.

Two instances are provided (matching the original assignment):

  knapsack-small.txt - 100 items, capacity 10,000:
      solved in pure Python (100 x 10,001 relaxations, well under a second);
  knapsack-big.txt   - 2000 items, capacity 2,000,000:
      the same 1-D rolling recurrence, vectorized with numpy so each item
      becomes one O(W) array operation (4 x 10^9 scalar relaxations would
      be infeasible in pure Python). Verified in the test suite against an
      independent min-weight-per-value formulation.

File format: header 'capacity n', then n lines 'value weight'.
"""

from __future__ import annotations

import argparse
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
DATA_DIR = REPO_ROOT / "datasets" / "data"


def read_instance(path: str) -> tuple[int, list]:
    tokens = [int(t) for t in Path(path).read_text().split()]
    capacity, n = tokens[0], tokens[1]
    items = []
    pos = 2
    for _ in range(n):
        items.append((tokens[pos], tokens[pos + 1]))  # (value, weight)
        pos += 2
    return capacity, items


def knapsack_pure(capacity: int, items: list) -> int:
    """1-D rolling-array DP in pure Python (suitable for small capacity)."""
    dp = [0] * (capacity + 1)
    for value, weight in items:
        for c in range(capacity, weight - 1, -1):
            cand = dp[c - weight] + value
            if cand > dp[c]:
                dp[c] = cand
    return dp[capacity]


def knapsack_numpy(capacity: int, items: list) -> int:
    """Same recurrence vectorized with numpy (used for the big instance)."""
    import numpy as np

    dp = np.zeros(capacity + 1, dtype=np.int64)
    for value, weight in items:
        # dp[w:] = max(dp[w:], dp[:-w] + v) reads the pre-update slice, so
        # each item can be taken at most once - exactly the 0/1 semantics.
        dp[weight:] = np.maximum(dp[weight:], dp[:-weight] + np.int64(value))
    return int(dp[capacity])


def knapsack_value_dimension(capacity: int, items: list) -> int:
    """Independent DP over the value dimension (min weight for each value)."""
    import numpy as np

    values = [v for v, _ in items]
    total_v = sum(values)
    INF = capacity + 1
    dp = np.full(total_v + 1, INF, dtype=np.int64)
    dp[0] = 0
    for value, weight in items:
        dp[value:] = np.minimum(dp[value:], dp[:-value] + np.int64(weight))
    reachable = np.nonzero(dp <= capacity)[0]
    return int(reachable.max())


def main(argv=None) -> None:
    parser = argparse.ArgumentParser(description="0/1 knapsack DP")
    parser.add_argument("input", nargs="?", default=str(DATA_DIR / "knapsack-small.txt"),
                        help="knapsack file (header 'capacity n', then 'value weight' lines)")
    args = parser.parse_args(argv)
    capacity, items = read_instance(args.input)
    if capacity <= 50000:
        best = knapsack_pure(capacity, items)
    else:
        best = knapsack_numpy(capacity, items)
    print(f"optimal-value: {best}")


if __name__ == "__main__":
    main()
