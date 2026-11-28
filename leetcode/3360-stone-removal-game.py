# Problem: 3360. Stone Removal Game
# Link: https://leetcode.com/problems/stone-removal-game/
# Difficulty: Easy
# Approach: Simulate the game. Count successful moves; if the count is odd,
#           the last mover was Alice, so Bob cannot move and Alice wins.
# Time: O(1) (at most 10 moves), Space: O(1)

class Solution:
    def canAliceWin(self, n: int) -> bool:
        take = 10
        moves = 0

        while take > 0 and n >= take:
            n -= take
            take -= 1
            moves += 1

        return moves % 2 == 1