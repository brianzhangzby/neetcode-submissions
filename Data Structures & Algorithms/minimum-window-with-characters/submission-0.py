class Solution:
    def minWindow(self, s: str, t: str) -> str:
        want, window = {},{}
        for i in t:
            want[i] = 1 + want.get(i, 0)
        left, right = 0, 0
        valid = 0
        length = float('inf')
        start = 0
        while right < len(s):
            c = s[right]
            if c in want:
                window[c] = 1 + window.get(c, 0)
                if window[c] == want[c]:
                    valid += 1
            right += 1
            while valid == len(want):
                d = s[left]
                if d in want:
                    if window[d] == want[d]:
                        valid -= 1
                    window[d] -= 1
                if right-left < length:
                    length = right-left
                    start = left
                left += 1
        if length == float('inf'):
            return ''
        return s[start:start+length]

