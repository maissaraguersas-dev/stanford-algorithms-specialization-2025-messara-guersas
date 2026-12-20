# Analysis: Traveling salesman: nearest neighbor plus 2-opt

## Problem

Construct a TSP tour through 2,000 cities of the unit square: a
nearest-neighbor tour, then a 2-opt local search to improve it.

## Algorithm

Nearest neighbor starts at city 0 and repeatedly jumps to the closest
unvisited city (O(n^2)). 2-opt replaces tour edges (a,b) and (c,d) by
(a,c) and (b,d) whenever that shortens the tour, reversing the enclosed
segment; a full O(n^2) neighborhood is impractical at n = 2,000, so
candidate moves only consider each city's 10 nearest neighbors - the
standard candidate-list restriction, since an improving 2-opt move
almost always joins near neighbors. Passes repeat until no candidate
move improves; everything (scan order, tie-breaks) is deterministic.

## Correctness

Tours are asserted to be Hamiltonian cycles after every stage, and
2-opt length <= nearest-neighbor length is asserted at run time. The
tests compare both heuristics to the exact optimum from Held-Karp
dynamic programming on 9-city instances: NN >= optimal, 2-opt >=
optimal, 2-opt <= NN, all tight.

## Results

nearest-neighbor: 41.0899, 2-opt: 35.7990. The Beardwood-Halayama-
Hammersley asymptotic optimum for n uniform points is
0.7124 * sqrt(n) = 31.85, so 2-opt lands ~13% above the asymptote -
typical for candidate-limited 2-opt. Runtime ~2.6 s (dominated by the
O(n^2) candidate lists).

## Pitfalls

2-opt segment reversal must also update the position index, or
subsequent candidate lookups silently corrupt the tour; the wrap-around
edge (last, first) is easy to miss in the gain formula.

