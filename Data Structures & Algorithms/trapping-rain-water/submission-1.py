class Solution:
    def trap(self, height: List[int]) -> int:
        left, right = 0, 0
        prev = 0
        res = 0
        leftmax, rightmax = [], []
        for i in range(len(height)):
            left = max(prev, left)
            leftmax.append(left)
            prev = height[i]
        prev = 0
        for i in range(len(height)-1,-1,-1):
            right = max(prev, right)
            rightmax = [right] + rightmax
            prev = height[i]
        print(leftmax)
        print(rightmax)
        for i in range(len(height)):
            if min(leftmax[i], rightmax[i]) - height[i] > 0:
                res += min(leftmax[i], rightmax[i]) - height[i]
        return res