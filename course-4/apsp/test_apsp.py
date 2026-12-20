"""Tests for Johnson's all-pairs algorithm (Course 4).

Johnson is validated three ways: against an independent per-source
Bellman-Ford reference, against the O(n^3) Floyd-Warshall implementation
shipped in the solution (including correct detection of planted negative
cycles), and against the committed answers for the three 1000-vertex
datasets.
"""

import importlib.util
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
DATA = REPO / "datasets" / "data"
ANSWERS = REPO / "datasets" / "answers"

spec = importlib.util.spec_from_file_location("apsp_solution", HERE / "solution.py")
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


def bf_min_pairwise(n, edges):
    """Independent reference: Bellman-Ford from every source."""
    overall = None
    for src in range(1, n + 1):
        dist = [0] + [float("inf")] * n
        dist[src] = 0
        for _ in range(n):
            changed = False
            for u, v, w in edges:
                if dist[u] + w < dist[v]:
                    dist[v] = dist[u] + w
                    changed = True
            if not changed:
                break
        else:
            return None  # negative cycle
        for v in range(1, n + 1):
            if v != src and dist[v] != float("inf"):
                if overall is None or dist[v] < overall:
                    overall = dist[v]
    return overall


def test_johnson_matches_reference_and_fw_on_dags():
    rng = Rng(20250401)
    for case in range(10):
        n = rng.below(30) + 8
        edges = []
        seen = set()
        while len(edges) < rng.below(3 * n) + n:
            a = rng.below(n)
            b = rng.below(n)
            if a == b:
                continue
            u, v = min(a, b) + 1, max(a, b) + 1
            if (u, v) in seen:
                continue
            seen.add((u, v))
            edges.append((u, v, rng.below(1000) - 500))
        want_fw = sol.floyd_warshall_min(n, edges)
        want_bf = bf_min_pairwise(n, edges)
        got = sol.johnson_min(n, edges)
        assert got == want_fw == want_bf, (case, n)


def test_negative_cycle_detection_agrees():
    n = 4
    cycle = [(1, 2, 1), (2, 3, 1), (3, 1, -3)]  # negative cycle 1 -> 2 -> 3 -> 1
    assert sol.johnson_min(n, cycle) is None
    assert sol.floyd_warshall_min(n, cycle) is None
    positive = [(1, 2, 1), (2, 3, 1), (3, 1, 3)]
    assert sol.johnson_min(n, positive) == 1
    assert sol.floyd_warshall_min(n, positive) == 1


def test_directed_edges():
    n = 3
    edges = [(1, 2, -5)]  # one-way street
    assert sol.johnson_min(n, edges) == -5
    assert sol.floyd_warshall_min(n, edges) == -5


@pytest.mark.skipif(not (DATA / "apsp-1.txt").exists(), reason="dataset not generated")
def test_dataset_answers():
    lines = ANSWERS.joinpath("apsp.txt").read_text().strip().split("\n")
    expected = {}
    for ln in lines:
        label, value = ln.split(": ")
        expected[label] = None if value == "NULL" else int(value)
    for i in (1, 2, 3):
        n, edges = sol.read_graph(str(DATA / f"apsp-{i}.txt"))
        assert n == 1000
        got = sol.johnson_min(n, edges)
        label = f"apsp-{i}"
        if expected[label] is None:
            assert got is None
        else:
            assert got == expected[label]
    # Structural expectations: graph 1 all positive (min > 0), graph 2 has
    # negative edges but no negative cycle (min << 0), graph 3 has one.
    assert expected["apsp-1"] > 0
    assert expected["apsp-2"] < -1000
    assert expected["apsp-3"] is None
