# Problem: 1202. Smallest String With Swaps
# Link: https://leetcode.com/problems/smallest-string-with-swaps/
# Difficulty: Medium
# Approach: Union-Find groups the indices that can be swapped with each other.
#           Inside every group, sort the characters and put them back on the
#           sorted indices.
# Time: O(n log n), Space: O(n)

from collections import defaultdict

class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        n = len(s)
        parent = list(range(n))

        def find(x: int) -> int:
            while parent[x] != x:
                parent[x] = parent[parent[x]]   # path compression
                x = parent[x]
            return x

        for a, b in pairs:
            ra, rb = find(a), find(b)
            if ra != rb:
                parent[ra] = rb

        # group the indices of every connected component
        groups = defaultdict(list)
        for i in range(n):
            groups[find(i)].append(i)

        res = list(s)
        for indices in groups.values():           # indices are already in increasing order
            chars = sorted(res[i] for i in indices)
            for i, ch in zip(indices, chars):
                res[i] = ch

        return "".join(res)