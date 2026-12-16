class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        if not intervals: 
            return []

        intervals.sort()

        result = [intervals[0]]

        for curr in intervals:
            if curr[0] > result[-1][1]:
                result.append(curr)
            else:
                result[-1][1] = max(result[-1][1], curr[1])
        
        return result