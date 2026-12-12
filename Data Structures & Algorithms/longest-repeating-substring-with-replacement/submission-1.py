class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        l, res = 0, 0
        newdict = {}
        for r in range(len(s)):
            newdict[s[r]] = 1 + newdict.get(s[r], 0)
            while (r - l + 1) - max(newdict.values()) > k:
                newdict[s[l]] -= 1
                l += 1
            res = max(res, r - l + 1)
        return res
            