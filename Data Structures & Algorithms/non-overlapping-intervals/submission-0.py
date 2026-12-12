class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals.sort(key=lambda x: x[1])
        count = 0
        finish = float('-inf')
        for interval in intervals:
            if interval[0] >= finish:
                count += 1
                finish = interval[1]
        return len(intervals) - count