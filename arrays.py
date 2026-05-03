"""
Arrays — DSA Solutions
======================
Classic array problems with time & space complexity analysis.
"""

from typing import List, Optional


# ────────────────────────────────────────────
# 1. Two Sum
# ────────────────────────────────────────────
def two_sum(nums: List[int], target: int) -> List[int]:
    """
    Return indices of the two numbers that add up to target.

    Approach : Hash map — store each complement as we scan.
    Time     : O(n)
    Space    : O(n)
    """
    seen = {}
    for i, num in enumerate(nums):
        complement = target - num
        if complement in seen:
            return [seen[complement], i]
        seen[num] = i
    return []


# ────────────────────────────────────────────
# 2. Maximum Subarray (Kadane's Algorithm)
# ────────────────────────────────────────────
def max_subarray(nums: List[int]) -> int:
    """
    Find the contiguous subarray with the largest sum.

    Approach : Kadane's algorithm — track local vs global max.
    Time     : O(n)
    Space    : O(1)
    """
    max_sum = current = nums[0]
    for num in nums[1:]:
        current = max(num, current + num)
        max_sum = max(max_sum, current)
    return max_sum


# ────────────────────────────────────────────
# 3. Best Time to Buy and Sell Stock
# ────────────────────────────────────────────
def max_profit(prices: List[int]) -> int:
    """
    Maximize profit from one buy-sell transaction.

    Approach : Track minimum price seen so far; compute max profit.
    Time     : O(n)
    Space    : O(1)
    """
    if not prices:
        return 0
    min_price = float('inf')
    profit = 0
    for price in prices:
        min_price = min(min_price, price)
        profit = max(profit, price - min_price)
    return profit


# ────────────────────────────────────────────
# 4. Contains Duplicate
# ────────────────────────────────────────────
def contains_duplicate(nums: List[int]) -> bool:
    """
    Return True if any value appears at least twice.

    Approach : Hash set membership check.
    Time     : O(n)
    Space    : O(n)
    """
    return len(nums) != len(set(nums))


# ────────────────────────────────────────────
# 5. Product of Array Except Self
# ────────────────────────────────────────────
def product_except_self(nums: List[int]) -> List[int]:
    """
    Return array where output[i] = product of all elements except nums[i].
    Division not allowed.

    Approach : Prefix products left-to-right, suffix products right-to-left.
    Time     : O(n)
    Space    : O(1)  (output array not counted)
    """
    n = len(nums)
    result = [1] * n
    prefix = 1
    for i in range(n):
        result[i] = prefix
        prefix *= nums[i]
    suffix = 1
    for i in range(n - 1, -1, -1):
        result[i] *= suffix
        suffix *= nums[i]
    return result


# ────────────────────────────────────────────
# 6. Rotate Array
# ────────────────────────────────────────────
def rotate(nums: List[int], k: int) -> None:
    """
    Rotate array to the right by k steps (in-place).

    Approach : Reverse entire array, then reverse first k, then rest.
    Time     : O(n)
    Space    : O(1)
    """
    n = len(nums)
    k %= n

    def reverse(lo: int, hi: int):
        while lo < hi:
            nums[lo], nums[hi] = nums[hi], nums[lo]
            lo += 1
            hi -= 1

    reverse(0, n - 1)
    reverse(0, k - 1)
    reverse(k, n - 1)


# ────────────────────────────────────────────
# 7. Move Zeroes
# ────────────────────────────────────────────
def move_zeroes(nums: List[int]) -> None:
    """
    Move all 0s to the end while maintaining relative order (in-place).

    Approach : Two-pointer — write pointer tracks next non-zero position.
    Time     : O(n)
    Space    : O(1)
    """
    write = 0
    for num in nums:
        if num != 0:
            nums[write] = num
            write += 1
    for i in range(write, len(nums)):
        nums[i] = 0


# ────────────────────────────────────────────
# 8. Find Peak Element
# ────────────────────────────────────────────
def find_peak_element(nums: List[int]) -> int:
    """
    Find an index i such that nums[i] is a peak (greater than neighbors).

    Approach : Binary search — move toward the larger neighbor.
    Time     : O(log n)
    Space    : O(1)
    """
    lo, hi = 0, len(nums) - 1
    while lo < hi:
        mid = (lo + hi) // 2
        if nums[mid] > nums[mid + 1]:
            hi = mid
        else:
            lo = mid + 1
    return lo


# ────────────────────────────────────────────
# Quick self-test
# ────────────────────────────────────────────
if __name__ == "__main__":
    assert two_sum([2, 7, 11, 15], 9) == [0, 1]
    assert max_subarray([-2, 1, -3, 4, -1, 2, 1, -5, 4]) == 6
    assert max_profit([7, 1, 5, 3, 6, 4]) == 5
    assert contains_duplicate([1, 2, 3, 1]) is True
    assert product_except_self([1, 2, 3, 4]) == [24, 12, 8, 6]
    print("✅ All array tests passed.")
