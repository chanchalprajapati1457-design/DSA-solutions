# Problem: 3738. Longest Non-Decreasing Subarray After Replacing at Most One Element
# Link: https://leetcode.com/problems/longest-non-decreasing-subarray-after-replacing-at-most-one-element/
# Difficulty: Medium
# Approach: Compute left[i] (length of non-decreasing subarray ending at i) and
#           right[i] (length of non-decreasing subarray starting at i). For each
#           index i as a potential replacement point, bridge left[i-1] and
#           right[i+1] when nums[i-1] <= nums[i+1], or extend one side.
# Time: O(n), Space: O(n)

class Solution:
    def longestSubarray(self, nums: list[int]) -> int:
        n = len(nums)

        left = [1] * n
        right = [1] * n

        for i in range(1, n):
            if nums[i] >= nums[i - 1]:
                left[i] = left[i - 1] + 1

        for i in range(n - 2, -1, -1):
            if nums[i] <= nums[i + 1]:
                right[i] = right[i + 1] + 1

        ans = max(left)

        for i in range(n):
            l = left[i - 1] if i > 0 else 0
            r = right[i + 1] if i < n - 1 else 0

            if i == 0 or i == n - 1:
                ans = max(ans, 1 + l + r)

            elif nums[i - 1] <= nums[i + 1]:
                ans = max(ans, l + 1 + r)

            else:
                ans = max(ans, l + 1, r + 1)

        return min(ans, n)