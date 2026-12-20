"""Tests for two-sum target counting (Course 2).

Cross-checks the sorted-window algorithm against an O(n^2) brute force on
small arrays (including the distinctness edge case x == y) and re-derives
the committed answer for the 1,000,000-value dataset.
"""

import importlib.util
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
DATA = REPO / "datasets" / "data"
ANSWERS = REPO / "datasets" / "answers"

spec = importlib.util.spec_from_file_location("two_sum_solution", HERE / "solution.py")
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


def brute_count(values, low, high):
    values = list(dict.fromkeys(values))  # distinct elements of the file
    present = set(values)
    count = 0
    for t in range(low, high + 1):
        if any((t - x) in present and t - x != x for x in present):
            count += 1
    return count


def test_distinctness_rule():
    # A value must not be paired with itself.
    assert sol.count_targets([4], -10, 10) == 0
    assert sol.count_targets([4, 6], -10, 10) == 1   # 4 + 6 = 10 only
    # {1, 2, 3}: achievable targets are 3, 4, 5 - 6 would need 3 twice.
    assert sol.count_targets([1, 2, 3], 1, 6) == 3


def test_window_edges():
    assert sol.count_targets([-10000, 10000], -10000, 10000) == 1  # exactly 0
    assert sol.count_targets([-5, 5], -10, 10) == 1


def test_random_against_brute_force():
    rng = Rng(20250204)
    for case in range(20):
        n = rng.below(80) + 5
        values = []
        seen = set()
        while len(values) < n:
            x = rng.below(2001) - 1000
            if x not in seen:
                seen.add(x)
                values.append(x)
        low, high = -200, 200
        assert sol.count_targets(values, low, high) == brute_count(values, low, high), \
            (case, values)


@pytest.mark.skipif(not (DATA / "two-sum.txt").exists(), reason="dataset not generated")
def test_dataset_answer():
    values = sol.read_values(str(DATA / "two-sum.txt"))
    assert len(values) == 1000000 == len(set(values))
    assert min(values) >= -10**11 and max(values) <= 10**11
    expected = int(ANSWERS.joinpath("two-sum.txt").read_text().split()[1])
    assert sol.count_targets(values) == expected
