class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        res = 0
        l, r = 0, 0
        freq = defaultdict(int)
        while r < len(s):
            freq[s[r]] += 1
            r += 1

            while l < r and r - l > len(freq):
                freq[s[l]] -= 1
                if freq[s[l]] == 0:
                    del freq[s[l]]
                l += 1
            
            # print(s[l:r+1])
            res = max(res, r - l)
        return res
