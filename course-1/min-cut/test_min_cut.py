"""Tests for Karger randomized minimum cut (Course 1).

The true minimum cut is computed with the deterministic Stoer-Wagner
algorithm (O(n^3), exact) and used to verify both tiny hand-checked graphs
and the committed 200-vertex dataset answer; Karger itself is checked to
find the planted small cuts on the tiny graphs and to never return a cut
smaller than the true minimum on random small graphs.
"""

import importlib.util
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
DATA = REPO / "datasets" / "data"
ANSWERS = REPO / "datasets" / "answers"

spec = importlib.util.spec_from_file_location("min_cut_solution", HERE / "solution.py")
sol = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sol)


def stoer_wagner(n, edges):
    """Exact global minimum cut for simple undirected graphs (int weights)."""
    w = [[0] * (n + 1) for _ in range(n + 1)]
    for u, v in edges:
        w[u][v] += 1
        w[v][u] += 1
    vertices = list(range(1, n + 1))
    best = float("inf")
    while len(vertices) > 1:
        a = [vertices[0]]
        rest = set(vertices[1:])
        weights = {v: w[vertices[0]][v] for v in rest}
        while rest:
            s = max(rest, key=lambda v: (weights[v], -v))
            rest.discard(s)
            a.append(s)
            for v in rest:
                weights[v] += w[s][v]
        s, t = a[-2], a[-1]
        cut = weights[t]
        best = min(best, cut)
        # Merge t into s.
        for v in range(1, n + 1):
            w[s][v] += w[t][v]
        for v in range(1, n + 1):
            w[v][s] = w[s][v]
        vertices.remove(t)
    return best


def cycle_edges(n):
    return [(i, i % n + 1) for i in range(1, n + 1)]


def two_triangles():
    return [(1, 2), (2, 3), (1, 3), (4, 5), (5, 6), (4, 6), (3, 4)]


def k4():
    return [(1, 2), (1, 3), (1, 4), (2, 3), (2, 4), (3, 4)]


def test_stoer_wagner_known_graphs():
    assert stoer_wagner(6, cycle_edges(6)) == 2
    assert stoer_wagner(6, two_triangles()) == 1
    assert stoer_wagner(4, k4()) == 3
    assert stoer_wagner(2, [(1, 2)]) == 1


def test_karger_finds_small_cuts():
    assert sol.karger_min_cut(6, cycle_edges(6), trials=400, seed=7) == 2
    assert sol.karger_min_cut(6, two_triangles(), trials=400, seed=11) == 1
    assert sol.karger_min_cut(4, k4(), trials=400, seed=13) == 3


def test_karger_never_below_truth_on_random_graphs():
    rng = sol.Rng(99)
    for _ in range(8):
        n = 8
        edges = {(1 + a, 1 + b) if a < b else (1 + b, 1 + a)
                 for a in range(n) for b in range(a + 1, n)
                 if rng.below(100) < 60}
        edges = sorted(edges)
        truth = stoer_wagner(n, edges)
        found = sol.karger_min_cut(n, edges, trials=300, seed=21)
        assert found >= truth
        assert found <= max(truth, n)  # far better than any single-vertex cut bound


@pytest.mark.skipif(not (DATA / "min-cut.txt").exists(), reason="dataset not generated")
def test_dataset_answer_matches_exact_algorithm():
    n, edges = sol.read_graph(str(DATA / "min-cut.txt"))
    assert n == 200
    truth = stoer_wagner(n, edges)
    expected = int(ANSWERS.joinpath("min-cut.txt").read_text().split()[1])
    assert expected == truth, "committed Karger answer must equal the exact minimum cut"
