# Analysis: 0/1 knapsack, small and large instances

## Problem

Solve 0/1 knapsack exactly for two instances: 100 items with capacity
10,000 and 2,000 items with capacity 2,000,000 (matching the
assignment's "small" and "big" files).

## Algorithm

The classical one-dimensional rolling-array DP:
dp[c] = max(dp[c], dp[c - w_i] + v_i), scanning c downward so each item
is used at most once. The small instance runs this loop in pure Python
(100 x 10,001 relaxations, ~0.15 s). The big instance is the same
recurrence vectorized with numpy - dp[w:] = maximum(dp[w:], dp[:-w] + v)
reads the pre-update slice, preserving 0/1 semantics - because
2000 x 2,000,001 = 4 x 10^9 scalar relaxations would take hours in pure
Python but ~8 s as 2,000 vector operations.

## Correctness

The recurrence is exact by induction on items (each prefix's optimum
either uses item i or not). Three independent checks: brute-force subset
enumeration for tiny instances, pure-Python vs numpy on medium
instances, and - for the big instance - a structurally different DP over
the VALUE dimension (minimum weight needed to reach each achievable
value, then the best value within capacity), which must return the same
optimum. All agree.

## Results

small: optimal-value 194949; big: optimal-value 67823. With values up to
1,000 and weights up to 500,000, the big optimum packs many small-weight
items - the value-dimension DP confirms 67,823 exactly.

## Pitfalls

Iterating c upward would allow reusing an item within the same pass
(unbounded knapsack). The numpy formulation must read the OLD slice;
dp[:-w] + v evaluated before assignment does that correctly.

