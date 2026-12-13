# Benchmark: Python vs C++17 (Kosaraju SCC)

Same algorithm (iterative two-pass Kosaraju), same datasets
(`datasets/data/scc-{1,2,3}.txt`, 8000 vertices at three densities), same
answers (`4000,2000,1000,500,300` / `3000,2500,1500,700,200` /
`5000,1500,800,400,200`).

| Implementation | Time for all 3 graphs (best of 5) |
| --- | --- |
| Python 3.12 (`solution.py`) | 0.09 s |
| C++17, g++ 14.2 `-O2 -Wall -Wextra -Werror` (`scc.cpp`) | 0.011 s |

Speedup: about 8x.

Environment: Linux container, Debian, x86-64, single core. Timings are
wall-clock; best of five consecutive runs. Reproduce with:

```bash
python3 course-2/scc/solution.py
g++ -std=c++17 -O2 -Wall -Wextra -Werror -o scc course-2/scc/scc.cpp
./scc datasets/data/scc-1.txt datasets/data/scc-2.txt datasets/data/scc-3.txt
```
