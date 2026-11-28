# Problem: 3947. Maximum Number of Items From Sale II
# Link: https://leetcode.com/problems/maximum-number-of-items-from-sale-ii/
# Difficulty: Medium
# Approach: Item i has d_i "double" copies (purchased + free = value 2) and then
#           only value-1 copies. A double copy beats a single copy of the cheapest
#           item only if its price < 2 * cheapest. Take those greedily by price,
#           then spend the rest on single copies of the cheapest item.
# Time: O(n log n), Space: O(n)

class Solution:
    def maximumSaleItems(self, items: list[list[int]], budget: int) -> int:
        n = len(items)

        # cnt[x] = how many items have factor x
        cnt = [0] * (n + 1)
        for f, _ in items:
            cnt[f] += 1

        # multiples[x] = how many items have a factor that is a multiple of x
        multiples = [0] * (n + 1)
        for x in range(1, n + 1):
            if cnt[x]:
                for y in range(x, n + 1, x):
                    multiples[x] += cnt[y]

        cheapest = min(p for _, p in items)

        # d = free copies item i can give (one per other item j with f_i | f_j)
        slots = []
        for f, p in items:
            d = multiples[f] - 1
            if d > 0 and p < 2 * cheapest:
                slots.append((p, d))
        slots.sort()

        left = budget
        value = 0
        for p, d in slots:
            take = min(d, left // p)
            value += 2 * take
            left -= take * p
            if take < d:
                break

        # remaining money buys single copies of the cheapest item (value 1 each)
        return value + left // cheapest