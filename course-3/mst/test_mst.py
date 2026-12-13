"""Tests for the MST solvers (Course 3).

Prim and Kruskal must always agree; both are also checked against a
brute-force enumeration of all spanning trees on tiny graphs, and the
committed dataset answer is re-derived with both algorithms.
"""

import importlib.util
import itertools
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
DATA = REPO / "datasets" / "data"
ANSWERS = REPO / "datasets" / "answers"

spec = importlib.util.spec_from_file_location("mst_solution", HERE / "solution.py")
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


def brute_mst(n, edges):
    """Minimum total weight over all spanning trees (tiny graphs only)."""
    best = None
    for subset in itertools.combinations(edges, n - 1):
        parent = list(range(n + 1))

        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        count = 0
        ok = True
        for u, v, _ in subset:
            ru, rv = find(u), find(v)
            if ru == rv:
                ok = False
                break
            parent[ru] = rv
            count += 1
        if ok and count == n - 1:
            total = sum(w for _, _, w in subset)
            if best is None or total < best:
                best = total
    return best


def random_connected_graph(rng, n, extra_edges):
    edges = set()
    for v in range(2, n + 1):
        edges.add((rng.below(v - 1) + 1, v))
    while len(edges) < n - 1 + extra_edges:
        u = rng.below(n) + 1
        v = rng.below(n) + 1
        if u != v:
            edges.add((min(u, v), max(u, v)))
    return [(u, v, rng.below(1000) + 1) for u, v in sorted(edges)]


def test_prim_equals_kruskal_random():
    rng = Rng(20250301)
    for case in range(15):
        n = rng.below(60) + 4
        edges = random_connected_graph(rng, n, rng.below(n))
        assert sol.prim_total(n, edges) == sol.kruskal_total(n, edges), (case, n)


def test_random_against_brute_force():
    rng = Rng(20250302)
    for case in range(12):
        n = rng.below(4) + 4   # 4..7 vertices
        edges = random_connected_graph(rng, n, rng.below(3))
        assert len(edges) <= 12
        got = sol.prim_total(n, edges)
        assert got == sol.kruskal_total(n, edges)
        assert got == brute_mst(n, edges), (case, edges)


def test_two_vertex_graph():
    assert sol.prim_total(2, [(1, 2, 42)]) == 42
    assert sol.kruskal_total(2, [(1, 2, 42)]) == 42


def test_disconnected_graph_rejected():
    with pytest.raises(ValueError):
        sol.prim_total(3, [(1, 2, 1)])
    with pytest.raises(ValueError):
        sol.kruskal_total(3, [(1, 2, 1)])


@pytest.mark.skipif(not (DATA / "mst.txt").exists(), reason="dataset not generated")
def test_dataset_answer():
    n, edges = sol.read_graph(str(DATA / "mst.txt"))
    assert n == 500
    expected = int(ANSWERS.joinpath("mst.txt").read_text().split()[1])
    assert sol.prim_total(n, edges) == expected
    assert sol.kruskal_total(n, edges) == expected
