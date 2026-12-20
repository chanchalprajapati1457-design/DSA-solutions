# Problem: 2104. Sum of Subarray Ranges
# Link: https://leetcode.com/problems/sum-of-subarray-ranges/
# Difficulty: Medium
# Approach: sum of ranges = sum of subarray maximums - sum of subarray minimums.
#           For every element count the subarrays where it is the maximum using a
#           monotonic stack (previous >= and next > boundaries to avoid double counting).
#           Minimums are the maximums of the negated array.
# Time: O(n), Space: O(n)

class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        def sum_of_maximums(a):
            n = len(a)
            left = [0] * n            # choices for the left end of subarrays where a[i] is the (leftmost) max
            right = [0] * n           # choices for the right end

            stack = []
            for i in range(n):
                while stack and a[stack[-1]] < a[i]:
                    stack.pop()
                left[i] = i - (stack[-1] if stack else -1)      # previous element >= a[i]
                stack.append(i)

            stack = []
            for i in range(n - 1, -1, -1):
                while stack and a[stack[-1]] <= a[i]:
                    stack.pop()
                right[i] = (stack[-1] if stack else n) - i      # next element > a[i]
                stack.append(i)

            return sum(a[i] * left[i] * right[i] for i in range(n))

        # sum of ranges = sum of maximums - sum of minimums (minimums = maximums of the negated array)
        return sum_of_maximums(nums) + sum_of_maximums([-x for x in nums])