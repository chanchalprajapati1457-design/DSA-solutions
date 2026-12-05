# Problem: 3561. Resulting String After Adjacent Removals
# Link: https://leetcode.com/problems/resulting-string-after-adjacent-removals/
# Difficulty: Medium
# Approach: Stack. Pop when the new character is consecutive (circular) with the
#           top, otherwise push.
# Time: O(n), Space: O(n)

class Solution:
    def resultingString(self, s: str) -> str:
        stack = []
        for ch in s:
            if stack and abs(ord(ch) - ord(stack[-1])) in (1, 25):
                stack.pop()          # consecutive (circular), remove the pair
            else:
                stack.append(ch)
        return "".join(stack)
    