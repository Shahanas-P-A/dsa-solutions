"""
Dynamic Programming — DSA Solutions
=====================================
Classic DP problems with memoization and tabulation approaches.
"""

from typing import List
from functools import lru_cache


# ────────────────────────────────────────────
# 1. Fibonacci Number
# ────────────────────────────────────────────
def fib(n: int) -> int:
    """
    Return the nth Fibonacci number.

    Approach : Bottom-up DP with two variables (space optimized).
    Time     : O(n)
    Space    : O(1)
    """
    if n <= 1:
        return n
    a, b = 0, 1
    for _ in range(2, n + 1):
        a, b = b, a + b
    return b


# ────────────────────────────────────────────
# 2. Climbing Stairs
# ────────────────────────────────────────────
def climb_stairs(n: int) -> int:
    """
    Count distinct ways to climb n steps (1 or 2 steps at a time).

    Approach : Same recurrence as Fibonacci.
    Time     : O(n)
    Space    : O(1)
    """
    if n <= 2:
        return n
    a, b = 1, 2
    for _ in range(3, n + 1):
        a, b = b, a + b
    return b


# ────────────────────────────────────────────
# 3. Coin Change
# ────────────────────────────────────────────
def coin_change(coins: List[int], amount: int) -> int:
    """
    Find the fewest coins needed to make up 'amount'. Return -1 if impossible.

    Approach : 1-D DP table — dp[i] = min coins for amount i.
    Time     : O(amount * len(coins))
    Space    : O(amount)
    """
    INF = float('inf')
    dp = [INF] * (amount + 1)
    dp[0] = 0
    for i in range(1, amount + 1):
        for coin in coins:
            if coin <= i:
                dp[i] = min(dp[i], dp[i - coin] + 1)
    return dp[amount] if dp[amount] != INF else -1


# ────────────────────────────────────────────
# 4. Longest Common Subsequence
# ────────────────────────────────────────────
def longest_common_subsequence(text1: str, text2: str) -> int:
    """
    Find the length of the longest common subsequence of two strings.

    Approach : 2-D DP table.
    Time     : O(m * n)
    Space    : O(m * n)
    """
    m, n = len(text1), len(text2)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if text1[i-1] == text2[j-1]:
                dp[i][j] = dp[i-1][j-1] + 1
            else:
                dp[i][j] = max(dp[i-1][j], dp[i][j-1])
    return dp[m][n]


# ────────────────────────────────────────────
# 5. 0/1 Knapsack
# ────────────────────────────────────────────
def knapsack(weights: List[int], values: List[int], capacity: int) -> int:
    """
    Maximize value without exceeding weight capacity (each item used at most once).

    Approach : 2-D DP. dp[i][w] = max value using first i items and capacity w.
    Time     : O(n * W)
    Space    : O(n * W)
    """
    n = len(weights)
    dp = [[0] * (capacity + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        for w in range(capacity + 1):
            dp[i][w] = dp[i-1][w]
            if weights[i-1] <= w:
                dp[i][w] = max(dp[i][w], dp[i-1][w - weights[i-1]] + values[i-1])
    return dp[n][capacity]


# ────────────────────────────────────────────
# 6. Longest Increasing Subsequence
# ────────────────────────────────────────────
def length_of_lis(nums: List[int]) -> int:
    """
    Find the length of the longest strictly increasing subsequence.

    Approach : Binary search (patience sorting) — O(n log n) optimized.
    Time     : O(n log n)
    Space    : O(n)
    """
    import bisect
    tails = []
    for num in nums:
        pos = bisect.bisect_left(tails, num)
        if pos == len(tails):
            tails.append(num)
        else:
            tails[pos] = num
    return len(tails)


# ────────────────────────────────────────────
# 7. Word Break
# ────────────────────────────────────────────
def word_break(s: str, word_dict: List[str]) -> bool:
    """
    Determine if s can be segmented into words from the dictionary.

    Approach : 1-D DP. dp[i] = True if s[:i] can be segmented.
    Time     : O(n^2 * m)  m = average word length
    Space    : O(n)
    """
    word_set = set(word_dict)
    n = len(s)
    dp = [False] * (n + 1)
    dp[0] = True
    for i in range(1, n + 1):
        for j in range(i):
            if dp[j] and s[j:i] in word_set:
                dp[i] = True
                break
    return dp[n]


# ────────────────────────────────────────────
# Quick self-test
# ────────────────────────────────────────────
if __name__ == "__main__":
    assert fib(10) == 55
    assert climb_stairs(5) == 8
    assert coin_change([1, 5, 11], 15) == 3
    assert longest_common_subsequence("abcde", "ace") == 3
    assert knapsack([2, 3, 4], [3, 4, 5], 5) == 7
    assert length_of_lis([10, 9, 2, 5, 3, 7, 101, 18]) == 4
    assert word_break("leetcode", ["leet", "code"]) is True
    print("✅ All DP tests passed.")
