class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        if len(intervals) == 1:
            return intervals
        intervals.sort(key=lambda x : x[0], reverse=False)
        n, i = len(intervals), 0
        result = [intervals[0]]
        for start, end in intervals:
            lastEnd = result[-1][1]

            # new interval, [1, 8] [15, 19]
            if start > lastEnd:
                result.append([start, end])
            # upgrading end, [1,4][1,2][1,7] -> 7
            else:
                result[-1][1] = max(lastEnd, end)
        return result