# Problem: 2124. Check if All A's Appears Before All B's
# Link: https://leetcode.com/problems/check-if-all-as-appears-before-all-bs/
# Difficulty: Easy
# Approach: An 'a' after a 'b' means "ba" appears as a substring. So the answer
#           is true only if "ba" is not in the string.
# Time: O(n), Space: O(1)

class Solution:
    def checkString(self, s: str) -> bool:
        return "ba" not in s