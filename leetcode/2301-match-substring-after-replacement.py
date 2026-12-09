# Problem: 2301. Match Substring After Replacement
# Link: https://leetcode.com/problems/match-substring-after-replacement/
# Difficulty: Hard
# Approach: For every character c of sub build a bitmask over s (bit k = s[k] can stand
#           for c). A start i is valid if bit i survives AND-ing mask[sub[j]] >> j for all j.
# Time: O(n * distinct_chars + m * n / 64), Space: O(n * distinct_chars / 64)

class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        n = len(s)
        allowed = {}                                   # old -> set of characters it can become
        for old, new in mappings:
            allowed.setdefault(old, set()).add(new)

        # mask[c] has bit k set when s[k] can match the character c of sub
        mask = {}
        for c in set(sub):
            ok = allowed.get(c, set())
            bits = ''.join('1' if (s[k] == c or s[k] in ok) else '0' for k in range(n - 1, -1, -1))
            mask[c] = int(bits, 2)

        # start position i works if bit (i + j) is set in mask[sub[j]] for every j
        acc = (1 << n) - 1
        for j, c in enumerate(sub):
            acc &= mask[c] >> j
            if acc == 0:
                return False
        return acc != 0