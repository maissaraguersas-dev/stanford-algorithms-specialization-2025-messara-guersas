# Analysis: Max-spacing k-clustering via single linkage

## Problem

Cluster 500 vertices into k = 4 clusters maximizing the spacing - the
minimum cost of any edge crossing the cluster partition.

## Algorithm

Single-linkage clustering is Kruskal stopped early: sort edges by cost,
merge the two clusters they connect until exactly k clusters remain.
The next edge Kruskal would accept is the cheapest edge crossing the
final k-clustering, which is therefore exactly its spacing - and it is
the largest possible, because any 4-clustering that separates the
endpoints of that edge into different clusters would have some crossing
edge no more expensive, and one that puts them together still has to
cut somewhere later in the sorted order.

## Correctness

The exchange argument above is verified empirically: the test suite
brute-forces small instances by enumerating every k-partition and
maximizing the minimal crossing cost, and matches. The dataset plants
four well-separated planar blobs, and the committed answer equals the
cheapest inter-blob edge, with every intra-blob edge cheaper
(verified in the test).

## Results

max-spacing: 943 (blobs are centers at distance 14, sigma-sized spread;
the cheapest sampled inter-blob edge costs 943 after scaling distances
by 100). Runtime 0.07 s.

## Pitfalls

The spacing is the cost of the NEXT merging edge, not the last merged
one; counting clusters must include singleton clusters.

