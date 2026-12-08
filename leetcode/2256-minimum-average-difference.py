# Problem: 2256. Minimum Average Difference
# Link: https://leetcode.com/problems/minimum-average-difference/
# Difficulty: Medium
# Approach: Running prefix sum. For each index compute the left average and the
#           right average (0 when there are no elements) using integer division,
#           and keep the index with the smallest absolute difference.
# Time: O(n), Space: O(1)

class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        n = len(nums)
        total = sum(nums)
        left_sum = 0
        best_diff = float('inf')
        best_idx = 0

        for i in range(n):
            left_sum += nums[i]
            left_avg = left_sum // (i + 1)
            right_count = n - i - 1
            right_avg = (total - left_sum) // right_count if right_count else 0

            diff = abs(left_avg - right_avg)
            if diff < best_diff:               # strict <, so the smallest index wins ties
                best_diff = diff
                best_idx = i

        return best_idx