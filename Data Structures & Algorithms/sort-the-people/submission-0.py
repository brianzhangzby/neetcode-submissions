class Solution:
    def sortPeople(self, names: List[str], heights: List[int]) -> List[str]:
        tuples = []
        for i in range(len(names)):
            tuples.append((heights[i], names[i]))
        
        tuples.sort()
        res = []
        for tup in tuples[::-1]:
            res.append(tup[1])
        print(res)
        return res
