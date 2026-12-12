# Problem: 3732. Maximum Product of Three Elements After One Replacement
# Link: https://leetcode.com/problems/maximum-product-of-three-elements-after-one-replacement/
# Difficulty: Medium
# Approach: The replaced element can be set to +10^5 or -10^5 to make the product
#           positive, and using it in the triple is never worse. So the answer is
#           10^5 * (largest absolute value) * (second largest absolute value).
# Time: O(n), Space: O(1)

class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        LIMIT = 10**5
        first = second = 0
        for x in nums:
            a = abs(x)
            if a > first:
                first, second = a, first
            elif a > second:
                second = a
        return LIMIT * first * second