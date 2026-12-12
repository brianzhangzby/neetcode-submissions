class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        # init 
        freq = defaultdict(int)
        slow = 0
        fast = 0
        result = 0
        max_freq = 0
        # iterate the fast pointer
        for fast in range(len(s)):
            # freq of new added char
            freq[s[fast]] += 1
            # work out length
            # work out max_freq here
            max_freq = max(max_freq, freq[s[fast]])
            # character need to replace =length - max freq
            while ((fast - slow + 1) - max_freq > k):
                    # shift left pointer
                freq[s[slow]] -= 1
                slow += 1
            result = max(result, (fast - slow + 1))

        return result