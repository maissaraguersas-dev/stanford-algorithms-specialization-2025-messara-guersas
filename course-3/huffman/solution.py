#!/usr/bin/env python3
"""Huffman codes: minimum and maximum codeword length (Course 3, greedy).

Builds an optimal prefix-free binary code with Huffman's algorithm: repeat
merging the two cheapest symbols; every merge increases by one the depth of
every leaf in the two merged subtrees. Ties are broken by insertion order
so the tree is fully deterministic. The multiset of code lengths produced
minimizes the weighted total sum(w_i * depth_i) - a standard greedy
exchange argument proves no optimal tree can do better - and the program
reports the minimum and maximum codeword length over the 1000 symbols.

Default input: datasets/data/huffman.txt (header n, then n weights).
"""

from __future__ import annotations

import argparse
import heapq
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_INPUT = REPO_ROOT / "datasets" / "data" / "huffman.txt"


def huffman_lengths(weights: list) -> tuple[int, int]:
    """Return (min depth, max depth) over all leaves of a Huffman tree."""
    n = len(weights)
    if n == 0:
        raise ValueError("need at least one symbol")
    if n == 1:
        return 1, 1
    # Heap items: (weight, tiebreak, node_id). children maps node -> two kids.
    children = {}
    heap = []
    next_id = 0
    for w in weights:
        heap.append((w, next_id, next_id))
        next_id += 1
    heapq.heapify(heap)
    tiebreak = next_id
    while len(heap) > 1:
        w1, _, n1 = heapq.heappop(heap)
        w2, _, n2 = heapq.heappop(heap)
        merged = next_id
        next_id += 1
        children[merged] = (n1, n2)
        heapq.heappush(heap, (w1 + w2, tiebreak, merged))
        tiebreak += 1
    root = heap[0][2]
    depths = []
    stack = [(root, 0)]
    while stack:
        node, depth = stack.pop()
        if node in children:
            left, right = children[node]
            stack.append((left, depth + 1))
            stack.append((right, depth + 1))
        else:
            depths.append(depth)
    assert len(depths) == n, "self-check: every symbol must be one leaf"
    return min(depths), max(depths)


def read_weights(path: str) -> list:
    tokens = [int(t) for t in Path(path).read_text().split()]
    n, weights = tokens[0], tokens[1:]
    if len(weights) != n:
        raise ValueError("weight count does not match header")
    return weights


def main(argv=None) -> None:
    parser = argparse.ArgumentParser(description="Huffman min/max codeword lengths")
    parser.add_argument("input", nargs="?", default=str(DEFAULT_INPUT),
                        help="file with header n then n weights")
    args = parser.parse_args(argv)
    weights = read_weights(args.input)
    lo, hi = huffman_lengths(weights)
    print(f"min-length: {lo}")
    print(f"max-length: {hi}")


if __name__ == "__main__":
    main()
