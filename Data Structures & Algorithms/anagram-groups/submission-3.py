class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        """
        {counts in tuple : list of strings}
        represent occurences in tuple (encoding)
        (0, 0 ,0..., 0) -> 26 0s to represent ocurrences of characters
        everytime we check if this tuple already exists if not we add the dictionary
        if it does we append to the corresponding list

        returns values from the dictionary
        """
        res = {}
        for word in strs:
            freq = [0] * 26
            for c in word:
                
                index = ord('a') - ord(c)
                freq[index] += 1
            tup = tuple(freq)
            if tup in res:
                res[tup].append(word)
            else:
                res[tup] = [word]
        ret = []
        for key in res:
            ret.append(res[key])
        return ret

        