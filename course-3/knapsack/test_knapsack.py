"""Tests for the 0/1 knapsack DP (Course 3).

The pure-Python DP is checked against brute-force subset enumeration,
and the numpy vectorization is checked in two independent ways: against
the brute force on small instances and against a structurally different
DP over the value dimension on the committed 2,000,000-capacity instance.
"""

import importlib.util
import itertools
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
DATA = REPO / "datasets" / "data"
ANSWERS = REPO / "datasets" / "answers"

spec = importlib.util.spec_from_file_location("knapsack_solution", HERE / "solution.py")
sol = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sol)

numpy = pytest.importorskip("numpy")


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


def brute_best(capacity, items):
    best = 0
    for r in range(1, len(items) + 1):
        for combo in itertools.combinations(items, r):
            weight = sum(w for _, w in combo)
            if weight <= capacity:
                best = max(best, sum(v for v, _ in combo))
    return best


def test_trivial_instances():
    assert sol.knapsack_pure(0, []) == 0
    assert sol.knapsack_pure(5, [(5, 6)]) == 0        # weight 6 exceeds capacity 5
    assert sol.knapsack_pure(10, [(5, 6), (4, 5)]) == 5  # only the first fits


def test_random_against_brute_force():
    rng = Rng(20250306)
    for case in range(12):
        n = rng.below(12) + 1
        items = [(rng.below(50) + 1, rng.below(50) + 1) for _ in range(n)]
        capacity = rng.below(150) + 20
        got_pure = sol.knapsack_pure(capacity, items)
        got_np = sol.knapsack_numpy(capacity, items)
        want = brute_best(capacity, items)
        assert got_pure == want, (case, capacity, items)
        assert got_np == want, (case, capacity, items)


def test_numpy_matches_pure_on_medium():
    rng = Rng(20250307)
    for _ in range(3):
        items = [(rng.below(1000) + 1, rng.below(1000) + 1) for _ in range(100)]
        capacity = 20000
        assert sol.knapsack_numpy(capacity, items) == \
            sol.knapsack_pure(capacity, items)


@pytest.mark.skipif(not (DATA / "knapsack-small.txt").exists(),
                    reason="dataset not generated")
def test_small_dataset_answer():
    capacity, items = sol.read_instance(str(DATA / "knapsack-small.txt"))
    assert capacity == 10000 and len(items) == 100
    expected = int(ANSWERS.joinpath("knapsack-small.txt").read_text().split()[1])
    assert sol.knapsack_pure(capacity, items) == expected


@pytest.mark.skipif(not (DATA / "knapsack-big.txt").exists(),
                    reason="dataset not generated")
def test_big_dataset_cross_check():
    capacity, items = sol.read_instance(str(DATA / "knapsack-big.txt"))
    assert capacity == 2000000 and len(items) == 2000
    expected = int(ANSWERS.joinpath("knapsack-big.txt").read_text().split()[1])
    by_weight = sol.knapsack_numpy(capacity, items)
    by_value = sol.knapsack_value_dimension(capacity, items)
    assert by_weight == by_value, "two DP formulations must agree exactly"
    assert by_weight == expected
