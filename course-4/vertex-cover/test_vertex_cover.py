"""Tests for minimum vertex cover (Course 4).

The branch-and-bound optimum is checked against brute-force subset
enumeration on small graphs, against Konig's theorem on bipartite graphs,
and against the committed answers for the three datasets - including the
bipartite instance, where both methods must agree exactly.
"""

import importlib.util
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
DATA = REPO / "datasets" / "data"
ANSWERS = REPO / "datasets" / "answers"

spec = importlib.util.spec_from_file_location("vertex_cover_solution", HERE / "solution.py")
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


def brute_min_cover(n, edges):
    best = None
    for mask in range(1 << n):
        if all(mask >> (u - 1) & 1 or mask >> (v - 1) & 1 for u, v in edges):
            size = bin(mask).count("1")
            if best is None or size < best:
                best = size
    return best if best is not None else 0


def test_tiny_graphs():
    assert sol.min_cover_bnb(2, [(1, 2)]) == 1
    assert sol.min_cover_bnb(3, [(1, 2), (2, 3)]) == 1       # center only
    assert sol.min_cover_bnb(3, [(1, 2), (1, 3), (2, 3)]) == 2
    assert sol.min_cover_bnb(4, []) == 0                     # no edges at all


def test_clique_needs_all_but_one():
    edges = [(u, v) for u in range(1, 6) for v in range(u + 1, 6)]
    assert sol.min_cover_bnb(5, edges) == 4


def test_random_against_brute_force():
    rng = Rng(20250404)
    for case in range(12):
        n = rng.below(14) + 3
        edges = []
        for i in range(1, n + 1):
            for j in range(i + 1, n + 1):
                if rng.below(100) < 55:
                    edges.append((i, j))
        got = sol.min_cover_bnb(n, edges)
        want = brute_min_cover(n, edges)
        assert got == want, (case, n, edges)


def test_konig_agrees_on_random_bipartite():
    rng = Rng(20250405)
    for _ in range(10):
        left = rng.below(20) + 5
        right = rng.below(20) + 5
        edges = set()
        for _ in range(left + right + 10):
            u = rng.below(left) + 1
            v = left + rng.below(right) + 1
            edges.add((u, v))
        edges = sorted(edges)
        n = left + right
        adj = sol.build_adj(edges)
        assert sol.is_bipartite(adj)
        assert sol.min_cover_bnb(n, edges) == sol.konig_min_cover(adj)


@pytest.mark.skipif(not (DATA / "vc-1.txt").exists(), reason="dataset not generated")
def test_dataset_answers():
    lines = ANSWERS.joinpath("vertex-cover.txt").read_text().strip().split("\n")
    expected = {}
    for ln in lines:
        label, value = ln.split(": ")
        expected[label] = int(value)
    for i in (1, 2, 3):
        n, edges = sol.read_graph(str(DATA / f"vc-{i}.txt"))
        got = sol.min_cover_bnb(n, edges)
        assert got == expected[f"vc-{i}"]
        # Every committed optimum is a genuine cover-sized lower bound away
        # from the matching bound: cover >= matching must hold.
        adj = sol.build_adj(edges)
        assert got >= sol.matching_lower_bound(adj)
    # vc-2 is bipartite: Konig's theorem must reproduce the exact optimum.
    n2, edges2 = sol.read_graph(str(DATA / "vc-2.txt"))
    adj2 = sol.build_adj(edges2)
    assert sol.is_bipartite(adj2)
    assert sol.konig_min_cover(adj2) == expected["vc-2"]
