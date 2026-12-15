# Problem: 1992. Find All Groups of Farmland
# Link: https://leetcode.com/problems/find-all-groups-of-farmland/
# Difficulty: Medium
# Approach: Groups are rectangles, so a top-left corner is a 1 with no 1 above it and
#           no 1 to its left. From it, walk down and right to find the bottom-right corner.
# Time: O(m * n), Space: O(1) extra

class Solution:
    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
        m, n = len(land), len(land[0])
        result = []

        for i in range(m):
            for j in range(n):
                if land[i][j] != 1:
                    continue
                if i > 0 and land[i - 1][j] == 1:      # not a top-left corner
                    continue
                if j > 0 and land[i][j - 1] == 1:
                    continue

                # top-left corner found: walk right and down to find the bottom-right corner
                r, c = i, j
                while r + 1 < m and land[r + 1][j] == 1:
                    r += 1
                while c + 1 < n and land[i][c + 1] == 1:
                    c += 1
                result.append([i, j, r, c])

        return result