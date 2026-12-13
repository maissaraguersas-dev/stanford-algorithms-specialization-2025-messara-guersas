"""Tests for the two-heap streaming median (Course 2).

Cross-checks every running median against the brute-force definition
(the ceil(k/2)-th smallest of the first k values) on random streams and
re-derives the committed totals for the 10,000-value dataset.
"""

import importlib.util
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
DATA = REPO / "datasets" / "data"
ANSWERS = REPO / "datasets" / "answers"

spec = importlib.util.spec_from_file_location("median_solution", HERE / "solution.py")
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


def brute_medians(values):
    out = []
    prefix = []
    for v in values:
        prefix.append(v)
        s = sorted(prefix)
        out.append(s[(len(s) + 1) // 2 - 1])
    return out


def test_step_by_step():
    assert sol.median_stream([3]) == [3]
    assert sol.median_stream([3, 5]) == [3, 3]       # even count: lower middle
    assert sol.median_stream([3, 5, 1]) == [3, 3, 3]
    assert sol.median_stream([1, 2, 3, 4]) == [1, 1, 2, 2]


def test_even_counts_use_lower_middle():
    for n in (2, 4, 6, 8, 10):
        values = list(range(n, 0, -1))
        medians = sol.median_stream(values)
        assert medians[-1] == n // 2


def test_random_against_brute_force():
    rng = Rng(20250203)
    for case in range(25):
        n = rng.below(300) + 1
        values = [rng.below(10000) for _ in range(n)]
        assert sol.median_stream(values) == brute_medians(values), (case, values)


@pytest.mark.skipif(not (DATA / "median.txt").exists(), reason="dataset not generated")
def test_dataset_answer():
    values = sol.read_values(str(DATA / "median.txt"))
    assert len(values) == 10000
    medians = sol.median_stream(values)
    total = sum(medians)
    lines = ANSWERS.joinpath("median.txt").read_text().strip().split("\n")
    expected_total = int(lines[0].split()[1])
    expected_mod = int(lines[1].split()[1])
    assert total == expected_total
    assert total % 10000 == expected_mod
    # Spot-check three positions against brute force.
    for k in (1, 5000, 10000):
        assert medians[k - 1] == brute_medians(values[:k])[-1]
