class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        newdict = {}
        #creates value, index pair
        for i, j in enumerate(nums):
            newdict[j] = i

        for i, j in enumerate(nums):
            if target - j in newdict and i != newdict[target-j]:
                return [i, newdict[target-j]]