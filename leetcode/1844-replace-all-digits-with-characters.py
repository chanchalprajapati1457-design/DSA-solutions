# Problem: 1844. Replace All Digits with Characters
# Link: https://leetcode.com/problems/replace-all-digits-with-characters/
# Difficulty: Easy
# Approach: For every odd index i, replace the digit with the character
#           shifted forward from s[i - 1] by that digit.
# Time: O(n), Space: O(n)

class Solution:
    def replaceDigits(self, s: str) -> str:
        res = list(s)
        for i in range(1, len(s), 2):
            res[i] = chr(ord(s[i - 1]) + int(s[i]))
        return "".join(res)