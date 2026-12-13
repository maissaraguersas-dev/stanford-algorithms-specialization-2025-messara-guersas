# Analysis: Shortest paths with a binary heap

## Problem

Compute shortest-path distances from vertex 1 to ten given targets
(7, 37, 59, 82, 99, 115, 133, 146, 167, 182) in a graph with 200
vertices and ~2,500 weighted edges with non-negative weights.

## Algorithm

Dijkstra with a binary heap: maintain a tentative distance per vertex,
repeatedly extract the minimum, relax its outgoing edges. The heap makes
each extraction O(log n) and each decrease-key an O(log n) push,
totaling O(m log n). Unreachable targets report the sentinel
1,000,000 as the assignment specifies. Lazy deletion (pushing duplicates
and skipping stale entries with d > dist[u]) avoids a decrease-key
operation the standard library does not provide.

## Correctness

Non-negativity plus the greedy induction over extraction order: when a
vertex is extracted, its tentative distance is final. The test suite
cross-checks full distance arrays against an independent Bellman-Ford
reference on 12 random graphs plus the dataset, and asserts the
committed ten distances.

## Results

distances: 2543,11701,2508,6695,2875,5367,3955,2661,4044,2027.
Python 0.03 s; C++17 port 2.4 ms (~12x, benchmark.md).

## Pitfalls

Signed distances must not be re-relaxed after extraction (the
d > dist[u] guard); zero-weight edges are legal and must not be treated
as negative.

