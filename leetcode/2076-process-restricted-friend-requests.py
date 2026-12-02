# Problem: 2076. Process Restricted Friend Requests
# Link: https://leetcode.com/problems/process-restricted-friend-requests/
# Difficulty: Hard
# Approach: Union-Find. For a request between different groups, check every
#           restriction: if it connects exactly these two groups, merging is not allowed.
# Time: O(requests * restrictions * alpha(n)), Space: O(n)

class Solution:
    def friendRequests(self, n: int, restrictions: list[list[int]], requests: list[list[int]]) -> list[bool]:
        parent = list(range(n))

        def find(x: int) -> int:
            while parent[x] != x:
                parent[x] = parent[parent[x]]   # path compression
                x = parent[x]
            return x

        result = []
        for u, v in requests:
            ru, rv = find(u), find(v)

            if ru == rv:                       # already in the same friend group
                result.append(True)
                continue

            ok = True
            for x, y in restrictions:
                rx, ry = find(x), find(y)
                if (rx == ru and ry == rv) or (rx == rv and ry == ru):
                    ok = False                 # merging would join a restricted pair
                    break

            if ok:
                parent[ru] = rv                # union
            result.append(ok)

        return result