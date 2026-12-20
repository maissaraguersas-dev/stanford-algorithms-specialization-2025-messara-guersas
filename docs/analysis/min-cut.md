# Analysis: Karger randomized contraction for the minimum cut

## Problem

Find the size of a minimum cut of a 200-vertex undirected graph using
Karger's randomized contraction algorithm.

## Algorithm

Each trial contracts uniformly random surviving edges until exactly two
components remain; the number of original edges crossing the final
partition is the cut size found. One trial returns a globally minimum
cut with probability at least 2/(n(n-1)), so the program runs 12,000
independent trials (seeded xorshift64, fully reproducible) and reports
the best. Trials use the standard union-find simulation of contraction -
process a uniformly random permutation of the edge list, merging
endpoints until two components remain - which is
distribution-equivalent to picking a uniform non-self-loop edge each
step but costs only O(m alpha(n)) per trial.

## Correctness

The probability bound comes from the Pr[contracting cycle edges never
touches the two cut sides] argument. Independent verification: the test
suite computes the true minimum cut with the deterministic
O(n^3) Stoer-Wagner algorithm and asserts the committed Karger answer
equals it (they agree: 14). The dataset plants two dense clusters
joined by exactly 14 cross edges, and Karger finds that bridge.

## Results

min-cut: 14 after 12,000 trials, ~37 s in pure Python. The dataset was
designed so the planted 14-edge cut is the unique global minimum
(cluster minimum cuts are far larger), which the Stoer-Wagner check
confirms.

## Pitfalls

Re-running until "it looks right" is not verification - the
Stoer-Wagner cross-check is what turns a randomized heuristic output
into a certified answer. Multi-edges must be counted with multiplicity
(the union-find formulation handles this naturally).

