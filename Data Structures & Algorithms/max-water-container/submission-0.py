class Solution:
    def maxArea(self, heights: List[int]) -> int:
        start, end = 0, len(heights) - 1
        maxarea = 0
        while start < end:
            area = (end - start) * min(heights[start], heights[end])
            maxarea = max(area, maxarea)

            if heights[start] >= heights[end]:
                end -= 1
            else:
                start += 1

        return maxarea