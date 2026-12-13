# Course 3 notes - Greedy Algorithms, Minimum Spanning Trees, and Dynamic Programming

## Big picture

Two of the three fundamental algorithm-design paradigms in one course:
greedy algorithms, whose correctness always rests on an exchange
argument or a matroid-style structure, and dynamic programming, which
wins by remembering subproblem optima. Knowing when greedy fails is as
important as knowing when it works.

## Key concepts

- **Greedy needs a certificate.** Huffman's merge-the-two-cheapest rule
  is optimal for the weighted-total objective; the ratio rule for
  scheduling is provably optimal while the difference rule is not
  (the lecture's counterexample pairs a heavy-long job against
  light-short ones). Our Huffman implementation is verified against a
  brute-force DP over all full binary trees.
- **Cut property and the MST twins.** Prim (grow one tree, always take
  the cheapest leaving edge) and Kruskal (scan edges ascending, accept
  across-component edges with union-find) both instantiate the cut
  property; running both and getting identical totals is a run-time
  proof on every input. Union-find with path compression and union by
  rank gives the m alpha(n) near-linearity.
- **Single linkage as Kruskal stopped early.** The max-spacing
  k-clustering is exactly the forest after n-k merges; the next
  cheapest cross edge is the spacing, and it is optimal - a one-line
  reduction that turns a clustering question into a sorting question.
- **Dynamic programming on paths and knapsacks.** The MWIS recurrence
  best[i] = max(best[i-1], best[i-2] + w_i) shows DP's essence: an
  optimum that depends on a constant-size summary of history. Knapsack
  is the canonical pseudo-polynomial DP, O(nW) - fine at W = 10,000,
  needing vectorization (the same recurrence, array-sliced) at
  W = 2,000,000.

## Complexity takeaways

Greedy: sort once, then linear passes - O(m log m) or better, but only
with a proof. DP: identify subproblems whose count x cost fits the
budget; the knapsack table is the clean example of cost scaling with a
numeric parameter rather than n alone.

## What the assignments demonstrated

course-3/ implements all five with verification at each level: MST
double-solved and brute-forced on tiny graphs, clustering checked
against full partition enumeration, Huffman against a subset DP, MWIS
against 2^n enumeration, knapsack against brute force plus an
independent value-dimension DP at full scale.
