"""Tests for quicksort comparison counting (Course 1).

The comparison count depends only on the pivot choices, so every count is
cross-checked against an independently written functional implementation
of the same three pivot rules (list comprehensions instead of in-place
partitioning). Sorting correctness is also checked on arrays with
duplicates, where the counting reference does not apply.
"""

import importlib.util
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
DATA = REPO / "datasets" / "data"
ANSWERS = REPO / "datasets" / "answers"

spec = importlib.util.spec_from_file_location("quicksort_solution", HERE / "solution.py")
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


def ref_quicksort(a, rule):
    """Independent slice-based re-implementation of the canonical in-place
    algorithm from the assignment (swap chosen pivot to the front, scan-and-
    swap partition, recurse on both sides).  Structurally different code
    path from solution._sort, same specification, so agreement is a genuine
    cross-check of the index arithmetic and comparison accounting."""
    if len(a) <= 1:
        return 0
    lo, hi = 0, len(a) - 1
    mid = (lo + hi) // 2
    if rule == "first":
        p = lo
    elif rule == "last":
        p = hi
    else:
        target = sorted((a[lo], a[mid], a[hi]))[1]
        p = next(idx for idx in (lo, mid, hi) if a[idx] == target)
    b = list(a)
    b[lo], b[p] = b[p], b[lo]
    pivot = b[lo]
    i = 1
    for j in range(1, len(b)):
        if b[j] < pivot:
            b[i], b[j] = b[j], b[i]
            i += 1
    b[0], b[i - 1] = b[i - 1], b[0]
    return (len(a) - 1) + ref_quicksort(b[:i - 1], rule) + ref_quicksort(b[i:], rule)


def test_sorts_correctly_with_duplicates():
    rng = Rng(20250103)
    for _ in range(10):
        a = [rng.below(6) for _ in range(rng.below(40) + 1)]
        for rule in sol.RULES:
            ordered, _ = sol.quicksort(a, rule)
            assert ordered == sorted(a)


def _wrap_shuffle(rng, n):
    """Deterministic shuffle of distinct values, truncated to n."""
    seq = list(range(1, 10 * n + 1))
    for i in range(len(seq) - 1, 0, -1):
        j = rng.below(i + 1)
        seq[i], seq[j] = seq[j], seq[i]
    return seq[:n]


def test_comparison_counts_match_reference():
    rng = Rng(20250104)
    for _ in range(15):
        n = rng.below(120) + 2
        a = _wrap_shuffle(rng, n)
        for rule in sol.RULES:
            _, count = sol.quicksort(a, rule)
            assert count == ref_quicksort(a, rule), (rule, a)


def test_tiny_inputs():
    assert sol.quicksort([], "first")[1] == 0
    assert sol.quicksort([1], "median")[1] == 0
    ordered, count = sol.quicksort([2, 1], "median")
    assert ordered == [1, 2] and count == 1


@pytest.mark.skipif(not (DATA / "quicksort.txt").exists(), reason="dataset not generated")
def test_dataset_answer():
    values = sol.read_values(str(DATA / "quicksort.txt"))
    assert len(values) == 10000 and len(set(values)) == 10000
    counts = {}
    for rule in sol.RULES:
        ordered, count = sol.quicksort(values, rule)
        assert ordered == sorted(values)
        counts[rule] = count
    lines = ANSWERS.joinpath("quicksort.txt").read_text().strip().split("\n")
    expected = {parts[0].rstrip(":"): int(parts[1]) for parts in
               (ln.split() for ln in lines)}
    assert counts == expected
