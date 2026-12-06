# Problem: 2097. Valid Arrangement of Pairs
# Link: https://leetcode.com/problems/valid-arrangement-of-pairs/
# Difficulty: Hard
# Approach: Each pair is a directed edge, so a valid arrangement is an Euler path.
#           Start at the node with out - in == 1 (or any node if none exists)
#           and run iterative Hierholzer's algorithm.
# Time: O(n), Space: O(n)

from collections import defaultdict

class Solution:
    def validArrangement(self, pairs: list[list[int]]) -> list[list[int]]:
        adj = defaultdict(list)
        diff = defaultdict(int)               # out-degree minus in-degree
        for u, v in pairs:
            adj[u].append(v)
            diff[u] += 1
            diff[v] -= 1

        # an Euler path starts at the node with out - in == 1 (if there is none, any node works)
        start = pairs[0][0]
        for node, d in diff.items():
            if d == 1:
                start = node
                break

        # iterative Hierholzer's algorithm
        stack = [start]
        path = []
        while stack:
            u = stack[-1]
            if adj[u]:
                stack.append(adj[u].pop())
            else:
                path.append(stack.pop())
        path.reverse()

        return [[path[i], path[i + 1]] for i in range(len(path) - 1)]