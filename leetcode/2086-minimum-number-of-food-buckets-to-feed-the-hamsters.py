# Problem: 2086. Minimum Number of Food Buckets to Feed the Hamsters
# Link: https://leetcode.com/problems/minimum-number-of-food-buckets-to-feed-the-hamsters/
# Difficulty: Medium
# Approach: Greedy left to right. For an unfed hamster, place a bucket on its right if
#           possible (it can also feed the next hamster), otherwise on its left.
#           If neither side is free, the answer is -1.
# Time: O(n), Space: O(n)

class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        s = list(hamsters)
        n = len(s)
        count = 0

        for i in range(n):
            if s[i] != 'H':
                continue
            if i > 0 and s[i - 1] == 'B':          # already fed from the left
                continue
            if i + 1 < n and s[i + 1] == '.':      # best: bucket on the right (may also feed the next H)
                s[i + 1] = 'B'
                count += 1
            elif i > 0 and s[i - 1] == '.':        # otherwise bucket on the left
                s[i - 1] = 'B'
                count += 1
            else:
                return -1
        return count