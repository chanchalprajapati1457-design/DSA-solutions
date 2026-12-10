# Problem: 2295. Replace Elements in an Array
# Link: https://leetcode.com/problems/replace-elements-in-an-array/
# Difficulty: Medium
# Approach: Keep a hash map value -> index. For each operation, pop the old value's
#           index, write the new value there and store the new value's index.
# Time: O(n + m), Space: O(n)

class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        pos = {x: i for i, x in enumerate(nums)}      # value -> index
        for old, new in operations:
            i = pos.pop(old)
            nums[i] = new
            pos[new] = i
        return nums