class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        count1, count2 = 0, len(numbers)-1
        while numbers[count1] + numbers[count2] != target:
            if numbers[count1] + numbers[count2] < target:
                count1 += 1
            else:
                count2 -= 1
        return [count1+1, count2+1]

