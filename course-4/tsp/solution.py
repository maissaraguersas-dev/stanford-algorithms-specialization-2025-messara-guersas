#!/usr/bin/env python3
"""Traveling salesman: nearest neighbor + 2-opt (Course 4, local search).

Computes a TSP tour through cities of the unit square with two heuristic
stages, exactly as in the programming assignment:

  1. Nearest-neighbor tour starting from the first city: repeatedly go to
     the closest unvisited city.  O(n^2).
  2. 2-opt local search: replace two tour edges (a,b), (c,d) by (a,c),
     (b,d) whenever that shortens the tour, reversing the enclosed segment.
     To keep the O(n^2) neighborhood affordable for 2000 cities, candidate
     moves only consider the 10 nearest neighbors of each city (the
     standard candidate-list restriction - an improving 2-opt move almost
     always joins near neighbors).  Passes repeat until no candidate move
     improves, which makes the final tour 2-opt-optimal within the
     candidate set.  Ties and the scan order are deterministic.

Both tours are checked to be valid Hamiltonian cycles at run time, and the
2-opt length is asserted not to exceed the nearest-neighbor length.
Default input: datasets/data/tsp.txt (2000 points in [0,1]^2).
"""

from __future__ import annotations

import argparse
import heapq
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_INPUT = REPO_ROOT / "datasets" / "data" / "tsp.txt"
CANDIDATES = 10
EPS = 1e-9


def read_points(path: str) -> list:
    tokens = Path(path).read_text().split()
    n = int(tokens[0])
    pts = []
    pos = 1
    for _ in range(n):
        pts.append((float(tokens[pos]), float(tokens[pos + 1])))
        pos += 2
    return pts


def dist(p: tuple, q: tuple) -> float:
    return ((p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2) ** 0.5


def tour_length(pts: list, tour: list) -> float:
    n = len(tour)
    return sum(dist(pts[tour[i]], pts[tour[(i + 1) % n]]) for i in range(n))


def nearest_neighbor(pts: list) -> list:
    n = len(pts)
    tour = [0]
    visited = [False] * n
    visited[0] = True
    current = 0
    for _ in range(n - 1):
        best_j = -1
        best_d = float("inf")
        for j in range(n):
            if not visited[j]:
                d = dist(pts[current], pts[j])
                if d < best_d:
                    best_d = d
                    best_j = j
        visited[best_j] = True
        tour.append(best_j)
        current = best_j
    assert len(tour) == n and all(visited)
    return tour


def candidate_lists(pts: list, k: int = CANDIDATES) -> list:
    n = len(pts)
    cands = []
    for i in range(n):
        pairs = [(dist(pts[i], pts[j]), j) for j in range(n) if j != i]
        cands.append([j for _, j in heapq.nsmallest(k, pairs)])
    return cands


def two_opt(pts: list, tour: list, cands: list) -> list:
    n = len(tour)
    pos = [0] * n
    for idx, city in enumerate(tour):
        pos[city] = idx
    improved = True
    while improved:
        improved = False
        for i in range(n):
            a = tour[i - 1]
            b = tour[i]
            for c in cands[b]:
                j = pos[c]
                if j <= i or (j + 1) % n == i:
                    continue
                d = tour[(j + 1) % n]
                gain = (dist(pts[a], pts[b]) + dist(pts[c], pts[d])
                        - dist(pts[a], pts[c]) - dist(pts[b], pts[d]))
                if gain > EPS:
                    # Reverse the enclosed segment tour[i..j].
                    lo, hi = i, j
                    while lo < hi:
                        tour[lo], tour[hi] = tour[hi], tour[lo]
                        pos[tour[lo]] = lo
                        pos[tour[hi]] = hi
                        lo += 1
                        hi -= 1
                    improved = True
                    break
    return tour


def main(argv=None) -> None:
    parser = argparse.ArgumentParser(description="TSP nearest-neighbor + 2-opt")
    parser.add_argument("input", nargs="?", default=str(DEFAULT_INPUT),
                        help="file: header n, then 'x y' per city")
    args = parser.parse_args(argv)
    pts = read_points(args.input)
    nn = nearest_neighbor(pts)
    nn_len = tour_length(pts, nn)
    opt = two_opt(pts, list(nn), candidate_lists(pts))
    opt_len = tour_length(pts, opt)
    assert len(set(opt)) == len(pts) and opt_len <= nn_len + 1e-9
    print(f"nearest-neighbor: {nn_len:.4f}")
    print(f"2-opt: {opt_len:.4f}")


if __name__ == "__main__":
    main()
