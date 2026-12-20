#!/usr/bin/env python3
"""Minimum spanning tree: Prim vs Kruskal (Course 3, greedy).

Computes the total weight of a minimum spanning tree twice with two
classical greedy algorithms and checks that they agree:

  Prim     - grow one tree from vertex 1, always adding the cheapest edge
             leaving the tree (binary-heap implementation, O(m log n));
  Kruskal  - scan edges by increasing weight and accept an edge whenever it
             joins two different trees (union-find with path compression
             and union by rank, O(m log m) for the sort plus m alpha(n)).

Both algorithms are provably correct via the cut property (every cheapest
edge across any cut belongs to some MST), so their outputs must match - the
assertion turns that theorem into a run-time self-check.

Default input: datasets/data/mst.txt (500 vertices, 2499 edges,
header 'n m' followed by 'u v w' lines, connected by construction).
"""

from __future__ import annotations

import argparse
import heapq
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_INPUT = REPO_ROOT / "datasets" / "data" / "mst.txt"


def read_graph(path: str) -> tuple[int, list]:
    tokens = Path(path).read_text().split()
    n, m = int(tokens[0]), int(tokens[1])
    edges = []
    pos = 2
    for _ in range(m):
        u, v, w = int(tokens[pos]), int(tokens[pos + 1]), int(tokens[pos + 2])
        pos += 3
        edges.append((u, v, w))
    return n, edges


def prim_total(n: int, edges: list) -> int:
    adj = [[] for _ in range(n + 1)]
    for u, v, w in edges:
        adj[u].append((v, w))
        adj[v].append((u, w))
    visited = [False] * (n + 1)
    visited[1] = True
    heap = [(w, 1, v) for v, w in adj[1]]
    heapq.heapify(heap)
    total = 0
    taken = 1
    while heap and taken < n:
        w, _, v = heapq.heappop(heap)
        if visited[v]:
            continue
        visited[v] = True
        total += w
        taken += 1
        for u, ew in adj[v]:
            if not visited[u]:
                heapq.heappush(heap, (ew, v, u))
    if taken != n:
        raise ValueError("graph is not connected")
    return total


def kruskal_total(n: int, edges: list) -> int:
    parent = list(range(n + 1))
    rank = [0] * (n + 1)

    def find(x: int) -> int:
        root = x
        while parent[root] != root:
            root = parent[root]
        while parent[x] != root:
            parent[x], x = root, parent[x]
        return root

    total = 0
    taken = 0
    for u, v, w in sorted(edges, key=lambda e: e[2]):
        ru, rv = find(u), find(v)
        if ru != rv:
            if rank[ru] < rank[rv]:
                ru, rv = rv, ru
            parent[rv] = ru
            if rank[ru] == rank[rv]:
                rank[ru] += 1
            total += w
            taken += 1
            if taken == n - 1:
                return total
    raise ValueError("graph is not connected")


def main(argv=None) -> None:
    parser = argparse.ArgumentParser(description="MST weight via Prim and Kruskal")
    parser.add_argument("input", nargs="?", default=str(DEFAULT_INPUT),
                        help="graph file (header 'n m', then 'u v w' edges)")
    args = parser.parse_args(argv)
    n, edges = read_graph(args.input)
    prim = prim_total(n, edges)
    kruskal = kruskal_total(n, edges)
    assert prim == kruskal, "self-check: Prim and Kruskal disagree"
    print(f"weight: {prim}")


if __name__ == "__main__":
    main()
