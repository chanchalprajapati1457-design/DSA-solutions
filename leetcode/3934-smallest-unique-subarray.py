# Problem: 3934. Smallest Unique Subarray
# Link: https://leetcode.com/problems/smallest-unique-subarray/
# Difficulty: Hard
# Approach: If a unique subarray of length L exists, one of length L+1 exists too,
#           so binary search on the length. For a fixed length, use rolling hashes
#           of all windows and check if any hash appears exactly once.
# Time: O(n log n), Space: O(n)

import random
from collections import Counter

class Solution:
    def smallestUniqueSubarray(self, nums: list[int]) -> int:
        n = len(nums)
        MOD = (1 << 61) - 1
        BASE = random.randrange(10**6, MOD - 1)

        pre = [0] * (n + 1)   # prefix hashes
        pw = [1] * (n + 1)    # powers of BASE
        for i, x in enumerate(nums):
            pre[i + 1] = (pre[i] * BASE + x) % MOD
            pw[i + 1] = pw[i] * BASE % MOD

        def has_unique(L: int) -> bool:
            p = pw[L]
            cnt = Counter((pre[i + L] - pre[i] * p) % MOD for i in range(n - L + 1))
            return 1 in cnt.values()

        lo, hi = 1, n          # length n is always unique
        while lo < hi:
            mid = (lo + hi) // 2
            if has_unique(mid):
                hi = mid
            else:
                lo = mid + 1
        return lo