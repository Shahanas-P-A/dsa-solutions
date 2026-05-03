"""
Trees — DSA Solutions
=====================
Binary tree traversals and classic tree problems.
"""

from collections import deque
from typing import Optional, List


class TreeNode:
    """Standard binary tree node."""
    def __init__(self, val: int = 0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

    @staticmethod
    def from_list(values: List[Optional[int]]) -> Optional['TreeNode']:
        """Build a tree from level-order list (None = missing node)."""
        if not values:
            return None
        root = TreeNode(values[0])
        queue = deque([root])
        i = 1
        while queue and i < len(values):
            node = queue.popleft()
            if i < len(values) and values[i] is not None:
                node.left = TreeNode(values[i])
                queue.append(node.left)
            i += 1
            if i < len(values) and values[i] is not None:
                node.right = TreeNode(values[i])
                queue.append(node.right)
            i += 1
        return root


# ────────────────────────────────────────────
# 1. Maximum Depth of Binary Tree
# ────────────────────────────────────────────
def max_depth(root: Optional[TreeNode]) -> int:
    """
    Return the maximum depth (number of nodes along the longest path).

    Approach : Recursive DFS.
    Time     : O(n)
    Space    : O(h)  h = tree height (recursion stack)
    """
    if not root:
        return 0
    return 1 + max(max_depth(root.left), max_depth(root.right))


# ────────────────────────────────────────────
# 2. Invert Binary Tree
# ────────────────────────────────────────────
def invert_tree(root: Optional[TreeNode]) -> Optional[TreeNode]:
    """
    Mirror the binary tree left-right.

    Approach : Post-order DFS — swap children after recursing.
    Time     : O(n)
    Space    : O(h)
    """
    if not root:
        return None
    root.left, root.right = invert_tree(root.right), invert_tree(root.left)
    return root


# ────────────────────────────────────────────
# 3. Symmetric Tree
# ────────────────────────────────────────────
def is_symmetric(root: Optional[TreeNode]) -> bool:
    """
    Check whether a binary tree is a mirror of itself.

    Approach : Recursive mirror check on left and right subtrees.
    Time     : O(n)
    Space    : O(h)
    """
    def mirror(left, right):
        if not left and not right:
            return True
        if not left or not right:
            return False
        return (left.val == right.val
                and mirror(left.left, right.right)
                and mirror(left.right, right.left))
    return mirror(root.left, root.right) if root else True


# ────────────────────────────────────────────
# 4. Level Order Traversal (BFS)
# ────────────────────────────────────────────
def level_order(root: Optional[TreeNode]) -> List[List[int]]:
    """
    Return node values level by level.

    Approach : BFS with a deque; track level boundaries.
    Time     : O(n)
    Space    : O(n)  — queue holds up to n/2 nodes at the widest level
    """
    if not root:
        return []
    result, queue = [], deque([root])
    while queue:
        level = []
        for _ in range(len(queue)):
            node = queue.popleft()
            level.append(node.val)
            if node.left:  queue.append(node.left)
            if node.right: queue.append(node.right)
        result.append(level)
    return result


# ────────────────────────────────────────────
# 5. Validate Binary Search Tree
# ────────────────────────────────────────────
def is_valid_bst(root: Optional[TreeNode]) -> bool:
    """
    Verify that a binary tree satisfies BST ordering.

    Approach : DFS with min/max bounds propagated top-down.
    Time     : O(n)
    Space    : O(h)
    """
    def validate(node, lo=float('-inf'), hi=float('inf')):
        if not node:
            return True
        if not (lo < node.val < hi):
            return False
        return validate(node.left, lo, node.val) and validate(node.right, node.val, hi)
    return validate(root)


# ────────────────────────────────────────────
# 6. Lowest Common Ancestor of BST
# ────────────────────────────────────────────
def lowest_common_ancestor(root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
    """
    Find the LCA of nodes p and q in a BST.

    Approach : Use BST ordering to navigate: if both values are less than
               root, recurse left; if both greater, recurse right; else root is LCA.
    Time     : O(h)
    Space    : O(h)
    """
    if p.val < root.val and q.val < root.val:
        return lowest_common_ancestor(root.left, p, q)
    if p.val > root.val and q.val > root.val:
        return lowest_common_ancestor(root.right, p, q)
    return root


# ────────────────────────────────────────────
# 7. Path Sum
# ────────────────────────────────────────────
def has_path_sum(root: Optional[TreeNode], target: int) -> bool:
    """
    Check if there is a root-to-leaf path that sums to target.

    Approach : Recursive DFS — decrement target as we go deeper.
    Time     : O(n)
    Space    : O(h)
    """
    if not root:
        return False
    if not root.left and not root.right:
        return root.val == target
    return (has_path_sum(root.left,  target - root.val) or
            has_path_sum(root.right, target - root.val))


# ────────────────────────────────────────────
# Quick self-test
# ────────────────────────────────────────────
if __name__ == "__main__":
    root = TreeNode.from_list([3, 9, 20, None, None, 15, 7])
    assert max_depth(root) == 3
    assert level_order(root) == [[3], [9, 20], [15, 7]]

    sym = TreeNode.from_list([1, 2, 2, 3, 4, 4, 3])
    assert is_symmetric(sym) is True

    bst = TreeNode.from_list([2, 1, 3])
    assert is_valid_bst(bst) is True

    print("✅ All tree tests passed.")
