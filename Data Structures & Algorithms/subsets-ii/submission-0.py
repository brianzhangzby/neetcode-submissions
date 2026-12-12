class Solution:
    def __init__(self):
        self.res = []

    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        path = []
        nums.sort()
        self.backtrack(nums, path, 0)
        return self.res


    def backtrack(self, nums, path, start):
        self.res.append(path[:])
        for i in range(start, len(nums)):
            if nums[i] == nums[i-1] and i > start:
                continue
            path.append(nums[i])
            self.backtrack(nums, path, i+1)
            path.pop()



        