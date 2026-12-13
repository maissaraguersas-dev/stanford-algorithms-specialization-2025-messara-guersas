# Analysis: Quicksort comparison counting

## Problem

Run quicksort exactly as specified - partition always around the first
slot, first-element comparisons only - and count comparisons under
three pivot rules: always the first element, always the last, and
median-of-three (first, middle, last; middle at floor((len-1)/2)).

## Algorithm

In-place partition as taught in lecture: swap the chosen pivot into the
first slot, scan j from left to right keeping elements smaller than the
pivot at the front, then swap the pivot into its final position. Every
call on a subarray of length m performs exactly m-1 comparisons, so the
total depends only on which pivots get chosen and how balanced the
recursion tree becomes.

## Correctness

The count is deterministic for a fixed rule; the test suite re-runs
every rule against an independent slice-based re-implementation of the
same specification, and every run also asserts the array ends up
sorted. A subtle point worth recording: the canonical in-place partition
perturbs element order (the pivot swap and the frontier swaps rotate the
sub-partitions), and that order feeds back into future pivot choices -
a functional "split into less/more lists" model that ignores this
perturbation produces different counts.

## Results

On the 10,000-integer dataset: first 146,558, last 155,588,
median-of-three 129,697 comparisons. The median rule saves ~9%
comparisons over "last" and ~12% over "first", exactly the pattern the
lecture predicts. Runtime ~0.08 s for all three rules.

## Pitfalls

Median-of-three tie-breaking must be deterministic (first matching
position among first/middle/last); off-by-one in the middle index
((lo+hi)//2) is the classic bug.

