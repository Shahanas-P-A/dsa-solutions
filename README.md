# DSA Solutions 🧩

A curated collection of **Data Structures & Algorithms** solutions in Python, organized by topic with detailed complexity analysis and inline comments.

## 📁 Repository Structure

```
dsa-solutions/
├── arrays/
│   └── arrays.py
├── strings/
│   └── strings.py
├── trees/
│   └── trees.py
├── graphs/
│   └── graphs.py
├── dynamic_programming/
│   └── dp.py
└── sorting/
    └── sorting.py
```

---

## 📋 Problem Index

### 🔢 Arrays (`arrays/arrays.py`)

| # | Problem | Approach | Time | Space |
|---|---------|----------|------|-------|
| 1 | Two Sum | Hash Map | O(n) | O(n) |
| 2 | Maximum Subarray | Kadane's | O(n) | O(1) |
| 3 | Best Time to Buy & Sell Stock | Min tracking | O(n) | O(1) |
| 4 | Contains Duplicate | Hash Set | O(n) | O(n) |
| 5 | Product of Array Except Self | Prefix + Suffix | O(n) | O(1) |
| 6 | Rotate Array | Triple Reverse | O(n) | O(1) |
| 7 | Move Zeroes | Two Pointer | O(n) | O(1) |
| 8 | Find Peak Element | Binary Search | O(log n) | O(1) |

---

### 🔤 Strings (`strings/strings.py`)

| # | Problem | Approach | Time | Space |
|---|---------|----------|------|-------|
| 1 | Valid Anagram | Frequency Count | O(n) | O(1) |
| 2 | Valid Palindrome | Two Pointer | O(n) | O(n) |
| 3 | Longest Substring Without Repeating | Sliding Window | O(n) | O(n) |
| 4 | Group Anagrams | Sorted Key Map | O(nk log k) | O(nk) |
| 5 | Longest Common Prefix | Horizontal Scan | O(S) | O(1) |
| 6 | Reverse Words in a String | Split + Reverse | O(n) | O(n) |
| 7 | Roman to Integer | Right-to-Left Scan | O(n) | O(1) |
| 8 | Count and Say | Iterative Build | O(2^n) | O(2^n) |

---

### 🌲 Trees (`trees/trees.py`)

| # | Problem | Approach | Time | Space |
|---|---------|----------|------|-------|
| 1 | Maximum Depth | DFS | O(n) | O(h) |
| 2 | Invert Binary Tree | Post-order DFS | O(n) | O(h) |
| 3 | Symmetric Tree | Mirror DFS | O(n) | O(h) |
| 4 | Level Order Traversal | BFS | O(n) | O(n) |
| 5 | Validate BST | DFS + Bounds | O(n) | O(h) |
| 6 | Lowest Common Ancestor | BST Navigation | O(h) | O(h) |
| 7 | Path Sum | DFS | O(n) | O(h) |

---

### 🕸 Graphs (`graphs/graphs.py`)

| # | Problem | Approach | Time | Space |
|---|---------|----------|------|-------|
| 1 | Number of Islands | DFS Flood Fill | O(mn) | O(mn) |
| 2 | Clone Graph | BFS + Hash Map | O(V+E) | O(V) |
| 3 | Course Schedule | Topological Sort | O(V+E) | O(V+E) |
| 4 | Shortest Path in Binary Matrix | BFS | O(n²) | O(n²) |
| 5 | Graph Valid Tree | Union-Find | O(E·α(n)) | O(n) |

---

### 🧮 Dynamic Programming (`dynamic_programming/dp.py`)

| # | Problem | Approach | Time | Space |
|---|---------|----------|------|-------|
| 1 | Fibonacci Number | Bottom-up DP | O(n) | O(1) |
| 2 | Climbing Stairs | Bottom-up DP | O(n) | O(1) |
| 3 | Coin Change | 1-D DP | O(n·W) | O(W) |
| 4 | Longest Common Subsequence | 2-D DP | O(mn) | O(mn) |
| 5 | 0/1 Knapsack | 2-D DP | O(nW) | O(nW) |
| 6 | Longest Increasing Subsequence | Binary Search | O(n log n) | O(n) |
| 7 | Word Break | 1-D DP | O(n²m) | O(n) |

---

### 🔀 Sorting (`sorting/sorting.py`)

| # | Algorithm | Best | Average | Worst | Space | Stable |
|---|-----------|------|---------|-------|-------|--------|
| 1 | Bubble Sort | O(n) | O(n²) | O(n²) | O(1) | ✅ |
| 2 | Selection Sort | O(n²) | O(n²) | O(n²) | O(1) | ❌ |
| 3 | Insertion Sort | O(n) | O(n²) | O(n²) | O(1) | ✅ |
| 4 | Merge Sort | O(n log n) | O(n log n) | O(n log n) | O(n) | ✅ |
| 5 | Quick Sort | O(n log n) | O(n log n) | O(n²) | O(log n) | ❌ |
| 6 | Heap Sort | O(n log n) | O(n log n) | O(n log n) | O(1) | ❌ |
| 7 | Counting Sort | O(n+k) | O(n+k) | O(n+k) | O(k) | ✅ |

---

## 🚀 How to Run

```bash
# Run any solution file directly
python arrays/arrays.py
python strings/strings.py
python trees/trees.py
python graphs/graphs.py
python dynamic_programming/dp.py
python sorting/sorting.py
```

Each file has a `__main__` block with self-tests that print ✅ on success.

## 🐍 Requirements

- Python 3.8+
- No external dependencies

## 📚 Learning Resources

- [LeetCode](https://leetcode.com)
- [GeeksforGeeks](https://geeksforgeeks.org)
- [NeetCode.io](https://neetcode.io)
