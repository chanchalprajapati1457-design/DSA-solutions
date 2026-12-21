# Problem: 2060. Check if an Original String Exists Given Two Encoded Strings
# Link: https://leetcode.com/problems/check-if-an-original-string-exists-given-two-encoded-strings/
# Difficulty: Hard
# Approach: Memoized DFS over (i, j, diff) where diff = length produced by s1 minus
#           length produced by s2. When diff != 0 only the side that is behind moves;
#           when diff == 0 expand a digit group or match two equal letters.
# Time: O(n * m * D * 3) with |diff| < 1000, Space: O(n * m * D)

from functools import lru_cache

class Solution:
    def possiblyEquals(self, s1: str, s2: str) -> bool:
        n, m = len(s1), len(s2)

        @lru_cache(maxsize=None)
        def dfs(i: int, j: int, diff: int) -> bool:
            # diff = (length produced by s1 so far) - (length produced by s2 so far)
            if i == n and j == m:
                return diff == 0

            if diff == 0:
                # both sides are aligned: expand a digit group, or match two equal letters
                if i < n and s1[i].isdigit():
                    num = 0
                    for k in range(i, min(i + 3, n)):
                        if not s1[k].isdigit():
                            break
                        num = num * 10 + int(s1[k])
                        if dfs(k + 1, j, num):
                            return True
                if j < m and s2[j].isdigit():
                    num = 0
                    for k in range(j, min(j + 3, m)):
                        if not s2[k].isdigit():
                            break
                        num = num * 10 + int(s2[k])
                        if dfs(i, k + 1, -num):
                            return True
                if i < n and j < m and s1[i].isalpha() and s1[i] == s2[j]:
                    return dfs(i + 1, j + 1, 0)
                return False

            if diff > 0:
                # s1 is ahead, so s2 has to catch up
                if j == m:
                    return False
                if s2[j].isdigit():
                    num = 0
                    for k in range(j, min(j + 3, m)):
                        if not s2[k].isdigit():
                            break
                        num = num * 10 + int(s2[k])
                        if dfs(i, k + 1, diff - num):
                            return True
                    return False
                return dfs(i, j + 1, diff - 1)      # a letter of s2 uses one unit of s1's gap

            # diff < 0: s2 is ahead, so s1 has to catch up
            if i == n:
                return False
            if s1[i].isdigit():
                num = 0
                for k in range(i, min(i + 3, n)):
                    if not s1[k].isdigit():
                        break
                    num = num * 10 + int(s1[k])
                    if dfs(k + 1, j, diff + num):
                        return True
                return False
            return dfs(i + 1, j, diff + 1)

        return dfs(0, 0, 0)