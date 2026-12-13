#!/usr/bin/env python3
"""Maximum weight independent set on a path graph (Course 3, DP).

A path graph has vertices 1..n with vertex weights w_1..w_n and no edges
beyond consecutive pairs, so the independent-set problem is solvable in
O(n) with dynamic programming over the two obvious cases:

  best[i] = max(best[i-1], best[i-2] + w_i)

storing, for each i, whether taking vertex i is strictly better, which
allows reconstruction of the chosen set. The greedy "take every other
vertex starting from the heaviest" heuristic is not always optimal, so the
DP is genuinely needed.

The program reports the total weight of the MWIS and, exactly as the
original assignment asks, an 8-character 0/1 indicator string saying
whether each of the vertices 1, 2, 3, 4, 17, 117, 517, 997 belongs to the
reconstructed optimal set.

Default input: datasets/data/mwis.txt (header n, then n weights).
"""

from __future__ import annotations

import argparse
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_INPUT = REPO_ROOT / "datasets" / "data" / "mwis.txt"
PROBE_VERTICES = [1, 2, 3, 4, 17, 117, 517, 997]


def mwis(weights: list) -> tuple[int, set]:
    """Return (total weight, set of 1-based chosen vertices)."""
    n = len(weights)
    best = [0] * (n + 1)
    if n >= 1:
        best[1] = weights[0]
    for i in range(2, n + 1):
        skip = best[i - 1]
        take = best[i - 2] + weights[i - 1]
        best[i] = max(skip, take)
    chosen = set()
    i = n
    while i >= 1:
        if i >= 2 and best[i] == best[i - 1]:
            i -= 1
        else:
            chosen.add(i)
            i -= 2
    total = sum(weights[v - 1] for v in chosen)
    assert total == best[n], "self-check: reconstruction must reproduce DP value"
    return best[n], chosen


def read_weights(path: str) -> list:
    tokens = [int(t) for t in Path(path).read_text().split()]
    n, weights = tokens[0], tokens[1:]
    if len(weights) != n:
        raise ValueError("weight count does not match header")
    return weights


def main(argv=None) -> None:
    parser = argparse.ArgumentParser(description="MWIS on a path graph")
    parser.add_argument("input", nargs="?", default=str(DEFAULT_INPUT),
                        help="file with header n then n weights")
    args = parser.parse_args(argv)
    weights = read_weights(args.input)
    total, chosen = mwis(weights)
    bits = "".join("1" if v in chosen else "0" for v in PROBE_VERTICES)
    print(f"total: {total}")
    print(f"indicator: {bits}")


if __name__ == "__main__":
    main()
