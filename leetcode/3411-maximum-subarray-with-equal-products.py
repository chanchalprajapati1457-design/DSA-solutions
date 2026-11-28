# Problem: 3411. Maximum Subarray With Equal Products
# Link: https://leetcode.com/problems/maximum-subarray-with-equal-products/
# Difficulty: Easy
# Approach: For every start index, extend the subarray one element at a time while
#           maintaining product, gcd and lcm. Check prod == gcd * lcm.
# Time: O(n^2 * log(max)), Space: O(1)

from math import gcd

class Solution:
    def maxLength(self, nums: list[int]) -> int:
        n = len(nums)
        best = 0

        for i in range(n):
            prod = 1
            g = 0
            l = 1
            for j in range(i, n):
                x = nums[j]
                prod *= x
                g = gcd(g, x)
                l = l * x // gcd(l, x)
                if prod == g * l:
                    best = max(best, j - i + 1)

        return best