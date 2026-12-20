// Inversion counting via merge sort - C++17 port of the Python solution.
//
// Counts the inversions of the 100,000-integer permutation in
// datasets/data/inversions.txt with the same O(n log n) merge-sort
// counting as course-1/inversions/solution.py and prints the identical
// output line ("inversions: <count>"), so both implementations can be
// cross-checked and benchmarked against each other (see benchmark.md).
//
// Build:  g++ -std=c++17 -O2 -Wall -Wextra -Werror -o inversions inversions.cpp
// Usage:  ./inversions datasets/data/inversions.txt

#include <algorithm>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <string>
#include <vector>

namespace {

long long merge_count(std::vector<int>& a, std::vector<int>& tmp,
                     std::size_t lo, std::size_t mid, std::size_t hi) {
    // Merge a[lo..mid) and a[mid..hi) counting split inversions.
    std::size_t i = lo;
    std::size_t j = mid;
    std::size_t k = lo;
    long long inv = 0;
    while (i < mid && j < hi) {
        if (a[i] <= a[j]) {
            tmp[k++] = a[i++];
        } else {
            inv += static_cast<long long>(mid - i);
            tmp[k++] = a[j++];
        }
    }
    while (i < mid) tmp[k++] = a[i++];
    while (j < hi) tmp[k++] = a[j++];
    std::copy(tmp.begin() + lo, tmp.begin() + hi, a.begin() + lo);
    return inv;
}

long long sort_count(std::vector<int>& a, std::vector<int>& tmp,
                     std::size_t lo, std::size_t hi) {
    if (hi - lo < 2) return 0;
    std::size_t mid = lo + (hi - lo) / 2;
    long long left = sort_count(a, tmp, lo, mid);
    long long right = sort_count(a, tmp, mid, hi);
    long long split = merge_count(a, tmp, lo, mid, hi);
    return left + right + split;
}

}  // namespace

int main(int argc, char** argv) {
    if (argc < 2) {
        std::cerr << "usage: " << argv[0] << " <input-file>\n";
        return 1;
    }
    std::ifstream in(argv[1]);
    if (!in) {
        std::cerr << "cannot open " << argv[1] << "\n";
        return 1;
    }
    std::vector<int> values;
    int v = 0;
    while (in >> v) values.push_back(v);
    if (values.empty()) {
        std::cerr << "empty input\n";
        return 1;
    }
    std::vector<int> tmp(values.size());
    long long count = sort_count(values, tmp, 0, values.size());
    // Self-check: merge sort must actually sort.
    if (!std::is_sorted(values.begin(), values.end())) {
        std::cerr << "internal error: array not sorted\n";
        return 1;
    }
    std::cout << "inversions: " << count << "\n";
    return 0;
}
