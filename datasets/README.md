# Datasets

Every input file for the 17 programming assignments lives in `data/` and is
produced deterministically by `generate.py`:

```bash
python3 datasets/generate.py            # regenerate everything (30-60 s)
python3 datasets/generate.py --only scc two-sum   # regenerate a subset
```

Reproducibility: the generator uses its own xorshift64 PRNG with a fixed
per-dataset seed and rejection sampling, so the output is byte-for-byte
identical on every platform and Python version. `manifest.json` records the
SHA-256, byte size and line count of every generated file; regenerating
after a fresh clone reproduces the manifest exactly (this is asserted in
CI). Graph structures with planted answers (SCC sizes, min-cut bridges,
2-SAT labels, negative cycles) are self-checked by assertions inside the
generator - a successful run certifies the intended structure.

Answers produced by running the solvers on these datasets are committed
under `answers/` (one file per assignment, exactly the solver's stdout).
`verify_answers.py` re-runs every solver - including the C++ ports where
they exist - and diffs its output against the committed answers.

## File formats

| File | Assignment | Format |
| --- | --- | --- |
| `karatsuba.txt` | Course 1 / Karatsuba | two lines: the two 64-digit operands (first 64 digits of pi and e) |
| `inversions.txt` | Course 1 / Inversions | 100,000 lines: a permutation of 1..100000 |
| `quicksort.txt` | Course 1 / Quicksort | 10,000 lines: distinct integers from 1..100000 |
| `min-cut.txt` | Course 1 / Min cut | 200 lines: `v u1 u2 ...` adjacency lists; two dense clusters joined by a planted 14-edge cut |
| `scc-1.txt`, `scc-2.txt`, `scc-3.txt` | Course 2 / SCC | header `n m` then `u v` edges; 8000 vertices, three densities; planted component sizes 4000/2000/1000/500/300, 3000/2500/1500/700/200, 5000/1500/800/400/200 |
| `dijkstra.txt` | Course 2 / Dijkstra | header `n m` then `u v w` edges; 200 vertices, ~2500 edges, weights 1..10000 |
| `median.txt` | Course 2 / Median | 10,000 lines: integers 0..10000 |
| `two-sum.txt` | Course 2 / Two-sum | 1,000,000 lines: distinct integers in [-10^11, 10^11] |
| `mst.txt` | Course 3 / MST | header `n m` then `u v w`; 500 vertices, 2499 edges, weights 1..10^6 |
| `clustering.txt` | Course 3 / Clustering | header `n m` then `u v cost`; 500 vertices planted in 4 planar blobs |
| `huffman.txt` | Course 3 / Huffman | header `n` then n weights (floor(10^9 / i)) |
| `mwis.txt` | Course 3 / MWIS | header `n` then n path-graph weights |
| `knapsack-small.txt` | Course 3 / Knapsack | header `capacity n` then n lines `value weight`; 10,000 / 100 |
| `knapsack-big.txt` | Course 3 / Knapsack | header `capacity n` then n lines `value weight`; 2,000,000 / 2000 |
| `apsp-1.txt` | Course 4 / APSP | header `n m` then `u v w`; 1000 vertices, 5000 edges, all weights positive |
| `apsp-2.txt` | Course 4 / APSP | same shape; inter-block edges as low as -5000, no negative cycle |
| `apsp-3.txt` | Course 4 / APSP | same shape; one planted negative cycle (block 10) |
| `tsp.txt` | Course 4 / TSP | header `n` then `x y`; 2000 points uniform in the unit square |
| `two-sat-1..6.txt` | Course 4 / 2-SAT | header `n m` then m clauses `a b` (negative literal = negation); labels planted 1,0,1,0,1,1 |
| `vc-1.txt` | Course 4 / Vertex cover | header `n m` then `u v`; 150 vertices, general graph |
| `vc-2.txt` | Course 4 / Vertex cover | 200 vertices, bipartite (1..100 vs 101..200) |
| `vc-3.txt` | Course 4 / Vertex cover | 250 vertices, two 25-cliques plus sparse remainder |

Sizes were chosen to match the original assignments' scale (100k inversions,
1M two-sum values, 2000 TSP cities, capacity-2,000,000 knapsack) while
keeping the whole archive a few tens of megabytes and every solver
runnable in under a minute on a laptop.
