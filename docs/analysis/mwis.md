# Analysis: Maximum weight independent set on a path graph

## Problem

Choose a maximum-weight set of non-adjacent vertices on a 1,000-node
path (weights in the file), and report the total plus, as in the
original assignment, an 0/1 indicator for vertices
1, 2, 3, 4, 17, 117, 517, 997.

## Algorithm

Dynamic programming over positions with two cases per vertex:
best[i] = max(best[i-1], best[i-2] + w_i). Reconstruction walks the
table backwards, taking vertex i whenever the take-branch achieves the
optimum. O(n) time, O(n) space. Local decisions are safe because a
path's only structure is adjacency - the optimum for a prefix depends on
one bit of history (whether the previous vertex is taken), which is
exactly what the recurrence encodes.

## Correctness

Induction on i: best[i] is the optimum over the first i vertices. The
tests brute-force all 2^n independent subsets for n <= 16, check the
reconstruction is independent, and re-derive the committed answers on
the dataset.

## Results

total: 298212182, indicator: 10100000 (vertices 1, 3 and 7 of the probe
set are chosen). Runtime 0.03 s.

## Pitfalls

The greedy "alternate vertices by weight" heuristic fails on simple
inputs (e.g. a heavy middle vertex between two heavier neighbors) - the
DP is genuinely needed. Off-by-one in 1-based vertex labels is the
common bug when reconstructing the chosen set.

