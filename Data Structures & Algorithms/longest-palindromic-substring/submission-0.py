class Solution:
    def longestPalindrome(self, s: str) -> str:
        dp = []
        n = len(s)
        if n == 0:
            return ""
        
        start = 0
        max_length = 1

        for i in range(n):
            dp.append([False]*n)
        
        for i in range(n):
            dp[i][i] = True
        
        for length in range(2, n+1):
            for i in range(n - length + 1):
                j = i + length - 1
                if length == 2 and s[i] == s[j]:
                    dp[i][j] = True
                    start, max_length = i, length
                
                if s[i] == s[j] and dp[i+1][j-1]:
                    dp[i][j] = True
                    start, max_length = i, length


        return s[start:start+max_length]