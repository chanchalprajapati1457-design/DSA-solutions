# Problem: 3872. Longest Arithmetic Sequence After Changing At Most One Element
# Link: https://leetcode.com/problems/longest-arithmetic-sequence-after-changing-at-most-one-element/
# Difficulty: Medium
# Approach: For every index i, compute `left[i]` (length of arithmetic subarray ending
#           at i with common difference `d_left[i]`) and `right[i]` (length of
#           arithmetic subarray starting at i with common difference `d_right[i]`).
#           Consider:
#           1) No replacement: max(left[i])
#           2) Replace one endpoint of a subarray: extend `left[i-1]` by 1 or `right[i+1]` by 1
#           3) Replace `nums[i]` to bridge `left[i-1]` and `right[i+1]` when `d_left[i-1] == d_right[i+1]`
#              and `nums[i+1] - nums[i-1]` is divisible by 2 with difference equal to that common diff.
# Time: O(n), Space: O(n)

class Solution:
    def longestArithmetic(self, nums: list[int]) -> int:
        n = len(nums)
        if n <= 2:
            return n

        # left[i]: length of longest arithmetic subarray ending at i
        # d_left[i]: its common difference (None if left[i] == 1)
        left = [1] * n
        d_left: list[int | None] = [None] * n
        for i in range(1, n):
            diff = nums[i] - nums[i - 1]
            if d_left[i - 1] == diff:
                left[i] = left[i - 1] + 1
            else:
                left[i] = 2
            d_left[i] = diff

        # right[i]: length of longest arithmetic subarray starting at i
        # d_right[i]: its common difference (None if right[i] == 1)
        right = [1] * n
        d_right: list[int | None] = [None] * n
        for i in range(n - 2, -1, -1):
            diff = nums[i + 1] - nums[i]
            if d_right[i + 1] == diff:
                right[i] = right[i + 1] + 1
            else:
                right[i] = 2
            d_right[i] = diff

        # Case 1: 0 replacements
        ans = max(left)

        for i in range(n):
            # Case 2a: Extend left subarray ending at i - 1 by changing nums[i]
            if i > 0:
                ans = max(ans, left[i - 1] + 1)

            # Case 2b: Extend right subarray starting at i + 1 by changing nums[i]
            if i + 1 < n:
                ans = max(ans, right[i + 1] + 1)

            # Case 3: Bridge left[i - 1] and right[i + 1] by replacing nums[i]
            if 0 < i < n - 1:
                span = nums[i + 1] - nums[i - 1]
                if span % 2 == 0:
                    d = span // 2
                    l_len = left[i - 1] if d_left[i - 1] == d else 1
                    r_len = right[i + 1] if d_right[i + 1] == d else 1
                    ans = max(ans, l_len + 1 + r_len)

        return ans