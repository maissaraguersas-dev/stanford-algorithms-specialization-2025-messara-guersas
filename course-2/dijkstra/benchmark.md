# Benchmark: Python vs C++17 (heap Dijkstra)

Same algorithm (binary-heap Dijkstra from vertex 1), same dataset
(`datasets/data/dijkstra.txt`, 200 vertices, ~2500 edges), same answer
(`distances: 2543,11701,2508,6695,2875,5367,3955,2661,4044,2027`).

| Implementation | Time (best of 5 runs) |
| --- | --- |
| Python 3.12 (`solution.py`, `heapq`) | 0.03 s |
| C++17, g++ 14.2 `-O2 -Wall -Wextra -Werror` (`dijkstra.cpp`) | 0.0024 s |

Speedup: about 12x.

Environment: Linux container, Debian, x86-64, single core. Timings are
wall-clock; best of five consecutive runs. Reproduce with:

```bash
python3 course-2/dijkstra/solution.py
g++ -std=c++17 -O2 -Wall -Wextra -Werror -o dijkstra course-2/dijkstra/dijkstra.cpp
./dijkstra datasets/data/dijkstra.txt
```
