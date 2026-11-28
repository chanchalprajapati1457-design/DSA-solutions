# Problem: 1352. Product of the Last K Numbers
# Link: https://leetcode.com/problems/product-of-the-last-k-numbers/
# Difficulty: Medium
# Approach: Prefix products, reset the list when a 0 is added.
#           If k reaches past the last zero, the answer is 0.
# Time: O(1) for add and getProduct, Space: O(n)

class ProductOfNumbers:

    def __init__(self):
        self.prefix = [1]

    def add(self, num: int) -> None:
        if num == 0:
            self.prefix = [1]
        else:
            self.prefix.append(self.prefix[-1] * num)

    def getProduct(self, k: int) -> int:
        if k >= len(self.prefix):
            return 0
        return self.prefix[-1] // self.prefix[-1 - k]