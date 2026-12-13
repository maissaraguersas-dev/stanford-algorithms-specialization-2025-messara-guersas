#!/usr/bin/env python3
"""End-to-end answer verification.

For every assignment, re-runs the Python solver on its committed dataset
and diffs the solver's output against the committed answer file
(datasets/answers/<slug>.txt). Where a C++ port exists, it is compiled
with -Wall -Wextra -Werror and its output must match the Python output
byte for byte.

Entries whose solver, dataset or answer file is not (yet) present are
reported as "skip" instead of failing, so the verifier stays useful while
the archive is being assembled; a complete repository must verify every
entry.

Usage:
    python3 datasets/verify_answers.py            # verify everything
    python3 datasets/verify_answers.py --only inversions scc
"""

from __future__ import annotations

import argparse
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
DATA = REPO / "datasets" / "data"
ANSWERS = REPO / "datasets" / "answers"
DATA_DIR = Path("datasets") / "data"
ANS_DIR = Path("datasets") / "answers"

# (slug, solver, dataset files, answer file, optional C++ port)
ENTRIES = [
    ("karatsuba", Path("course-1/karatsuba/solution.py"), ["karatsuba.txt"],
     "karatsuba.txt", None),
    ("inversions", Path("course-1/inversions/solution.py"), ["inversions.txt"],
     "inversions.txt", Path("course-1/inversions/inversions.cpp")),
    ("quicksort", Path("course-1/quicksort/solution.py"), ["quicksort.txt"],
     "quicksort.txt", None),
    ("min-cut", Path("course-1/min-cut/solution.py"), ["min-cut.txt"],
     "min-cut.txt", None),
    ("scc", Path("course-2/scc/solution.py"),
     ["scc-1.txt", "scc-2.txt", "scc-3.txt"],
     "scc.txt", Path("course-2/scc/scc.cpp")),
    ("dijkstra", Path("course-2/dijkstra/solution.py"), ["dijkstra.txt"],
     "dijkstra.txt", Path("course-2/dijkstra/dijkstra.cpp")),
    ("median", Path("course-2/median/solution.py"), ["median.txt"],
     "median.txt", None),
    ("two-sum", Path("course-2/two-sum/solution.py"), ["two-sum.txt"],
     "two-sum.txt", None),
    ("mst", Path("course-3/mst/solution.py"), ["mst.txt"], "mst.txt", None),
    ("clustering", Path("course-3/clustering/solution.py"), ["clustering.txt"],
     "clustering.txt", None),
    ("huffman", Path("course-3/huffman/solution.py"), ["huffman.txt"],
     "huffman.txt", None),
    ("mwis", Path("course-3/mwis/solution.py"), ["mwis.txt"], "mwis.txt", None),
    ("knapsack-small", Path("course-3/knapsack/solution.py"),
     ["knapsack-small.txt"], "knapsack-small.txt", None),
    ("knapsack-big", Path("course-3/knapsack/solution.py"),
     ["knapsack-big.txt"], "knapsack-big.txt", None),
    ("apsp", Path("course-4/apsp/solution.py"),
     ["apsp-1.txt", "apsp-2.txt", "apsp-3.txt"], "apsp.txt", None),
    ("tsp", Path("course-4/tsp/solution.py"), ["tsp.txt"], "tsp.txt", None),
    ("two-sat", Path("course-4/two-sat/solution.py"),
     [f"two-sat-{i}.txt" for i in range(1, 7)], "two-sat.txt", None),
    ("vertex-cover", Path("course-4/vertex-cover/solution.py"),
     ["vc-1.txt", "vc-2.txt", "vc-3.txt"], "vertex-cover.txt", None),
]


def run(cmd: list) -> subprocess.CompletedProcess:
    return subprocess.run(cmd, cwd=REPO, capture_output=True, text=True)


def verify(slug: str, solver: Path, data_files: list, answer_file: str,
           cpp: Path | None) -> bool | None:
    """True = verified, False = mismatch, None = skipped."""
    if not (REPO / solver).exists():
        print(f"skip  {slug:16s} (solver missing)")
        return None
    if not all((DATA / f).exists() for f in data_files):
        print(f"skip  {slug:16s} (dataset missing)")
        return None
    answer_path = ANSWERS / answer_file
    if not answer_path.exists():
        print(f"skip  {slug:16s} (answer missing)")
        return None
    args = [str(REPO / solver)] + [str(DATA_DIR / f) for f in data_files]
    proc = run([sys.executable] + args)
    if proc.returncode != 0:
        print(f"FAIL  {slug:16s} solver exited {proc.returncode}\n"
              f"{proc.stderr[-1500:]}")
        return False
    expected = answer_path.read_text().strip()
    if proc.stdout.strip() != expected:
        print(f"FAIL  {slug:16s} output differs from committed answer\n"
              f"  expected: {expected!r}\n  got:      {proc.stdout.strip()!r}")
        return False

    cpp_note = ""
    if cpp is not None and (REPO / cpp).exists() and shutil.which("g++"):
        with tempfile.TemporaryDirectory() as tmp:
            binary = Path(tmp) / "port"
            build = run(["g++", "-std=c++17", "-O2", "-Wall", "-Wextra",
                         "-Werror", "-o", str(binary), str(REPO / cpp)])
            if build.returncode != 0:
                print(f"FAIL  {slug:16s} C++ port does not compile cleanly\n"
                      f"{build.stderr[-1500:]}")
                return False
            exe = run([str(binary)] + [str(DATA_DIR / f) for f in data_files])
            if exe.returncode != 0 or exe.stdout.strip() != expected:
                print(f"FAIL  {slug:16s} C++ port output differs")
                return False
            cpp_note = " (+C++ port matched)"
    print(f"OK    {slug:16s} answer verified{cpp_note}")
    return True


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--only", nargs="*", default=None,
                        help="verify only the listed slugs")
    args = parser.parse_args()
    results = []
    for slug, solver, data_files, answer_file, cpp in ENTRIES:
        if args.only is not None and slug not in args.only:
            continue
        results.append(verify(slug, solver, data_files, answer_file, cpp))
    failed = sum(1 for r in results if r is False)
    skipped = sum(1 for r in results if r is None)
    passed = sum(1 for r in results if r is True)
    print(f"\n{passed} verified, {failed} failed, {skipped} skipped")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
