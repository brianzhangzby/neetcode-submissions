class Solution:

    def encode(self, strs: List[str]) -> str:
        res = ""
        for i in strs:
            res += str(len(i)) + '@' + i
        print(res)
        return res

    def decode(self, s: str) -> List[str]:
        res = []
        count = 0
        while count < len(s):
            temp = ''
            while s[count].isnumeric():
                temp += s[count]
                count += 1
            length = int(temp)
            res.append(s[count+1:count+length+1])
            count += length + 1
        return res

    # [abc, defg] -> "3#abc4#defg"

