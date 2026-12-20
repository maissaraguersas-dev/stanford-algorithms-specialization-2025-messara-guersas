#!/usr/bin/env python3
"""2-SAT solved exactly via strongly connected components (Course 4).

A 2-CNF formula is satisfiable if and only if no variable ends up in the
same strongly connected component as its own negation in the implication
graph (clauses (a OR b) contribute the edges not-a -> b and not-b -> a).
Because every implication is an edge, an SCC forces all its literals to
share one truth value, so x and not-x in one SCC is exactly a contradiction.

The program builds the implication graph over 2n nodes, runs the iterative
Kosaraju two-pass SCC algorithm (O(n + m), no recursion), decides
satisfiability, and - when satisfiable - extracts an assignment from the
topological order of the condensation (x is true when the component of x
comes after the component of not-x), then verifies every clause against
the assignment as a run-time self-check. This is exact and deterministic,
unlike Papadimitriou's randomized local search, which the course presents
for the same problem (see the analysis document for the comparison).

Default inputs: datasets/data/two-sat-{1..6}.txt (each: header 'n m',
then m clauses 'a b' with negative literals denoting negation).
"""

from __future__ import annotations

import argparse
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
DATA_DIR = REPO_ROOT / "datasets" / "data"
DEFAULT_INPUTS = [DATA_DIR / f"two-sat-{i}.txt" for i in range(1, 7)]


def node(lit: int) -> int:
    """Implication-graph node: 2*(v-1) for literal +v, +1 for -v."""
    return 2 * (abs(lit) - 1) + (0 if lit > 0 else 1)


def read_formula(path: str) -> tuple[int, list]:
    tokens = [int(t) for t in Path(path).read_text().split()]
    n, m = tokens[0], tokens[1]
    clauses = []
    pos = 2
    for _ in range(m):
        clauses.append((tokens[pos], tokens[pos + 1]))
        pos += 2
    return n, clauses


def build_graph(n: int, clauses: list) -> list:
    graph = [[] for _ in range(2 * n)]
    for a, b in clauses:
        graph[node(-a)].append(node(b))
        graph[node(-b)].append(node(a))
    return graph


def scc_components(graph: list) -> tuple[list, list]:
    """Iterative Kosaraju: (component label per node, components in
    topological order of the condensation - sources first)."""
    size = len(graph)
    order = []
    seen = [False] * size
    for start in range(size):
        if seen[start]:
            continue
        seen[start] = True
        stack = [(start, 0)]
        while stack:
            v, i = stack.pop()
            if i < len(graph[v]):
                stack.append((v, i + 1))
                w = graph[v][i]
                if not seen[w]:
                    seen[w] = True
                    stack.append((w, 0))
            else:
                order.append(v)
    rgraph = [[] for _ in range(size)]
    for u in range(size):
        for v in graph[u]:
            rgraph[v].append(u)
    comp = [-1] * size
    labels = []
    for start in reversed(order):
        if comp[start] != -1:
            continue
        label = len(labels)
        labels.append([])
        comp[start] = label
        stack = [start]
        while stack:
            v = stack.pop()
            labels[label].append(v)
            for w in rgraph[v]:
                if comp[w] == -1:
                    comp[w] = label
                    stack.append(w)
    return comp, labels


def solve_two_sat(n: int, clauses: list) -> list | None:
    """Return a satisfying assignment (True for literal +v at index v-1) or None."""
    graph = build_graph(n, clauses)
    comp, _ = scc_components(graph)
    for v in range(1, n + 1):
        if comp[node(v)] == comp[node(-v)]:
            return None
    # Components are labelled in topological order (sources first): a
    # literal is true when its component appears after its negation's.
    value = [False] * (n + 1)
    for v in range(1, n + 1):
        value[v] = comp[node(v)] > comp[node(-v)]
    for a, b in clauses:
        va = value[abs(a)] == (a > 0)
        vb = value[abs(b)] == (b > 0)
        assert va or vb, "self-check: derived assignment violates a clause"
    return value


def main(argv=None) -> None:
    parser = argparse.ArgumentParser(description="Exact 2-SAT via SCC")
    parser.add_argument("inputs", nargs="*",
                        default=[str(p) for p in DEFAULT_INPUTS],
                        help="formula files (header 'n m', then 'a b' clauses)")
    args = parser.parse_args(argv)
    for path in args.inputs:
        n, clauses = read_formula(path)
        result = solve_two_sat(n, clauses)
        name = Path(path).name.replace(".txt", "")
        print(f"{name}: {0 if result is None else 1}")


if __name__ == "__main__":
    main()
