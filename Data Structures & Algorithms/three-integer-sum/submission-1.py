from typing import List

class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        res = []
        nums.sort()  # Step 1: Sort the array
        
        for i in range(len(nums) - 2):
            # Skip duplicates for i
            if i > 0 and nums[i] == nums[i - 1]:
                continue
            
            start, end = i + 1, len(nums) - 1
            
            while start < end:
                three_sum = nums[i] + nums[start] + nums[end]
                
                if three_sum == 0:
                    res.append([nums[i], nums[start], nums[end]])
                    
                    # Skip duplicates for start and end
                    while start < end and nums[start] == nums[start + 1]:
                        start += 1
                    while start < end and nums[end] == nums[end - 1]:
                        end -= 1
                    
                    # Move pointers after processing a valid triplet
                    start += 1
                    end -= 1
                
                elif three_sum < 0:
                    start += 1  # Increase sum by moving start forward
                else:
                    end -= 1  # Decrease sum by moving end backward
        
        return res
