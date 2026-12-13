# Analysis: Huffman codes: codeword lengths

## Problem

Build an optimal prefix-free binary code for 1,000 symbols with given
weights and report the minimum and maximum codeword lengths.

## Algorithm

Huffman's greedy: repeatedly merge the two cheapest symbols into a new
node whose weight is their sum; every merge deepens all leaves of the
two merged subtrees by one. Ties are broken by insertion order, making
the tree deterministic. The resulting code minimizes the weighted total
sum(w_i * depth_i) - the standard exchange argument shows any code tree
with two sibling-swappable leaves can be improved, and Huffman's merge
choice is precisely the safe one.

## Correctness

The tests verify optimality against an independent subset DP that
computes the minimum of sum(w_i * depth_i) over all full binary trees
(f(S) = weight(S) + min over splits) for up to 8 symbols, and confirm
the balanced structure forced by equal weights. With the zipf-like
weights floor(10^9/i), the depth profile follows the entropy: short
codes for the heaviest symbols.

## Results

min-length: 3, max-length: 13. The heaviest symbol (weight 10^9) sits at
depth 3, and the lightest (weight 10^6) at depth 13 - consistent with
log2(total/w) ranging from ~2.9 to ~13. Runtime 0.03 s.

## Pitfalls

Depth must be computed on leaves only (internal nodes are not codewords);
tie-breaking policy can permute individual symbol lengths, so the
committed lengths are those of the documented deterministic tie-break.

