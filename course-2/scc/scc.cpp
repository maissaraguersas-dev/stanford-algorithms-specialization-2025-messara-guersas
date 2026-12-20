// Iterative Kosaraju SCC - C++17 port of the Python solution.
//
// Reads directed graphs in the same format as course-2/scc/solution.py
// (header "n m", then m lines "u v"), computes the five largest strongly
// connected components with two stack-based DFS passes, and prints one
// line per input file identical to the Python output
// ("scc-N: a,b,c,d,e").
//
// Build:  g++ -std=c++17 -O2 -Wall -Wextra -Werror -o scc scc.cpp
// Usage:  ./scc datasets/data/scc-1.txt datasets/data/scc-2.txt ...

#include <algorithm>
#include <cstdint>
#include <fstream>
#include <functional>
#include <iostream>
#include <string>
#include <utility>
#include <vector>

namespace {

// (No dataset-specific constants needed; formats mirror the Python solver.)

}  // namespace

int main(int argc, char** argv) {
    if (argc < 2) {
        std::cerr << "usage: " << argv[0] << " <graph-file>...\n";
        return 1;
    }
    std::vector<std::pair<std::string, std::string>> results;
    for (int f = 1; f < argc; ++f) {
        std::ifstream in(argv[f]);
        if (!in) {
            std::cerr << "cannot open " << argv[f] << "\n";
            return 1;
        }
        std::size_t n = 0;
        std::size_t m = 0;
        in >> n >> m;
        std::vector<std::vector<int>> adj(n + 1);
        std::vector<std::vector<int>> radj(n + 1);
        for (std::size_t e = 0; e < m; ++e) {
            std::size_t u = 0;
            std::size_t v = 0;
            in >> u >> v;
            adj[u].push_back(static_cast<int>(v));
            radj[v].push_back(static_cast<int>(u));
        }
        // Pass 1: iterative post-order on the original graph.
        std::vector<std::size_t> order;
        std::vector<bool> seen(n + 1, false);
        for (std::size_t s = 1; s <= n; ++s) {
            if (seen[s]) continue;
            std::vector<std::pair<std::size_t, std::size_t>> stack;
            seen[s] = true;
            stack.emplace_back(s, 0);
            while (!stack.empty()) {
                // Copy the frame: emplace_back below may reallocate.
                auto frame = stack.back();
                std::size_t v = frame.first;
                std::size_t i = frame.second;
                if (i < adj[v].size()) {
                    stack.back().second = i + 1;
                    std::size_t w = static_cast<std::size_t>(adj[v][i]);
                    if (!seen[w]) {
                        seen[w] = true;
                        stack.emplace_back(w, 0);
                    }
                } else {
                    order.push_back(v);
                    stack.pop_back();
                }
            }
        }
        // Pass 2: DFS on the reversed graph in decreasing finish order.
        std::vector<int> comp(n + 1, -1);
        std::vector<std::size_t> sizes;
        for (auto it = order.rbegin(); it != order.rend(); ++it) {
            std::size_t s = *it;
            if (comp[s] != -1) continue;
            int label = static_cast<int>(sizes.size());
            sizes.push_back(0);
            comp[s] = label;
            std::vector<std::size_t> stack{s};
            while (!stack.empty()) {
                std::size_t v = stack.back();
                stack.pop_back();
                sizes[static_cast<std::size_t>(label)]++;
                for (int w : radj[v]) {
                    if (comp[static_cast<std::size_t>(w)] == -1) {
                        comp[static_cast<std::size_t>(w)] = label;
                        stack.push_back(static_cast<std::size_t>(w));
                    }
                }
            }
        }
        std::sort(sizes.begin(), sizes.end(), std::greater<std::size_t>());
        std::string label_name = argv[f];
        std::size_t slash = label_name.find_last_of('/');
        if (slash != std::string::npos) label_name = label_name.substr(slash + 1);
        std::size_t dot = label_name.find(".txt");
        if (dot != std::string::npos) label_name = label_name.substr(0, dot);
        std::string line = label_name + ": ";
        for (int i = 0; i < 5; ++i) {
            std::size_t sz = static_cast<std::size_t>(i) < sizes.size()
                                 ? sizes[static_cast<std::size_t>(i)] : 0;
            line += std::to_string(sz);
            if (i < 4) line += ",";
        }
        std::cout << line << "\n";
    }
    return 0;
}
