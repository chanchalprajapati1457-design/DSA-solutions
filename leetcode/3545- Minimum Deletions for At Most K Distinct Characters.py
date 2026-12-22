# Problem: 3545. Minimum Deletions for At Most K Distinct Characters
# Link: https://leetcode.com/problems/minimum-deletions-for-at-most-k-distinct-characters/
# Difficulty: Easy
# Approach: Count character frequencies in s. If distinct count <= k, return 0.
#           Otherwise, sort frequencies ascending and delete the smallest
#           (distinct - k) frequencies to minimize total deletions.
# Time: O(n + Sigma log Sigma), Space: O(Sigma)  [Sigma <= 26]

from collections import Counter


class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        freq = Counter(s)
        distinct = len(freq)
        if distinct <= k:
            return 0

        counts = sorted(freq.values())
        deletions_needed = distinct - k
        return sum(counts[:deletions_needed])