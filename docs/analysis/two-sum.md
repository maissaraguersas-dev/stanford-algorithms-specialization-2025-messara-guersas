# Analysis: Counting two-sum targets in a million-value set

## Problem

Given 1,000,000 distinct integers spread over [-10^11, 10^11], count how
many values t in [-10000, 10000] can be written as x + y with x and y
distinct values of the file.

## Algorithm

Sort the values once. For each value x, only y in the window
[-10000 - x, 10000 - x] can contribute, and that window is located with
two binary searches; every found pair marks t = x + y in a 20,001-entry
flag table, and the answer counts the marked targets. Because marking
is idempotent, the work is the sort plus one bisect pair per element
plus the actual near-cancelling pairs - about a second for a million
values, versus 2 x 10^10 operations for the naive
for-each-x-for-each-t scan.

## Correctness

The window is exactly the set of y that can pair with x; the flag table
makes double-counting impossible; the x != y guard enforces
distinctness (the dataset values are unique, so this only excludes
self-pairs). Tests cross-check 20 random sets against an O(n^2) brute
force and re-derive the committed answer on the full dataset.

## Results

count: 18415 out of 20,001 possible targets. That coverage (~92%) is
what a uniform million-point set over a 2 x 10^11 range predicts: about
25,000 near-cancelling pairs whose sums are near-uniform over the
window. Runtime 1.4 s.

## Pitfalls

Restricting to "small" x is wrong here - big opposite-sign values can
also cancel into the window; the bisect formulation handles them for
free. Duplicated values would need multiset care (the assignment file
is distinct).

