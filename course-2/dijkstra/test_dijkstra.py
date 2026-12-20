"""Tests for heap-based Dijkstra (Course 2).

Checks the lecture example, the 1000000 unreachable-target convention,
agreement with an independent Bellman-Ford reference on random graphs,
and the committed distances for the 200-vertex dataset.
"""

import importlib.util
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
DATA = REPO / "datasets" / "data"
ANSWERS = REPO / "datasets" / "answers"

spec = importlib.util.spec_from_file_location("dijkstra_solution", HERE / "solution.py")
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


def bellman_ford(n, adj, source):
    INF = float("inf")
    dist = [INF] * (n + 1)
    dist[source] = 0
    edges = [(u, v, w) for u in range(1, n + 1) for v, w in adj[u]]
    for _ in range(n):
        changed = False
        for u, v, w in edges:
            if dist[u] + w < dist[v]:
                dist[v] = dist[u] + w
                changed = True
        if not changed:
            break
    return dist


def build(n, edges):
    adj = [[] for _ in range(n + 1)]
    for u, v, w in edges:
        adj[u].append((v, w))
    return adj


def test_lecture_example():
    edges = [(1, 2, 1), (1, 3, 4), (2, 3, 2), (2, 4, 6), (3, 4, 3)]
    adj = build(4, edges)
    dist = sol.dijkstra(4, adj, source=1)
    assert dist[4] == 6 and dist[2] == 1 and dist[3] == 3


def test_unreachable_convention():
    adj = build(3, [(1, 2, 5)])
    dist = sol.dijkstra(3, adj, source=1)
    assert dist[3] == sol.UNREACHABLE == 1000000


def test_directedness_and_self_loops():
    # Edge 2 -> 1 must not create a path back from 1 to 2.
    adj = build(3, [(2, 1, 1)])
    dist = sol.dijkstra(3, adj, source=1)
    assert dist[2] == sol.UNREACHABLE


def test_random_against_bellman_ford():
    rng = Rng(20250202)
    for case in range(12):
        n = 5 + rng.below(35)
        m = n + rng.below(2 * n)
        edges = []
        for _ in range(m):
            u = rng.below(n) + 1
            v = rng.below(n) + 1
            if u != v:
                edges.append((u, v, rng.below(1000) + 1))
        adj = build(n, edges)
        got = sol.dijkstra(n, adj, source=1)
        want = bellman_ford(n, adj, 1)
        for v in range(1, n + 1):
            assert got[v] == (want[v] if want[v] != float("inf") else sol.UNREACHABLE), \
                (case, v)


@pytest.mark.skipif(not (DATA / "dijkstra.txt").exists(), reason="dataset not generated")
def test_dataset_answer():
    n, adj = sol.read_graph(str(DATA / "dijkstra.txt"))
    assert n == 200
    dist = sol.dijkstra(n, adj, source=1)
    assert dist[1] == 0
    reference = bellman_ford(n, adj, 1)
    for t in sol.TARGETS:
        assert dist[t] == reference[t]
    expected = [int(v) for v in
                ANSWERS.joinpath("dijkstra.txt").read_text().split()[1].split(",")]
    assert [dist[t] for t in sol.TARGETS] == expected
