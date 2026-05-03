"""
Graphs — DSA Solutions
======================
Graph traversal, connectivity, and pathfinding problems.
"""

from collections import deque, defaultdict
from typing import List, Optional


# ────────────────────────────────────────────
# 1. Number of Islands (DFS)
# ────────────────────────────────────────────
def num_islands(grid: List[List[str]]) -> int:
    """
    Count the number of islands ('1's) in a 2-D grid.

    Approach : DFS flood-fill — mark visited cells as '0'.
    Time     : O(m * n)
    Space    : O(m * n)  recursion stack in worst case
    """
    if not grid:
        return 0
    rows, cols = len(grid), len(grid[0])
    count = 0

    def dfs(r, c):
        if r < 0 or c < 0 or r >= rows or c >= cols or grid[r][c] != '1':
            return
        grid[r][c] = '0'   # mark visited
        for dr, dc in [(-1,0),(1,0),(0,-1),(0,1)]:
            dfs(r + dr, c + dc)

    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == '1':
                dfs(r, c)
                count += 1
    return count


# ────────────────────────────────────────────
# 2. Clone Graph
# ────────────────────────────────────────────
class GraphNode:
    def __init__(self, val: int = 0, neighbors=None):
        self.val = val
        self.neighbors = neighbors or []


def clone_graph(node: Optional[GraphNode]) -> Optional[GraphNode]:
    """
    Deep-clone an undirected graph.

    Approach : BFS with a hash map {original → clone}.
    Time     : O(V + E)
    Space    : O(V)
    """
    if not node:
        return None
    clones = {node: GraphNode(node.val)}
    queue = deque([node])
    while queue:
        curr = queue.popleft()
        for nb in curr.neighbors:
            if nb not in clones:
                clones[nb] = GraphNode(nb.val)
                queue.append(nb)
            clones[curr].neighbors.append(clones[nb])
    return clones[node]


# ────────────────────────────────────────────
# 3. Course Schedule (Cycle Detection)
# ────────────────────────────────────────────
def can_finish(num_courses: int, prerequisites: List[List[int]]) -> bool:
    """
    Determine if all courses can be finished given prerequisites (detect cycle).

    Approach : Topological sort (Kahn's BFS / in-degree reduction).
    Time     : O(V + E)
    Space    : O(V + E)
    """
    in_degree = [0] * num_courses
    graph = defaultdict(list)
    for course, prereq in prerequisites:
        graph[prereq].append(course)
        in_degree[course] += 1

    queue = deque(c for c in range(num_courses) if in_degree[c] == 0)
    completed = 0
    while queue:
        node = queue.popleft()
        completed += 1
        for neighbor in graph[node]:
            in_degree[neighbor] -= 1
            if in_degree[neighbor] == 0:
                queue.append(neighbor)
    return completed == num_courses


# ────────────────────────────────────────────
# 4. Shortest Path in Binary Matrix (BFS)
# ────────────────────────────────────────────
def shortest_path_binary_matrix(grid: List[List[int]]) -> int:
    """
    Find the shortest clear path from top-left to bottom-right in a binary grid.

    Approach : BFS — level by level expansion guarantees shortest path.
    Time     : O(n^2)
    Space    : O(n^2)
    """
    n = len(grid)
    if grid[0][0] == 1 or grid[n-1][n-1] == 1:
        return -1
    queue = deque([(0, 0, 1)])   # (row, col, path_length)
    grid[0][0] = 1               # mark visited
    dirs = [(-1,-1),(-1,0),(-1,1),(0,-1),(0,1),(1,-1),(1,0),(1,1)]
    while queue:
        r, c, length = queue.popleft()
        if r == n - 1 and c == n - 1:
            return length
        for dr, dc in dirs:
            nr, nc = r + dr, c + dc
            if 0 <= nr < n and 0 <= nc < n and grid[nr][nc] == 0:
                grid[nr][nc] = 1
                queue.append((nr, nc, length + 1))
    return -1


# ────────────────────────────────────────────
# 5. Graph Valid Tree
# ────────────────────────────────────────────
def valid_tree(n: int, edges: List[List[int]]) -> bool:
    """
    Check if n nodes and given edges form a valid tree
    (connected + no cycles → exactly n-1 edges).

    Approach : Union-Find (Disjoint Set Union).
    Time     : O(E * α(n))  α = inverse Ackermann (nearly O(1))
    Space    : O(n)
    """
    if len(edges) != n - 1:
        return False
    parent = list(range(n))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]  # path compression
            x = parent[x]
        return x

    def union(x, y):
        px, py = find(x), find(y)
        if px == py:
            return False
        parent[px] = py
        return True

    return all(union(u, v) for u, v in edges)


# ────────────────────────────────────────────
# Quick self-test
# ────────────────────────────────────────────
if __name__ == "__main__":
    grid = [["1","1","0","0","0"],
            ["1","1","0","0","0"],
            ["0","0","1","0","0"],
            ["0","0","0","1","1"]]
    assert num_islands(grid) == 3

    assert can_finish(2, [[1,0]]) is True
    assert can_finish(2, [[1,0],[0,1]]) is False

    assert valid_tree(5, [[0,1],[0,2],[0,3],[1,4]]) is True

    print("✅ All graph tests passed.")
