# Problem: 3500. Minimum Cost to Divide Array Into Subarrays
# Link: https://leetcode.com/problems/minimum-cost-to-divide-array-into-subarrays/
# Difficulty: Hard
# Approach: The sum of k * i * cost_i over the subarrays equals k * (cost of everything
#           from each subarray's start onwards), so the subarray index disappears:
#           dp[r] = min over l of dp[l] + P[r] * (C[r] - C[l]) + k * (C[n] - C[l])
# Time: O(n^2), Space: O(n)

class Solution:
    def minimumCost(self, nums: list[int], cost: list[int], k: int) -> int:
        n = len(nums)
        P = [0] * (n + 1)          # prefix sums of nums
        C = [0] * (n + 1)          # prefix sums of cost
        for i in range(n):
            P[i + 1] = P[i] + nums[i]
            C[i + 1] = C[i] + cost[i]

        INF = float('inf')
        dp = [INF] * (n + 1)       # dp[r] = min cost for the first r elements
        dp[0] = 0
        for r in range(1, n + 1):
            for l in range(r):
                # subarray l+1..r: P[r] * its cost + k * (cost of everything from its start onward)
                val = dp[l] + P[r] * (C[r] - C[l]) + k * (C[n] - C[l])
                if val < dp[r]:
                    dp[r] = val
        return dp[n]