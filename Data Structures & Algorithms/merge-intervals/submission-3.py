class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        if not intervals: 
            return []

        intervals.sort(key=lambda x: (x[0], x[1]))

        result = []
        prev = intervals[0]

        for curr in intervals:
            if curr[0] > prev[1]:
                result.append(prev)
                prev = curr
            else:
                prev[1] = max(prev[1], curr[1])
        
        if prev:
            result.append(prev)

        return result