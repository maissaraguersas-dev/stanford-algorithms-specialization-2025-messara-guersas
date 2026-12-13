"""Tests for merge-sort inversion counting (Course 1).

Cross-checks the O(n log n) merge-sort counter against an O(n^2) brute
force on sorted, reversed, small, duplicate-laden and random arrays, and
re-derives the committed answer for the 100,000-element dataset.
"""

import importlib.util
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
DATA = REPO / "datasets" / "data"
ANSWERS = REPO / "datasets" / "answers"

spec = importlib.util.spec_from_file_location("inversions_solution", HERE / "solution.py")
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


def brute_inversions(a):
    return sum(1 for i in range(len(a)) for j in range(i + 1, len(a)) if a[i] > a[j])


def test_sorted_and_reversed():
    _, zero = sol.count_inversions(list(range(1, 200)))
    assert zero == 0
    _, full = sol.count_inversions(list(range(200, 0, -1)))
    assert full == 200 * 199 // 2


def test_tiny_inputs():
    assert sol.count_inversions([])[1] == 0
    assert sol.count_inversions([7])[1] == 0
    assert sol.count_inversions([2, 1])[1] == 1
    assert sol.count_inversions([1, 2])[1] == 0


def test_duplicates_are_not_inversions():
    assert sol.count_inversions([3, 3, 3])[1] == 0
    assert sol.count_inversions([2, 2, 1])[1] == 2


def test_random_against_brute_force():
    rng = Rng(20250102)
    for case in range(20):
        n = rng.below(200) + 1
        a = [rng.below(50) for _ in range(n)]
        merged, count = sol.count_inversions(a)
        assert merged == sorted(a)
        assert count == brute_inversions(a), (case, a)


@pytest.mark.skipif(not (DATA / "inversions.txt").exists(), reason="dataset not generated")
def test_dataset_answer():
    values = sol.read_values(str(DATA / "inversions.txt"))
    assert len(values) == 100000
    merged, count = sol.count_inversions(values)
    assert merged == sorted(values)
    expected = int(ANSWERS.joinpath("inversions.txt").read_text().split()[1])
    assert count == expected
    # A uniform random permutation has ~n(n-1)/4 inversions; sanity band.
    assert 2.4e9 < count < 2.6e9
