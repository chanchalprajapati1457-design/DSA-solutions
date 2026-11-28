# Problem: 3946. Maximum Number of Items From Sale I
# Link: https://leetcode.com/problems/maximum-number-of-items-from-sale-i/
# Difficulty: Medium
# Approach: gain[i] = number of other items whose factor is a multiple of factor[i].
#           First copy of item i costs price[i] and is worth 1 + gain[i] -> 0/1 knapsack.
#           Remaining budget buys extra copies of the cheapest item (1 each).
# Time: O(n^2 + n * budget), Space: O(budget)

class Solution:
    def maxItems(self, items: list[list[int]], budget: int) -> int:
        n = len(items)

        # free copies gained by buying item i at least once
        gain = [0] * n
        for i in range(n):
            fi = items[i][0]
            for j in range(n):
                if j != i and items[j][0] % fi == 0:
                    gain[i] += 1

        # 0/1 knapsack: first copy of item i costs price and gives 1 + gain[i]
        dp = [0] * (budget + 1)
        for i in range(n):
            price = items[i][1]
            value = 1 + gain[i]
            for b in range(budget, price - 1, -1):
                if dp[b - price] + value > dp[b]:
                    dp[b] = dp[b - price] + value

        # leftover money buys extra copies of the cheapest item (1 item each)
        cheapest = min(p for _, p in items)
        return max(dp[b] + (budget - b) // cheapest for b in range(budget + 1))