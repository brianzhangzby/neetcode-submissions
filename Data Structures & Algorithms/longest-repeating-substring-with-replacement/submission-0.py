class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        res, l = 0, 0
        freqs = {}
        for r in range(len(s)):
            freqs[s[r]] = 1 + freqs.get(s[r], 0)
            while (r - l + 1) - max(freqs.values()) > k:
                freqs[s[l]] -= 1
                l += 1
            res = max(res, r - l + 1)
        return res