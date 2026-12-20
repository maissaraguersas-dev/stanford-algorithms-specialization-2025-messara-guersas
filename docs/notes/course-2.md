# Course 2 notes - Graph Search, Shortest Paths, and Data Structures

## Big picture

Graphs at scale: linear-time exploration algorithms (with the right data
structure doing the heavy lifting), and how the choice of heap, array or
hash set changes what is computable at all.

## Key concepts

- **DFS/SCC structure (Kosaraju).** Finishing times of a first DFS give
  a topological order of the condensation; a second DFS on the reversed
  graph in decreasing finish order then isolates each strongly connected
  component in one sweep. O(n + m) total - the key at 8,000 vertices is
  iterative rather than recursive DFS, or the interpreter stack dies.
- **Breadth-first as shortest path.** BFS solves unweighted shortest
  paths; weighted non-negative shortest paths need the greedy invariant
  of Dijkstra plus a priority queue for efficiency (O(m log n) with a
  binary heap, lazy deletion instead of decrease-key).
- **Two heaps for a running median.** A max-heap for the lower half and
  a min-heap for the upper half, balanced to within one element, answers
  "median so far" in O(log k) per insertion. The data structure insight:
  only the boundary between halves needs to be maintained, not full
  order.
- **Hash-based set membership at scale.** The two-sum problem looks
  quadratic in the size of the target range; sorting plus binary
  searches (or hashing) reduces it to near-linear - the lesson is to
  pre-process into a structure that makes each query cheap.

## Complexity takeaways

Linear-time graph exploration is optimal (every edge must at least be
read). Dijkstra's log n factor is the price of weights; the heap choice
is what separates Theta(n^2) array scans from Theta(m log n). Streaming
variants (median) trade tiny maintenance cost per element for constant
query time later.

## What the assignments demonstrated

course-2/ implements all four at the original scales: SCC at 8,000
vertices with planted component sizes reproduced exactly, Dijkstra on
200 vertices verified against Bellman-Ford, a streaming median whose
10,000 medians are checked one by one, and a million-value two-sum
whose 18,415 targets are re-derived in ~1.4 s. SCC and Dijkstra also
ship C++17 ports (8x and 12x speedups, byte-identical outputs).
