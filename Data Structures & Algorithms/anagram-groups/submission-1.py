from typing import List

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res = {}
        for i in strs:
            # same approach as sorting, but faster
            count = [0]*26
            for j in i:
                count[ord(j) - ord("a")] += 1
            key = tuple(count)
            if key not in res:
                res[key] = []
            res[key] += [i]
        
        return res.values()