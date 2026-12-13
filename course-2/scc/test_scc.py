"""Tests for iterative Kosaraju SCC (Course 2).

Cross-checks the SCC computation against a brute-force reachability
definition of strong connectivity on random small digraphs, verifies
hand-built components, and re-derives the committed top-5 answers for the
three planted 8000-vertex datasets.
"""

import importlib.util
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
DATA = REPO / "datasets" / "data"
ANSWERS = REPO / "datasets" / "answers"

spec = importlib.util.spec_from_file_location("scc_solution", HERE / "solution.py")
sol = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sol)


class Rng:
    def __init__(self, seed):
        s = (seed ^ 0x9E3779B97F4A7C15) & ((1 << 64) - 1)
        self.s = s if s else 0x123456789ABCDEF

    def next(self):
        x = self.s
        x ^= (x << 13) & ((1 << 64) - 1)
        x ^= x >> 7
        x ^= (x << 17) & ((1 << 64) - 1)
        self.s = x
        return x

    def below(self, n):
        limit = ((1 << 64) // n) * n
        while True:
            r = self.next()
            if r < limit:
                return r % n


def brute_scc_sizes(n, edges):
    """u and v share an SCC iff mutually reachable - closure via BFS."""
    adj = {v: set() for v in range(1, n + 1)}
    radj = {v: set() for v in range(1, n + 1)}
    for u, v in edges:
        adj[u].add(v)
        radj[v].add(u)

    def reach(graph, src):
        seen = {src}
        stack = [src]
        while stack:
            x = stack.pop()
            for y in graph[x]:
                if y not in seen:
                    seen.add(y)
                    stack.append(y)
        return seen

    same = [[False] * (n + 1) for _ in range(n + 1)]
    for u in range(1, n + 1):
        fwd = reach(adj, u)    # vertices u can reach
        back = reach(radj, u)  # vertices that can reach u
        for v in fwd:
            if v in back:
                same[u][v] = True
    assigned = set()
    sizes = []
    for u in range(1, n + 1):
        if u in assigned:
            continue
        comp = [v for v in range(1, n + 1) if same[u][v]]
        assigned.update(comp)
        sizes.append(len(comp))
    sizes.sort(reverse=True)
    return sizes


def test_known_small_graphs():
    # Two 3-cycles linked by a one-way edge: SCCs of sizes 3 and 3.
    edges = [(1, 2), (2, 3), (3, 1), (4, 5), (5, 6), (6, 4), (1, 4)]
    assert sol.kosaraju(*_reverse_args(6, edges))[:2] == [3, 3]
    # A single big cycle: one SCC.
    edges = [(i, i % 7 + 1) for i in range(1, 8)]
    sizes = sol.kosaraju(*_reverse_args(7, edges))
    assert sizes == [7]


def _reverse_args(n, edges):
    adj = [[] for _ in range(n + 1)]
    radj = [[] for _ in range(n + 1)]
    for u, v in edges:
        adj[u].append(v)
        radj[v].append(u)
    return adj, radj, n


def test_random_against_brute_force():
    rng = Rng(20250201)
    for case in range(12):
        n = 8 + rng.below(45)
        m = n + rng.below(3 * n)
        edges = []
        for _ in range(m):
            u = rng.below(n) + 1
            v = rng.below(n) + 1
            if u != v:
                edges.append((u, v))
        got = sol.kosaraju(*_reverse_args(n, edges))
        expected = brute_scc_sizes(n, edges)
        assert sorted(got, reverse=True) == expected, (case, n, edges)


@pytest.mark.skipif(not (DATA / "scc-1.txt").exists(), reason="dataset not generated")
def test_dataset_planted_sizes():
    lines = ANSWERS.joinpath("scc.txt").read_text().strip().split("\n")
    expected = {}
    for ln in lines:
        label, values = ln.split(": ")
        expected[label] = [int(v) for v in values.split(",")]
    for i in (1, 2, 3):
        n, adj, radj = sol.read_graph(str(DATA / f"scc-{i}.txt"))
        assert n == 8000
        sizes = sol.kosaraju(adj, radj, n)
        assert sum(sizes) == 8000
        top = [int(v) for v in sol.top_five(sizes).split(",")]
        assert top == expected[f"scc-{i}"]
