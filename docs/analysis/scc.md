# Analysis: Kosaraju's two-pass algorithm for strongly connected components

## Problem

Compute the sizes of the five largest strongly connected components of
three directed graphs with 8,000 vertices at three edge densities.

## Algorithm

Kosaraju: (1) one DFS over the graph, recording post-order finishing
times; (2) one DFS over the reversed graph, processing vertices in
decreasing finishing time - each tree of the second pass is exactly one
SCC. Both passes run in O(n + m).

## Correctness

Two facts combine: finishing-time order is a topological order of the
condensation, and reversing the graph keeps SCCs while reversing all
inter-SCC edges; hence each second-pass tree that starts at a fresh
"source" SCC cannot leak into an already-labeled one. The test suite
cross-checks random digraphs against a brute-force definition of SCCs
(mutual reachability), and the generator plants known component sizes
(4000/2000/1000/500/300, 3000/2500/1500/700/200, 5000/1500/800/400/200)
which the solver reproduces exactly.

## Results

Top-5 sizes per graph: 4000,2000,1000,500,300; 3000,2500,1500,700,200;
5000,1500,800,400,200. Python: 0.09 s for all three graphs; the C++17
port (course-2/scc/scc.cpp) 11 ms, ~8x faster, byte-identical output
(see benchmark.md).

## Pitfalls

Recursion depth is the classic killer - the original assignment's graph
has ~875,000 vertices and naive recursive DFS overflows the interpreter
stack; both implementations use explicit stacks. The post-order
emulation must push the frame back with an incremented edge cursor
before descending, or vertices get finished too early.

