# Analysis: Streaming median with two heaps

## Problem

For a stream of 10,000 integers, maintain the median after each
insertion and sum all 10,000 medians (the assignment asks for the sum
modulo 10,000).

## Algorithm

Two heaps: a max-heap `low` holding the smaller half (values negated to
simulate a max-heap on Python's min-heap) and a min-heap `high` holding
the larger half, rebalanced after every insertion so their sizes never
differ by more than one. With the convention that `low` may be larger by
one, the median after k insertions - defined as the ceil(k/2)-th
smallest element, the lower middle for even k - is always the top of
`low`. Each insertion costs O(log k), so the stream costs O(n log n)
versus O(n^2 log n) for re-sorting prefixes.

## Correctness

The size invariant plus the heap-order invariant imply the top of `low`
is the ceil(k/2)-th smallest: everything in `low` is <= it, everything
in `high` is >= it, and the sizes pin its rank. The tests verify every
median of 25 random streams against sorted-prefix brute force, and the
committed totals (raw and mod 10,000) are re-derived.

## Results

total: 49468204, modulo-10000: 8204 (for a uniform 0..10000 stream the
sum is close to 5000*10000/2 = 5e7, matching the observed 4.95e7).
Runtime 0.04 s.

## Pitfalls

The "which heap first" decision needs a tie-break consistent with the
balance rule (<= low's top goes left); forgetting the lower-middle
convention for even counts shifts the whole sum.

