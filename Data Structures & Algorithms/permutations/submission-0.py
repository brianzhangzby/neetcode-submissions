class Solution:
    def __init__(self):
        self.res = []

    def permute(self, nums: List[int]) -> List[List[int]]:
        path = []
        used = [False] * len(nums)
        self.backtrack(nums, path, used)
        return self.res
    
    def backtrack(self, nums, path, used):
        if len(nums) == len(path):
            self.res.append(path.copy())
        
        for i in range(len(nums)):
            #we skipped used ones
            if used[i]:
                continue
            path.append(nums[i])
            used[i] = True
            self.backtrack(nums, path, used)
            path.pop()
            used[i] = False

