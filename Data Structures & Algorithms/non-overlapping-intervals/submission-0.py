class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals.sort(key=lambda x: x[1])
        res = 0
        prev_end = []

        for start, end in intervals:
            if not prev_end or start >= prev_end[1]:
                prev_end = [start, end]
            else:
                res += 1
        
        return res