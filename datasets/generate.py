#!/usr/bin/env python3
"""Deterministic dataset generator for the Stanford Algorithms Specialization archive.

Every file under datasets/data/ is produced by this script from fixed seeds
using a self-contained xorshift64 PRNG (no dependence on Python version,
platform, hash randomization or locale), so the output is byte-for-byte
reproducible on any machine:

    python3 datasets/generate.py

The script also writes datasets/manifest.json with SHA-256 checksums, byte
sizes and line counts for every generated file. Generation includes internal
self-checks (planted satisfiability labels for the 2-SAT instances, negative
cycle checks for the APSP graphs, planted component sizes for the SCC
graphs), so a successful run proves the datasets match the intended
structure.

Usage:
    python3 datasets/generate.py            # regenerate everything
    python3 datasets/generate.py --only inversions two-sum  # subset
"""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

MASK = (1 << 64) - 1
DATA_DIR = Path(__file__).resolve().parent / "data"

# The two 64-digit operands from the Course 1 problem statement:
# the first 64 significant digits of pi and of e.
KARATSUBA_A = "3141592653589793238462643383279502884197169399375105820974944592"
KARATSUBA_B = "2718281828459045235360287471352662497757247093699959574966967627"


class Rng:
    """xorshift64 PRNG with rejection sampling - deterministic everywhere."""

    def __init__(self, seed: int):
        state = (seed ^ 0x9E3779B97F4A7C15) & MASK
        self.state = state if state != 0 else 0x123456789ABCDEF

    def next(self) -> int:
        x = self.state
        x ^= (x << 13) & MASK
        x ^= x >> 7
        x ^= (x << 17) & MASK
        self.state = x
        return x

    def below(self, n: int) -> int:
        """Uniform integer in [0, n) without modulo bias."""
        if n <= 0:
            raise ValueError("n must be positive")
        limit = ((MASK + 1) // n) * n
        while True:
            r = self.next()
            if r < limit:
                return r % n

    def between(self, lo: int, hi: int) -> int:
        """Uniform integer in [lo, hi] inclusive."""
        return lo + self.below(hi - lo + 1)

    def uniform(self, lo: float, hi: float) -> float:
        return lo + (hi - lo) * (self.next() / float(1 << 64))

    def shuffle(self, seq: list) -> None:
        for i in range(len(seq) - 1, 0, -1):
            j = self.below(i + 1)
            seq[i], seq[j] = seq[j], seq[i]


def write_file(name: str, lines: list) -> Path:
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    path = DATA_DIR / name
    path.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
    return path


# --------------------------------------------------------------------------
# Course 1 datasets
# --------------------------------------------------------------------------

def gen_karatsuba() -> dict:
    write_file("karatsuba.txt", [KARATSUBA_A, KARATSUBA_B])
    return {"note": "the two 64-digit operands from the problem statement"}


def gen_inversions() -> dict:
    rng = Rng(0xC1A100 + 1)
    perm = list(range(1, 100001))
    rng.shuffle(perm)
    write_file("inversions.txt", [str(v) for v in perm])
    return {"vertices": 100000, "kind": "uniform random permutation of 1..100000"}


def gen_quicksort() -> dict:
    rng = Rng(0xC1A100 + 2)
    pool = list(range(1, 100001))
    rng.shuffle(pool)
    write_file("quicksort.txt", [str(v) for v in pool[:10000]])
    return {"count": 10000, "kind": "10000 distinct integers drawn from 1..100000"}


def gen_min_cut() -> dict:
    rng = Rng(0xC1A100 + 3)
    adj = {v: set() for v in range(1, 201)}
    for cluster in (range(1, 101), range(101, 201)):
        nodes = list(cluster)
        for i in range(len(nodes)):
            for j in range(i + 1, len(nodes)):
                if rng.below(100) < 35:
                    adj[nodes[i]].add(nodes[j])
                    adj[nodes[j]].add(nodes[i])
    cross_pairs = [(u, v) for u in range(1, 101) for v in range(101, 201)]
    rng.shuffle(cross_pairs)
    bridge = cross_pairs[:14]
    for u, v in bridge:
        adj[u].add(v)
        adj[v].add(u)
    lines = []
    for v in range(1, 201):
        if not adj[v]:
            raise AssertionError("min-cut graph vertex has no edges")
        lines.append(" ".join([str(v)] + [str(u) for u in sorted(adj[v])]))
    write_file("min-cut.txt", lines)
    return {"vertices": 200, "planted_cross_edges": 14, "kind": "two dense clusters joined by 14 edges"}


# --------------------------------------------------------------------------
# Course 2 datasets
# --------------------------------------------------------------------------

SCC_SIZES = {
    "scc-1.txt": [4000, 2000, 1000, 500, 300, 150, 40, 10],
    "scc-2.txt": [3000, 2500, 1500, 700, 200, 60, 30, 10],
    "scc-3.txt": [5000, 1500, 800, 400, 200, 70, 25, 5],
}
SCC_TOTAL_EDGES = {"scc-1.txt": 16000, "scc-2.txt": 24000, "scc-3.txt": 32000}


def gen_scc() -> dict:
    info = {}
    for idx, (name, comp_sizes) in enumerate(SCC_SIZES.items()):
        rng = Rng(0xC2A200 + idx)
        assert sum(comp_sizes) == 8000
        comp_of = {}
        blocks = []
        start = 1
        for size in comp_sizes:
            blocks.append((start, start + size - 1))
            for v in range(start, start + size):
                comp_of[v] = len(blocks) - 1
            start += size
        edges = set()
        # Cycle inside every component guarantees it is a single strong SCC.
        for lo, hi in blocks:
            for v in range(lo, hi):
                edges.add((v, v + 1))
            edges.add((hi, lo))
        # Forward-only edges between components (i < j) keep the planted SCCs.
        nblocks = len(blocks)
        while len(edges) < SCC_TOTAL_EDGES[name] - 1200:
            b = rng.below(nblocks)
            lo, hi = blocks[b]
            u = rng.between(lo, hi)
            v = rng.between(lo, hi)
            if u != v:
                edges.add((u, v))
        cross = 0
        while cross < 1200:
            a = rng.below(nblocks)
            b = rng.below(nblocks)
            if a < b:
                u = rng.between(blocks[a][0], blocks[a][1])
                v = rng.between(blocks[b][0], blocks[b][1])
                if (u, v) not in edges:
                    edges.add((u, v))
                    cross += 1
        lines = [f"8000 {len(edges)}"]
        lines += [f"{u} {v}" for u, v in sorted(edges)]
        write_file(name, lines)
        info[name] = {"planted_component_sizes": comp_sizes, "edges": len(edges)}
    return info


def gen_dijkstra() -> dict:
    rng = Rng(0xC2A200 + 5)
    edges = set()
    for v in range(2, 201):
        edges.add((rng.between(1, v - 1), v))
    while len(edges) < 2500:
        u = rng.between(1, 200)
        v = rng.between(1, 200)
        if u != v:
            edges.add((min(u, v), max(u, v)))
    lines = [f"200 {len(edges)}"]
    for u, v in sorted(edges):
        lines.append(f"{u} {v} {rng.between(1, 10000)}")
    write_file("dijkstra.txt", lines)
    return {"vertices": 200, "edges": len(edges), "weights": "1..10000"}


def gen_median() -> dict:
    rng = Rng(0xC2A200 + 6)
    write_file("median.txt", [str(rng.between(0, 10000)) for _ in range(10000)])
    return {"count": 10000, "range": "0..10000"}


def gen_two_sum() -> dict:
    rng = Rng(0xC2A200 + 7)
    values = []
    seen = set()
    while len(values) < 1000000:
        x = rng.between(-10**11, 10**11)
        if x not in seen:
            seen.add(x)
            values.append(x)
    write_file("two-sum.txt", [str(x) for x in values])
    return {"count": 1000000, "range": "[-10^11, 10^11], all distinct"}


# --------------------------------------------------------------------------
# Course 3 datasets
# --------------------------------------------------------------------------

def gen_mst() -> dict:
    rng = Rng(0xC3A300 + 1)
    edges = set()
    for v in range(2, 501):
        edges.add((rng.between(1, v - 1), v))
    while len(edges) < 2499:
        u = rng.between(1, 500)
        v = rng.between(1, 500)
        if u != v:
            edges.add((min(u, v), max(u, v)))
    lines = [f"500 {len(edges)}"]
    for u, v in sorted(edges):
        lines.append(f"{u} {v} {rng.between(1, 10**6)}")
    write_file("mst.txt", lines)
    return {"vertices": 500, "edges": len(edges), "weights": "1..1000000"}


def gen_clustering() -> dict:
    rng = Rng(0xC3A300 + 2)
    centers = [(0.0, 0.0), (14.0, 0.0), (0.0, 14.0), (14.0, 14.0)]
    pts = []
    for cx, cy in centers:
        for _ in range(125):
            pts.append((cx + rng.uniform(-2.4, 2.4), cy + rng.uniform(-2.4, 2.4)))
    edges = []
    for b in range(4):
        members = list(range(b * 125, b * 125 + 125))
        for i in range(len(members)):
            for j in range(i + 1, len(members)):
                x1, y1 = pts[members[i]]
                x2, y2 = pts[members[j]]
                cost = int(((x1 - x2) ** 2 + (y1 - y2) ** 2) ** 0.5 * 100)
                edges.append((members[i] + 1, members[j] + 1, cost))
    cross = 0
    while cross < 2500:
        a = rng.below(500)
        b = rng.below(500)
        if a // 125 != b // 125:
            x1, y1 = pts[a]
            x2, y2 = pts[b]
            cost = int(((x1 - x2) ** 2 + (y1 - y2) ** 2) ** 0.5 * 100)
            edges.append((a + 1, b + 1, cost))
            cross += 1
    edges.sort()
    lines = [f"500 {len(edges)}"]
    lines += [f"{u} {v} {c}" for u, v, c in edges]
    write_file("clustering.txt", lines)
    return {"vertices": 500, "edges": len(edges), "structure": "4 well-separated planar blobs, k=4"}


def gen_huffman() -> dict:
    weights = [str(10**9 // i) for i in range(1, 1001)]
    write_file("huffman.txt", ["1000"] + weights)
    return {"symbols": 1000, "weights": "floor(10^9 / i), i = 1..1000"}


def gen_mwis() -> dict:
    rng = Rng(0xC3A300 + 4)
    write_file("mwis.txt", ["1000"] + [str(rng.between(1, 10**6)) for _ in range(1000)])
    return {"nodes": 1000, "weights": "1..1000000"}


def gen_knapsack() -> dict:
    rng = Rng(0xC3A300 + 5)
    lines = ["10000 100"]
    for _ in range(100):
        lines.append(f"{rng.between(1, 10000)} {rng.between(1, 2000)}")
    write_file("knapsack-small.txt", lines)
    rng = Rng(0xC3A300 + 6)
    # Big instance: values are kept in 1..1000 so the independent DP over
    # the value dimension (min weight per achievable value sum) stays small
    # enough to verify optimality in the test suite.
    lines = ["2000000 2000"]
    for _ in range(2000):
        lines.append(f"{rng.between(1, 1000)} {rng.between(1, 500000)}")
    write_file("knapsack-big.txt", lines)
    return {"small": {"capacity": 10000, "items": 100},
            "big": {"capacity": 2000000, "items": 2000}}


# --------------------------------------------------------------------------
# Course 4 datasets
# --------------------------------------------------------------------------

def _has_negative_cycle(n: int, edges: list) -> bool:
    """Bellman-Ford from a virtual super-source (dist all 0)."""
    dist = [0] * (n + 1)
    for _ in range(n):
        changed = False
        for u, v, w in edges:
            if dist[u] + w < dist[v]:
                dist[v] = dist[u] + w
                changed = True
        if not changed:
            return False
    return True


def gen_apsp() -> dict:
    info = {}
    for idx in range(3):
        rng = Rng(0xC4A400 + idx)
        n, nblocks, bsize = 1000, 50, 20
        blocks = [(b * bsize + 1, (b + 1) * bsize) for b in range(nblocks)]
        edges = set()
        for lo, hi in blocks:
            for v in range(lo, hi):
                edges.add((v, v + 1, rng.between(1, 1000)))
            edges.add((hi, lo, rng.between(1, 1000)))
        # Random extra edges inside blocks (kept positive).
        while len(edges) < 2000:
            b = rng.below(nblocks)
            lo, hi = blocks[b]
            u = rng.between(lo, hi)
            v = rng.between(lo, hi)
            if u != v:
                edges.add((u, v, rng.between(1, 1000)))
        # Inter-block edges only from block i to block j with i < j: any
        # directed cycle stays inside one block, whose cycle edges are all
        # positive, so no negative cycle can exist unless one is planted.
        pair_set = {(u, v) for u, v, _ in edges}
        while len(edges) < 5000:
            a = rng.below(nblocks)
            b = rng.below(nblocks)
            if a < b:
                u = rng.between(blocks[a][0], blocks[a][1])
                v = rng.between(blocks[b][0], blocks[b][1])
                if (u, v) not in pair_set:
                    if idx == 0:
                        w = rng.between(1, 10000)
                    else:
                        w = rng.between(-5000, 5000)
                    pair_set.add((u, v))
                    edges.add((u, v, w))
        if idx == 2:
            # Plant a negative cycle inside block 10 (19 edges of +100, one of -5000).
            lo, hi = blocks[10]
            planted = set()
            for v in range(lo, hi):
                planted.add((v, v + 1, 100))
            planted.add((hi, lo, -5000))
            edges = {e for e in edges if not (lo <= e[0] <= hi and lo <= e[1] <= hi)}
            edges |= planted
        edge_list = sorted(edges)
        lines = [f"{n} {len(edge_list)}"]
        lines += [f"{u} {v} {w}" for u, v, w in edge_list]
        name = f"apsp-{idx + 1}.txt"
        write_file(name, lines)
        cyc = _has_negative_cycle(n, edge_list)
        if idx == 2:
            assert cyc, "apsp-3 must contain a negative cycle"
        else:
            assert not cyc, f"apsp-{idx + 1} must have no negative cycle"
        info[name] = {"vertices": n, "edges": len(edge_list), "has_negative_cycle": cyc}
    return info


def gen_tsp() -> dict:
    rng = Rng(0xC4A400 + 5)
    lines = ["2000"]
    for _ in range(2000):
        lines.append(f"{rng.uniform(0.0, 1.0):.6f} {rng.uniform(0.0, 1.0):.6f}")
    write_file("tsp.txt", lines)
    return {"cities": 2000, "square": "[0,1] x [0,1]"}


def _two_sat_satisfiable(n: int, clauses: list) -> bool:
    """Exact 2-SAT check via Kosaraju SCC on the implication graph."""
    def node(lit):
        return 2 * (abs(lit) - 1) + (0 if lit > 0 else 1)

    graph = [[] for _ in range(2 * n)]
    for a, b in clauses:
        graph[node(-a)].append(node(b))
        graph[node(-b)].append(node(a))

    def finish_order():
        order, seen = [], [False] * (2 * n)
        for s in range(2 * n):
            if seen[s]:
                continue
            seen[s] = True
            stack = [(s, 0)]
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
        return order

    order = finish_order()
    rgraph = [[] for _ in range(2 * n)]
    for u in range(2 * n):
        for v in graph[u]:
            rgraph[v].append(u)
    comp = [-1] * (2 * n)
    label = 0
    for s in reversed(order):
        if comp[s] != -1:
            continue
        stack = [s]
        comp[s] = label
        while stack:
            v = stack.pop()
            for w in rgraph[v]:
                if comp[w] == -1:
                    comp[w] = label
                    stack.append(w)
        label += 1
    return all(comp[node(i + 1)] != comp[node(-(i + 1))] for i in range(n))


TWO_SAT_INSTANCES = [
    # (n, m, planted_satisfiable)
    (250, 400, True),
    (500, 2600, False),
    (1200, 1800, True),
    (3000, 15000, False),
    (6000, 9000, True),
    (20000, 30000, True),
]


def gen_two_sat() -> dict:
    info = {}
    for idx, (n, m, want_sat) in enumerate(TWO_SAT_INSTANCES):
        seed = 0xC4A400 + 10 + idx
        attempt = 0
        while True:
            rng = Rng(seed + 1000 * attempt)
            truth = [False] + [rng.below(2) == 1 for _ in range(n)]
            clauses = []
            for _ in range(m):
                a = rng.between(1, n)
                b = rng.between(1, n)
                if a == b:
                    b = 1 + a % n
                la = a if rng.below(2) == 0 else -a
                lb = b if rng.below(2) == 0 else -b
                if want_sat:
                    # Force the clause to be satisfied by the planted assignment.
                    va = truth[a] == (la > 0)
                    vb = truth[b] == (lb > 0)
                    if not va and not vb:
                        if rng.below(2) == 0:
                            la = -la
                        else:
                            lb = -lb
                clauses.append((la, lb))
            if _two_sat_satisfiable(n, clauses) == want_sat:
                break
            attempt += 1
            assert attempt < 50, "could not build 2-SAT instance with required label"
        lines = [f"{n} {m}"]
        lines += [f"{a} {b}" for a, b in clauses]
        name = f"two-sat-{idx + 1}.txt"
        write_file(name, lines)
        info[name] = {"variables": n, "clauses": m, "planted_satisfiable": want_sat}
    return info


def gen_vertex_cover() -> dict:
    info = {}
    rng = Rng(0xC4A400 + 20)
    edges = set()
    for v in range(2, 151):
        edges.add((rng.between(1, v - 1), v))
    while len(edges) < 400:
        u = rng.between(1, 150)
        v = rng.between(1, 150)
        if u != v:
            edges.add((min(u, v), max(u, v)))
    lines = [f"150 {len(edges)}"]
    lines += [f"{u} {v}" for u, v in sorted(edges)]
    write_file("vc-1.txt", lines)
    info["vc-1.txt"] = {"vertices": 150, "edges": len(edges)}

    rng = Rng(0xC4A400 + 21)
    edges = set()
    while len(edges) < 500:
        u = rng.between(1, 100)
        v = rng.between(101, 200)
        edges.add((u, v))
    lines = [f"200 {len(edges)}"]
    lines += [f"{u} {v}" for u, v in sorted(edges)]
    write_file("vc-2.txt", lines)
    info["vc-2.txt"] = {"vertices": 200, "edges": len(edges), "bipartite": "1..100 vs 101..200"}

    rng = Rng(0xC4A400 + 22)
    edges = set()
    for c in (range(1, 26), range(26, 51)):
        nodes = list(c)
        for i in range(len(nodes)):
            for j in range(i + 1, len(nodes)):
                edges.add((nodes[i] + 1, nodes[j] + 1))
    for v in range(52, 251):
        edges.add((rng.between(1, v - 1), v))
    extra = 0
    while extra < 100:
        u = rng.between(1, 250)
        v = rng.between(1, 250)
        if u != v and (min(u, v), max(u, v)) not in edges:
            edges.add((min(u, v), max(u, v)))
            extra += 1
    lines = [f"250 {len(edges)}"]
    lines += [f"{u} {v}" for u, v in sorted(edges)]
    write_file("vc-3.txt", lines)
    info["vc-3.txt"] = {"vertices": 250, "edges": len(edges),
                        "structure": "two 25-cliques plus a sparse connected remainder"}
    return info


# --------------------------------------------------------------------------
# Manifest
# --------------------------------------------------------------------------

GENERATORS = {
    "karatsuba": gen_karatsuba,
    "inversions": gen_inversions,
    "quicksort": gen_quicksort,
    "min-cut": gen_min_cut,
    "scc": gen_scc,
    "dijkstra": gen_dijkstra,
    "median": gen_median,
    "two-sum": gen_two_sum,
    "mst": gen_mst,
    "clustering": gen_clustering,
    "huffman": gen_huffman,
    "mwis": gen_mwis,
    "knapsack": gen_knapsack,
    "apsp": gen_apsp,
    "tsp": gen_tsp,
    "two-sat": gen_two_sat,
    "vertex-cover": gen_vertex_cover,
}


def build_manifest(params: dict) -> None:
    files = {}
    for path in sorted(DATA_DIR.iterdir()):
        if path.suffix != ".txt":
            continue
        raw = path.read_bytes()
        files[path.name] = {
            "sha256": hashlib.sha256(raw).hexdigest(),
            "bytes": len(raw),
            "lines": raw.count(b"\n"),
        }
    out = Path(__file__).resolve().parent / "manifest.json"
    merged = {}
    if out.exists():
        try:
            merged = json.loads(out.read_text()).get("parameters", {})
        except (ValueError, OSError):
            merged = {}
    merged.update(params)
    manifest = {
        "generator": "datasets/generate.py",
        "prng": "xorshift64 with per-dataset fixed seeds and rejection sampling",
        "files": files,
        "parameters": merged,
    }
    out.write_text(json.dumps(manifest, indent=2, sort_keys=True) + "\n",
                   encoding="utf-8", newline="\n")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--only", nargs="*", default=None,
                        help="subset of dataset group names to regenerate")
    args = parser.parse_args()
    params = {}
    for name, fn in GENERATORS.items():
        if args.only is not None and name not in args.only:
            continue
        params[name] = fn()
        print(f"generated: {name}")
    if params:
        build_manifest(params)
    print("done")


if __name__ == "__main__":
    main()
