"""Tests for max-spacing k-clustering (Course 3).

The Kruskal-based clustering is checked against a brute force that
enumerates every partition into k parts and maximizes the minimum
cross-partition edge cost, on small random graphs; the planted
4-cluster dataset answer is re-derived and checked to separate the blobs.
"""

import importlib.util
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
DATA = REPO / "datasets" / "data"
ANSWERS = REPO / "datasets" / "answers"

spec = importlib.util.spec_from_file_location("clustering_solution", HERE / "solution.py")
sol = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sol)


class Rng:
    def __init__(self, seed):
        s = (seed ^ 0x9E3779B97F4A7C15) & ((1 << 64) - 1)
        self.s = s if s else 0x123456789ABCDEF

    def next(self):
        x = self.s
        x ^= (x << 13) & ((1 << 64) - 1)
        x ^= x >> 7
        x ^= (x << 17) & ((1 << 64) - 1)
        self.s = x
        return x

    def below(self, n):
        limit = ((1 << 64) // n) * n
        while True:
            r = self.next()
            if r < limit:
                return r % n


def brute_max_spacing(n, edges, k):
    """Max over all k-partitions of the min cross-partition edge cost."""
    best = None
    # Recursive enumeration of assignments of vertices to k buckets.
    assignment = [0] * (n + 1)

    def recurse(v, used):
        nonlocal best
        if v > n:
            if used == k:
                crossing = [c for u, w, c in edges
                           if assignment[u] != assignment[w]]
                if crossing:
                    spacing = min(crossing)
                    if best is None or spacing > best:
                        best = spacing
            return
        for b in range(1, min(used + 1, k) + 1):
            assignment[v] = b
            recurse(v + 1, used if b <= used else used + 1)
        assignment[v] = 0

    recurse(1, 0)
    return best


def test_two_clusters_edge():
    # Chain 1 - 2 - 3 with cheap and expensive edges: the best 2-clustering
    # keeps {1,2} together (spacing 100); the best 3-clustering is all
    # singletons (spacing 1).
    n = 3
    edges = [(1, 2, 1), (2, 3, 100)]
    assert sol.max_spacing(n, edges, k=2) == 100
    assert sol.max_spacing(n, edges, k=3) == 1


def test_random_against_brute_force():
    rng = Rng(20250303)
    for case in range(12):
        n = rng.below(4) + 4
        edges = []
        for i in range(1, n + 1):
            for j in range(i + 1, n + 1):
                if rng.below(100) < 80:
                    edges.append((i, j, rng.below(50) + 1))
        for k in (2, 3, 4):
            if n < k:
                continue
            got = sol.max_spacing(n, edges, k)
            want = brute_max_spacing(n, edges, k)
            assert got == want, (case, n, k, edges)


@pytest.mark.skipif(not (DATA / "clustering.txt").exists(), reason="dataset not generated")
def test_dataset_answer():
    n, edges = sol.read_graph(str(DATA / "clustering.txt"))
    assert n == 500
    expected = int(ANSWERS.joinpath("clustering.txt").read_text().split()[1])
    assert sol.max_spacing(n, edges, k=4) == expected
    # The four planted blobs are (vertices 1-125, 126-250, 251-375, 376-500):
    # intra-blob edges must all be cheaper than the reported spacing.
    intra = [c for u, v, c in edges if (u - 1) // 125 == (v - 1) // 125]
    cross = [c for u, v, c in edges if (u - 1) // 125 != (v - 1) // 125]
    assert max(intra) < expected <= min(cross)
