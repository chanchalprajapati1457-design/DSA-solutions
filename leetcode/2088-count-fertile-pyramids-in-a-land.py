# Problem: 2088. Count Fertile Pyramids in a Land
# Link: https://leetcode.com/problems/count-fertile-pyramids-in-a-land/
# Difficulty: Hard
# Approach: dp[i][j] = tallest pyramid with apex (i, j) pointing up:
#           1 + min(dp[i+1][j-1], dp[i+1][j], dp[i+1][j+1]) for fertile cells.
#           Each apex gives dp - 1 pyramids (heights 2..dp). Inverse pyramids are the
#           same count on the upside-down grid.
# Time: O(m * n), Space: O(n)

class Solution:
    def countPyramids(self, grid: list[list[int]]) -> int:
        m, n = len(grid), len(grid[0])

        def count(g):
            total = 0
            below = [0] * n                       # dp of the row under the current one
            for i in range(m - 1, -1, -1):
                cur = [0] * n
                for j in range(n):
                    if g[i][j] == 0:
                        continue
                    if i == m - 1 or j == 0 or j == n - 1:
                        cur[j] = 1
                    else:
                        cur[j] = 1 + min(below[j - 1], below[j], below[j + 1])
                    total += cur[j] - 1           # heights 2 .. cur[j]
                below = cur
            return total

        # pyramids point up; inverse pyramids are pyramids of the upside-down grid
        return count(grid) + count(grid[::-1])