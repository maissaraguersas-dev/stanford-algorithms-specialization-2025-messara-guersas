# Benchmark: Python vs C++17 (inversions)

Same algorithm (merge sort with split-inversion counting), same dataset
(`datasets/data/inversions.txt`, 100,000 integers), same answer
(`inversions: 2503240914`).

| Implementation | Time (best of 5 runs) |
| --- | --- |
| Python 3.12 (`solution.py`, list-based recursion) | 0.40 s |
| C++17, g++ 14.2 `-O2 -Wall -Wextra -Werror` (`inversions.cpp`) | 0.012 s |

Speedup: about 33x. Both implementations agree on the exact count and the
sorted output is self-checked at run time in both.

Environment: Linux container, Debian, x86-64, single core. Timings are
wall-clock; best of five consecutive runs. Reproduce with:

```bash
python3 course-1/inversions/solution.py datasets/data/inversions.txt
g++ -std=c++17 -O2 -Wall -Wextra -Werror -o inversions course-1/inversions/inversions.cpp
./inversions datasets/data/inversions.txt
```
