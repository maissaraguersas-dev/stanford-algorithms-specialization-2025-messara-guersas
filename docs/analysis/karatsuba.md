# Analysis: Karatsuba multiplication

## Problem

Multiply two 64-digit integers. Grade-school multiplication needs
O(n^2) digit products; the assignment asks for the divide-and-conquer
algorithm that beats it.

## Algorithm

Split each number around its middle digit: x = a1*10^h + a0,
y = b1*10^h + b0. Then x*y = z2*10^(2h) + z1*10^h + z0 with
z0 = a0*b0, z2 = a1*b1 and the Gauss trick
z1 = (a0+a1)(b0+b1) - z0 - z2. The recursion performs three half-size
multiplications per level, so T(n) = 3T(n/2) + O(n) and the running
time is O(n^log2 3) = O(n^1.585). The implementation works purely on
digit strings (addition/subtraction helpers), so it never uses
Python's big-integer multiplication; the base case is a single digit
pair. Operands are padded to a common even length at each level, which
keeps the splits valid for unequal lengths.

## Correctness

Each recursive level applies an algebraic identity, so induction on the
number of digits gives exactness. The program self-checks every run
against Python's built-in `int` product (used only as an oracle in an
assertion) - the committed answer is produced by the string recursion.

## Results

The product of the two 64-digit operands from the problem statement
(first 64 significant digits of pi and e) is
8539734222673567065463550869546574495034888535765114961879601127067743044893204848617875072216249073013374895871952806582723184.
Runtime is dominated by interpreter overhead: ~0.04 s.

## Pitfalls

Leading zeros from zfill must be stripped in the final assembly, or the
answer string carries garbage high-order zeros; the (a0+a1)(b0+b1)
product must be reduced by z0 and z2, never computed as four products.

