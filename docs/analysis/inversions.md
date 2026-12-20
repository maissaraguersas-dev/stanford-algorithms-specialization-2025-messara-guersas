# Analysis: Merge-sort inversion counting

## Problem

Count inversions - pairs (i, j) with i < j and a[i] > a[j] - in a file of
100,000 distinct integers, in O(n log n) instead of the O(n^2) brute
force.

## Algorithm

Merge sort, instrumented. While merging two sorted halves, whenever an
element is taken from the right half while the left half still has
k elements remaining, exactly k new inversions are formed (the taken
element is smaller than all k). Split inversions found during the merge
plus the recursive counts give the total; every inversion is counted by
exactly one of the ~log2 n merge levels, so the count is exact and the
cost stays O(n log n).

## Correctness

Induction on the recurrence: the merge counts exactly the inversions
whose endpoints lie in different halves; the recursions count those
inside each half; the two categories partition all inversions.

## Results

The dataset (a uniform random permutation of 1..100000, see
datasets/data/inversions.txt) has 2,503,240,914 inversions - close to
the n(n-1)/4 = 2.49975e9 expectation for a random permutation, a
strong plausibility check. Python runs in 0.40 s; the C++17 port
(course-1/inversions/inversions.cpp, built with -O2 -Wall -Wextra
-Werror) runs in 12 ms, a 33x speedup, and prints the identical count
(see benchmark.md). The test suite cross-checks 20 random arrays
against an O(n^2) brute force and re-derives the committed answer.

## Pitfalls

The count reaches ~2.5e9, beyond 32-bit range - the C++ port uses
long long throughout. Equal elements must not count as inversions
(the merge takes from the left on ties).

