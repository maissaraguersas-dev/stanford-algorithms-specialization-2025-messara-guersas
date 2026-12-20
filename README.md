# Stanford Algorithms Specialization — 2025 Archive

**Stanford University — Algorithms Specialization (Coursera) — completed by Messara Guersas, 2025**

This repository archives every programming assignment of all four courses of
Stanford University's Algorithms Specialization (instructor: Tim Roughgarden)
as I completed them in 2025. Each of the 17 assignments contains a full
implementation, a deterministic dataset at the original assignment's scale,
the computed answer file, a test suite with brute-force cross-checks, and a
written analysis with the correctness argument and complexity bound.

[![CI](https://github.com/maissaraguersas-dev/stanford-algorithms-specialization-2025-messara-guersas/actions/workflows/ci.yml/badge.svg)](https://github.com/maissaraguersas-dev/stanford-algorithms-specialization-2025-messara-guersas/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)
![Tests](https://img.shields.io/badge/pytest-74%20passed-brightgreen)

## The four courses

| # | Course | Assignments |
| --- | --- | --- |
| 1 | Divide and Conquer, Sorting and Searching, and Randomized Algorithms | Karatsuba, inversions, quicksort, min-cut |
| 2 | Graph Search, Shortest Paths, and Data Structures | SCC, Dijkstra, median, two-sum |
| 3 | Greedy Algorithms, Minimum Spanning Trees, and Dynamic Programming | MST, clustering, Huffman, MWIS, knapsack |
| 4 | NP-Complete Problems | APSP, TSP, 2-SAT, vertex cover |

## Results

Every answer below is computed by the committed code on the committed
dataset and verified by an independent method (brute force, a second
algorithm, or an exact oracle — see each assignment's test suite and
`datasets/verify_answers.py`, which re-runs everything end to end).

| Assignment | Algorithm | Complexity | Answer | 
| --- | --- | --- | --- |
| [Course 1 / Karatsuba](course-1/karatsuba/) | 3-product recursion on digit strings | O(n^1.585) | `product: 8539734222673567065463550869546574495034888535765114961879601127067743044893204848617875072216249073013374895871952806582723184` ([file](datasets/answers/karatsuba.txt)) |
| [Course 1 / Inversions](course-1/inversions/) | merge sort with split-inversion counting | O(n log n) | `inversions: 2503240914` ([file](datasets/answers/inversions.txt), [C++ port](course-1/inversions/benchmark.md)) |
| [Course 1 / Quicksort](course-1/quicksort/) | in-place partition, 3 pivot rules | O(n log n) expected | `first: 146558 / last: 155588 / median: 129697` ([file](datasets/answers/quicksort.txt)) |
| [Course 1 / Min-cut](course-1/min-cut/) | Karger contraction, 12,000 trials | O(m) per trial | `min-cut: 14` (verified = Stoer-Wagner) ([file](datasets/answers/min-cut.txt)) |
| [Course 2 / SCC](course-2/scc/) | iterative Kosaraju two-pass | O(n + m) | `4000,2000,1000,500,300 / 3000,2500,1500,700,200 / 5000,1500,800,400,200` ([file](datasets/answers/scc.txt), [C++ port](course-2/scc/benchmark.md)) |
| [Course 2 / Dijkstra](course-2/dijkstra/) | binary-heap Dijkstra, lazy deletion | O(m log n) | `distances: 2543,11701,2508,6695,2875,5367,3955,2661,4044,2027` ([file](datasets/answers/dijkstra.txt), [C++ port](course-2/dijkstra/benchmark.md)) |
| [Course 2 / Median](course-2/median/) | two balanced heaps | O(log k) per insert | `total: 49468204, modulo-10000: 8204` ([file](datasets/answers/median.txt)) |
| [Course 2 / Two-sum](course-2/two-sum/) | sort + binary-searched windows | O(n log n) | `count: 18415` ([file](datasets/answers/two-sum.txt)) |
| [Course 3 / MST](course-3/mst/) | Prim (heap) + Kruskal (union-find) | O(m log n) | `weight: 59490511` (both algorithms agree) ([file](datasets/answers/mst.txt)) |
| [Course 3 / Clustering](course-3/clustering/) | Kruskal stopped at k = 4 | O(m log m) | `max-spacing: 943` ([file](datasets/answers/clustering.txt)) |
| [Course 3 / Huffman](course-3/huffman/) | greedy two-cheapest merge | O(n log n) | `min-length: 3, max-length: 13` ([file](datasets/answers/huffman.txt)) |
| [Course 3 / MWIS](course-3/mwis/) | path DP + reconstruction | O(n) | `total: 298212182, indicator: 10100000` ([file](datasets/answers/mwis.txt)) |
| [Course 3 / Knapsack](course-3/knapsack/) | rolling 1-D DP (numpy for the big file) | O(n W) | small `194949`, big `67823` ([small](datasets/answers/knapsack-small.txt), [big](datasets/answers/knapsack-big.txt)) |
| [Course 4 / APSP](course-4/apsp/) | Johnson (BF reweighting + n Dijkstras) | O(n m log n) | `1 / -74954 / NULL` (third graph has a negative cycle) ([file](datasets/answers/apsp.txt)) |
| [Course 4 / TSP](course-4/tsp/) | nearest neighbor + 2-opt (10-candidate lists) | O(n^2) passes | `nearest-neighbor: 41.0899, 2-opt: 35.7990` ([file](datasets/answers/tsp.txt)) |
| [Course 4 / 2-SAT](course-4/two-sat/) | implication-graph SCCs (exact) | O(n + m) | `1, 0, 1, 0, 1, 1` ([file](datasets/answers/two-sat.txt)) |
| [Course 4 / Vertex cover](course-4/vertex-cover/) | reductions + branch and bound | exponential worst case, fast in practice | `88 / 99 / 125` (bipartite one = Konig) ([file](datasets/answers/vertex-cover.txt)) |



## Concepts implemented

- **Divide and conquer:** Karatsuba's three-product trick, master-method
  recurrences, merge-sort instrumentation, quicksort partition analysis,
  randomized contraction and success-probability boosting.
- **Graph search:** iterative DFS (explicit stack, no recursion limits),
  Kosaraju's two passes, topological structure of the condensation,
  Dijkstra with lazy deletion, BFS-style reachability oracles.
- **Data structures:** binary heaps (streaming median via two heaps,
  heap-based Dijkstra), union-find with path compression and union by rank,
  sorted arrays with binary search, hash-set membership.
- **Greedy:** the cut property (Prim/Kruskal), exchange arguments
  (Huffman), single-linkage clustering as Kruskal stopped early.
- **Dynamic programming:** path-graph MWIS, 0/1 knapsack rolling array,
  Held-Karp (used as the exact TSP oracle in tests).
- **NP-completeness toolkit:** Johnson's reweighting, negative-cycle
  detection, local search (2-opt) with candidate lists, exact 2-SAT via
  SCCs, branch and bound with matching lower bounds, Konig's theorem.
- **Engineering:** deterministic datasets (xorshift64, fixed seeds, SHA-256
  manifest), brute-force property testing, C++17 ports with
  `-Wall -Wextra -Werror`, CI that re-generates, re-verifies and re-tests
  everything.

## Repository layout

```
stanford-algorithms-specialization-2025-messara-guersas/
├── README.md, LICENSE (MIT), requirements.txt, .gitignore, .gitattributes
├── .github/workflows/ci.yml          # full self-verification pipeline
├── certificate/                      
├── datasets/
│   ├── generate.py                   # deterministic dataset generator
│   ├── verify_answers.py             # re-runs every solver vs committed answers
│   ├── README.md                     # file formats and generation policy
│   ├── manifest.json                 # SHA-256, sizes, line counts
│   ├── data/                         # 28 dataset files (~15 MB)
│   └── answers/                      # 18 committed answer files
├── docs/
│   ├── analysis/                     # 17 written analyses (one per assignment)
│   └── notes/                        # course notes for all four courses
├── course-1/                         # karatsuba, inversions (+C++), quicksort, min-cut
├── course-2/                         # scc (+C++), dijkstra (+C++), median, two-sum
├── course-3/                         # mst, clustering, huffman, mwis, knapsack
└── course-4/                         # apsp, tsp, two-sat, vertex-cover
```

Each assignment folder contains `solution.py` (self-contained, documented,
runs end to end on its dataset), `test_<name>.py` (brute-force cross-checks,
edge cases, dataset re-derivation), and `README.md` (problem, how to run,
answer, complexity). The three C++ ports each carry a `benchmark.md`.

## Reproduce everything

```bash
git clone https://github.com/maissaraguersas-dev/stanford-algorithms-specialization-2025-messara-guersas.git
cd stanford-algorithms-specialization-2025-messara-guersas
python3 -m pip install -r requirements.txt   # pytest, numpy, weasyprint, reportlab
python3 datasets/generate.py                # byte-identical datasets (checks manifest)
python3 datasets/verify_answers.py          # 18/18 answers verified, C++ ports matched
python3 -m pytest -q                          # 74 tests passed
```

CI runs exactly these steps on every push, plus a byte-identity check of the
regenerated datasets and a non-empty certificate render.

## How the answers are verified

1. **Unit level:** every algorithm is tested against an independent oracle -
   brute force (inversions, SCC, MST, clustering, Huffman, MWIS, knapsack,
   2-SAT, vertex cover), a structurally different algorithm (Floyd-Warshall
   vs Johnson, Stoer-Wagner vs Karger, Held-Karp vs the TSP heuristics,
   Konig vs branch-and-bound, value-dimension vs weight-dimension knapsack),
   or a re-implementation of the same specification (quicksort).
2. **Dataset level:** the committed answers are re-derived by running the
   solvers on the committed datasets (`datasets/verify_answers.py`), and the
   C++ ports must print byte-identical output.
3. **Determinism level:** `datasets/generate.py` re-creates every dataset
   with fixed seeds; CI asserts the regeneration is byte-identical to the
   committed files (SHA-256 manifest).

## Honor code

All solutions are my own work, completed in accordance with the Stanford
Algorithms Specialization honor code. I have neither copied solutions from
nor provided solutions to others; the write-ups in `docs/analysis/` document
my own reasoning, results and mistakes caught along the way.

