# Problem: 672. Bulb Switcher II
# Link: https://leetcode.com/problems/bulb-switcher-ii/
# Difficulty: Medium
# Approach: Toggle operations commute and cancel mod 2, and the first 6 bulbs
#           (1..6) determine the periodicity of all four buttons (mod 2 and mod 3).
#           For presses == 0, only 1 state exists. For n == 1, at most 2 states.
#           For n == 2, 3 states when presses == 1, else 4. For n >= 3,
#           presses == 1 -> 4, presses == 2 -> 7, presses >= 3 -> 8.
# Time: O(1), Space: O(1)

class Solution:
    def flipLights(self, n: int, presses: int) -> int:
        if presses == 0:
            return 1
        if n == 1:
            return 2
        if n == 2:
            return 3 if presses == 1 else 4
        if presses == 1:
            return 4
        if presses == 2:
            return 7
        return 8