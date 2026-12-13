"""Tests for the exact 2-SAT solver (Course 4).

Satisfiability labels are cross-checked against brute-force enumeration on
small formulas (both satisfiable and unsatisfiable cases), the produced
assignment is verified clause by clause, and the committed labels for the
six datasets are re-derived.
"""

import importlib.util
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
DATA = REPO / "datasets" / "data"
ANSWERS = REPO / "datasets" / "answers"

spec = importlib.util.spec_from_file_location("two_sat_solution", HERE / "solution.py")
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


def brute_satisfiable(n, clauses):
    for mask in range(1 << n):
        value = {v + 1: bool(mask >> v & 1) for v in range(n)}
        if all((value[abs(a)] == (a > 0)) or (value[abs(b)] == (b > 0))
               for a, b in clauses):
            return True
    return False


def test_simple_unsat():
    n = 2
    clauses = [(1, 1), (1, 2), (1, -2), (-1, -1)]
    # (x1 or x1) forces x1 true; (-x1 or -x1) forces x1 false.
    assert sol.solve_two_sat(n, clauses) is None


def test_simple_sat_with_forcing():
    n = 2
    clauses = [(1, 1), (-1, 2)]
    value = sol.solve_two_sat(n, clauses)
    assert value is not None and value[1] is True and value[2] is True


def test_implication_chain():
    n = 3
    clauses = [(-1, 2), (-2, 3)]   # x1 -> x2 -> x3
    value = sol.solve_two_sat(n, clauses)
    assert value is not None
    # Setting x1 false satisfies everything; solver picks some valid option.
    if value[1]:
        assert value[2] and value[3]


def test_random_against_brute_force():
    rng = Rng(20250403)
    for case in range(15):
        n = rng.below(10) + 3
        m = rng.below(2 * n) + n
        clauses = []
        for _ in range(m):
            a = rng.below(n) + 1
            b = rng.below(n) + 1
            if rng.below(2):
                a = -a
            if rng.below(2):
                b = -b
            clauses.append((a, b))
        got = sol.solve_two_sat(n, clauses)
        want = brute_satisfiable(n, clauses)
        assert (got is not None) == want, (case, n, clauses)
        if got is not None:
            # The assignment satisfies every clause (also self-checked in
            # the solver, but verified independently here).
            for a, b in clauses:
                assert got[abs(a)] == (a > 0) or got[abs(b)] == (b > 0)


@pytest.mark.skipif(not (DATA / "two-sat-1.txt").exists(), reason="dataset not generated")
def test_dataset_labels():
    lines = ANSWERS.joinpath("two-sat.txt").read_text().strip().split("\n")
    expected = {}
    for ln in lines:
        label, value = ln.split(": ")
        expected[label] = int(value)
    for i in range(1, 7):
        n, clauses = sol.read_formula(str(DATA / f"two-sat-{i}.txt"))
        result = sol.solve_two_sat(n, clauses)
        assert expected[f"two-sat-{i}"] == (0 if result is None else 1)
    # Sanity on the planted structure: two satisfiable, two unsatisfiable.
    assert [expected[f"two-sat-{i}"] for i in range(1, 7)] == [1, 0, 1, 0, 1, 1]
