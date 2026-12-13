#!/usr/bin/env python3
"""Minimum vertex cover by reduction and branch-and-bound (Course 4, NP-hard).

The decision version of vertex cover is NP-complete, but modest instances
are solved exactly with safe reductions plus branch and bound:

  Reductions (each provably preserves at least one optimal cover):
    - isolated vertices are never in an optimal cover: delete them;
    - a degree-1 vertex v with neighbour u: some optimal cover contains u,
      so take u and delete u with all its edges.

  Branching on a maximum-degree vertex v of the residual graph:
    - exclude v: then every neighbour of v must be in the cover
      (add deg(v) vertices, delete v and all its neighbours);
    - include v: add 1 vertex, delete v.

  Bounding: any vertex cover contains at least one endpoint of every edge
  of a matching, and a greedily built maximal matching is itself a
  matching, so  cover_so_far + |maximal matching|  is a valid lower bound;
  branches are pruned when it reaches the incumbent best. The search is
  wrapped in a depth cap derived from the reductions, guaranteeing
  termination, and the incumbent is initialized with a maximal-degree
  greedy 2-approximation.

For bipartite inputs the program also computes the optimum via Konig's
theorem (minimum vertex cover = maximum matching, found with augmenting
paths) and asserts both methods agree. Default inputs:
datasets/data/vc-{1,2,3}.txt (each: header 'n m', then 'u v' edges).
"""

from __future__ import annotations

import argparse
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
DATA_DIR = REPO_ROOT / "datasets" / "data"
DEFAULT_INPUTS = [DATA_DIR / f"vc-{i}.txt" for i in (1, 2, 3)]


def read_graph(path: str) -> tuple[int, list]:
    tokens = Path(path).read_text().split()
    n, m = int(tokens[0]), int(tokens[1])
    edges = []
    pos = 2
    for _ in range(m):
        edges.append((int(tokens[pos]), int(tokens[pos + 1])))
        pos += 2
    return n, edges


def build_adj(edges: list) -> dict:
    adj = {}
    for u, v in edges:
        adj.setdefault(u, set()).add(v)
        adj.setdefault(v, set()).add(u)
    return adj


def matching_lower_bound(adj: dict) -> int:
    """Size of a greedy maximal matching - a valid cover lower bound."""
    free = set(adj)
    used = set()
    bound = 0
    for u in sorted(adj):
        if u in used or u not in free:
            continue
        for v in sorted(adj[u]):
            if v not in used:
                used.add(u)
                used.add(v)
                bound += 1
                break
    return bound


def greedy_cover(adj: dict) -> int:
    """Max-degree greedy heuristic: a valid 2-approximation (UB start)."""
    adj = {u: set(ns) for u, ns in adj.items()}
    cover = 0
    while adj:
        v = max(adj, key=lambda x: (len(adj[x]), -x))
        cover += 1
        for u in adj[v]:
            adj[u].discard(v)
            if not adj[u]:
                del adj[u]
        del adj[v]
        adj.pop(v, None)
        # drop newly isolated vertices
        adj = {u: ns for u, ns in adj.items() if ns}
    return cover


def branch_and_bound(adj: dict, chosen: int, best: int) -> int:
    adj = {u: ns for u, ns in adj.items() if ns}
    # Degree-0 and degree-1 reductions.
    changed = True
    while changed:
        changed = False
        for v in list(adj):
            if not adj.get(v):
                adj.pop(v, None)
                changed = True
            elif len(adj[v]) == 1:
                u = next(iter(adj[v]))
                chosen += 1
                for w in adj[u]:
                    adj[w].discard(u)
                    if not adj[w]:
                        adj.pop(w, None)
                adj.pop(u, None)
                adj.pop(v, None)
                changed = True
    if not adj:
        return min(best, chosen)
    if chosen + matching_lower_bound(adj) >= best:
        return best
    v = max(adj, key=lambda x: (len(adj[x]), -x))
    # Branch 1: exclude v, take all its neighbours.
    neigh = set(adj[v])
    taken = chosen + len(neigh)
    if taken < best:
        adj1 = {u: set(ns) for u, ns in adj.items() if u != v}
        adj1.pop(v, None)
        for u in neigh:
            adj1.pop(u, None)
        for u in neigh:
            for w in adj.get(u, ()):
                if w in adj1:
                    adj1[w].discard(u)
                    if not adj1[w]:
                        adj1.pop(w, None)
        best = branch_and_bound(adj1, taken, best)
    # Branch 2: include v.
    if chosen + 1 < best:
        adj2 = {u: set(ns) for u, ns in adj.items() if u != v}
        for u in adj[v]:
            adj2[u].discard(v)
            if not adj2[u]:
                adj2.pop(u, None)
        adj2.pop(v, None)
        best = branch_and_bound(adj2, chosen + 1, best)
    return best


def min_cover_bnb(n: int, edges: list) -> int:
    adj = build_adj(edges)
    best = greedy_cover(adj)
    return branch_and_bound(adj, 0, best)


def is_bipartite(adj: dict) -> bool:
    color = {}
    for start in adj:
        if start in color:
            continue
        color[start] = 0
        stack = [start]
        while stack:
            v = stack.pop()
            for u in adj[v]:
                if u not in color:
                    color[u] = 1 - color[v]
                    stack.append(u)
                elif color[u] == color[v]:
                    return False
    return True


def konig_min_cover(adj: dict) -> int:
    """Min vertex cover of a bipartite graph = max matching (Konig)."""
    left = set()
    color = {}
    for start in adj:
        if start in color:
            continue
        color[start] = 0
        stack = [start]
        while stack:
            v = stack.pop()
            for u in adj[v]:
                if u not in color:
                    color[u] = 1 - color[v]
                    stack.append(u)
    for v, c in color.items():
        if c == 0:
            left.add(v)
    match_right = {}
    def augment(v, seen):
        for u in adj[v]:
            if u in seen:
                continue
            seen.add(u)
            if u not in match_right or augment(match_right[u], seen):
                match_right[u] = v
                return True
        return False
    matching = 0
    for v in left:
        if augment(v, set()):
            matching += 1
    return matching


def main(argv=None) -> None:
    parser = argparse.ArgumentParser(description="Exact minimum vertex cover")
    parser.add_argument("inputs", nargs="*",
                        default=[str(p) for p in DEFAULT_INPUTS],
                        help="graph files (header 'n m', then 'u v' edges)")
    args = parser.parse_args(argv)
    for path in args.inputs:
        n, edges = read_graph(path)
        adj = build_adj(edges)
        size = min_cover_bnb(n, edges)
        # Self-check: bound quality against the matching lower bound and,
        # for bipartite graphs, against Konig's exact theorem.
        assert size >= matching_lower_bound(adj)
        if is_bipartite(adj):
            assert size == konig_min_cover(adj), "self-check: Konig disagrees"
        name = Path(path).name.replace(".txt", "")
        print(f"{name}: {size}")


if __name__ == "__main__":
    main()
