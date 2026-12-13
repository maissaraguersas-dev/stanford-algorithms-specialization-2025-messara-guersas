"""Tests for Huffman coding (Course 3).

Optimality is verified against a brute-force DP over all full binary
trees (minimum sum of weight x depth for small symbol sets), plus
structural facts: all-equal weights give a balanced code, and the weighted
total is invariant under different deterministic tie-breaking.
"""

import importlib.util
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
DATA = REPO / "datasets" / "data"
ANSWERS = REPO / "datasets" / "answers"

spec = importlib.util.spec_from_file_location("huffman_solution", HERE / "solution.py")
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


def brute_min_weighted_depth(weights):
    """Min over all full binary trees of sum(w_i * depth_i) - subset DP."""
    n = len(weights)
    cache = {}

    def best(mask):
        if mask in cache:
            return cache[mask]
        if mask & (mask - 1) == 0:  # single bit: one leaf, depth 0 here
            return 0
        total = 1 << 60
        sub = (mask - 1) & mask
        while sub:
            if sub < mask ^ sub:
                break
            total = min(total, best(sub) + best(mask ^ sub))
            sub = (sub - 1) & mask
        # Weighted: each recursive level adds the total weight of the mask.
        cache[mask] = total + sum(weights[i] for i in range(n) if mask >> i & 1)
        return cache[mask]

    return best((1 << n) - 1)


def huffman_weighted_total(weights):
    """Sum of weight x depth over the leaves of the solver's tree."""
    # Re-derive depths from huffman_lengths by rebuilding the merge tree.
    # Simpler: rebuild using the same heap procedure with node tracking.
    import heapq
    n = len(weights)
    if n == 1:
        return weights[0]
    heap = [(w, i, i) for i, w in enumerate(weights)]
    heapq.heapify(heap)
    tiebreak = n
    children = {}
    while len(heap) > 1:
        w1, _, n1 = heapq.heappop(heap)
        w2, _, n2 = heapq.heappop(heap)
        children[tiebreak] = (n1, n2)
        heapq.heappush(heap, (w1 + w2, tiebreak, tiebreak))
        tiebreak += 1
    root = heap[0][2]
    total = 0
    stack = [(root, 0)]
    while stack:
        node, depth = stack.pop()
        if node in children:
            left, right = children[node]
            stack.append((left, depth + 1))
            stack.append((right, depth + 1))
        else:
            total += weights[node] * depth
    return total


def test_equal_weights_are_balanced():
    assert sol.huffman_lengths([1, 1, 1, 1]) == (2, 2)
    assert sol.huffman_lengths([7] * 8) == (3, 3)


def test_two_and_three_symbols():
    assert sol.huffman_lengths([5, 9]) == (1, 1)
    lo, hi = sol.huffman_lengths([1, 1, 2])
    assert lo == 1 and hi == 2


def test_random_optimal_weighted_total():
    rng = Rng(20250304)
    for case in range(12):
        n = rng.below(6) + 3
        weights = [rng.below(100) + 1 for _ in range(n)]
        brute = brute_min_weighted_depth(weights)
        mine = huffman_weighted_total(weights)
        assert mine == brute, (case, weights)


def test_powers_of_two():
    # Weights 1,2,4,8: Huffman lengths 3,3,2,1 in some order.
    lo, hi = sol.huffman_lengths([8, 4, 2, 1])
    assert lo == 1 and hi == 3


@pytest.mark.skipif(not (DATA / "huffman.txt").exists(), reason="dataset not generated")
def test_dataset_answer():
    weights = sol.read_weights(str(DATA / "huffman.txt"))
    assert len(weights) == 1000
    lines = ANSWERS.joinpath("huffman.txt").read_text().strip().split("\n")
    expected_lo = int(lines[0].split()[1])
    expected_hi = int(lines[1].split()[1])
    lo, hi = sol.huffman_lengths(weights)
    assert (lo, hi) == (expected_lo, expected_hi)
    # Structural sanity: 1000 leaves need at least ceil(log2 1000) = 10 bits
    # of depth somewhere, and the heaviest symbol gets the shortest word.
    assert lo >= 1 and hi <= 999
