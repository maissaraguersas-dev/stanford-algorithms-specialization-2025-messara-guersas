// Heap-based Dijkstra - C++17 port of the Python solution.
//
// Reads a graph in the same format as course-2/dijkstra/solution.py
// (header "n m", then m lines "u v w", positive weights), computes
// single-source shortest paths from vertex 1 with a binary heap, and
// prints the same line as the Python solver: distances to vertices
// 7, 37, 59, 82, 99, 115, 133, 146, 167, 182 (unreachable = 1000000).
//
// Build:  g++ -std=c++17 -O2 -Wall -Wextra -Werror -o dijkstra dijkstra.cpp
// Usage:  ./dijkstra datasets/data/dijkstra.txt

#include <cstdint>
#include <fstream>
#include <functional>
#include <iostream>
#include <queue>
#include <utility>
#include <vector>

namespace {

const long long UNREACHABLE = 1000000;
const int TARGETS[10] = {7, 37, 59, 82, 99, 115, 133, 146, 167, 182};

}  // namespace

int main(int argc, char** argv) {
    if (argc < 2) {
        std::cerr << "usage: " << argv[0] << " <graph-file>\n";
        return 1;
    }
    std::ifstream in(argv[1]);
    if (!in) {
        std::cerr << "cannot open " << argv[1] << "\n";
        return 1;
    }
    std::size_t n = 0;
    std::size_t m = 0;
    in >> n >> m;
    std::vector<std::vector<std::pair<int, int>>> adj(n + 1);
    for (std::size_t e = 0; e < m; ++e) {
        std::size_t u = 0;
        std::size_t v = 0;
        int w = 0;
        in >> u >> v >> w;
        adj[u].emplace_back(static_cast<int>(v), w);
    }
    std::vector<long long> dist(n + 1, UNREACHABLE);
    std::vector<bool> done(n + 1, false);
    dist[1] = 0;
    std::priority_queue<std::pair<long long, int>,
                        std::vector<std::pair<long long, int>>,
                        std::greater<std::pair<long long, int>>> heap;
    heap.emplace(0LL, 1);
    while (!heap.empty()) {
        auto [d, u] = heap.top();
        heap.pop();
        if (done[static_cast<std::size_t>(u)]) continue;
        done[static_cast<std::size_t>(u)] = true;
        if (d > dist[static_cast<std::size_t>(u)]) continue;
        for (auto [v, w] : adj[static_cast<std::size_t>(u)]) {
            long long nd = d + w;
            if (nd < dist[static_cast<std::size_t>(v)]) {
                dist[static_cast<std::size_t>(v)] = nd;
                heap.emplace(nd, v);
            }
        }
    }
    std::cout << "distances: ";
    for (int i = 0; i < 10; ++i) {
        std::cout << dist[static_cast<std::size_t>(TARGETS[i])];
        if (i < 9) std::cout << ",";
    }
    std::cout << "\n";
    return 0;
}
