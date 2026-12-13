# Course 1 notes - Divide and Conquer, Sorting and Searching, Randomized Algorithms

## Big picture

The course's thesis: when a problem's cost scales like n^2 with input
size, splitting the input, solving halves recursively and combining
cheaply can drop the exponent. The four assignments each prove one
facet of that thesis.

## Key concepts

- **Karatsuba multiplication.** x = a1*10^h + a0, y = b1*10^h + b0 gives
  x*y with three half-size products instead of four (the Gauss trick
  reuses (a0+a1)(b0+b1)), turning O(n^2) into O(n^1.585). The master
  theorem T(n) = 3T(n/2) + O(n) is the workhorse calculation for nearly
  every algorithm in the course.
- **Merge sort and inversions.** The merge step detects exactly the
  inversions that straddle the split: counting them costs nothing extra
  on top of the O(n log n) sort. This is the first of several
  "instrument a clean algorithm" patterns - rank (as a permutation's
  inversion count) becomes computable at sorting speed.
- **Quicksort.** Comparisons per recursive call are fixed at m-1;
  only the split balance varies with the pivot rule. First and last
  element pivots degrade to Theta(n^2) on sorted inputs;
  median-of-three costs almost nothing and removes the common worst
  cases - our measurements show ~12% fewer comparisons than the
  first-element rule on random data.
- **Karger randomized contraction.** A randomized algorithm whose
  correctness is a probability statement: each trial returns a minimum
  cut with probability >= 2/(n(n-1)), so O(n^2 log n) trials give high
  confidence - here verified exactly against the deterministic
  Stoer-Wagner algorithm.

## Complexity takeaways

Master theorem applications dominated the problem sets: aT(n/b) + O(n^d)
is O(n^log_b a) when log_b a > d. Karatsuba (3,2), merge sort (2,2),
strassen-like patterns (7,2) all instantiate it. Randomized analysis
(repetition boosting a small success probability, expectation of the
contraction trace) is the other pillar.

## What the assignments demonstrated

Implemented solutions live in course-1/: every algorithm runs on a
dataset at the assignment's original scale, every answer is
independently verified (Karatsuba against the Python bigint oracle,
inversions against brute force, quicksort against an independent
re-implementation, min cut against Stoer-Wagner), and the inversion
counter additionally ships a C++17 port with a 33x measured speedup.
