# Problem: 319. Bulb Switcher
# Link: https://leetcode.com/problems/bulb-switcher/
# Difficulty: Medium
# Approach: Bulb i is toggled in round k iff k divides i. A bulb ends up ON
#           iff it has an odd number of divisors, which holds iff i is a
#           perfect square. Count of perfect squares <= n is floor(sqrt(n)).
# Time: O(1), Space: O(1)

import math


class Solution:
    def bulbSwitch(self, n: int) -> int:
        return math.isqrt(n)