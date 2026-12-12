class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        freq = defaultdict(list)
        for string in strs:
            occ = [0] * 26
            for c in string:
                occ[ord('a')-ord(c)] += 1

            tmp = tuple(occ)
            if tmp in freq:
                freq[tmp].append(string)
            else:
                freq[tmp] = [string]
        res = []
        for key in freq:
            res.append(freq[key])
        return res
