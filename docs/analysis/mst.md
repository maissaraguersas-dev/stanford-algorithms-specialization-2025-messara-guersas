# Analysis: Minimum spanning trees: Prim and Kruskal

## Problem

Compute the total weight of a minimum spanning tree of a 500-vertex,
2,499-edge graph - twice, with both classical greedy algorithms.

## Algorithm

Prim grows one tree from vertex 1, always adding the cheapest edge
leaving the current tree, using a binary heap (O(m log n)). Kruskal
sorts all edges and accepts an edge whenever it joins two different
trees, using union-find with path compression and union by rank
(O(m log m) for the sort, plus m alpha(n)). Both rely on the cut
property: the cheapest edge across any cut belongs to some MST.

## Correctness

The two algorithms are independently correct, so their outputs must be
equal - the solver asserts it at run time, turning the theorem into a
self-check. The test suite additionally enumerates all spanning trees
of tiny graphs as a brute-force oracle and checks both algorithms
against it.

## Results

weight: 59490511, with Prim and Kruskal agreeing exactly. Runtime
0.03 s. The dataset is a random connected graph (spanning tree plus
2,000 extra edges) with weights 1..10^6.

## Pitfalls

Kruskal needs the sort by weight, not by insertion order; Prim needs a
visited check when popping stale heap entries. Disconnected input must
be reported, not silently undercounted (both implementations raise).

