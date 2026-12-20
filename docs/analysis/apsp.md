# Analysis: All-pairs shortest paths: Johnson with Floyd-Warshall verification

## Problem

For each of three 1,000-vertex graphs report the minimum over all pairs
of distinct vertices of the shortest-path distance, or NULL if the graph
contains a negative cycle anywhere.

## Algorithm

Johnson: (1) add a virtual super-source with weight-0 edges and run
Bellman-Ford to get potentials h(v) - a further relaxation on the n-th
round certifies a negative cycle; (2) reweight every edge to
w' = w + h(u) - h(v) >= 0 (telescoping sums leave all pairwise distances
shifted equally); (3) run heap Dijkstra from every vertex on the
reweighted graph and translate back. Cost O(nm log n) - versus
Floyd-Warshall's O(n^3), which needs ~10^9 relaxations per graph at this
scale. Floyd-Warshall is nevertheless implemented in the same module and
used by the tests as an independent oracle on small graphs, including
negative-cycle detection via the diagonal.

## Correctness

The reweighting identity and Dijkstra's non-negativity precondition
carry the proof. Tests: Johnson vs Floyd-Warshall vs per-source
Bellman-Ford on random DAGs with negative weights; planted negative
cycles must be flagged by all three. The datasets are engineered so
cycles stay inside blocks (making the no-negative-cycle guarantee
structural): apsp-1 has all-positive weights, apsp-2 has inter-block
edges down to -5,000 but no cycle can use them, and apsp-3 plants a
negative cycle inside one block.

## Results

apsp-1: 1 (a single minimum-weight edge), apsp-2: -74954 (long chains of
negative inter-block edges), apsp-3: NULL. Runtime 2.1 s for all three.

## Pitfalls

Reporting "distance 0" for u == v pairs would swamp the minimum; the
minimum excludes u = v and the negative-cycle answer is per graph, not
per pair.

