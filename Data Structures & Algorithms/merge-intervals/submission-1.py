class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        res = []
        # sort array
        intervals.sort()
        # loop through intervals in sorted array
        for interval in intervals:
            # if res is empty
            if not res:
                res.append(interval)
            # elif next interval can be merged with current
            elif interval[0] <= res[-1][1]:
                res[-1][1] = max(interval[1], res[-1][1])
            # elif next interval can't be merged with current
            else:
                res.append(interval)
        return res