# Course 4 notes - NP-Complete Problems

## Big picture

The wall: many natural problems are NP-complete, and the course teaches
the three honest responses - exact algorithms that are exponential only
in a small parameter or that crush practical instances, algorithms with
provable approximation guarantees, and local-search heuristics with
empirical validation.

## Key concepts

- **Reductions as the core skill.** Vertex cover's decision version is
  NP-complete (via 3-SAT or independent set reductions); 2-SAT, by
  contrast, sits just below the wall and is solvable in linear time via
  its implication graph's SCCs. The P vs NP boundary in practice:
  one literal per side is polynomial, three is the cliff.
- **Exact algorithms that still finish.** Johnson's reweighting turns
  all-pairs shortest paths with negative edges into n Dijkstras
  (O(nm log n)) after one Bellman-Ford pass - compared to
  Floyd-Warshall's O(n^3), which at n = 1,000 is a 100-fold difference.
  Branch-and-bound with a matching lower bound and safe reductions
  solves 250-vertex vertex-cover instances exactly in milliseconds.
- **Provable approximations.** The maximal-greedy-matching 2-
  approximation for vertex cover (every cover pays at least one vertex
  per matching edge), Konig's theorem making bipartite vertex cover
  exactly a maximum matching, and the Christofides-level idea that
  structure (bipartiteness, metric closure) buys guarantees.
- **Local search with discipline.** Nearest neighbor plus 2-opt for
  TSP: no optimality claim, but validated against the exact Held-Karp
  optimum on small instances and within ~13% of the
  Beardwood-Halayama-Hammersley asymptote at n = 2,000.

## Complexity takeaways

Exponential worst cases can coexist with instant practical runs when
branch-and-bound bounds are tight (our planted clique instances search
tiny trees). For heuristics, the honest protocol is: exact oracle on
small inputs, asymptotic law at large scale, determinism throughout.

## What the assignments demonstrated

course-4/ ships exact verified solvers for APSP (with planted negative
cycles detected), TSP (validated against Held-Karp), 2-SAT (exact via
SCC, with certificates verified clause-by-clause), and vertex cover
(branch-and-bound cross-checked against Konig on bipartite inputs) -
every committed answer re-derived by an independent method.
