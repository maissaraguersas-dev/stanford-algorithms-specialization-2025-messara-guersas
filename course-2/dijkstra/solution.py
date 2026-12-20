#!/usr/bin/env python3
"""Shortest path distances with heap-based Dijkstra (Course 2).

Computes one-source shortest path distances with Dijkstra's algorithm using
a binary heap (Python's heapq), giving O(m log n) time. Distances to the
ten target vertices of the original programming assignment (7, 37, 59, 82,
99, 115, 133, 146, 167, 182) are printed as a comma-separated line;
unreachable targets are reported as 1000000, following the assignment
convention.

Default input: datasets/data/dijkstra.txt (200 vertices, ~2500 edges,
weights 1..10000, header 'n m' followed by 'u v w' edges).
A C++17 port lives in dijkstra.cpp; see benchmark.md.
"""

from __future__ import annotations

import argparse
import heapq
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_INPUT = REPO_ROOT / "datasets" / "data" / "dijkstra.txt"
TARGETS = [7, 37, 59, 82, 99, 115, 133, 146, 167, 182]
UNREACHABLE = 1000000


def read_graph(path: str) -> tuple[int, list]:
    tokens = Path(path).read_text().split()
    n, m = int(tokens[0]), int(tokens[1])
    adj = [[] for _ in range(n + 1)]
    pos = 2
    for _ in range(m):
        u, v, w = int(tokens[pos]), int(tokens[pos + 1]), int(tokens[pos + 2])
        pos += 3
        adj[u].append((v, w))
    return n, adj


def dijkstra(n: int, adj: list, source: int = 1) -> list:
    """Distance array from source; UNREACHABLE marks unreachable vertices."""
    dist = [UNREACHABLE] * (n + 1)
    dist[source] = 0
    heap = [(0, source)]
    while heap:
        d, u = heapq.heappop(heap)
        if d > dist[u]:
            continue
        for v, w in adj[u]:
            nd = d + w
            if nd < dist[v]:
                dist[v] = nd
                heapq.heappush(heap, (nd, v))
    return dist


def main(argv=None) -> None:
    parser = argparse.ArgumentParser(description="Dijkstra distances to targets")
    parser.add_argument("input", nargs="?", default=str(DEFAULT_INPUT),
                        help="graph file (header 'n m', then 'u v w' edges)")
    args = parser.parse_args(argv)
    n, adj = read_graph(args.input)
    dist = dijkstra(n, adj, source=1)
    values = [dist[t] for t in TARGETS]
    print("distances: " + ",".join(str(v) for v in values))


if __name__ == "__main__":
    main()
