#!/usr/bin/env python3
"""Karger randomized minimum cut (Course 1, Divide & Conquer).

Computes the minimum cut of a connected undirected graph with Karger's
randomized contraction algorithm: repeatedly contract a uniformly random
surviving edge until exactly two components remain; the number of original
edges crossing the final partition is the size of the cut found in that
trial. One trial succeeds (returns a globally minimum cut) with probability
at least 2 / (n (n - 1)), so a fixed number of independent trials makes the
overall success probability overwhelming; the answer reported is the best
cut over all trials.

Each trial is implemented with the standard union-find simulation of
contraction: take a uniformly random permutation of the edge list and merge
endpoints (union) in that order until two components remain - which is
distribution-equivalent to picking a uniformly random non-self-loop current
edge at every contraction step, but costs only O(m alpha(n)) per trial.

All randomness comes from a seeded xorshift64 generator, so repeated runs
are reproducible. The default input is datasets/data/min-cut.txt
(200 vertices, two dense clusters joined by a planted 14-edge cut).

The companion test computes the true minimum cut with the deterministic
Stoer-Wagner algorithm and checks that Karger's answer matches it.
"""

from __future__ import annotations

import argparse
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_INPUT = REPO_ROOT / "datasets" / "data" / "min-cut.txt"
TRIALS = 12000
SEED = 0x5EEDC01

MASK = (1 << 64) - 1


class Rng:
    """xorshift64 PRNG - deterministic across platforms."""

    def __init__(self, seed: int):
        state = (seed ^ 0x9E3779B97F4A7C15) & MASK
        self.state = state if state != 0 else 0x123456789ABCDEF

    def next(self) -> int:
        x = self.state
        x ^= (x << 13) & MASK
        x ^= x >> 7
        x ^= (x << 17) & MASK
        self.state = x
        return x

    def below(self, n: int) -> int:
        limit = ((MASK + 1) // n) * n
        while True:
            r = self.next()
            if r < limit:
                return r % n

    def shuffle(self, seq: list) -> None:
        for i in range(len(seq) - 1, 0, -1):
            j = self.below(i + 1)
            seq[i], seq[j] = seq[j], seq[i]


def read_graph(path: str) -> tuple[int, list]:
    """Parse the adjacency-list format: each line is 'v u1 u2 ...'."""
    vertices = set()
    edge_set = set()
    for line in Path(path).read_text().split("\n"):
        parts = line.split()
        if not parts:
            continue
        v = int(parts[0])
        vertices.add(v)
        for tok in parts[1:]:
            u = int(tok)
            vertices.add(u)
            edge_set.add((min(v, u), max(v, u)))
    n = len(vertices)
    if vertices != set(range(1, n + 1)):
        raise ValueError("vertices must be consecutive 1..n")
    return n, sorted(edge_set)


def karger_trial(n: int, edges: list, rng: Rng) -> int:
    """One contraction trial: cut size of the resulting 2-partition."""
    order = list(edges)
    rng.shuffle(order)
    parent = list(range(n + 1))

    def find(x: int) -> int:
        root = x
        while parent[root] != root:
            root = parent[root]
        while parent[x] != root:
            parent[x], x = root, parent[x]
        return root

    comps = n
    idx = 0
    while comps > 2:
        u, v = order[idx]
        idx += 1
        ru, rv = find(u), find(v)
        if ru != rv:
            parent[ru] = rv
            comps -= 1
    return sum(1 for u, v in edges if find(u) != find(v))


def karger_min_cut(n: int, edges: list, trials: int = TRIALS, seed: int = SEED) -> int:
    """Best (smallest) cut found over the given number of trials."""
    best = None
    for t in range(trials):
        cut = karger_trial(n, edges, Rng(seed + t))
        if best is None or cut < best:
            best = cut
    return best


def main(argv=None) -> None:
    parser = argparse.ArgumentParser(description="Karger randomized minimum cut")
    parser.add_argument("input", nargs="?", default=str(DEFAULT_INPUT),
                        help="adjacency-list file")
    parser.add_argument("--trials", type=int, default=TRIALS,
                        help="number of contraction trials (default 12000)")
    args = parser.parse_args(argv)
    n, edges = read_graph(args.input)
    best = karger_min_cut(n, edges, trials=args.trials)
    print(f"min-cut: {best}")


if __name__ == "__main__":
    main()
