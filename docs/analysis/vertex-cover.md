# Analysis: Minimum vertex cover by reduction and branch-and-bound

## Problem

Compute the exact minimum vertex cover of three graphs (150, 200 and 250
vertices) despite the problem being NP-complete.

## Algorithm

Safe reductions first: isolated vertices are never needed; a degree-1
vertex's neighbour is always replaceable by itself, so take the
neighbour. Then branch on a maximum-degree vertex v: either exclude v -
forcing all its neighbours into the cover (add deg(v), delete the
closed neighbourhood) - or include v (add 1, delete v). Branches are
pruned with a lower bound of (cover so far) + (size of a greedy maximal
matching), valid because every vertex cover must contain at least one
endpoint of each matching edge. The incumbent starts from a
max-degree greedy 2-approximation. For bipartite inputs the optimum is
independently computed via Konig's theorem (minimum vertex cover =
maximum matching, augmenting paths) and must agree - and does, including
on the committed bipartite dataset vc-2.

## Correctness

Reductions preserve at least one optimal cover; the branching covers
both residual cases exhaustively; the matching bound is sound. Tests
brute-force all 2^n subsets for n <= 14 graphs, check Konig agreement on
random bipartite graphs, and re-derive the three committed answers.

## Results

vc-1: 88, vc-2: 99 (bipartite; Konig's maximum matching also 99),
vc-3: 125 (two planted 25-cliques cost 24 + 24, the rest of the sparse
tree structure supplies the remainder). Runtime 0.39 s.

## Pitfalls

Vertex cover is NP-complete in general - exactness here comes from small
instances plus strong bounds, not from a polynomial algorithm. The
degree-1 reduction must take the NEIGHBOUR, not the leaf.

