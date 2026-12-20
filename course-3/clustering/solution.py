#!/usr/bin/env python3
"""Max-spacing k-clustering (Course 3, greedy).

Single-linkage clustering through Kruskal's algorithm: sort the edges by
increasing cost and merge the two clusters they connect until exactly k
clusters remain. The resulting clustering maximizes the spacing - the
minimum cost of any edge crossing the cluster partition - because the next
edge that Kruskal would accept is precisely the cheapest edge crossing the
final k-clustering.

The program reports the maximum possible spacing for k = 4 on the default
input datasets/data/clustering.txt (500 vertices planted in four
well-separated planar blobs, header 'n m', then 'u v cost' lines).
"""

from __future__ import annotations

import argparse
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_INPUT = REPO_ROOT / "datasets" / "data" / "clustering.txt"
K = 4


def read_graph(path: str) -> tuple[int, list]:
    tokens = Path(path).read_text().split()
    n, m = int(tokens[0]), int(tokens[1])
    edges = []
    pos = 2
    for _ in range(m):
        u, v, c = int(tokens[pos]), int(tokens[pos + 1]), int(tokens[pos + 2])
        pos += 3
        edges.append((u, v, c))
    return n, edges


def max_spacing(n: int, edges: list, k: int = K) -> int:
    """Largest possible spacing of a k-clustering (edges sorted by cost)."""
    parent = list(range(n + 1))
    rank = [0] * (n + 1)

    def find(x: int) -> int:
        root = x
        while parent[root] != root:
            root = parent[root]
        while parent[x] != root:
            parent[x], x = root, parent[x]
        return root

    clusters = n
    for u, v, cost in sorted(edges, key=lambda e: e[2]):
        ru, rv = find(u), find(v)
        if ru != rv:
            if clusters == k:
                return cost  # first edge crossing the final k-clustering
            if rank[ru] < rank[rv]:
                ru, rv = rv, ru
            parent[rv] = ru
            if rank[ru] == rank[rv]:
                rank[ru] += 1
            clusters -= 1
    raise ValueError(f"graph has fewer than {k} clusters")


def main(argv=None) -> None:
    parser = argparse.ArgumentParser(description="Max-spacing k-clustering")
    parser.add_argument("input", nargs="?", default=str(DEFAULT_INPUT),
                        help="graph file (header 'n m', then 'u v cost' edges)")
    args = parser.parse_args(argv)
    n, edges = read_graph(args.input)
    spacing = max_spacing(n, edges, k=K)
    print(f"max-spacing: {spacing}")


if __name__ == "__main__":
    main()
