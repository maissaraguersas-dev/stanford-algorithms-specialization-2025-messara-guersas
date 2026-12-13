# Analysis: 2-SAT solved exactly with strongly connected components

## Problem

For each of six 2-CNF formulas (up to 20,000 variables and 30,000
clauses) decide satisfiability, answering 1 or 0 per instance.

## Algorithm

Build the implication graph: clause (a OR b) contributes edges
not-a -> b and not-b -> a. A formula is satisfiable iff no variable
shares an SCC with its own negation (an SCC forces all its literals to
one truth value, so x and not-x together are a contradiction). Kosaraju
(iterative, O(n + m)) computes the SCCs; for satisfiable instances an
assignment falls out of the topological order of the condensation
(x true when its component follows its negation's). The assignment is
verified clause-by-clause at run time. This is exact and deterministic -
in contrast to Papadimitriou's randomized local search from the
lectures (O(n^2) expected restarts, no certificate of unsatisfiability),
which the same problem motivated.

## Correctness

Satisfiability characterization plus the clause-level verification of
the produced assignment; tests brute-force enumerate all 2^n
assignments for small formulas and match on 15 random instances
(satisfiable and unsatisfiable), and the six dataset labels
(planted 1,0,1,0,1,1) are re-derived.

## Results

two-sat-1..6: 1, 0, 1, 0, 1, 1 - the two dense random instances (clause/
variable ratios 5.2 and 5.0, far above the 2-SAT threshold of 1) are
unsatisfiable, exactly as random-formula theory predicts; the planted
instances are satisfiable with certificates. Runtime 0.24 s.

## Pitfalls

Implication edges must be added for BOTH orderings of the two literals;
variable indices need a stable mapping for x and not-x nodes
(2v / 2v+1 with negation as XOR 1).

