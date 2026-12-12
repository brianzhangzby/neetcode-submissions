from typing import List

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res = {}
        for i in strs:
            key = ''.join(sorted(i))
            if key not in res:
                res[key] = [i]
            else:
                res[key] += [i]
        return res.values()