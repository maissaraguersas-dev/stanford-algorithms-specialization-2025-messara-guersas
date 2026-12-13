#!/usr/bin/env python3
"""All-pairs shortest paths: Johnson, with Floyd-Warshall cross-check (Course 4).

For each input graph the program reports the minimum, over all pairs of
distinct vertices, of the shortest-path distance - or NULL when the graph
contains a negative cycle anywhere.

Johnson's algorithm (the one used for the 1000-vertex datasets):

  1. Add a virtual super-source with weight-0 edges to every vertex and run
     one Bellman-Ford pass to obtain potentials h(v).  If Bellman-Ford
     still relaxes on the n-th round, the graph has a negative cycle.
  2. Reweight every edge to w'(u,v) = w(u,v) + h(u) - h(v) >= 0
     (the telescoping sum along any path preserves relative distances).
  3. Run heap-based Dijkstra from every vertex on the reweighted graph and
     translate distances back with d(u,v) = d'(u,v) - h(u) + h(v).

Total cost O(n m + n m log n), which is exactly what makes 1000-vertex
all-pairs tractable, whereas the O(n^3) Floyd-Warshall (also implemented
here and used to verify Johnson on small graphs inside the test suite)
would need ~10^9 inner relaxations per graph.

Default inputs: datasets/data/apsp-{1,2,3}.txt (each: header 'n m', then
'u v w' lines with possibly negative weights; apsp-3 contains a planted
negative cycle).
"""

from __future__ import annotations

import argparse
import heapq
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
DATA_DIR = REPO_ROOT / "datasets" / "data"
DEFAULT_INPUTS = [DATA_DIR / f"apsp-{i}.txt" for i in (1, 2, 3)]


def read_graph(path: str) -> tuple[int, list]:
    tokens = Path(path).read_text().split()
    n, m = int(tokens[0]), int(tokens[1])
    edges = []
    pos = 2
    for _ in range(m):
        edges.append((int(tokens[pos]), int(tokens[pos + 1]), int(tokens[pos + 2])))
        pos += 3
    return n, edges


def build_adj(n: int, edges: list) -> list:
    adj = [[] for _ in range(n + 1)]
    for u, v, w in edges:
        adj[u].append((v, w))
    return adj


def bellman_ford_potentials(n: int, edges: list) -> list | None:
    """h(v) from a virtual super-source; None when a negative cycle exists."""
    h = [0] * (n + 1)  # super-source starts every vertex at distance 0
    for _ in range(n):
        changed = False
        for u, v, w in edges:
            if h[u] + w < h[v]:
                h[v] = h[u] + w
                changed = True
        if not changed:
            return h
    return None


def dijkstra_min(n: int, adj: list, h: list, source: int) -> int:
    """Minimum reweighted distance from source to any other vertex."""
    INF = float("inf")
    dist = [INF] * (n + 1)
    dist[source] = 0
    heap = [(0, source)]
    best = INF
    while heap:
        d, u = heapq.heappop(heap)
        if d > dist[u]:
            continue
        if u != source:
            real = d - h[source] + h[u]
            if real < best:
                best = real
        for v, w in adj[u]:
            nd = d + w
            if nd < dist[v]:
                dist[v] = nd
                heapq.heappush(heap, (nd, v))
    return best


def johnson_min(n: int, edges: list) -> int | None:
    """Minimum pairwise distance, or None when a negative cycle exists."""
    h = bellman_ford_potentials(n, edges)
    if h is None:
        return None
    reweighted = [(u, v, w + h[u] - h[v]) for u, v, w in edges]
    adj = build_adj(n, reweighted)
    overall = float("inf")
    for source in range(1, n + 1):
        if not adj[source]:
            continue
        m = dijkstra_min(n, adj, h, source)
        if m < overall:
            overall = m
    return overall


def floyd_warshall_min(n: int, edges: list) -> int | None:
    """O(n^3) Floyd-Warshall; reference implementation for small graphs."""
    INF = float("inf")
    dist = [[INF] * (n + 1) for _ in range(n + 1)]
    for v in range(1, n + 1):
        dist[v][v] = 0
    for u, v, w in edges:
        if w < dist[u][v]:
            dist[u][v] = w
    for k in range(1, n + 1):
        row_k = dist[k]
        for i in range(1, n + 1):
            dik = dist[i][k]
            if dik == INF:
                continue
            row_i = dist[i]
            for j in range(1, n + 1):
                alt = dik + row_k[j]
                if alt < row_i[j]:
                    row_i[j] = alt
    for v in range(1, n + 1):
        if dist[v][v] < 0:
            return None  # negative cycle on the diagonal
    overall = INF
    for u in range(1, n + 1):
        for v in range(1, n + 1):
            if u != v and dist[u][v] < overall:
                overall = dist[u][v]
    return overall


def main(argv=None) -> None:
    parser = argparse.ArgumentParser(description="Johnson all-pairs shortest paths")
    parser.add_argument("inputs", nargs="*",
                        default=[str(p) for p in DEFAULT_INPUTS],
                        help="graph files (header 'n m', then 'u v w' edges)")
    args = parser.parse_args(argv)
    for path in args.inputs:
        n, edges = read_graph(path)
        result = johnson_min(n, edges)
        name = Path(path).name.replace(".txt", "")
        print(f"{name}: {'NULL' if result is None else result}")


if __name__ == "__main__":
    main()
