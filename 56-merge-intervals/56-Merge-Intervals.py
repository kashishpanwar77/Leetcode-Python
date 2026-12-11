class Solution:
    def merge(self, intervals: list[list[int]]) -> list[list[int]]:
        intervals.sort()
        result = []
        start = intervals[0][0]
        end = intervals[0][1]

        for i in range(len(intervals)):
            if intervals[i][0] <= end:
                start = min(start, intervals[i][0])
                end = max(end, intervals[i][1])
            else:
                result.append([start,end])
                start = intervals[i][0]
                end = intervals[i][1]
        result.append([start,end])
        return result