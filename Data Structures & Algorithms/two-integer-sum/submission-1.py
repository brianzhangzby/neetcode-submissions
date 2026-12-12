class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        newdict = {}
        for i, j in enumerate(nums):
            newdict[j] = i
        
        for i, j in enumerate(nums):
            if target - j in newdict and newdict[target - j] != i:
                return [i, newdict[target - j]]