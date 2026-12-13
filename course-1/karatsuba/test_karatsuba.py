"""Tests for the Karatsuba implementation (Course 1).

Checks the digit-string recursion against Python's built-in big-integer
multiplication on the assignment operands, on random operands of many
lengths, and on edge cases (zeros, single digits, carries).
"""

import importlib.util
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
DATA = REPO / "datasets" / "data"

spec = importlib.util.spec_from_file_location("karatsuba_solution", HERE / "solution.py")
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

    def digits(self, length):
        first = self.next() % 9 + 1
        rest = "".join(str(self.next() % 10) for _ in range(length - 1))
        return str(first) + rest


def test_assignment_operands():
    a = sol.ASSIGNMENT_A
    b = sol.ASSIGNMENT_B
    assert len(a) == 64 and len(b) == 64
    assert sol.karatsuba(a, b) == str(int(a) * int(b))


def test_random_operands_match_builtin():
    rng = Rng(20250101)
    for length_a in (1, 2, 3, 5, 8, 13, 21, 33, 50, 64, 80):
        for _ in range(3):
            x = rng.digits(length_a)
            y = rng.digits(max(1, length_a // 2))
            assert sol.karatsuba(x, y) == str(int(x) * int(y)), (x, y)


def test_unequal_lengths_and_padding():
    assert sol.karatsuba("1", "999999999999999") == str(1 * 999999999999999)
    assert sol.karatsuba("1000000000", "1") == "1000000000"
    assert sol.karatsuba("99999", "99999") == str(99999 * 99999)


def test_zero_and_single_digits():
    assert sol.karatsuba("0", "0") == "0"
    assert sol.karatsuba("0", "123456") == "0"
    for d1 in range(1, 10):
        for d2 in range(1, 10):
            assert sol.karatsuba(str(d1), str(d2)) == str(d1 * d2)


@pytest.mark.skipif(not (DATA / "karatsuba.txt").exists(), reason="dataset not generated")
def test_dataset_file():
    a, b = sol.read_operands(str(DATA / "karatsuba.txt"))
    assert sol.karatsuba(a, b) == str(int(a) * int(b))
