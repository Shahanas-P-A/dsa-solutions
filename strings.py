"""
Strings — DSA Solutions
========================
Common string manipulation and pattern problems.
"""

from collections import Counter
from typing import List


# ────────────────────────────────────────────
# 1. Valid Anagram
# ────────────────────────────────────────────
def is_anagram(s: str, t: str) -> bool:
    """
    Check if t is an anagram of s.

    Approach : Compare character frequency counts.
    Time     : O(n)
    Space    : O(1)  — at most 26 keys for lowercase English
    """
    return Counter(s) == Counter(t)


# ────────────────────────────────────────────
# 2. Valid Palindrome
# ────────────────────────────────────────────
def is_palindrome(s: str) -> bool:
    """
    Check if s reads the same forwards and backwards (alphanumeric only, case-insensitive).

    Approach : Two-pointer on filtered string.
    Time     : O(n)
    Space    : O(n)  (filtered copy); O(1) if we skip non-alphanumeric in-place
    """
    cleaned = [c.lower() for c in s if c.isalnum()]
    return cleaned == cleaned[::-1]


# ────────────────────────────────────────────
# 3. Longest Substring Without Repeating Characters
# ────────────────────────────────────────────
def length_of_longest_substring(s: str) -> int:
    """
    Find the length of the longest substring without repeating characters.

    Approach : Sliding window with a hash set.
    Time     : O(n)
    Space    : O(min(n, m))  m = charset size
    """
    char_index = {}
    max_len = start = 0
    for i, ch in enumerate(s):
        if ch in char_index and char_index[ch] >= start:
            start = char_index[ch] + 1
        char_index[ch] = i
        max_len = max(max_len, i - start + 1)
    return max_len


# ────────────────────────────────────────────
# 4. Group Anagrams
# ────────────────────────────────────────────
def group_anagrams(strs: List[str]) -> List[List[str]]:
    """
    Group strings that are anagrams of each other.

    Approach : Use sorted string as hash map key.
    Time     : O(n * k log k)  k = max string length
    Space    : O(n * k)
    """
    groups: dict = {}
    for word in strs:
        key = tuple(sorted(word))
        groups.setdefault(key, []).append(word)
    return list(groups.values())


# ────────────────────────────────────────────
# 5. Longest Common Prefix
# ────────────────────────────────────────────
def longest_common_prefix(strs: List[str]) -> str:
    """
    Find the longest common prefix among all strings.

    Approach : Horizontal scanning — shrink prefix until it matches.
    Time     : O(S)  S = sum of all characters
    Space    : O(1)
    """
    if not strs:
        return ""
    prefix = strs[0]
    for s in strs[1:]:
        while not s.startswith(prefix):
            prefix = prefix[:-1]
            if not prefix:
                return ""
    return prefix


# ────────────────────────────────────────────
# 6. Reverse Words in a String
# ────────────────────────────────────────────
def reverse_words(s: str) -> str:
    """
    Reverse word order in a string (words separated by spaces).

    Approach : Split on whitespace, reverse list, rejoin.
    Time     : O(n)
    Space    : O(n)
    """
    return " ".join(s.split()[::-1])


# ────────────────────────────────────────────
# 7. Roman to Integer
# ────────────────────────────────────────────
def roman_to_int(s: str) -> int:
    """
    Convert a Roman numeral string to an integer.

    Approach : Scan right-to-left; subtract if current < previous value.
    Time     : O(n)
    Space    : O(1)
    """
    values = {'I': 1, 'V': 5, 'X': 10, 'L': 50,
              'C': 100, 'D': 500, 'M': 1000}
    result = prev = 0
    for ch in reversed(s):
        curr = values[ch]
        result += curr if curr >= prev else -curr
        prev = curr
    return result


# ────────────────────────────────────────────
# 8. Count and Say
# ────────────────────────────────────────────
def count_and_say(n: int) -> str:
    """
    Generate the nth term of the count-and-say sequence.

    Approach : Iteratively build each term from the previous one.
    Time     : O(2^n)  (length roughly doubles each step)
    Space    : O(2^n)
    """
    result = "1"
    for _ in range(n - 1):
        new = []
        i = 0
        while i < len(result):
            ch = result[i]
            count = 1
            while i + count < len(result) and result[i + count] == ch:
                count += 1
            new.append(str(count) + ch)
            i += count
        result = "".join(new)
    return result


# ────────────────────────────────────────────
# Quick self-test
# ────────────────────────────────────────────
if __name__ == "__main__":
    assert is_anagram("anagram", "nagaram") is True
    assert is_palindrome("A man, a plan, a canal: Panama") is True
    assert length_of_longest_substring("abcabcbb") == 3
    assert longest_common_prefix(["flower", "flow", "flight"]) == "fl"
    assert roman_to_int("MCMXCIV") == 1994
    print("✅ All string tests passed.")
