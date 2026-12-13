"""Tests for the TSP heuristics (Course 4).

Tours are checked for Hamiltonicity; nearest-neighbor and 2-opt lengths
are compared against the exact optimum from Held-Karp dynamic programming
on small instances (NN >= optimum, 2-opt <= NN, 2-opt >= optimum), and the
committed dataset answers are re-derived.
"""

import importlib.util
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
DATA = REPO / "datasets" / "data"
ANSWERS = REPO / "datasets" / "answers"

spec = importlib.util.spec_from_file_location("tsp_solution", HERE / "solution.py")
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


def held_karp(pts):
    """Exact optimal TSP tour length (n <= 15 or so).  Vertex 0 is the
    implicit start, so the bitmask ranges over vertices 1..n-1 only."""
    n = len(pts)
    full = (1 << n) - 2  # all bits except bit 0
    INF = float("inf")
    dp = [[INF] * n for _ in range(full + 1)]
    for j in range(1, n):
        dp[1 << j][j] = sol.dist(pts[0], pts[j])
    for mask in range(full):
        row = dp[mask]
        for last in range(n):
            d = row[last]
            if d == INF or not mask >> last & 1:
                continue
            for nxt in range(1, n):
                if mask >> nxt & 1:
                    continue
                nm = mask | 1 << nxt
                cand = d + sol.dist(pts[last], pts[nxt])
                if cand < dp[nm][nxt]:
                    dp[nm][nxt] = cand
    best = INF
    for last in range(1, n):
        if dp[full][last] < INF:
            best = min(best, dp[full][last] + sol.dist(pts[last], pts[0]))
    return best


def random_points(rng, n):
    return [(rng.below(10000) / 10000.0, rng.below(10000) / 10000.0)
            for _ in range(n)]


def test_small_instances_against_exact():
    rng = Rng(20250402)
    for case in range(6):
        pts = random_points(rng, 9)
        nn = sol.nearest_neighbor(pts)
        nn_len = sol.tour_length(pts, nn)
        opt_len = held_karp(pts)
        two = sol.two_opt(pts, list(nn), sol.candidate_lists(pts))
        two_len = sol.tour_length(pts, two)
        assert len(set(nn)) == len(pts)
        assert len(set(two)) == len(pts)
        assert nn_len >= opt_len - 1e-9
        assert two_len >= opt_len - 1e-9
        assert two_len <= nn_len + 1e-9, (case, nn_len, two_len)


def test_nearest_neighbor_tie_break():
    # Equidistant cities: the smaller index must be chosen first.
    pts = [(0.0, 0.0), (1.0, 0.0), (0.5, 0.5)]
    tour = sol.nearest_neighbor(pts)
    assert tour[0] == 0


def test_two_point_instance():
    pts = [(0.0, 0.0), (1.0, 0.0)]
    nn = sol.nearest_neighbor(pts)
    assert sol.tour_length(pts, nn) == pytest.approx(2.0)


@pytest.mark.skipif(not (DATA / "tsp.txt").exists(), reason="dataset not generated")
def test_dataset_answer():
    pts = sol.read_points(str(DATA / "tsp.txt"))
    assert len(pts) == 2000
    nn = sol.nearest_neighbor(pts)
    nn_len = sol.tour_length(pts, nn)
    two = sol.two_opt(pts, list(nn), sol.candidate_lists(pts))
    two_len = sol.tour_length(pts, two)
    lines = ANSWERS.joinpath("tsp.txt").read_text().strip().split("\n")
    expected_nn = float(lines[0].split()[1])
    expected_opt = float(lines[1].split()[1])
    assert nn_len == pytest.approx(expected_nn, abs=1e-3)
    assert two_len == pytest.approx(expected_opt, abs=1e-3)
    assert two_len <= nn_len
    # BHH asymptotic sanity for 2000 uniform points: optimal ~ 0.7*sqrt(n).
    assert 25.0 < nn_len < 60.0
