#!/usr/bin/env python3
"""Karatsuba multiplication (Course 1, Divide & Conquer).

Multiplies two 64-digit integers using only grade-school addition and
subtraction on digit strings plus the three-product Karatsuba recursion

    x = a1 * 10^h + a0,  y = b1 * 10^h + b0
    x * y = z2 * 10^(2h) + z1 * 10^h + z0
    z0 = a0 * b0,  z2 = a1 * b1,
    z1 = (a0 + a1)(b0 + b1) - z0 - z2

so a multiplication of two n-digit numbers costs three multiplications of
roughly n/2-digit numbers, giving the recurrence T(n) = 3 T(n/2) + O(n) and
the O(n^log2 3) ~= O(n^1.585) running time proved in lecture.

The two 64-digit operands are the ones given in the programming assignment;
they can also be supplied in a two-line text file (default:
datasets/data/karatsuba.txt).
"""

from __future__ import annotations

import argparse
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_INPUT = REPO_ROOT / "datasets" / "data" / "karatsuba.txt"
# The two 64-digit operands from the Course 1 problem statement: the first
# 64 significant digits of pi and of e.
ASSIGNMENT_A = "3141592653589793238462643383279502884197169399375105820974944592"
ASSIGNMENT_B = "2718281828459045235360287471352662497757247093699959574966967627"


def str_add(a: str, b: str) -> str:
    """Sum of two non-negative decimal strings."""
    i, j, carry = len(a) - 1, len(b) - 1, 0
    out = []
    while i >= 0 or j >= 0 or carry:
        da = ord(a[i]) - 48 if i >= 0 else 0
        db = ord(b[j]) - 48 if j >= 0 else 0
        carry, digit = divmod(da + db + carry, 10)
        out.append(chr(48 + digit))
        i -= 1
        j -= 1
    return "".join(reversed(out))


def str_sub(a: str, b: str) -> str:
    """Difference a - b of two non-negative decimal strings, requires a >= b."""
    i, j, borrow = len(a) - 1, len(b) - 1, 0
    out = []
    while i >= 0:
        da = ord(a[i]) - 48 - borrow
        db = ord(b[j]) - 48 if j >= 0 else 0
        if da < db:
            da += 10
            borrow = 1
        else:
            borrow = 0
        out.append(chr(48 + da - db))
        i -= 1
        j -= 1
    return "".join(reversed(out)).lstrip("0") or "0"


def karatsuba(x: str, y: str) -> str:
    """Product of two non-negative decimal strings via Karatsuba recursion."""
    x = x.lstrip("0") or "0"
    y = y.lstrip("0") or "0"
    if len(x) == 1 and len(y) == 1:
        return str((ord(x) - 48) * (ord(y) - 48))
    n = max(len(x), len(y))
    n += n & 1  # make the split even
    x = x.zfill(n)
    y = y.zfill(n)
    h = n // 2
    a1, a0 = x[:-h], x[-h:]
    b1, b0 = y[:-h], y[-h:]
    z0 = karatsuba(a0, b0)
    z2 = karatsuba(a1, b1)
    z1 = str_sub(str_sub(karatsuba(str_add(a0, a1), str_add(b0, b1)), z0), z2)
    product = str_add(str_add(z2 + "0" * (2 * h), z1 + "0" * h), z0)
    return product.lstrip("0") or "0"


def read_operands(path: str | None) -> tuple[str, str]:
    if path is None:
        if DEFAULT_INPUT.exists():
            path = str(DEFAULT_INPUT)
        else:
            return ASSIGNMENT_A, ASSIGNMENT_B
    lines = [ln.strip() for ln in Path(path).read_text().split("\n") if ln.strip()]
    if len(lines) != 2:
        raise ValueError("input file must contain exactly two lines of digits")
    return lines[0], lines[1]


def main(argv=None) -> None:
    parser = argparse.ArgumentParser(description="Karatsuba multiplication")
    parser.add_argument("input", nargs="?", default=None,
                        help="two-line file of non-negative integers")
    args = parser.parse_args(argv)
    a, b = read_operands(args.input)
    product = karatsuba(a, b)
    assert product == str(int(a) * int(b)), "self-check against Python bigint failed"
    print(f"product: {product}")


if __name__ == "__main__":
    main()
