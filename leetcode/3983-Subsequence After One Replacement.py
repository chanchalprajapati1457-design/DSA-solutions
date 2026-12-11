# Problem: 3983. Subsequence After One Replacement
# Link: https://leetcode.com/problems/subsequence-after-one-replacement/
# Difficulty: Medium
# Approach: Match prefixes of s greedily from left to right in t (pref[i]) and
#           suffixes of s greedily from right to left in t (suff[i]). To replace
#           s[i] with any letter, there must be at least one character in t
#           strictly between the end of s[0..i-1] and start of s[i+1..n-1].
# Time: O(n + m), Space: O(n)

class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n, m = len(s), len(t)

        # pref[i]: smallest index in t where s[0..i] finishes matching
        pref = [m] * n
        j = 0
        for i in range(n):
            while j < m and t[j] != s[i]:
                j += 1
            if j < m:
                pref[i] = j
                j += 1
            else:
                break

        # Already a subsequence with 0 replacements
        if pref[n - 1] < m:
            return True

        # suff[i]: largest index in t where s[i..n-1] starts matching
        suff = [-1] * n
        k = m - 1
        for i in range(n - 1, -1, -1):
            while k >= 0 and t[k] != s[i]:
                k -= 1
            if k >= 0:
                suff[i] = k
                k -= 1
            else:
                break

        # Try replacing s[i] with any lowercase letter
        for i in range(n):
            p = -1 if i == 0 else pref[i - 1]
            q = m if i == n - 1 else suff[i + 1]

            if p < m and q >= 0 and p + 1 < q:
                return True

        return False