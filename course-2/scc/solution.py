#!/usr/bin/env python3
"""Strongly connected components via iterative Kosaraju (Course 2).

Computes the SCCs of a directed graph with Kosaraju's two-pass algorithm:
(1) run DFS on the graph, recording post-order finishing times;
(2) run DFS on the reversed graph, processing vertices in decreasing
finishing time; every tree of the second pass is exactly one SCC.

Both passes use an explicit stack (no recursion), so the 8000-vertex
datasets cannot overflow the interpreter stack. Running time is
O(n + m). For each input graph the five largest SCC sizes are printed in
decreasing order (padded with zeros when fewer than five exist), matching
the format of the original programming assignment.

Default inputs: datasets/data/scc-1.txt, scc-2.txt, scc-3.txt
(each: header 'n m', then m lines 'u v', 8000 vertices at three densities).
A C++17 port lives in scc.cpp; see benchmark.md.
"""

from __future__ import annotations

import argparse
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
DATA_DIR = REPO_ROOT / "datasets" / "data"
DEFAULT_INPUTS = [DATA_DIR / f"scc-{i}.txt" for i in (1, 2, 3)]


def read_graph(path: str) -> tuple[int, list]:
    tokens = Path(path).read_text().split()
    n, m = int(tokens[0]), int(tokens[1])
    adj = [[] for _ in range(n + 1)]
    radj = [[] for _ in range(n + 1)]
    pos = 2
    for _ in range(m):
        u, v = int(tokens[pos]), int(tokens[pos + 1])
        pos += 2
        adj[u].append(v)
        radj[v].append(u)
    return n, adj, radj


def finishing_order(adj: list, n: int) -> list:
    """Post-order of a DFS over the whole graph, computed iteratively."""
    order = []
    seen = [False] * (n + 1)
    for start in range(1, n + 1):
        if seen[start]:
            continue
        seen[start] = True
        stack = [(start, 0)]
        while stack:
            v, i = stack.pop()
            if i < len(adj[v]):
                stack.append((v, i + 1))
                w = adj[v][i]
                if not seen[w]:
                    seen[w] = True
                    stack.append((w, 0))
            else:
                order.append(v)
    return order


def kosaraju(adj: list, radj: list, n: int) -> list:
    """Return the list of SCC sizes."""
    order = finishing_order(adj, n)
    comp = [0] * (n + 1)
    sizes = []
    for start in reversed(order):
        if comp[start] != 0:
            continue
        label = len(sizes) + 1
        size = 0
        stack = [start]
        comp[start] = label
        while stack:
            v = stack.pop()
            size += 1
            for w in radj[v]:
                if comp[w] == 0:
                    comp[w] = label
                    stack.append(w)
        sizes.append(size)
    sizes.sort(reverse=True)
    return sizes


def top_five(sizes: list) -> str:
    top = (sizes + [0, 0, 0, 0, 0])[:5]
    return ",".join(str(s) for s in top)


def main(argv=None) -> None:
    parser = argparse.ArgumentParser(description="Kosaraju SCC sizes")
    parser.add_argument("inputs", nargs="*",
                        default=[str(p) for p in DEFAULT_INPUTS],
                        help="one or more graph files (header 'n m', then 'u v' edges)")
    args = parser.parse_args(argv)
    for path in args.inputs:
        n, adj, radj = read_graph(path)
        sizes = kosaraju(adj, radj, n)
        assert sum(sizes) == n, "self-check: component sizes must partition the graph"
        name = Path(path).name.replace(".txt", "")
        print(f"{name}: {top_five(sizes)}")


if __name__ == "__main__":
    main()
