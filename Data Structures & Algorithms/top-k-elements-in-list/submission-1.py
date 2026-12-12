class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        #create a value/count pair hashmap
        newdict = {}
        #create a list, each element is a list of numbers that have the same count(index)
        freq = [[] for i in range(len(nums)+1)]
        res = []

        for i in nums:
            if i not in newdict:
                newdict[i] = 0
            newdict[i] += 1

        for i, j in newdict.items():
            freq[j].append(i)

        for i in range(len(freq)-1, 0, -1):
            for j in freq[i]:
                res.append(j)
                if len(res) == k:
                    return res

        