# Problem: 1203. Sort Items by Groups Respecting Dependencies
# Link: https://leetcode.com/problems/sort-items-by-groups-respecting-dependencies/
# Difficulty: Hard
# Approach: Give ungrouped items their own group. Topologically sort the items and
#           the groups separately (a cycle in either means no answer). Then place
#           items into their group's bucket in item order and output buckets in
#           group order.
# Time: O(n + m + edges), Space: O(n + m + edges)

from collections import deque

class Solution:
    def sortItems(self, n: int, m: int, group: list[int], beforeItems: list[list[int]]) -> list[int]:
        group = list(group)
        # every item without a group gets its own new group
        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1

        item_adj = [[] for _ in range(n)]
        item_in = [0] * n
        group_adj = [set() for _ in range(m)]
        group_in = [0] * m

        for i in range(n):
            for b in beforeItems[i]:               # b must come before i
                item_adj[b].append(i)
                item_in[i] += 1
                gb, gi = group[b], group[i]
                if gb != gi and gi not in group_adj[gb]:
                    group_adj[gb].add(gi)
                    group_in[gi] += 1

        def topo_sort(size, adj, indeg):
            queue = deque(v for v in range(size) if indeg[v] == 0)
            order = []
            while queue:
                v = queue.popleft()
                order.append(v)
                for w in adj[v]:
                    indeg[w] -= 1
                    if indeg[w] == 0:
                        queue.append(w)
            return order if len(order) == size else []

        item_order = topo_sort(n, item_adj, item_in)
        group_order = topo_sort(m, group_adj, group_in)
        if not item_order or not group_order:
            return []

        buckets = [[] for _ in range(m)]
        for it in item_order:                      # keeps the item order inside each group
            buckets[group[it]].append(it)

        result = []
        for g in group_order:
            result.extend(buckets[g])
        return result