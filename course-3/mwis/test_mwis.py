"""Tests for path-graph MWIS (Course 3).

The linear DP is checked against brute-force enumeration over all
independent subsets on small paths, the reconstructed set is validated to
be independent, and the committed dataset answers are re-derived.
"""

import importlib.util
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
DATA = REPO / "datasets" / "data"
ANSWERS = REPO / "datasets" / "answers"

spec = importlib.util.spec_from_file_location("mwis_solution", HERE / "solution.py")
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


def brute_mwis(weights):
    n = len(weights)
    best = 0
    for mask in range(1 << n):
        if mask & (mask << 1):
            continue  # two adjacent vertices chosen
        total = sum(weights[i] for i in range(n) if mask >> i & 1)
        best = max(best, total)
    return best


def test_classic_example():
    # Lecture example: weights (1, 4, 5, 4, 5) on a 5-node path.
    # Brute force (checked below): the best is {1, 3, 5} = 1 + 5 + 5 = 11.
    total, chosen = sol.mwis([1, 4, 5, 4, 5])
    assert total == 11 and chosen == {1, 3, 5}
    assert total == brute_mwis([1, 4, 5, 4, 5])


def test_tiny_paths():
    assert sol.mwis([10]) == (10, {1})
    assert sol.mwis([1, 10]) == (10, {2})
    assert sol.mwis([6, 1, 6])[0] == 12  # take both ends, skip middle


def test_random_against_brute_force():
    rng = Rng(20250305)
    for case in range(12):
        n = rng.below(16) + 1
        weights = [rng.below(100) + 1 for _ in range(n)]
        total, chosen = sol.mwis(weights)
        assert total == brute_mwis(weights), (case, weights)
        # Reconstruction validity: independent and matches the DP total.
        assert all(v + 1 not in chosen for v in chosen)
        assert sum(weights[v - 1] for v in chosen) == total


@pytest.mark.skipif(not (DATA / "mwis.txt").exists(), reason="dataset not generated")
def test_dataset_answer():
    weights = sol.read_weights(str(DATA / "mwis.txt"))
    assert len(weights) == 1000
    total, chosen = sol.mwis(weights)
    lines = ANSWERS.joinpath("mwis.txt").read_text().strip().split("\n")
    assert int(lines[0].split()[1]) == total
    assert lines[1].split()[1] == "".join(
        "1" if v in chosen else "0" for v in sol.PROBE_VERTICES)
    # Full independence check on the 1000-node path.
    assert all(v + 1 not in chosen for v in chosen)
